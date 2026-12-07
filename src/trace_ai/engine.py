from dataclasses import dataclass, asdict
from .models import Claim, Source


@dataclass(frozen=True)
class ConflictCandidate:
    claim_a: str
    claim_b: str
    reason: str
    review_priority: float

    def to_dict(self):
        return asdict(self)


def _key(text: str) -> str:
    return " ".join(text.casefold().split())


def find_conflicts(claims: list[Claim]) -> list[ConflictCandidate]:
    """Flag differing values for the same normalized subject/predicate.

    This intentionally conservative baseline does not infer semantic equivalence,
    negation, time validity, or domain-specific logic.
    """
    found = []
    for i, left in enumerate(claims):
        for right in claims[i + 1:]:
            same_slot = (_key(left.subject), _key(left.predicate)) == (
                _key(right.subject), _key(right.predicate)
            )
            if same_slot and _key(left.value) != _key(right.value):
                found.append(ConflictCandidate(
                    claim_a=left.claim_id,
                    claim_b=right.claim_id,
                    reason="Same subject and predicate, different recorded values; human review required.",
                    review_priority=0.5,
                ))
    return found


def evidence_strength(claim: Claim, sources: dict[str, Source]) -> dict:
    """Return a transparent heuristic, not a probability of truth."""
    source = sources.get(claim.source_id)
    hint = source.reliability_hint if source else 0.0
    completeness = sum(bool(x.strip()) for x in (
        claim.subject, claim.predicate, claim.value, claim.source_id
    )) / 4
    score = round(0.7 * hint + 0.3 * completeness, 3)
    return {
        "score": score,
        "label": "heuristic evidence-strength indicator",
        "warning": "Not a calibrated probability and not a verdict on truth.",
        "factors": {"source_reliability_hint": hint, "record_completeness": completeness},
    }


def build_report(claims: list[Claim], sources: dict[str, Source]) -> dict:
    return {
        "claim_count": len(claims),
        "conflict_candidates": [c.to_dict() for c in find_conflicts(claims)],
        "claim_assessments": [
            {"claim_id": c.claim_id, **evidence_strength(c, sources)} for c in claims
        ],
        "limitations": [
            "Conflict candidates require human review.",
            "Source hints are supplied metadata, not verified reliability.",
            "No claim is labelled true or false by this prototype.",
        ],
    }
