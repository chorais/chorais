"""ECOS-CORE Stratum 4 — ADR-0105 Trust evaluation surface.

Implements trust *evaluation* (ADR-0105 §7, §7A, §11A, §12). ADR-0105 owns
trust evaluation; it does not own identity (ADR-0101), capability (ADR-0102),
resource observation (ADR-0103), selection, resolution or admission
(ADR-0104), governance policy (§4B FA-2) or trust decisions (§4B FA-4).

Normative boundaries honoured:

- NR-2  Trust is separable from Identity, Capability and Resource
        Observation: this module consumes evidence classes; it never fuses
        with them (§5 P-1/P-2).
- NR-6  Trust consumes evidence. Trust does not create evidence: every
        consumed evidence record must pre-exist and carry a source reference;
        evaluation over absent evidence emits an absent/unknown finding, never
        synthesised evidence.
- NR-8  Trust participation does not redefine Selection, Resolution or
        Admission: ownership of those remains ADR-0104 (§11, §11A).
- §7.2  Trust inputs are five evidence classes: Identity Evidence, Provenance
        Evidence, Observation Evidence, Federation Evidence, Integrity
        Findings.
- §7.3  Trust outputs are Trust Findings, Confidence Findings and Governance
        Inputs.
- §7A   Composite trust layering: declaration-side trust metadata
        participates **as evidence**; declaration is not evaluation.
        Evaluation ownership remains ADR-0105, application ownership ADR-0104,
        consequence ownership ADR-0105.
- §11A  Trust and governance findings participate through two distinct,
        non-collapsible surfaces: resolution-time participation (ADR-0104
        §14) and admission-time participation (ADR-0104 §10.4). Collapsing
        the surfaces is a testable violation.
- §12   Evaluation consumes evidence and produces findings; no implementation
        mechanism is mandated beyond this contract, and no trust *model* is
        adopted (OQ-1 deferred): finding vocabularies below are illustrative
        and non-ratified.
- §18B  Findings consumed by deterministic processes are frozen at the point
        of consumption (``evaluation_records``).
- NR-5  Trust participation is auditable.

This module sits outside the RegistryHub (§18A, ADR-0097). See
CORE-D2-ADR-0105-SURFACE-DISPOSITIONS.md for the §18C estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Sequence

from chorais.execution.evaluation_records import (
    AUDIT_FLOW_TRUST_PARTICIPATION,
    EvaluationAuditRecord,
    EvaluationRecordsError,
    freeze_evaluation_inputs,
    inputs_signature,
)

__all__ = [
    "EVIDENCE_IDENTITY",
    "EVIDENCE_PROVENANCE",
    "EVIDENCE_OBSERVATION",
    "EVIDENCE_FEDERATION",
    "EVIDENCE_INTEGRITY_FINDINGS",
    "TRUST_EVIDENCE_CLASSES",
    "TRUST_FINDING_POSITIVE",
    "TRUST_FINDING_NEGATIVE",
    "TRUST_FINDING_NO_FINDING",
    "TRUST_FINDING_UNKNOWN",
    "TRUST_FINDING_STANCES",
    "CONFIDENCE_LOW",
    "CONFIDENCE_MEDIUM",
    "CONFIDENCE_HIGH",
    "CONFIDENCE_LEVELS",
    "PARTICIPATION_SURFACE_RESOLUTION",
    "PARTICIPATION_SURFACE_ADMISSION",
    "PARTICIPATION_SURFACES",
    "EvidenceRecord",
    "TrustFinding",
    "ConfidenceFinding",
    "GovernanceInput",
    "TrustEvaluationResult",
    "TrustParticipationCarrier",
    "TrustEvaluationError",
    "TrustParticipationSurfaceError",
    "evaluate_trust",
    "declaration_as_evidence",
    "resolution_time_participation",
    "admission_time_participation",
    "assert_participation_surface",
    "participation_inputs_signature",
]


# §7.2 evidence classes (inputs).
EVIDENCE_IDENTITY = "identity_evidence"
EVIDENCE_PROVENANCE = "provenance_evidence"
EVIDENCE_OBSERVATION = "observation_evidence"
EVIDENCE_FEDERATION = "federation_evidence"
EVIDENCE_INTEGRITY_FINDINGS = "integrity_findings"

TRUST_EVIDENCE_CLASSES: tuple[str, ...] = (
    EVIDENCE_IDENTITY,
    EVIDENCE_PROVENANCE,
    EVIDENCE_OBSERVATION,
    EVIDENCE_FEDERATION,
    EVIDENCE_INTEGRITY_FINDINGS,
)

# §7.3 output vocabularies — illustrative and non-ratified (OQ-1 deferred).
TRUST_FINDING_POSITIVE = "POSITIVE"
TRUST_FINDING_NEGATIVE = "NEGATIVE"
TRUST_FINDING_NO_FINDING = "NO_FINDING"
TRUST_FINDING_UNKNOWN = "UNKNOWN"
TRUST_FINDING_STANCES: tuple[str, ...] = (
    TRUST_FINDING_POSITIVE,
    TRUST_FINDING_NEGATIVE,
    TRUST_FINDING_NO_FINDING,
    TRUST_FINDING_UNKNOWN,
)

CONFIDENCE_LOW = "LOW"
CONFIDENCE_MEDIUM = "MEDIUM"
CONFIDENCE_HIGH = "HIGH"
CONFIDENCE_LEVELS: tuple[str, ...] = (CONFIDENCE_LOW, CONFIDENCE_MEDIUM, CONFIDENCE_HIGH)

# §11A participation surfaces — two distinct, non-collapsible surfaces.
PARTICIPATION_SURFACE_RESOLUTION = "resolution"
PARTICIPATION_SURFACE_ADMISSION = "admission"
PARTICIPATION_SURFACES: tuple[str, ...] = (
    PARTICIPATION_SURFACE_RESOLUTION,
    PARTICIPATION_SURFACE_ADMISSION,
)


class TrustEvaluationError(RuntimeError):
    """Raised when trust evaluation semantics are violated (§7, NR-2, NR-6)."""


class TrustParticipationSurfaceError(RuntimeError):
    """Raised when §11A participation surfaces are collapsed or misused."""


@dataclass(frozen=True)
class EvidenceRecord:
    """A pre-existing evidence record consumed by trust evaluation (§7.2).

    ``source_ref`` is a by-reference pointer to where the evidence already
    exists. Trust evaluation consumes evidence; it never creates it (NR-6) —
    an :class:`EvidenceRecord` can only be constructed explicitly by the
    evidence holder, and evaluation rejects records without a source.
    """

    evidence_class: str
    source_ref: str
    description: str = ""

    def __post_init__(self) -> None:
        if self.evidence_class not in TRUST_EVIDENCE_CLASSES:
            raise TrustEvaluationError(
                f"Unknown trust evidence class {self.evidence_class!r}; §7.2 "
                f"classes: {list(TRUST_EVIDENCE_CLASSES)}."
            )
        if not (isinstance(self.source_ref, str) and self.source_ref.strip()):
            raise TrustEvaluationError(
                "evidence records carry a by-reference source_ref (NR-6: trust "
                "consumes evidence; it does not create it)"
            )


@dataclass(frozen=True)
class TrustFinding:
    """A trust finding (§7.3); vocabulary illustrative, OQ-1 deferred."""

    subject: str
    stance: str
    basis: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.stance not in TRUST_FINDING_STANCES:
            raise TrustEvaluationError(
                f"trust finding stance {self.stance!r} is not an illustrative "
                f"stance {list(TRUST_FINDING_STANCES)} (OQ-1 deferred: no "
                "canonical trust model adopted)"
            )


@dataclass(frozen=True)
class ConfidenceFinding:
    """A confidence finding (§7.3); vocabulary illustrative, OQ-1 deferred."""

    subject: str
    level: str
    basis: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.level not in CONFIDENCE_LEVELS:
            raise TrustEvaluationError(
                f"confidence level {self.level!r} is not an illustrative level "
                f"{list(CONFIDENCE_LEVELS)} (OQ-1 deferred)"
            )


@dataclass(frozen=True)
class GovernanceInput:
    """A governance input referencing findings by reference only (§7.3).

    A governance input points at existing findings; it is not itself a
    finding and creates none (NR-9).
    """

    subject: str
    finding_refs: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.finding_refs:
            raise TrustEvaluationError(
                "a governance input references at least one existing finding "
                "by reference (NR-9: governance consumes findings, never "
                "produces them)"
            )


@dataclass(frozen=True)
class TrustEvaluationResult:
    """The output of one trust evaluation (§7.3, §12)."""

    subject: str
    trust_findings: tuple[TrustFinding, ...]
    confidence_findings: tuple[ConfidenceFinding, ...]
    governance_inputs: tuple[GovernanceInput, ...]
    audit_record: EvaluationAuditRecord


@dataclass(frozen=True)
class TrustParticipationCarrier:
    """A §11A participation carrier for trust/governance findings.

    The carrier is typed for exactly one participation surface: resolution-
    time participation (ADR-0104 §14) or admission-time participation
    (ADR-0104 §10.4). The surfaces shall not be collapsed (§11A, ADR-0104
    §21): consuming a carrier against the other surface raises loudly.
    """

    surface: str
    subject: str
    finding_refs: tuple[str, ...]
    frozen_inputs: tuple[Any, ...] = ()

    def __post_init__(self) -> None:
        if self.surface not in PARTICIPATION_SURFACES:
            raise TrustParticipationSurfaceError(
                f"participation surface {self.surface!r} is not one of the two "
                f"§11A surfaces {list(PARTICIPATION_SURFACES)}; the surfaces "
                "shall not be collapsed"
            )
        if not self.finding_refs:
            raise TrustParticipationSurfaceError(
                "a participation carrier references at least one existing "
                "finding (§11A carries findings into ADR-0104 surfaces; it "
                "creates none)"
            )


def evaluate_trust(
    subject: str,
    evidence: Mapping[str, Sequence[EvidenceRecord]],
) -> TrustEvaluationResult:
    """Evaluate trust over the five §7.2 evidence classes (§7, §12).

    ``evidence`` maps evidence classes to pre-existing evidence records. For
    every class: supplied records are consumed by reference; an absent or
    empty class emits a ``NO_FINDING`` trust stance with ``UNKNOWN``
    confidence — absent evidence is never converted into synthesised evidence
    (NR-6) and never into a fabricated negative or positive finding.

    Evaluation produces findings and governance inputs only (FA-4): it makes
    no trust decision, applies no admissibility policy and owns no
    resolution/admission outcome (NR-8).
    """
    if not isinstance(subject, str) or not subject:
        raise TrustEvaluationError("trust evaluation subject must be a non-empty string")
    unknown_classes = sorted(set(evidence) - set(TRUST_EVIDENCE_CLASSES))
    if unknown_classes:
        raise TrustEvaluationError(
            f"supplied evidence contains non-§7.2 classes {unknown_classes}; "
            f"classes: {list(TRUST_EVIDENCE_CLASSES)}."
        )
    for evidence_class, records in evidence.items():
        for record in records:
            if not isinstance(record, EvidenceRecord):
                raise TrustEvaluationError(
                    f"evidence class {evidence_class!r} carries a non-evidence "
                    f"object {type(record).__name__!r}; trust evaluation "
                    "consumes pre-existing EvidenceRecords only (NR-6)"
                )
            if record.evidence_class != evidence_class:
                raise TrustEvaluationError(
                    f"evidence record class {record.evidence_class!r} supplied "
                    f"under class {evidence_class!r}; classes must match"
                )

    trust_findings: list[TrustFinding] = []
    confidence_findings: list[ConfidenceFinding] = []
    governance_inputs: list[GovernanceInput] = []
    consumed: list[str] = []

    for evidence_class in TRUST_EVIDENCE_CLASSES:
        records = tuple(evidence.get(evidence_class, ()))
        consumed.extend(f"{record.evidence_class}:{record.source_ref}" for record in records)
        if records:
            basis = tuple(f"{record.evidence_class}:{record.source_ref}" for record in records)
            trust_findings.append(
                TrustFinding(subject=subject, stance=TRUST_FINDING_UNKNOWN, basis=basis)
            )
            confidence_findings.append(
                ConfidenceFinding(subject=subject, level=CONFIDENCE_LOW, basis=basis)
            )
        else:
            basis = (f"{evidence_class}:absent",)
            trust_findings.append(
                TrustFinding(subject=subject, stance=TRUST_FINDING_NO_FINDING, basis=basis)
            )
            confidence_findings.append(
                ConfidenceFinding(subject=subject, level=CONFIDENCE_LOW, basis=basis)
            )

    finding_refs = tuple(f"trust-finding:{index}" for index in range(len(trust_findings)))
    if finding_refs:
        governance_inputs.append(GovernanceInput(subject=subject, finding_refs=finding_refs))

    audit = EvaluationAuditRecord(
        flow=AUDIT_FLOW_TRUST_PARTICIPATION,
        subject=subject,
        consumed_inputs=tuple(consumed) or ("no evidence supplied",),
        emitted=(
            f"{len(trust_findings)} trust findings, "
            f"{len(confidence_findings)} confidence findings, "
            f"{len(governance_inputs)} governance inputs",
        ),
        notes=(
            "§7.2 five evidence classes consumed; declaration-side metadata "
            "participates as evidence (§7A); no trust model adopted (OQ-1)",
        ),
    )
    return TrustEvaluationResult(
        subject=subject,
        trust_findings=tuple(trust_findings),
        confidence_findings=tuple(confidence_findings),
        governance_inputs=tuple(governance_inputs),
        audit_record=audit,
    )


def declaration_as_evidence(
    subject: str,
    declared_metadata: Mapping[str, Any],
    source_ref: str,
) -> EvidenceRecord:
    """Consume declaration-side trust metadata as evidence only (§7A).

    A plugin's declared trust-related metadata participates **as evidence**
    (Identity Evidence class). Declaration is not evaluation: the returned
    object is an evidence *input*; producing it performs no evaluation, emits
    no finding and exercises no admissibility policy. Evaluation ownership
    remains ADR-0105; application ownership remains ADR-0104.
    """
    if not isinstance(declared_metadata, Mapping) or not declared_metadata:
        raise TrustEvaluationError(
            "declaration-side trust metadata must be a non-empty mapping to "
            "participate as evidence (§7A); an absent declaration is simply "
            "not supplied as evidence"
        )
    description = ";".join(f"{key}={declared_metadata[key]!r}" for key in sorted(declared_metadata))
    return EvidenceRecord(
        evidence_class=EVIDENCE_IDENTITY,
        source_ref=source_ref,
        description=f"declaration-side trust metadata (§7A): {description}",
    )


def resolution_time_participation(
    subject: str,
    findings: Sequence[Any],
) -> TrustParticipationCarrier:
    """Build the resolution-time §11A participation carrier.

    Trust findings participate in the resolution pipeline (ADR-0104 §14) as
    recorded inputs frozen at consumption (§18B); resolution ownership
    remains ADR-0104 (NR-8). The carrier is typed for the resolution surface
    only.
    """
    if not findings:
        raise TrustEvaluationError(
            "resolution-time participation carries at least one existing "
            "finding; with no findings there is nothing to participate (NR-9)"
        )
    return TrustParticipationCarrier(
        surface=PARTICIPATION_SURFACE_RESOLUTION,
        subject=subject,
        finding_refs=tuple(f"finding:{type(f).__name__}:{index}" for index, f in enumerate(findings)),
        frozen_inputs=(freeze_evaluation_inputs(findings),),
    )


def admission_time_participation(
    subject: str,
    findings: Sequence[Any],
) -> TrustParticipationCarrier:
    """Build the admission-time §11A participation carrier.

    Trust evidence participates in admission evaluation (ADR-0104 §10.4) as
    external trust evidence for the Trust concern; admission ownership
    remains ADR-0104 (NR-8). The carrier is typed for the admission surface
    only.
    """
    if not findings:
        raise TrustEvaluationError(
            "admission-time participation carries at least one existing "
            "finding; with no findings there is nothing to participate (NR-9)"
        )
    return TrustParticipationCarrier(
        surface=PARTICIPATION_SURFACE_ADMISSION,
        subject=subject,
        finding_refs=tuple(f"finding:{type(f).__name__}:{index}" for index, f in enumerate(findings)),
        frozen_inputs=(freeze_evaluation_inputs(findings),),
    )


def assert_participation_surface(carrier: TrustParticipationCarrier, expected: str) -> None:
    """Guard: §11A surfaces shall not be collapsed.

    Consuming a carrier against the other participation surface raises
    :class:`TrustParticipationSurfaceError` — collapsing the surfaces is a
    testable violation (§11A, ADR-0104 §21).
    """
    if expected not in PARTICIPATION_SURFACES:
        raise TrustParticipationSurfaceError(
            f"expected surface {expected!r} is not a §11A surface "
            f"{list(PARTICIPATION_SURFACES)}"
        )
    if carrier.surface != expected:
        raise TrustParticipationSurfaceError(
            f"a {carrier.surface!r}-surface participation carrier cannot be "
            f"consumed on the {expected!r} surface: resolution-time and "
            "admission-time participation are distinct surfaces and shall not "
            "be collapsed (§11A, ADR-0104 §21)"
        )


def participation_inputs_signature(carrier: TrustParticipationCarrier) -> tuple[str, ...]:
    """By-reference description of a carrier's frozen inputs for audit use."""
    if not carrier.frozen_inputs:
        raise EvaluationRecordsError("participation carrier carries no frozen inputs (§18B)")
    return inputs_signature(carrier.frozen_inputs)