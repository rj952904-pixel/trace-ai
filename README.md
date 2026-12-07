# TRACE AI

**Trust-aware Reasoning, Adaptive Computation & Evidence** — an experimental, evidence-centred reasoning system.

TRACE AI is not a chatbot or a truth oracle. The v0.2 foundation stores claims and sources, flags explicit conflicts, records provenance, and produces a transparent review report. It does not independently establish whether a claim is true.

## v0.2 scope
- Claim and source records with stable IDs
- Transparent contradiction candidates for claims sharing a subject and predicate but differing in value
- Evidence strength as an explainable heuristic (not a calibrated probability)
- SQLite persistence and append-only audit events
- CLI demo and automated tests

## Quick start (Python 3.10+)
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
python -m trace_ai demo
pytest
```

## Research safeguards
- A conflict is a **candidate**, not proof that either claim is false.
- Source reliability scores are user-supplied metadata, not objective truth scores.
- Hashes detect changes to stored content; they do not prove source authenticity or factual accuracy.
- Keep original evidence and record transformations rather than silently overwriting data.

## Roadmap
1. v0.2: evidence records, conflict candidates, audit log, tests.
2. v0.3: graph-based provenance and temporal relations.
3. v0.4: adaptive review policy evaluated against fixed baselines.
4. v1.0: benchmark suite, reproducibility package, and documented limitations.
