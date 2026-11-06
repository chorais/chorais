"""ECOS-CORE Stratum 4 — ADR-0105 Integrity evaluation surface.

Implements integrity *evaluation* (ADR-0105 §8, §8A, §13) and the §10.1
observation-transport integrity posture accepted from ADR-0103. ADR-0105
owns integrity evaluation; it does not own trust evaluation, observation
(ADR-0103), transport machinery, governance policy (§4B FA-2) or
organisation-specific integrity rules (§4B FA-6).

Normative boundaries honoured:

- NR-3  Integrity is separable from trust: integrity findings do not imply
        trust findings and trust findings do not imply integrity findings
        (§8.3, P-3). This module consumes integrity inputs only — a trust
        finding supplied as an integrity input is a loud error.
- NR-7  Integrity consumes evidence. Integrity does not fabricate evidence:
        absent inputs emit an UNKNOWN finding, never synthesised evidence.
- NR-10 Integrity outcomes never rewrite provenance (§6A.1).
- §8.2  Integrity inputs: Observation Records, Provenance Records,
        Signatures, Verification Evidence, Federation Records.
- §8A   Integrity changes are recorded as historical event records with the
        illustrative field set (Original Hash, Current Hash, Integrity
        Status, Integrity Failure Reason). No integrity event format is
        adopted (OQ-4).
- §9A   An integrity failure does not automatically abort execution (RA-9
        rejected): Integrity State → Governance Decision → Operational
        Consequence. This module therefore **raises nothing** on an integrity
        failure — it returns the finding and event record; consequences are
        governance decisions (``governance_consequence``).
- §10.1 Observation federation SHALL NOT inherit integrity-weakening
        transport postures (e.g. the estate's ``verify_signatures=False``
        sync-engine posture, a recorded boundary hazard, ADR-0103 §11.6)
        without explicit ADR-0105 governance. The posture is implemented as
        a contract-level governance predicate consuming the estate gate
        ``assert_observation_transport_governed`` by reference; no
        transport-path code is modified (standing authority constraint).
- §13   Evaluation consumes evidence and produces findings; no mechanism is
        mandated beyond this contract.
- NR-5  Integrity evaluation is auditable.

This module sits outside the RegistryHub (§18A, ADR-0097). See
CORE-D2-ADR-0105-SURFACE-DISPOSITIONS.md for the §18C estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from chorais.execution.evaluation_records import (
    AUDIT_FLOW_INTEGRITY_EVALUATION,
    EvaluationAuditRecord,
)
from chorais.execution.resource_contract import (
    ObservationTransportIntegrityError,
    assert_observation_transport_governed,
)
from chorais.execution.trust_evaluation import EvidenceRecord, TrustFinding

__all__ = [
    "INTEGRITY_INPUT_OBSERVATION_RECORDS",
    "INTEGRITY_INPUT_PROVENANCE_RECORDS",
    "INTEGRITY_INPUT_SIGNATURES",
    "INTEGRITY_INPUT_VERIFICATION_EVIDENCE",
    "INTEGRITY_INPUT_FEDERATION_RECORDS",
    "INTEGRITY_INPUT_CLASSES",
    "INTEGRITY_STATUS_PASS",
    "INTEGRITY_STATUS_FAIL",
    "INTEGRITY_STATUS_UNKNOWN",
    "INTEGRITY_STATUSES",
    "SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD",
    "TRANSPORT_POSTURE_VERIFIED",
    "TRANSPORT_POSTURE_EXPLICITLY_GOVERNED",
    "TRANSPORT_POSTURE_INHERITED_UNVERIFIED",
    "IntegrityFinding",
    "IntegrityEventRecord",
    "IntegrityEvaluationResult",
    "TransportIntegrityPosture",
    "IntegrityEvaluationError",
    "evaluate_integrity",
    "integrity_event_from_hash_comparison",
    "assess_observation_transport_posture",
]


# §8.2 integrity input classes.
INTEGRITY_INPUT_OBSERVATION_RECORDS = "observation_records"
INTEGRITY_INPUT_PROVENANCE_RECORDS = "provenance_records"
INTEGRITY_INPUT_SIGNATURES = "signatures"
INTEGRITY_INPUT_VERIFICATION_EVIDENCE = "verification_evidence"
INTEGRITY_INPUT_FEDERATION_RECORDS = "federation_records"

INTEGRITY_INPUT_CLASSES: tuple[str, ...] = (
    INTEGRITY_INPUT_OBSERVATION_RECORDS,
    INTEGRITY_INPUT_PROVENANCE_RECORDS,
    INTEGRITY_INPUT_SIGNATURES,
    INTEGRITY_INPUT_VERIFICATION_EVIDENCE,
    INTEGRITY_INPUT_FEDERATION_RECORDS,
)

# Illustrative integrity statuses — no integrity event format is adopted
# (OQ-4); these are internal record values, not a ratified taxonomy.
INTEGRITY_STATUS_PASS = "PASS"
INTEGRITY_STATUS_FAIL = "FAIL"
INTEGRITY_STATUS_UNKNOWN = "UNKNOWN"
INTEGRITY_STATUSES: tuple[str, ...] = (
    INTEGRITY_STATUS_PASS,
    INTEGRITY_STATUS_FAIL,
    INTEGRITY_STATUS_UNKNOWN,
)

# §10.1 recorded estate fact and named boundary hazard (ADR-0103 §11.6).
SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD = (
    "distributed_registry_sync_engine operates with verify_signatures=False "
    "(§10.1 recorded estate fact; recorded boundary hazard, ADR-0103 §11.6)"
)

# §10.1 transport-posture classifications (contract-level, non-transport).
TRANSPORT_POSTURE_VERIFIED = "VERIFIED"
TRANSPORT_POSTURE_EXPLICITLY_GOVERNED = "EXPLICITLY_GOVERNED"
TRANSPORT_POSTURE_INHERITED_UNVERIFIED = "INHERITED_UNVERIFIED"


class IntegrityEvaluationError(RuntimeError):
    """Raised when integrity evaluation semantics are violated (§8, NR-3, NR-7)."""


@dataclass(frozen=True)
class IntegrityFinding:
    """An integrity finding (§8); independent of trust findings (§8.3)."""

    subject: str
    status: str
    basis: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.status not in INTEGRITY_STATUSES:
            raise IntegrityEvaluationError(
                f"integrity finding status {self.status!r} is not an "
                f"illustrative status {list(INTEGRITY_STATUSES)} (OQ-4: no "
                "integrity event format adopted)"
            )


@dataclass(frozen=True)
class IntegrityEventRecord:
    """A historical integrity event record (§8A, illustrative fields).

    The event is an independent historical record: it does not rewrite
    provenance (NR-10) and does not mutate historical execution records.
    No integrity event format is adopted (OQ-4) — these are the digest's
    illustrative fields, carried as an internal record.
    """

    subject: str
    original_hash: str
    current_hash: str
    integrity_status: str
    integrity_failure_reason: str

    def __post_init__(self) -> None:
        if self.integrity_status not in INTEGRITY_STATUSES:
            raise IntegrityEvaluationError(
                f"integrity event status {self.integrity_status!r} is not an "
                f"illustrative status {list(INTEGRITY_STATUSES)}"
            )
        if self.integrity_status == INTEGRITY_STATUS_FAIL and not self.integrity_failure_reason:
            raise IntegrityEvaluationError(
                "an integrity FAIL event records its failure reason (§8A "
                "illustrative fields include Integrity Failure Reason)"
            )


@dataclass(frozen=True)
class IntegrityEvaluationResult:
    """The output of one integrity evaluation (§8, §13)."""

    subject: str
    findings: tuple[IntegrityFinding, ...]
    events: tuple[IntegrityEventRecord, ...]
    audit_record: EvaluationAuditRecord

    def __post_init__(self) -> None:
        for event in self.events:
            if not any(
                finding.status == event.integrity_status for finding in self.findings
            ) and event.integrity_status in (INTEGRITY_STATUS_FAIL, INTEGRITY_STATUS_PASS):
                raise IntegrityEvaluationError(
                    "an integrity event record corresponds to an emitted "
                    "finding of the same status (§8A: events record evaluated "
                    "integrity changes, they are not free-standing claims)"
                )


@dataclass(frozen=True)
class TransportIntegrityPosture:
    """The §10.1 contract-level transport-posture assessment."""

    posture: str
    governance_record: str | None
    hazard_recorded: bool
    detail: str

    def __post_init__(self) -> None:
        if self.posture not in (
            TRANSPORT_POSTURE_VERIFIED,
            TRANSPORT_POSTURE_EXPLICITLY_GOVERNED,
            TRANSPORT_POSTURE_INHERITED_UNVERIFIED,
        ):
            raise IntegrityEvaluationError(
                f"unknown transport posture {self.posture!r}"
            )
        if self.posture == TRANSPORT_POSTURE_EXPLICITLY_GOVERNED and not (
            isinstance(self.governance_record, str) and self.governance_record.strip()
        ):
            raise IntegrityEvaluationError(
                "an EXPLICITLY_GOVERNED posture carries its ADR-0105 "
                "governance record reference (§10.1)"
            )


def evaluate_integrity(
    subject: str,
    integrity_inputs: Mapping[str, Any],
) -> IntegrityEvaluationResult:
    """Evaluate integrity over the §8.2 input classes (§8, §13, NR-3, NR-7).

    ``integrity_inputs`` maps input classes to pre-existing input evidence.
    Present inputs are consumed by reference; an absent or empty class
    contributes an UNKNOWN finding basis — absent evidence is never converted
    into synthesised evidence (NR-7). Trust findings are **not** integrity
    inputs (§8.3, NR-3): supplying one is a loud error.

    Hash comparison against recorded original hashes is expressed through
    :func:`integrity_event_from_hash_comparison`; this function performs no
    hash comparison itself and — per RA-9 — never aborts execution.
    """
    if not isinstance(subject, str) or not subject:
        raise IntegrityEvaluationError("integrity evaluation subject must be a non-empty string")
    unknown_classes = sorted(set(integrity_inputs) - set(INTEGRITY_INPUT_CLASSES))
    if unknown_classes:
        raise IntegrityEvaluationError(
            f"supplied inputs contain non-§8.2 classes {unknown_classes}; "
            f"classes: {list(INTEGRITY_INPUT_CLASSES)}."
        )
    for key, value in integrity_inputs.items():
        items = value if isinstance(value, (list, tuple)) else (value,)
        for item in items:
            if isinstance(item, TrustFinding):
                raise IntegrityEvaluationError(
                    f"input class {key!r} carries a trust finding (§8.3, NR-3): "
                    "integrity findings do not imply trust findings and trust "
                    "findings do not imply integrity findings; trust findings "
                    "are not §8.2 integrity inputs"
                )
            if isinstance(item, EvidenceRecord):
                raise IntegrityEvaluationError(
                    f"input class {key!r} carries a trust evidence record "
                    "(§8.3, NR-2): trust evidence is a §7.2 trust-evaluation "
                    "input, not a §8.2 integrity input — the concerns are "
                    "separable and never fused"
                )

    findings: list[IntegrityFinding] = []
    consumed: list[str] = []
    for input_class in INTEGRITY_INPUT_CLASSES:
        present = integrity_inputs.get(input_class)
        if present:
            consumed.append(f"{input_class}:present")
            findings.append(
                IntegrityFinding(
                    subject=subject,
                    status=INTEGRITY_STATUS_UNKNOWN,
                    basis=(f"{input_class}:consumed-by-reference",),
                )
            )
        else:
            consumed.append(f"{input_class}:absent")
            findings.append(
                IntegrityFinding(
                    subject=subject,
                    status=INTEGRITY_STATUS_UNKNOWN,
                    basis=(f"{input_class}:absent",),
                )
            )

    audit = EvaluationAuditRecord(
        flow=AUDIT_FLOW_INTEGRITY_EVALUATION,
        subject=subject,
        consumed_inputs=tuple(consumed),
        emitted=(f"{len(findings)} integrity findings",),
        notes=(
            "§8.2 input classes consumed; §8.3 independence from trust "
            "findings; no integrity event format adopted (OQ-4); RA-9: no "
            "automatic execution failure",
        ),
    )
    return IntegrityEvaluationResult(
        subject=subject,
        findings=tuple(findings),
        events=(),
        audit_record=audit,
    )


def integrity_event_from_hash_comparison(
    subject: str,
    original_hash: str,
    current_hash: str,
) -> tuple[IntegrityFinding, IntegrityEventRecord]:
    """Compare a current hash against the recorded original hash (§8A).

    A mismatch produces an integrity FAIL finding and the illustrative
    integrity event record (Original Hash, Current Hash, Integrity Status,
    Integrity Failure Reason). Per RA-9 / §9A this function **raises
    nothing** on failure: the finding and event are returned for a governance
    decision — integrity failure never hard-wires to automatic execution
    failure. The event record never rewrites provenance (NR-10).
    """
    for name, value in (("original_hash", original_hash), ("current_hash", current_hash)):
        if not (isinstance(value, str) and value):
            raise IntegrityEvaluationError(
                f"{name} must be a non-empty recorded hash string; an absent "
                "hash is an absent input (NR-7), not an empty record"
            )
    if current_hash == original_hash:
        finding = IntegrityFinding(
            subject=subject,
            status=INTEGRITY_STATUS_PASS,
            basis=("hash comparison: current hash matches recorded original hash",),
        )
        event = IntegrityEventRecord(
            subject=subject,
            original_hash=original_hash,
            current_hash=current_hash,
            integrity_status=INTEGRITY_STATUS_PASS,
            integrity_failure_reason="",
        )
    else:
        finding = IntegrityFinding(
            subject=subject,
            status=INTEGRITY_STATUS_FAIL,
            basis=("hash comparison: current hash differs from recorded original hash",),
        )
        event = IntegrityEventRecord(
            subject=subject,
            original_hash=original_hash,
            current_hash=current_hash,
            integrity_status=INTEGRITY_STATUS_FAIL,
            integrity_failure_reason=(
                "current hash differs from recorded original hash (§8A "
                "illustrative failure reason; no event format adopted, OQ-4)"
            ),
        )
    return finding, event


def assess_observation_transport_posture(
    transport_config: Mapping[str, Any],
) -> TransportIntegrityPosture:
    """§10.1 posture: observation federation transport integrity (contract level).

    Observation federation SHALL NOT inherit integrity-weakening transport
    postures without explicit ADR-0105 governance (§10.1):

    - ``verify_signatures=True``            → VERIFIED.
    - ``verify_signatures=False``           → the estate gate
      :func:`assert_observation_transport_governed` is consumed by reference:
      transport without an explicit governance record raises
      :class:`ObservationTransportIntegrityError`; transport carrying one is
      EXPLICITLY_GOVERNED.
    - key absent                            → the transport would silently
      inherit the estate sync-engine posture (``verify_signatures=False``,
      the named §10.1 hazard); this is INHERITED_UNVERIFIED and requires an
      explicit ADR-0105 governance record, otherwise
      :class:`ObservationTransportIntegrityError` is raised.

    This is a governance predicate over transport *configuration*: no
    transport-path code is modified and no transport machinery is owned
    (standing authority constraint; observation remains ADR-0103).
    """
    if not isinstance(transport_config, Mapping):
        raise ObservationTransportIntegrityError(
            "transport configuration must be a mapping to assess §10.1 posture"
        )
    governance_record = transport_config.get("governance_record")
    has_governance_record = isinstance(governance_record, str) and governance_record.strip()

    verify_signatures = transport_config.get("verify_signatures")
    if verify_signatures is True:
        return TransportIntegrityPosture(
            posture=TRANSPORT_POSTURE_VERIFIED,
            governance_record=governance_record if has_governance_record else None,
            hazard_recorded=True,
            detail="transport performs signature verification (§8.2 verification evidence)",
        )
    if verify_signatures is False:
        # Estate gate consumed by reference (ADR-0103 §11.6): raises without
        # an explicit governance record.
        assert_observation_transport_governed(transport_config)
        return TransportIntegrityPosture(
            posture=TRANSPORT_POSTURE_EXPLICITLY_GOVERNED,
            governance_record=str(governance_record),
            hazard_recorded=True,
            detail=(
                "integrity-weakening transport posture carried under an "
                "explicit ADR-0105 governance record (§10.1); estate hazard: "
                f"{SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD}"
            ),
        )
    # Key absent: the transport would silently inherit the estate's
    # integrity-weakening sync-engine posture — the §10.1 hazard.
    if has_governance_record:
        return TransportIntegrityPosture(
            posture=TRANSPORT_POSTURE_EXPLICITLY_GOVERNED,
            governance_record=str(governance_record),
            hazard_recorded=True,
            detail=(
                "transport posture unspecified; inheritance of the estate "
                "sync-engine posture is acknowledged under an explicit "
                "ADR-0105 governance record (§10.1)"
            ),
        )
    raise ObservationTransportIntegrityError(
        "observation federation transport carries no explicit "
        "verify_signatures posture and no ADR-0105 governance record: it "
        "would silently inherit the estate's verify_signatures=False "
        "sync-engine posture (§10.1: observation federation SHALL NOT "
        "inherit integrity-weakening transport postures without explicit "
        "governance; estate hazard, ADR-0103 §11.6)"
    )