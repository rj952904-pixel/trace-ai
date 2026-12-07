from trace_ai.models import Claim, Source
from trace_ai.engine import find_conflicts, evidence_strength


def test_conflict_detected_for_same_subject_predicate_different_values():
    claims = [
        Claim("c1", "Room A", "temperature", "22 C", "s1"),
        Claim("c2", "room a", "TEMPERATURE", "28 C", "s2"),
    ]
    conflicts = find_conflicts(claims)
    assert len(conflicts) == 1
    assert {conflicts[0].claim_a, conflicts[0].claim_b} == {"c1", "c2"}


def test_no_conflict_for_same_value():
    claims = [
        Claim("c1", "Room A", "temperature", "22 C", "s1"),
        Claim("c2", "Room A", "temperature", "22 C", "s2"),
    ]
    assert find_conflicts(claims) == []


def test_strength_is_explicit_heuristic():
    claim = Claim("c1", "Room A", "temperature", "22 C", "s1")
    result = evidence_strength(claim, {"s1": Source("s1", "sensor", 0.8)})
    assert 0 <= result["score"] <= 1
    assert "not a calibrated probability" in result["warning"]
