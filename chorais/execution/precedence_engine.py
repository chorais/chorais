"""X.8.6.5 - Core precedence arbitration engine.

Implements deterministic arbitration over evaluator outputs and canonical runtime
metadata surfaces, yielding exactly one authoritative outcome or an escalation
state with structured escalation metadata.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import hashlib
import json
from types import MappingProxyType
from typing import Any, Mapping, Sequence

from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorSeverity,
)


class PrecedenceResultState(str, Enum):
    """Canonical result-state ordering labels from X.8.6.3/X.8.6.4."""

    DOMINANT = "dominant"
    FALLBACK = "fallback"
    SUPPRESSED = "suppressed"
    AMBIGUOUS = "ambiguous"
    ESCALATE = "escalate"


@dataclass(frozen=True, slots=True)
class EvaluatorSignal:
    """Normalized evaluator output signal consumed by arbitration."""

    evaluator_name: str
    diagnostics: tuple[EvaluatorDiagnostic, ...] = ()
    provider_id: str | None = None
    persona_id: str | None = None
    node_id: str | None = None
    transformed_subject: Any = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "diagnostics", tuple(self.diagnostics))

    def to_dict(self) -> dict[str, Any]:
        return {
            "evaluator_name": self.evaluator_name,
            "diagnostics": [
                {
                    "code": diag.code,
                    "severity": getattr(diag.severity, "value", str(diag.severity)),
                    "message": diag.message,
                    "details": dict(diag.details),
                }
                for diag in self.diagnostics
            ],
            "provider_id": self.provider_id,
            "persona_id": self.persona_id,
            "node_id": self.node_id,
            "transformed_subject": self.transformed_subject,
        }


@dataclass(frozen=True, slots=True)
class PrecedenceCandidateOutcome:
    """Candidate arbitration outcome with computed precedence state."""

    evaluator_name: str
    state: PrecedenceResultState
    severity: str
    boundary_class: str
    lineage_identity: tuple[str, ...]
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "lineage_identity", tuple(self.lineage_identity))
        object.__setattr__(self, "details", MappingProxyType(dict(self.details)))


@dataclass(frozen=True, slots=True)
class PrecedenceEscalationMetadata:
    """Structured escalation metadata for unresolved arbitration."""

    escalation_id: str
    arbitration_context_id: str
    conflicting_evaluator_identities: tuple[str, ...]
    conflicting_metadata_keys: tuple[str, ...]
    unresolved_compatibility_surfaces: tuple[str, ...]
    unresolved_security_surfaces: tuple[str, ...]
    unresolved_federation_surfaces: tuple[str, ...]
    reason: str
    suppressed_candidates: tuple[str, ...] = ()
    ambiguous_candidates: tuple[str, ...] = ()
    lineage_map: Mapping[str, tuple[str, ...]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "conflicting_evaluator_identities", tuple(self.conflicting_evaluator_identities))
        object.__setattr__(self, "conflicting_metadata_keys", tuple(self.conflicting_metadata_keys))
        object.__setattr__(self, "unresolved_compatibility_surfaces", tuple(self.unresolved_compatibility_surfaces))
        object.__setattr__(self, "unresolved_security_surfaces", tuple(self.unresolved_security_surfaces))
        object.__setattr__(self, "unresolved_federation_surfaces", tuple(self.unresolved_federation_surfaces))
        object.__setattr__(self, "suppressed_candidates", tuple(self.suppressed_candidates))
        object.__setattr__(self, "ambiguous_candidates", tuple(self.ambiguous_candidates))
        object.__setattr__(
            self,
            "lineage_map",
            MappingProxyType({str(k): tuple(v) for k, v in dict(self.lineage_map).items()}),
        )


@dataclass(frozen=True, slots=True)
class PrecedenceBehaviouralMatrixInput:
    """Boundary-safe behavioural matrix input envelope."""

    mode: str
    authoritative_outcome: Mapping[str, Any] | None = None
    escalation: Mapping[str, Any] | None = None

    def __post_init__(self) -> None:
        if self.mode not in {"authoritative", "escalate"}:
            raise ValueError("mode must be 'authoritative' or 'escalate'")
        if self.mode == "authoritative" and self.authoritative_outcome is None:
            raise ValueError("authoritative mode requires authoritative_outcome")
        if self.mode == "escalate" and self.escalation is None:
            raise ValueError("escalate mode requires escalation payload")
        object.__setattr__(
            self,
            "authoritative_outcome",
            MappingProxyType(dict(self.authoritative_outcome or {})) if self.authoritative_outcome is not None else None,
        )
        object.__setattr__(
            self,
            "escalation",
            MappingProxyType(dict(self.escalation or {})) if self.escalation is not None else None,
        )


@dataclass(frozen=True, slots=True)
class PrecedenceArbitrationResult:
    """Final arbitration output for precedence engine."""

    terminal_state: PrecedenceResultState
    authoritative_outcome: PrecedenceCandidateOutcome | None
    candidate_outcomes: tuple[PrecedenceCandidateOutcome, ...]
    metadata_normalization: Mapping[str, Any]
    behavioural_matrix_input: PrecedenceBehaviouralMatrixInput
    escalation_metadata: PrecedenceEscalationMetadata | None = None
    diagnostic_details: dict[str, Any] = field(default_factory=dict)  # New field for structured diagnostics

    def __post_init__(self) -> None:
        object.__setattr__(self, "candidate_outcomes", tuple(self.candidate_outcomes))
        object.__setattr__(self, "metadata_normalization", MappingProxyType(dict(self.metadata_normalization)))


class PrecedenceArbitrationEngine:
    """Deterministic precedence arbitration engine (X.8.6.5)."""

    _CATEGORY_RANK = {
        "governance": 0,
        "security": 1,
        "precedence": 2,
        "federation": 3,
        "performance": 4,
        "diagnostic": 5,
        "compatibility": 6,
        "replay_sealing": 7,
    }
    _SEVERITY_RANK = {
        EvaluatorSeverity.BLOCK.value: 0,
        EvaluatorSeverity.ERROR.value: 1,
        EvaluatorSeverity.WARN.value: 2,
        EvaluatorSeverity.INFO.value: 3,
        "PASS": 4,
    }
    _RESULT_STATE_RANK = {
        PrecedenceResultState.DOMINANT: 0,
        PrecedenceResultState.FALLBACK: 1,
        PrecedenceResultState.SUPPRESSED: 2,
        PrecedenceResultState.AMBIGUOUS: 3,
    }
    _METADATA_SURFACE_RANK = {
        "security": 0,
        "federation": 1,
        "compatibility": 2,
        "governance": 3,
        "lifecycle": 4,
        "evaluator": 5,
        "diagnostic": 6,
    }
    _METADATA_SOURCE_TYPE_RANK = {
        "workspace": 0,
        "stdlib": 1,
        "plugin": 2,
        "remote": 3,
    }
    _METADATA_KEY_CLASS_RANK = {
        "blocking": 0,
        "persona_impact": 1,
        "lifecycle": 2,
        "evaluator_specific": 3,
        "diagnostic": 4,
    }
    _COMPATIBILITY_RANK = {
        "incompatible": 0,
        "conditionally_compatible": 1,
        "compatible": 2,
    }

    def arbitrate(
        self,
        *,
        signals: Sequence[EvaluatorSignal],
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> PrecedenceArbitrationResult:
        normalized_signals, signal_normalization = self._normalize_provider_persona_node_signals(signals)
        normalized_metadata = self._normalize_metadata(metadata)
        if not signals:
            escalation = self._build_escalation(
                signals=(),
                normalized_metadata=normalized_metadata,
                reason="no_admissible_candidate",
                suppressed=(),
                ambiguous=(),
            )
            return PrecedenceArbitrationResult(
                terminal_state=PrecedenceResultState.ESCALATE,
                authoritative_outcome=None,
                candidate_outcomes=(),
                metadata_normalization=normalized_metadata,
                behavioural_matrix_input=PrecedenceBehaviouralMatrixInput(
                    mode="escalate",
                    escalation={
                        "escalation_id": escalation.escalation_id,
                        "reason": escalation.reason,
                    },
                ),
                escalation_metadata=escalation,
                diagnostic_details={  # Populate structured diagnostics
                    "evaluator_name": [signal.evaluator_name for signal in signals],
                    "signal_details": [signal.to_dict() for signal in signals],
                    "metadata": normalized_metadata,
                    "context_posture": {
                        "workspace_id": context.workspace_id,
                        "posture": context.posture,
                        "security_level": context.security_level,
                        "federated_context": dict(context.federated_context),
                    },
                },
            )

        compatibility_rank = self._compatibility_rank(normalized_signals)
        candidates: list[tuple[tuple[Any, ...], tuple[Any, ...], EvaluatorSignal]] = []
        for signal in normalized_signals:
            severity = self._worst_severity(signal)
            boundary_rank, boundary_name = self._boundary_rank(signal, severity)
            category_rank = self._CATEGORY_RANK.get(signal.evaluator_name, 99)
            severity_rank = self._SEVERITY_RANK[severity]
            source_rank = self._signal_source_type_rank(signal)
            key_rank = self._signal_metadata_key_rank(signal)
            pre_vector = (
                boundary_rank,
                category_rank,
                severity_rank,
                source_rank,
                key_rank,
                compatibility_rank,
            )
            tie_break = self._lineage_tie_break(signal, context)
            candidates.append((pre_vector, tie_break, signal))

        sorted_candidates = sorted(candidates, key=lambda item: (item[0], item[1]))
        top_pre = sorted_candidates[0][0]
        top_equivalent = [item for item in sorted_candidates if item[0] == top_pre]
        top_full = [item for item in top_equivalent if item[1] == top_equivalent[0][1]]

        metadata_conflicts = normalized_metadata.get("irreducible_conflicts", ())
        compatibility_ambiguous = self._compatibility_ambiguous(normalized_signals)
        divergence_ambiguous = bool(signal_normalization["ambiguous_divergence"])

        if top_full and len(top_full) > 1:
            ambiguous_names = tuple(self._signal_identity(item[2]) for item in top_full)
            suppressed = tuple(
                self._signal_identity(item[2])
                for item in sorted_candidates
                if self._signal_identity(item[2]) not in ambiguous_names
            )
            escalation = self._build_escalation(
                signals=tuple(signal for _, _, signal in sorted_candidates),
                normalized_metadata=normalized_metadata,
                reason="equally_ranked_candidates",
                suppressed=suppressed,
                ambiguous=ambiguous_names,
            )
            outcomes = self._build_candidate_outcomes(
                sorted_candidates=sorted_candidates,
                dominant=None,
                fallback=None,
                ambiguous=ambiguous_names,
            )
            return PrecedenceArbitrationResult(
                terminal_state=PrecedenceResultState.ESCALATE,
                authoritative_outcome=None,
                candidate_outcomes=outcomes,
                metadata_normalization=normalized_metadata,
                behavioural_matrix_input=PrecedenceBehaviouralMatrixInput(
                    mode="escalate",
                    escalation={
                        "escalation_id": escalation.escalation_id,
                        "reason": escalation.reason,
                    },
                ),
                escalation_metadata=escalation,
                diagnostic_details={  # Populate structured diagnostics
                    "evaluator_name": [signal.evaluator_name for signal in signals],
                    "signal_details": [signal.to_dict() for signal in signals],
                    "metadata": normalized_metadata,
                    "context_posture": {
                        "workspace_id": context.workspace_id,
                        "posture": context.posture,
                        "security_level": context.security_level,
                        "federated_context": dict(context.federated_context),
                    },
                },
            )

        if metadata_conflicts or compatibility_ambiguous or divergence_ambiguous:
            reason = "metadata_conflict_unresolved"
            if compatibility_ambiguous:
                reason = "compatibility_conflict_unresolved"
            elif divergence_ambiguous:
                reason = "provider_persona_node_divergence_unresolved"

            dominant = self._signal_identity(sorted_candidates[0][2])
            fallback = self._signal_identity(sorted_candidates[1][2]) if len(sorted_candidates) > 1 else None
            outcomes = self._build_candidate_outcomes(
                sorted_candidates=sorted_candidates,
                dominant=dominant,
                fallback=fallback,
                ambiguous=(),
            )
            suppressed = tuple(self._signal_identity(item[2]) for item in sorted_candidates if self._signal_identity(item[2]) not in {dominant, fallback})
            escalation = self._build_escalation(
                signals=tuple(signal for _, _, signal in sorted_candidates),
                normalized_metadata=normalized_metadata,
                reason=reason,
                suppressed=tuple(sorted(set(suppressed) | set(signal_normalization["suppressed_identities"]))),
                ambiguous=tuple(signal_normalization["ambiguous_identities"]),
            )
            return PrecedenceArbitrationResult(
                terminal_state=PrecedenceResultState.ESCALATE,
                authoritative_outcome=None,
                candidate_outcomes=outcomes,
                metadata_normalization=normalized_metadata,
                behavioural_matrix_input=PrecedenceBehaviouralMatrixInput(
                    mode="escalate",
                    escalation={
                        "escalation_id": escalation.escalation_id,
                        "reason": escalation.reason,
                    },
                ),
                escalation_metadata=escalation,
                diagnostic_details={  # Populate structured diagnostics
                    "evaluator_name": [signal.evaluator_name for signal in signals],
                    "signal_details": [signal.to_dict() for signal in signals],
                    "metadata": normalized_metadata,
                    "context_posture": {
                        "workspace_id": context.workspace_id,
                        "posture": context.posture,
                        "security_level": context.security_level,
                        "federated_context": dict(context.federated_context),
                    },
                },
            )

        dominant_signal = sorted_candidates[0][2]
        fallback_signal = sorted_candidates[1][2] if len(sorted_candidates) > 1 else None
        outcomes = self._build_candidate_outcomes(
            sorted_candidates=sorted_candidates,
            dominant=self._signal_identity(dominant_signal),
            fallback=self._signal_identity(fallback_signal) if fallback_signal is not None else None,
            ambiguous=(),
        )
        dominant_outcome = next(item for item in outcomes if item.state == PrecedenceResultState.DOMINANT)

        return PrecedenceArbitrationResult(
            terminal_state=PrecedenceResultState.DOMINANT,
            authoritative_outcome=dominant_outcome,
            candidate_outcomes=outcomes,
            metadata_normalization=normalized_metadata,
            behavioural_matrix_input=PrecedenceBehaviouralMatrixInput(
                mode="authoritative",
                authoritative_outcome={
                    "evaluator_name": dominant_outcome.evaluator_name,
                    "severity": dominant_outcome.severity,
                    "boundary_class": dominant_outcome.boundary_class,
                },
            ),
            escalation_metadata=None,
        )

    def _build_candidate_outcomes(
        self,
        *,
        sorted_candidates: Sequence[tuple[tuple[Any, ...], tuple[Any, ...], EvaluatorSignal]],
        dominant: str | None,
        fallback: str | None,
        ambiguous: tuple[str, ...],
    ) -> tuple[PrecedenceCandidateOutcome, ...]:
        outcomes: list[PrecedenceCandidateOutcome] = []
        for pre_vector, tie_break, signal in sorted_candidates:
            severity = self._worst_severity(signal)
            boundary_rank, boundary_name = self._boundary_rank(signal, severity)
            state = PrecedenceResultState.SUPPRESSED
            identity = self._signal_identity(signal)
            if identity == dominant:
                state = PrecedenceResultState.DOMINANT
            elif fallback is not None and identity == fallback:
                state = PrecedenceResultState.FALLBACK
            elif identity in ambiguous:
                state = PrecedenceResultState.AMBIGUOUS

            outcomes.append(
                PrecedenceCandidateOutcome(
                    evaluator_name=signal.evaluator_name,
                    state=state,
                    severity=severity,
                    boundary_class=boundary_name,
                    lineage_identity=tuple(str(item) for item in tie_break),
                    details={
                        "pre_vector": pre_vector,
                        "result_state_rank": self._RESULT_STATE_RANK.get(state, 99),
                        "diagnostic_codes": [diag.code for diag in signal.diagnostics],
                        "provider_id": signal.provider_id,
                        "persona_id": signal.persona_id,
                        "node_id": signal.node_id,
                    },
                )
            )

        return tuple(outcomes)

    def _build_escalation(
        self,
        *,
        signals: Sequence[EvaluatorSignal],
        normalized_metadata: Mapping[str, Any],
        reason: str,
        suppressed: tuple[str, ...],
        ambiguous: tuple[str, ...],
    ) -> PrecedenceEscalationMetadata:
        evaluator_ids = tuple(self._signal_identity(signal) for signal in signals)
        conflict_keys = tuple(normalized_metadata.get("conflicting_keys", ()))

        unresolved_compatibility = tuple(
            sorted(
                {
                    diag.code
                    for signal in signals
                    if signal.evaluator_name == "compatibility"
                    for diag in signal.diagnostics
                    if diag.severity in {EvaluatorSeverity.BLOCK, EvaluatorSeverity.ERROR}
                }
            )
        )
        unresolved_security = tuple(
            sorted(
                {
                    diag.code
                    for signal in signals
                    if signal.evaluator_name == "security"
                    for diag in signal.diagnostics
                    if diag.severity in {EvaluatorSeverity.BLOCK, EvaluatorSeverity.ERROR}
                }
            )
        )
        unresolved_federation = tuple(
            sorted(
                {
                    diag.code
                    for signal in signals
                    if signal.evaluator_name == "federation"
                    for diag in signal.diagnostics
                    if diag.severity in {EvaluatorSeverity.BLOCK, EvaluatorSeverity.ERROR}
                }
            )
        )

        lineage_map = {
            self._signal_identity(signal): self._lineage_tuple(signal)
            for signal in signals
        }

        payload = {
            "reason": reason,
            "evaluator_ids": evaluator_ids,
            "conflicting_keys": conflict_keys,
            "compatibility": unresolved_compatibility,
            "security": unresolved_security,
            "federation": unresolved_federation,
            "suppressed": suppressed,
            "ambiguous": ambiguous,
            "lineage": lineage_map,
        }
        digest = _canonical_hash(payload)

        return PrecedenceEscalationMetadata(
            escalation_id=f"x865-escalation-{digest[:16]}",
            arbitration_context_id=f"x865-context-{digest[16:32]}",
            conflicting_evaluator_identities=evaluator_ids,
            conflicting_metadata_keys=conflict_keys,
            unresolved_compatibility_surfaces=unresolved_compatibility,
            unresolved_security_surfaces=unresolved_security,
            unresolved_federation_surfaces=unresolved_federation,
            reason=reason,
            suppressed_candidates=suppressed,
            ambiguous_candidates=ambiguous,
            lineage_map=lineage_map,
        )

    def _normalize_metadata(self, metadata: EvaluatorMetadata) -> dict[str, Any]:
        default_source_type = str(metadata.provenance_metadata.get("source_type", "workspace")).strip().lower() or "workspace"
        sources = {
            "security": self._as_map(metadata.metadata_extensions.get("security_contract")),
            "federation": self._as_map(metadata.metadata_extensions.get("federation_contract")),
            "compatibility": self._as_map(metadata.metadata_extensions.get("compatibility_contract")),
            "governance": self._as_map(metadata.metadata_extensions.get("governance_contract")),
            "lifecycle": self._as_map(metadata.lifecycle_metadata),
            "evaluator": self._as_map(metadata.metadata_extensions),
            "diagnostic": {},
        }

        resolved: dict[str, Any] = {}
        conflicting_keys: list[str] = []
        collision_registry: list[dict[str, Any]] = []
        suppressed_keys: list[str] = []
        ambiguous_keys: list[str] = []

        key_sources: dict[str, list[tuple[str, str, Any]]] = {}
        for source_name, payload in sources.items():
            payload_source_type = self._metadata_payload_source_type(payload, default_source_type)
            for key, value in payload.items():
                normalized_key = str(key)
                key_sources.setdefault(normalized_key, []).append((source_name, payload_source_type, value))

        irreducible_conflicts: list[str] = []
        for key in sorted(key_sources):
            options = key_sources[key]
            if len(options) == 1:
                resolved[key] = options[0][2]
                continue

            options_sorted = sorted(
                options,
                key=lambda item: (
                    self._METADATA_SOURCE_TYPE_RANK.get(item[1], 99),
                    self._METADATA_SURFACE_RANK.get(item[0], 99),
                    self._METADATA_KEY_CLASS_RANK.get(self._metadata_key_class(key), 99),
                    item[0],
                    key,
                ),
            )
            winner_source, winner_source_type, winner_value = options_sorted[0]
            values = {_canonical_hash(option[2]) for option in options}
            if len(values) > 1:
                conflicting_keys.append(key)
                suppressed_sources = [source for source, _, _ in options_sorted[1:]]
                collision_registry.append(
                    {
                        "key": key,
                        "winner_source": winner_source,
                        "winner_source_type": winner_source_type,
                        "sources": [source for source, _, _ in options_sorted],
                        "suppressed_sources": suppressed_sources,
                        "ambiguous": False,
                    }
                )
                if len(options_sorted) > 1:
                    first_rank = (
                        self._METADATA_SOURCE_TYPE_RANK.get(options_sorted[0][1], 99),
                        self._METADATA_KEY_CLASS_RANK.get(self._metadata_key_class(key), 99),
                    )
                    second_rank = (
                        self._METADATA_SOURCE_TYPE_RANK.get(options_sorted[1][1], 99),
                        self._METADATA_KEY_CLASS_RANK.get(self._metadata_key_class(key), 99),
                    )
                    if first_rank == second_rank:
                        irreducible_conflicts.append(key)
                        ambiguous_keys.append(key)
                        suppressed_keys.append(key)
                        collision_registry[-1]["ambiguous"] = True
                        continue
            resolved[key] = winner_value

        return {
            "resolved": resolved,
            "collision_registry": tuple(collision_registry),
            "conflicting_keys": tuple(conflicting_keys),
            "suppressed_keys": tuple(sorted(set(suppressed_keys))),
            "ambiguous_keys": tuple(sorted(set(ambiguous_keys))),
            "irreducible_conflicts": tuple(sorted(set(irreducible_conflicts))),
        }

    def _compatibility_rank(self, signals: Sequence[EvaluatorSignal]) -> int:
        compatibility = next((signal for signal in signals if signal.evaluator_name == "compatibility"), None)
        if compatibility is None:
            return self._COMPATIBILITY_RANK["compatible"]
        severity = self._worst_severity(compatibility)
        if severity in {EvaluatorSeverity.BLOCK.value, EvaluatorSeverity.ERROR.value}:
            return self._COMPATIBILITY_RANK["incompatible"]
        if severity == EvaluatorSeverity.WARN.value:
            return self._COMPATIBILITY_RANK["conditionally_compatible"]
        return self._COMPATIBILITY_RANK["compatible"]

    def _compatibility_ambiguous(self, signals: Sequence[EvaluatorSignal]) -> bool:
        compatibility = next((signal for signal in signals if signal.evaluator_name == "compatibility"), None)
        if compatibility is None:
            return False
        for diagnostic in compatibility.diagnostics:
            if diagnostic.code == "X7CP65":
                return True
            if "ambiguous" in diagnostic.message.lower():
                return True
        return False

    def _normalize_provider_persona_node_signals(
        self,
        signals: Sequence[EvaluatorSignal],
    ) -> tuple[tuple[EvaluatorSignal, ...], dict[str, Any]]:
        sorted_signals = sorted(
            signals,
            key=lambda signal: (
                self._CATEGORY_RANK.get(signal.evaluator_name, 99),
                signal.evaluator_name,
                signal.provider_id or "",
                signal.persona_id or "",
                signal.node_id or "",
                _canonical_hash(self._lineage_tuple(signal)),
            ),
        )

        dedup: dict[tuple[str, str, str, str], EvaluatorSignal] = {}
        for signal in sorted_signals:
            key = (
                signal.evaluator_name,
                signal.provider_id or "",
                signal.persona_id or "",
                signal.node_id or "",
            )
            existing = dedup.get(key)
            if existing is None:
                dedup[key] = signal
                continue
            merged_diagnostics = tuple(
                sorted(
                    {
                        _canonical_hash(
                            {
                                "code": d.code,
                                "severity": d.severity.value,
                                "message": d.message,
                                "details": dict(d.details),
                            }
                        ): d
                        for d in (*existing.diagnostics, *signal.diagnostics)
                    }.values(),
                    key=lambda d: (d.code, self._SEVERITY_RANK.get(d.severity.value, 99), d.message),
                )
            )
            dedup[key] = EvaluatorSignal(
                evaluator_name=existing.evaluator_name,
                diagnostics=merged_diagnostics,
                provider_id=existing.provider_id,
                persona_id=existing.persona_id,
                node_id=existing.node_id,
                transformed_subject=existing.transformed_subject
                if existing.transformed_subject is not None
                else signal.transformed_subject,
            )

        normalized = tuple(
            sorted(
                dedup.values(),
                key=lambda signal: (
                    self._CATEGORY_RANK.get(signal.evaluator_name, 99),
                    signal.evaluator_name,
                    signal.provider_id or "",
                    signal.persona_id or "",
                    signal.node_id or "",
                    _canonical_hash(self._lineage_tuple(signal)),
                ),
            )
        )

        suppressed_identities: list[str] = []
        ambiguous_identities: list[str] = []

        provider_normalized, provider_suppressed, provider_ambiguous = self._collapse_divergence_group(
            normalized,
            group_key=lambda signal: (
                signal.evaluator_name,
                signal.persona_id or "",
                signal.node_id or "",
            ),
            tie_attr=lambda signal: signal.provider_id or "",
        )
        suppressed_identities.extend(provider_suppressed)
        ambiguous_identities.extend(provider_ambiguous)

        persona_normalized, persona_suppressed, persona_ambiguous = self._collapse_divergence_group(
            provider_normalized,
            group_key=lambda signal: (
                signal.evaluator_name,
                signal.provider_id or "",
                signal.node_id or "",
            ),
            tie_attr=lambda signal: signal.persona_id or "",
        )
        suppressed_identities.extend(persona_suppressed)
        ambiguous_identities.extend(persona_ambiguous)

        node_normalized, node_suppressed, node_ambiguous = self._collapse_divergence_group(
            persona_normalized,
            group_key=lambda signal: (
                signal.evaluator_name,
                signal.provider_id or "",
                signal.persona_id or "",
            ),
            tie_attr=lambda signal: signal.node_id or "",
        )
        suppressed_identities.extend(node_suppressed)
        ambiguous_identities.extend(node_ambiguous)

        return node_normalized, {
            "ambiguous_divergence": bool(ambiguous_identities),
            "ambiguous_identities": tuple(sorted(set(ambiguous_identities))),
            "suppressed_identities": tuple(sorted(set(suppressed_identities))),
        }

    def _collapse_divergence_group(
        self,
        signals: Sequence[EvaluatorSignal],
        *,
        group_key: Any,
        tie_attr: Any,
    ) -> tuple[tuple[EvaluatorSignal, ...], tuple[str, ...], tuple[str, ...]]:
        grouped: dict[tuple[Any, ...], list[EvaluatorSignal]] = {}
        for signal in signals:
            key = group_key(signal)
            grouped.setdefault(key, []).append(signal)

        winners: list[EvaluatorSignal] = []
        suppressed: list[str] = []
        ambiguous: list[str] = []

        for _, group in sorted(grouped.items(), key=lambda item: item[0]):
            if len(group) == 1:
                winners.append(group[0])
                continue

            ranked = sorted(
                group,
                key=lambda signal: (
                    self._SEVERITY_RANK.get(self._worst_severity(signal), 99),
                    tie_attr(signal),
                    _canonical_hash(self._lineage_tuple(signal)),
                ),
            )
            winner = ranked[0]
            winners.append(winner)

            winner_rank = self._SEVERITY_RANK.get(self._worst_severity(winner), 99)
            same_severity = [
                signal
                for signal in ranked
                if self._SEVERITY_RANK.get(self._worst_severity(signal), 99) == winner_rank
            ]
            if len(same_severity) > 1:
                ambiguous.append(self._signal_identity(winner))

            for signal in group:
                if signal is not winner:
                    suppressed.append(self._signal_identity(signal))

        normalized = tuple(
            sorted(
                winners,
                key=lambda signal: (
                    self._CATEGORY_RANK.get(signal.evaluator_name, 99),
                    signal.evaluator_name,
                    signal.provider_id or "",
                    signal.persona_id or "",
                    signal.node_id or "",
                    _canonical_hash(self._lineage_tuple(signal)),
                ),
            )
        )
        return normalized, tuple(sorted(set(suppressed))), tuple(sorted(set(ambiguous)))

    def _lineage_tie_break(self, signal: EvaluatorSignal, context: EvaluatorContext) -> tuple[str, ...]:
        lineage = self._lineage_tuple(signal)
        return (
            signal.evaluator_name,
            signal.provider_id or "",
            signal.persona_id or "",
            signal.node_id or "",
            context.workspace_id or "",
            _canonical_hash(lineage),
        )

    def _signal_identity(self, signal: EvaluatorSignal) -> str:
        return "|".join(
            (
                signal.evaluator_name,
                signal.provider_id or "*",
                signal.persona_id or "*",
                signal.node_id or "*",
            )
        )

    def _lineage_tuple(self, signal: EvaluatorSignal) -> tuple[str, ...]:
        parts: list[str] = []
        for diagnostic in signal.diagnostics:
            provenance = diagnostic.provenance.canonical_payload()
            parts.extend(
                f"{key}:{str(value).strip()}"
                for key, value in sorted(provenance.items())
                if str(value).strip()
            )
            parts.append(f"code:{diagnostic.code}")
        if signal.provider_id:
            parts.append(f"provider:{signal.provider_id}")
        if signal.persona_id:
            parts.append(f"persona:{signal.persona_id}")
        if signal.node_id:
            parts.append(f"node:{signal.node_id}")
        if not parts:
            parts.append("lineage:none")
        return tuple(sorted(parts))

    def _signal_metadata_key_rank(self, signal: EvaluatorSignal) -> int:
        if not signal.diagnostics:
            return self._METADATA_KEY_CLASS_RANK["evaluator_specific"]

        ranks = [
            self._METADATA_KEY_CLASS_RANK.get(self._metadata_key_class(str(key)), 99)
            for diagnostic in signal.diagnostics
            for key in diagnostic.details.keys()
        ]
        if not ranks:
            return self._METADATA_KEY_CLASS_RANK["diagnostic"]
        return min(ranks)

    def _signal_source_type_rank(self, signal: EvaluatorSignal) -> int:
        source_type = "workspace"
        for diagnostic in signal.diagnostics:
            candidate = str(diagnostic.details.get("source_type", "")).strip().lower()
            if candidate in self._METADATA_SOURCE_TYPE_RANK:
                source_type = candidate
                break
        return self._METADATA_SOURCE_TYPE_RANK.get(source_type, 99)

    def _metadata_payload_source_type(self, payload: Mapping[str, Any], default_source_type: str) -> str:
        source_type = str(payload.get("source_type", default_source_type)).strip().lower()
        if source_type not in self._METADATA_SOURCE_TYPE_RANK:
            return default_source_type
        return source_type

    def _metadata_key_class(self, key: str) -> str:
        lowered = key.strip().lower()
        if any(token in lowered for token in ("deny", "blocked", "forbid", "immutable", "required", "block")):
            return "blocking"
        if any(token in lowered for token in ("persona", "provider", "node", "workspace", "trust", "impact")):
            return "persona_impact"
        if any(token in lowered for token in ("lifecycle", "state", "archive", "purge", "replay")):
            return "lifecycle"
        if any(token in lowered for token in ("policy", "operation", "allow", "compat", "capability", "version", "governance")):
            return "evaluator_specific"
        return "diagnostic"

    def _boundary_rank(self, signal: EvaluatorSignal, severity: str) -> tuple[int, str]:
        if signal.evaluator_name == "security":
            if severity in {EvaluatorSeverity.BLOCK.value, EvaluatorSeverity.ERROR.value}:
                return 0, "security_hard_deny"
            if severity == EvaluatorSeverity.WARN.value:
                return 2, "security_constrained_allow"
        if signal.evaluator_name == "federation":
            if severity in {EvaluatorSeverity.BLOCK.value, EvaluatorSeverity.ERROR.value}:
                return 1, "federation_hard_deny"
            if severity == EvaluatorSeverity.WARN.value:
                return 3, "federation_constrained_allow"
        return 4, "unconstrained_allow"

    def _worst_severity(self, signal: EvaluatorSignal) -> str:
        if not signal.diagnostics:
            return "PASS"
        severities = [diagnostic.severity.value for diagnostic in signal.diagnostics]
        return min(severities, key=lambda item: self._SEVERITY_RANK.get(item, 99))

    @staticmethod
    def _as_map(value: Any) -> Mapping[str, Any]:
        return value if isinstance(value, Mapping) else {}


def _canonical_hash(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


__all__ = [
    "EvaluatorSignal",
    "PrecedenceArbitrationEngine",
    "PrecedenceArbitrationResult",
    "PrecedenceBehaviouralMatrixInput",
    "PrecedenceCandidateOutcome",
    "PrecedenceEscalationMetadata",
    "PrecedenceResultState",
]
