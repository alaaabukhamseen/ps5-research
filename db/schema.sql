-- PS5 research database schema
-- Vocabulary: evidence grades A/B/C/D/U; verification statuses are explicit.
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS source (
  id             TEXT PRIMARY KEY,
  title          TEXT NOT NULL,
  url            TEXT,
  publisher      TEXT,
  source_type    TEXT,          -- vendor, researcher, community, tertiary, standard, tool
  evidence_grade TEXT CHECK (evidence_grade IN ('A','B','C','D','U')),
  accessed_at    TEXT,
  http_status    INTEGER,
  content_sha256 TEXT,
  notes          TEXT
);

CREATE TABLE IF NOT EXISTS firmware (
  id                  INTEGER PRIMARY KEY AUTOINCREMENT,
  version_label       TEXT NOT NULL UNIQUE,
  model               TEXT,          -- retail model number, e.g. CFI-1216A
  full_build_string   TEXT,
  release_date        TEXT,
  hardware_revision   TEXT,          -- die/board revision, not the model number
  kernel_version      TEXT,
  hypervisor_version  TEXT,
  verification_status TEXT NOT NULL DEFAULT 'unverified'
                      CHECK (verification_status IN ('unverified','partially_verified','verified')),
  source_id           TEXT REFERENCES source(id),
  notes               TEXT
);

CREATE TABLE IF NOT EXISTS component (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  name        TEXT NOT NULL UNIQUE,
  kind        TEXT,             -- kernel, hypervisor, loader, userland, webkit, bd-j, driver, crypto
  description TEXT
);

CREATE TABLE IF NOT EXISTS firmware_component (
  firmware_id    INTEGER NOT NULL REFERENCES firmware(id),
  component_id   INTEGER NOT NULL REFERENCES component(id),
  version_string TEXT,
  confidence     TEXT CHECK (confidence IN ('A','B','C','D','U')),
  source_id      TEXT REFERENCES source(id),
  notes          TEXT,
  PRIMARY KEY (firmware_id, component_id)
);

CREATE TABLE IF NOT EXISTS vulnerability (
  id               INTEGER PRIMARY KEY AUTOINCREMENT,
  external_id      TEXT,
  title            TEXT NOT NULL,
  vuln_class       TEXT,
  component_id     INTEGER REFERENCES component(id),
  disclosed_by     TEXT,
  disclosure_date  TEXT,
  affected_versions TEXT,       -- free text exactly as stated by the discloser
  fixed_in         TEXT,
  firmware_14_23   TEXT NOT NULL DEFAULT 'unknown'
                   CHECK (firmware_14_23 IN ('affected','not_affected','unknown')),
  evidence_grade   TEXT CHECK (evidence_grade IN ('A','B','C','D','U')),
  status           TEXT NOT NULL DEFAULT 'unverified'
                   CHECK (status IN ('unverified','reproduced','confirmed','disputed','retracted')),
  notes            TEXT
);

CREATE TABLE IF NOT EXISTS vulnerability_source (
  vulnerability_id INTEGER NOT NULL REFERENCES vulnerability(id) ON DELETE CASCADE,
  source_id        TEXT NOT NULL REFERENCES source(id),
  PRIMARY KEY (vulnerability_id, source_id)
);

-- Leads are explicitly NOT vulnerabilities. They are unverified pointers.
CREATE TABLE IF NOT EXISTS lead (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  title      TEXT NOT NULL UNIQUE,
  claim      TEXT,
  lead_type  TEXT,             -- public_artifact, observation, rumor, hypothesis, research_question
  confidence TEXT CHECK (confidence IN ('A','B','C','D','U')),
  status     TEXT NOT NULL DEFAULT 'needs_source'
             CHECK (status IN ('needs_source','investigating','supported','refuted','inconclusive')),
  source_id  TEXT REFERENCES source(id),
  notes      TEXT
);

-- A lead may rest on several sources. lead.source_id stays as the primary pointer;
-- every source behind a lead (including that one) is listed here with its role.
CREATE TABLE IF NOT EXISTS lead_source (
  lead_id   INTEGER NOT NULL REFERENCES lead(id) ON DELETE CASCADE,
  source_id TEXT    NOT NULL REFERENCES source(id),
  role      TEXT    NOT NULL DEFAULT 'supports'
            CHECK (role IN ('primary','supports','context','contradicts')),
  PRIMARY KEY (lead_id, source_id)
);

CREATE TABLE IF NOT EXISTS experiment (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  slug        TEXT NOT NULL UNIQUE,
  title       TEXT NOT NULL,
  hypothesis  TEXT,
  status      TEXT NOT NULL DEFAULT 'planned'
              CHECK (status IN ('planned','running','completed','abandoned')),
  firmware_id INTEGER REFERENCES firmware(id),
  created_at  TEXT,
  result      TEXT,
  notes       TEXT
);

CREATE INDEX IF NOT EXISTS idx_vuln_component ON vulnerability(component_id);
CREATE INDEX IF NOT EXISTS idx_vuln_status ON vulnerability(status);
CREATE INDEX IF NOT EXISTS idx_lead_status ON lead(status);
CREATE INDEX IF NOT EXISTS idx_lead_source_source ON lead_source(source_id);
