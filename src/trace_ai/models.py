from dataclasses import dataclass, asdict
from typing import Any
import hashlib
import json
import uuid


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:12]}"


@dataclass(frozen=True)
class Source:
    source_id: str
    label: str
    reliability_hint: float = 0.5
    source_type: str = "unspecified"

    def __post_init__(self):
        if not 0.0 <= self.reliability_hint <= 1.0:
            raise ValueError("reliability_hint must be between 0 and 1")


@dataclass(frozen=True)
class Claim:
    claim_id: str
    subject: str
    predicate: str
    value: str
    source_id: str
    observed_at: str | None = None
    context: str = ""

    def fingerprint(self) -> str:
        payload = json.dumps(asdict(self), sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
