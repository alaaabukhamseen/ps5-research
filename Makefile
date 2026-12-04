.PHONY: help env verify db report check clean

help:
	@echo "make env     - audit host toolchain -> data/env-report.txt"
	@echo "make verify  - fetch registered sources and log verification results"
	@echo "make db      - create and seed db/ps5_research.db"
	@echo "make report  - print Markdown status report"
	@echo "make check   - validate JSON, CSV, Python, and shell files"
	@echo "make clean   - remove generated db and caches"

env:
	./tools/check_env.sh

verify:
	python3 ./tools/verify_sources.py

db:
	python3 ./tools/firmware_db.py init
	python3 ./tools/firmware_db.py seed

report:
	python3 ./tools/firmware_db.py report

check:
	python3 ./tools/check_repo.py

clean:
	rm -f db/ps5_research.db
	find . -name '__pycache__' -type d -prune -exec rm -rf {} +
