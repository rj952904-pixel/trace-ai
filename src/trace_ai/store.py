import json
import sqlite3
from dataclasses import asdict
from pathlib import Path
from .models import Claim, Source


SCHEMA = '''
CREATE TABLE IF NOT EXISTS sources (
  source_id TEXT PRIMARY KEY, payload TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS claims (
  claim_id TEXT PRIMARY KEY, payload TEXT NOT NULL, content_hash TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS audit_events (
  event_id INTEGER PRIMARY KEY AUTOINCREMENT,
  event_type TEXT NOT NULL, record_id TEXT NOT NULL, payload TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
'''


class EvidenceStore:
    def __init__(self, path: str | Path = "trace_ai.db"):
        self.path = str(path)
        with self._connect() as con:
            con.executescript(SCHEMA)

    def _connect(self):
        return sqlite3.connect(self.path)

    def add_source(self, source: Source):
        payload = json.dumps(asdict(source), ensure_ascii=False, sort_keys=True)
        with self._connect() as con:
            con.execute("INSERT INTO sources VALUES (?, ?)", (source.source_id, payload))
            con.execute("INSERT INTO audit_events(event_type, record_id, payload) VALUES (?, ?, ?)",
                        ("SOURCE_ADDED", source.source_id, payload))

    def add_claim(self, claim: Claim):
        payload = json.dumps(claim.to_dict(), ensure_ascii=False, sort_keys=True)
        with self._connect() as con:
            con.execute("INSERT INTO claims VALUES (?, ?, ?)",
                        (claim.claim_id, payload, claim.fingerprint()))
            con.execute("INSERT INTO audit_events(event_type, record_id, payload) VALUES (?, ?, ?)",
                        ("CLAIM_ADDED", claim.claim_id, payload))

    def get_all(self):
        with self._connect() as con:
            sources = [Source(**json.loads(row[0])) for row in
                       con.execute("SELECT payload FROM sources ORDER BY rowid")]
            claims = [Claim(**json.loads(row[0])) for row in
                      con.execute("SELECT payload FROM claims ORDER BY rowid")]
        return claims, {s.source_id: s for s in sources}

    def audit_log(self):
        with self._connect() as con:
            return con.execute(
                "SELECT event_id, event_type, record_id, payload, created_at "
                "FROM audit_events ORDER BY event_id"
            ).fetchall()
