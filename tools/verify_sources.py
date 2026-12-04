#!/usr/bin/env python3
"""Fetch registered sources, record HTTP status and content hashes.

Stdlib only. This proves what was retrieved and when; it does not judge truth.
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources" / "sources.json"
LOG = ROOT / "sources" / "verification-log.jsonl"
STATUS = ROOT / "sources" / "verification-status.json"
UA = "ps5-research/0.1 (source-verification; local research)"
MAX_BYTES = 5 * 1024 * 1024


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch(url: str, timeout: int) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(MAX_BYTES + 1)  # one extra byte tells "exactly MAX" from "more"
            truncated = len(body) > MAX_BYTES
            body = body[:MAX_BYTES]
            return {
                "ok": True,
                "http_status": resp.status,
                "final_url": resp.geturl(),
                "bytes": len(body),
                "truncated": truncated,
                "sha256": hashlib.sha256(body).hexdigest(),
            }
    except urllib.error.HTTPError as exc:
        return {"ok": False, "http_status": exc.code, "error": f"HTTPError {exc.code}"}
    except Exception as exc:  # network, TLS, timeout, DNS
        return {"ok": False, "http_status": None, "error": f"{type(exc).__name__}: {exc}"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--only", help="verify a single source id")
    ap.add_argument("--timeout", type=int, default=20)
    ap.add_argument("--strict", action="store_true", help="exit non-zero if any fetch fails")
    args = ap.parse_args()

    data = json.loads(SOURCES.read_text())
    sources = data.get("sources", [])
    if args.only:
        sources = [s for s in sources if s["id"] == args.only]
        if not sources:
            print(f"unknown source id: {args.only}", file=sys.stderr)
            return 2

    status = {}
    if STATUS.exists():
        try:
            status = json.loads(STATUS.read_text())
        except json.JSONDecodeError:
            status = {}

    failures = 0
    attempted = 0
    fetched = 0
    skipped = 0
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as log:
        for src in sources:
            url = src.get("url")
            if not url:
                skipped += 1
                print(f"skip {src['id']}: no url")
                continue
            attempted += 1
            result = fetch(url, args.timeout)
            record = {
                "source_id": src["id"],
                "url": url,
                "checked_at": utc_now(),
                **result,
            }
            log.write(json.dumps(record, ensure_ascii=False) + "\n")
            status[src["id"]] = record
            if result["ok"]:
                fetched += 1
                print(f"OK   {src['id']:<24} {result['http_status']} {result['bytes']}B")
            else:
                failures += 1
                print(f"FAIL {src['id']:<24} {result.get('http_status')} {result.get('error')}")

    STATUS.write_text(json.dumps(status, indent=2, ensure_ascii=False) + "\n")
    print(
        f"\n{attempted} URLs attempted: {fetched} fetched, {failures} failed, "
        f"{skipped} skipped (no URL); log={LOG.relative_to(ROOT)}"
    )
    if args.strict and failures:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
