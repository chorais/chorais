"""ECOS-CORE Stratum 4 — ADR-0105 Governance consequence surface.

Implements governance *consequences* (ADR-0105 §9, §9A, §14). ADR-0105 owns
governance consequences; it does not own governance policy (§4B FA-2), trust
evaluation, integrity evaluation, provenance evaluation, or any authority
act. Authority remains external.

Normative boundaries honoured:

- NR-4  Governance consequences are explicit: every consequence names its
        outcome and rationale.
- NR-9  Governance consequences follow findings. Governance does not produce
        findings: this surface consumes existing
        :class:`TrustFinding` / :class:`IntegrityFinding` /
        :class:`ProvenanceFinding` objects and rejects raw evidence (evidence
        is not a finding). A consequence invoked with no findings emits no
        finding — it records "no findings consumed".
- §9.2  Governance consumes Trust Findings, Integrity Findings and Provenance
        Findings; it does not produce them (P-4).
- §9.3  Illustrative outcomes: Allow, Restrict, Require Review, Deny, Record,
        Escalate. **No governance taxonomy is ratified** (OQ-2): these are
        illustrative values for validation, extensible by governance.
- §9A   Change tolerance: Integrity State → Governance Decision →
        Operational Consequence — **not** Integrity State → Automatic
        Execution Failure (RA-9 rejected). An integrity finding carries no
        automatic consequence: without a governance decision the recorded
        state simply stands, execution is not affected, and the default
        posture is Record. No code path maps an integrity FAIL finding to
        Deny automatically.
- §11.3 Governance participation ownership belongs to ADR-0105; resolution,
        admission and candidate-set ownership remain ADR-0104 (NR-8).
- §14   Governance consequence ownership only: no governance policy is
        mandated or implemented.
- NR-5  Governance consequences are auditable.
- §18C  The estate's governance-fatal machinery
        (``RuntimeFailureSemanticsEngine`` FAIL_STOP vocabulary,
        ``chorais/runtime/admissibility.py``) is consumed by reference as a
        possible operational-consequence vocabulary pointer; it is not
        extended, and no governance-fatal code is created here.

This module sits outside the RegistryHub (§18A, ADR-0097). See
CORE-D2-ADR-0105-SURFACE-DISPOSITIONS.md for the §18C estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence

from chorais.execution.evaluation_records import (
    AUDIT_FLOW_GOVERNANCE_CONSEQUENCE,
    EvaluationAuditRecord,
)
from chorais.execution.integrity_evaluation import IntegrityFinding
from chorais.execution.provenance_evaluation import ProvenanceFinding
from chorais.execution.trust_evaluation import TrustFinding

__all__ = [
    "OUTCOME_ALLOW",
    "OUTCOME_RESTRICT",
    "OUTCOME_REQUIRE_REVIEW",
    "OUTCOME_DENY",
    "OUTCOME_RECORD",
    "OUTCOME_ESCALATE",
    "ILLUSTRATIVE_OUTCOMES",
    "ESTATE_FAIL_STOP_REFERENCE",
    "GovernanceDecision",
    "OperationalConsequence",
    "GovernanceConsequenceError",
    "consequence_finding_signature",
    "determine_operational_consequence",
]


# §9.3 illustrative outcomes — NOT a ratified taxonomy (OQ-2 deferred).
OUTCOME_ALLOW = "ALLOW"
OUTCOME_RESTRICT = "RESTRICT"
OUTCOME_REQUIRE_REVIEW = "REQUIRE_REVIEW"
OUTCOME_DENY = "DENY"
OUTCOME_RECORD = "RECORD"
OUTCOME_ESCALATE = "ESCALATE"

ILLUSTRATIVE_OUTCOMES: tuple[str, ...] = (
    OUTCOME_ALLOW,
    OUTCOME_RESTRICT,
    OUTCOME_REQUIRE_REVIEW,
    OUTCOME_DENY,
    OUTCOME_RECORD,
    OUTCOME_ESCALATE,
)

# §18C consumed-by-reference pointer to the estate's terminal governance
# vocabulary (FAIL_STOP <-> governance-fatal codes). Consumed, never
# extended; no governance-fatal code is created by ADR-0105.
ESTATE_FAIL_STOP_REFERENCE = (
    "chorais.runtime.admissibility.RECOVERY_ACTION_FAIL_STOP "
    "(estate governance-fatal vocabulary, consumed by reference, §18C)"
)


class GovernanceConsequenceError(RuntimeError):
    """Raised when governance-consequence semantics are violated (§9, NR-9)."""


@dataclass(frozen=True)
class GovernanceDecision:
    """A governance decision consuming existing findings (§9.2).

    Decisions are made by governance (external authority); this record type
    carries the decision into the consequence chain. ``finding_refs`` point
    at findings that already exist — a decision cannot create a finding
    (NR-9, P-4).
    """

    outcome: str
    rationale: str
    finding_refs: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.outcome not in ILLUSTRATIVE_OUTCOMES:
            raise GovernanceConsequenceError(
                f"outcome {self.outcome!r} is not an illustrative §9.3 outcome "
                f"{list(ILLUSTRATIVE_OUTCOMES)}; no governance taxonomy is "
                "ratified (OQ-2) — outcomes are illustrative and extensible "
                "by governance, not invented here"
            )
        if not (isinstance(self.rationale, str) and self.rationale.strip()):
            raise GovernanceConsequenceError(
                "governance consequences are explicit (NR-4): every decision "
                "carries a rationale"
            )
        if not self.finding_refs:
            raise GovernanceConsequenceError(
                "a governance decision consumes at least one existing finding "
                "by reference (§9.2, NR-9); a decision without findings is "
                "recorded through the no-findings posture of "
                "determine_operational_consequence, not as an empty decision"
            )


@dataclass(frozen=True)
class OperationalConsequence:
    """The operational consequence of a governance decision (§9A chain).

    ``execution_affected`` records whether execution is affected. The
    no-decision posture (§9A, RA-9 rejected) yields ``execution_affected``
    False with outcome RECORD: an integrity state without a governance
    decision never aborts execution automatically. The consequence carries
    its audit record (NR-5).
    """

    outcome: str
    rationale: str
    execution_affected: bool
    finding_refs: tuple[str, ...]
    audit_record: EvaluationAuditRecord
    recovery_action_ref: str | None = None

    def __post_init__(self) -> None:
        if self.outcome not in ILLUSTRATIVE_OUTCOMES:
            raise GovernanceConsequenceError(
                f"operational consequence outcome {self.outcome!r} is not an "
                f"illustrative §9.3 outcome {list(ILLUSTRATIVE_OUTCOMES)}"
            )
        if self.audit_record.flow != AUDIT_FLOW_GOVERNANCE_CONSEQUENCE:
            raise GovernanceConsequenceError(
                "an operational consequence carries a governance-consequence "
                "audit record (NR-5)"
            )


def consequence_finding_signature(findings: Sequence[Any]) -> tuple[str, ...]:
    """By-reference descriptions of consumed findings for audit carriage."""
    return tuple(sorted({type(finding).__name__ for finding in findings}))


def determine_operational_consequence(
    decision: GovernanceDecision | None,
    findings: Sequence[TrustFinding | IntegrityFinding | ProvenanceFinding],
) -> OperationalConsequence:
    """Exercise the §9A change-tolerance chain.

    Integrity State → Governance Decision → Operational Consequence:

    - With a :class:`GovernanceDecision`: the consequence carries the
      decision's illustrative outcome and rationale; execution behaviour is
      affected only by Restrict/Deny outcomes — Record, Require Review,
      Escalate and Allow add governance state without constraining execution
      (the change-tolerance posture, §9A): strict reject is not hard-wired.
    - Without a decision (RA-9 rejected): the finding stands recorded,
      execution is **not** affected, and the outcome is RECORD. No code path
      maps an integrity FAIL finding to automatic execution failure.

    Findings must pre-exist: raw evidence objects are rejected loudly
    (NR-9 — governance follows findings, it does not produce them).
    """
    finding_types = {type(finding) for finding in findings}
    allowed = {TrustFinding, IntegrityFinding, ProvenanceFinding}
    foreign = finding_types - allowed
    if foreign:
        raise GovernanceConsequenceError(
            f"governance consequences consume Trust, Integrity and Provenance "
            f"findings (§9.2); supplied objects of type "
            f"{sorted(t.__name__ for t in foreign)} are not findings — "
            "evidence is not a finding and governance does not produce "
            "findings (NR-9, P-4)"
        )

    if decision is None:
        audit = EvaluationAuditRecord(
            flow=AUDIT_FLOW_GOVERNANCE_CONSEQUENCE,
            subject="governance-consequence-chain",
            consumed_inputs=consequence_finding_signature(findings) or ("no findings consumed",),
            emitted=("no-decision posture: outcome RECORD, execution unaffected",),
            notes=(
                "§9A change tolerance; RA-9 rejected: integrity failure does "
                "not automatically prevent execution — a governance decision "
                "intervenes",
            ),
        )
        return OperationalConsequence(
            outcome=OUTCOME_RECORD,
            rationale=(
                "no governance decision present: the integrity/trust/"
                "provenance state stands recorded and execution is not "
                "affected (§9A; RA-9 rejected — no automatic execution "
                "failure)"
            ),
            execution_affected=False,
            finding_refs=tuple(f"finding:{type(f).__name__}:{i}" for i, f in enumerate(findings)),
            audit_record=audit,
        )

    execution_affected = decision.outcome in (
        OUTCOME_RESTRICT,
        OUTCOME_DENY,
    )
    recovery_action_ref = (
        ESTATE_FAIL_STOP_REFERENCE
        if decision.outcome == OUTCOME_DENY
        else None
    )
    audit = EvaluationAuditRecord(
        flow=AUDIT_FLOW_GOVERNANCE_CONSEQUENCE,
        subject="governance-consequence-chain",
        consumed_inputs=(
            tuple(consequence_finding_signature(findings))
            + (f"decision:{decision.outcome}",)
        ),
        emitted=(f"operational consequence {decision.outcome}",),
        notes=("§9A change-tolerance chain exercised; no taxonomy ratified (OQ-2)",),
    )
    return OperationalConsequence(
        outcome=decision.outcome,
        rationale=decision.rationale,
        execution_affected=execution_affected,
        finding_refs=decision.finding_refs,
        audit_record=audit,
        recovery_action_ref=recovery_action_ref,
    )