from trace_ai.models import Claim, Source
from trace_ai.store import EvidenceStore


def test_store_persists_records_and_audit(tmp_path):
    store = EvidenceStore(tmp_path / "test.db")
    source = Source("s1", "Test source", 0.7)
    claim = Claim("c1", "A", "status", "open", "s1")
    store.add_source(source)
    store.add_claim(claim)
    claims, sources = store.get_all()
    assert claims == [claim]
    assert sources["s1"] == source
    assert [row[1] for row in store.audit_log()] == ["SOURCE_ADDED", "CLAIM_ADDED"]
