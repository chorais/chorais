"""ECOS-CORE Stratum 4 — ADR-0105 shared evaluation records.

Shared record machinery for the ADR-0105 provenance / trust / integrity /
governance-consequence evaluation surfaces (ADR-0105 §4, §4A):

- **NR-5**  Trust participation, integrity evaluation, provenance evaluation
  and governance consequences are auditable: every evaluation flow emits an
  :class:`EvaluationAuditRecord`.
- **§18B**  Trust and integrity findings participate in deterministic
  processes as recorded inputs **frozen at the point of consumption**.
  :class:`FrozenEvaluationInput` carries the canonical serialisation and hash
  of consumed findings; re-running a deterministic process from the recorded
  inputs yields the same outcome regardless of subsequent trust changes.
  ADR-0096 replay identity and ADR-0104 frozen selection composition are
  preserved; no alternate replay logic is introduced.

This module carries records only. It performs no evaluation, creates no
evidence (NR-6/NR-7) and produces no findings (NR-9). It sits outside the
RegistryHub (§18A, ADR-0097). See CORE-D2-ADR-0105-SURFACE-DISPOSITIONS.md
for the §18C estate inventory.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Mapping, Sequence

__all__ = [
    "AUDIT_FLOW_TRUST_PARTICIPATION",
    "AUDIT_FLOW_INTEGRITY_EVALUATION",
    "AUDIT_FLOW_PROVENANCE_EVALUATION",
    "AUDIT_FLOW_GOVERNANCE_CONSEQUENCE",
    "EVALUATION_AUDIT_FLOWS",
    "EvaluationAuditRecord",
    "FrozenEvaluationInput",
    "EvaluationRecordsError",
    "freeze_evaluation_inputs",
    "verify_frozen_input_equality",
]


AUDIT_FLOW_TRUST_PARTICIPATION = "trust_participation"
AUDIT_FLOW_INTEGRITY_EVALUATION = "integrity_evaluation"
AUDIT_FLOW_PROVENANCE_EVALUATION = "provenance_evaluation"
AUDIT_FLOW_GOVERNANCE_CONSEQUENCE = "governance_consequence"

# NR-5: all four evaluation/consequence flows are auditable.
EVALUATION_AUDIT_FLOWS: tuple[str, ...] = (
    AUDIT_FLOW_TRUST_PARTICIPATION,
    AUDIT_FLOW_INTEGRITY_EVALUATION,
    AUDIT_FLOW_PROVENANCE_EVALUATION,
    AUDIT_FLOW_GOVERNANCE_CONSEQUENCE,
)


class EvaluationRecordsError(RuntimeError):
    """Raised when evaluation-record semantics are violated (NR-5, §18B)."""


@dataclass(frozen=True)
class EvaluationAuditRecord:
    """Audit record emitted by every ADR-0105 evaluation flow (NR-5).

    ``consumed_inputs`` and ``emitted`` are by-reference descriptions of what
    the flow consumed and emitted. The record is immutable history: it is
    never rewritten by later trust, integrity or governance outcomes (NR-10).
    """

    flow: str
    subject: str
    consumed_inputs: tuple[str, ...]
    emitted: tuple[str, ...]
    notes: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.flow not in EVALUATION_AUDIT_FLOWS:
            raise EvaluationRecordsError(
                f"Unknown audit flow {self.flow!r}; auditable flows (NR-5): "
                f"{list(EVALUATION_AUDIT_FLOWS)}."
            )

    def serialise(self) -> str:
        """Deterministic serialisation for audit carriage.

        This is an internal audit serialisation, not a ratified provenance or
        integrity-event format (OQ-3/OQ-4 remain deferred).
        """
        return json.dumps(
            {
                "flow": self.flow,
                "subject": self.subject,
                "consumed_inputs": list(self.consumed_inputs),
                "emitted": list(self.emitted),
                "notes": list(self.notes),
            },
            sort_keys=True,
            separators=(",", ":"),
        )


@dataclass(frozen=True)
class FrozenEvaluationInput:
    """A finding input frozen at the point of consumption (§18B).

    ``payload`` is the canonical serialisation of the consumed findings at
    consumption time; ``input_hash`` is its deterministic hash. A subsequent
    trust change does not alter the recorded input: deterministic processes
    re-run from these recorded inputs yield identical outcomes (§18B).
    """

    payload: str
    input_hash: str

    def __post_init__(self) -> None:
        if not isinstance(self.payload, str) or not self.payload:
            raise EvaluationRecordsError("frozen evaluation input payload must be a non-empty string")
        if not isinstance(self.input_hash, str) or not self.input_hash:
            raise EvaluationRecordsError("frozen evaluation input hash must be a non-empty string")


def _canonical_payload(value: Any) -> str:
    """Canonical JSON serialisation used only for frozen-input recording.

    Composes with the estate's canonical serialisation posture (ADR-0012
    lineage); it makes no new format claim (OQ-3/OQ-4 deferred).
    """
    if isinstance(value, str):
        return value
    return json.dumps(value, sort_keys=True, separators=(",", ":"), default=repr)


def freeze_evaluation_inputs(findings: Sequence[Any]) -> FrozenEvaluationInput:
    """Freeze consumed findings as a recorded deterministic input (§18B).

    The findings must already exist: freezing records what was consumed and
    creates nothing (NR-6/NR-7/NR-9 — a frozen input is a record of prior
    findings, not a finding).
    """
    if not findings:
        raise EvaluationRecordsError(
            "freeze_evaluation_inputs requires at least one consumed finding; "
            "an empty finding set is recorded by the consuming flow's audit "
            "record, not as a fabricated frozen input (NR-6/NR-7/NR-9)."
        )
    payload = _canonical_payload(
        [_canonical_payload(finding) for finding in findings]
    )
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return FrozenEvaluationInput(payload=payload, input_hash=digest)


def verify_frozen_input_equality(record: FrozenEvaluationInput, payload: Any) -> bool:
    """Verify (do not recompute) frozen-input equality (§18B).

    Follows the estate's verify-equality replay posture: the recorded payload
    is compared against the supplied payload; nothing is re-evaluated. A
    sequence payload is canonicalised the same way :func:`freeze_evaluation_inputs`
    canonicalised it (per-element), so a frozen input verifies against both the
    original findings and the recorded serialisation.
    """
    if isinstance(payload, str):
        candidate = payload
    elif isinstance(payload, (list, tuple)):
        candidate = _canonical_payload([_canonical_payload(item) for item in payload])
    else:
        candidate = _canonical_payload(payload)
    digest = hashlib.sha256(candidate.encode("utf-8")).hexdigest()
    return digest == record.input_hash and candidate == record.payload


def inputs_signature(findings: Sequence[Any]) -> tuple[str, ...]:
    """By-reference descriptions of consumed findings for audit carriage."""
    return tuple(sorted({type(finding).__name__ for finding in findings}))


def mapping_signature(mapping: Mapping[str, Any]) -> tuple[str, ...]:
    """By-reference descriptions of consumed mapping keys for audit carriage."""
    return tuple(sorted(mapping.keys()))