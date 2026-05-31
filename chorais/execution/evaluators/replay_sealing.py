"""X.8.2.H — Replay Sealing Evaluator canonicalization.

Defines the canonical replay sealing evaluator as the final evaluator in the
X.8.2.B pipeline ordering.

Responsibilities:
- scena canonical hash verification
- registry canonical hash verification
- execution envelope hash verification
- replay divergence detection
- tamper and mutation detection
- federated sealing validation
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar, Mapping

from chorais.core_identity import compute_identity_hash
from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    EvaluatorSubject,
)


@dataclass(frozen=True, slots=True)
class ReplaySealingPolicy:
    """Static replay sealing defaults used by ReplaySealingEvaluator."""

    supported_sealing_versions: frozenset[str] = field(default_factory=lambda: frozenset({"1.0.0"}))


class ReplaySealingEvaluator(BaseEvaluator):
    """Canonical replay sealing evaluator (X.8.2.H)."""

    evaluator_name: ClassVar[str] = "replay_sealing"

    def __init__(self, *, policy: ReplaySealingPolicy | None = None) -> None:
        self._policy = policy or ReplaySealingPolicy()

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        diagnostics: list[EvaluatorDiagnostic] = []

        sealing = self._as_map(metadata.metadata_extensions.get("replay_sealing_contract"))
        if not sealing:
            diagnostics.append(
                self._diag(
                    code="X7R01",
                    severity=EvaluatorSeverity.ERROR,
                    message="Missing replay_sealing_contract metadata",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        malformed = self._validate_contract_shape(sealing, subject)
        diagnostics.extend(malformed)
        if malformed:
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if not isinstance(subject, Mapping):
            diagnostics.append(
                self._diag(
                    code="X7R02",
                    severity=EvaluatorSeverity.ERROR,
                    message="Replay sealing subject must be a mapping",
                    subject=subject,
                    details={"subject_type": type(subject).__name__},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        subject_map = subject

        scena_hash = str(sealing.get("scena_canonical_hash", "")).strip()
        registry_hash = str(sealing.get("registry_canonical_hash", "")).strip()
        envelope_hash = str(sealing.get("execution_envelope_hash", "")).strip()

        # 1) Scena canonical hash verification.
        computed_scena_hash = self._compute_hash(subject_map.get("scena_payload"))
        if computed_scena_hash and scena_hash != computed_scena_hash:
            diagnostics.append(
                self._diag(
                    code="X7R10",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Scena canonical hash mismatch",
                    subject=subject,
                    details={"expected": scena_hash, "computed": computed_scena_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        persisted_scena_hash = str(subject_map.get("persisted_scena_hash", "")).strip()
        retrieved_scena_hash = str(subject_map.get("retrieved_scena_hash", "")).strip()
        envelope_scena_hash = str(subject_map.get("execution_envelope_scena_hash", "")).strip()
        for observed in (persisted_scena_hash, retrieved_scena_hash, envelope_scena_hash):
            if observed and observed != scena_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R11",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Scena hash diverges across artifact surfaces",
                        subject=subject,
                        details={"expected": scena_hash, "observed": observed},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 2) Registry canonical hash verification.
        computed_registry_hash = self._compute_hash(subject_map.get("registry_payload"))
        if computed_registry_hash and registry_hash != computed_registry_hash:
            diagnostics.append(
                self._diag(
                    code="X7R20",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Registry canonical hash mismatch",
                    subject=subject,
                    details={"expected": registry_hash, "computed": computed_registry_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        persisted_registry_hash = str(subject_map.get("persisted_registry_hash", "")).strip()
        envelope_registry_hash = str(subject_map.get("execution_envelope_registry_hash", "")).strip()
        for observed in (persisted_registry_hash, envelope_registry_hash):
            if observed and observed != registry_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R21",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Registry hash diverges across artifact surfaces",
                        subject=subject,
                        details={"expected": registry_hash, "observed": observed},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 3) Execution envelope hash verification.
        computed_envelope_hash = self._compute_hash(subject_map.get("execution_envelope_payload"))
        if computed_envelope_hash and envelope_hash != computed_envelope_hash:
            diagnostics.append(
                self._diag(
                    code="X7R30",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Execution envelope hash mismatch",
                    subject=subject,
                    details={"expected": envelope_hash, "computed": computed_envelope_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        persisted_envelope_hash = str(subject_map.get("persisted_envelope_hash", "")).strip()
        replay_envelope_hash = str(subject_map.get("replay_envelope_hash", "")).strip()
        for observed in (persisted_envelope_hash, replay_envelope_hash):
            if observed and observed != envelope_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R31",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Execution envelope hash diverges across artifact surfaces",
                        subject=subject,
                        details={"expected": envelope_hash, "observed": observed},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 3b) Pipe identity hash verification (X.13.3).
        pipe_identity_hash = str(sealing.get("pipe_identity_hash", "")).strip()
        computed_pipe_identity_hash = self._compute_hash(subject_map.get("pipe_identity_payload"))
        if pipe_identity_hash and computed_pipe_identity_hash and pipe_identity_hash != computed_pipe_identity_hash:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Pipe identity hash mismatch",
                    subject=subject,
                    details={"local": pipe_identity_hash, "computed": computed_pipe_identity_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        chain_identity_hash = str(sealing.get("chain_identity_hash", "")).strip()
        computed_chain_identity_hash = self._compute_hash(subject_map.get("chain_identity_payload"))
        if chain_identity_hash and computed_chain_identity_hash and chain_identity_hash != computed_chain_identity_hash:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Pipe-chain identity hash mismatch",
                    subject=subject,
                    details={"local": chain_identity_hash, "computed": computed_chain_identity_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        local_hop_trace = self._normalise_hop_trace(sealing.get("pipe_hop_trace"))
        computed_hop_trace = self._normalise_hop_trace(subject_map.get("pipe_hop_trace"))
        if local_hop_trace and computed_hop_trace and local_hop_trace != computed_hop_trace:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Pipe-chain hop trace mismatch",
                    subject=subject,
                    details={"local": local_hop_trace, "computed": computed_hop_trace},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        local_branch_ids = self._normalise_branch_ids(sealing.get("branch_ids"))
        computed_branch_ids = self._normalise_branch_ids(subject_map.get("branch_ids"))
        if local_branch_ids and computed_branch_ids and local_branch_ids != computed_branch_ids:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Pipe-chain branch id trace mismatch",
                    subject=subject,
                    details={"local": local_branch_ids, "computed": computed_branch_ids},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        local_branch_hops = self._normalise_branch_hop_traces(sealing.get("branch_hop_traces"))
        computed_branch_hops = self._normalise_branch_hop_traces(subject_map.get("branch_hop_traces"))
        if local_branch_hops and computed_branch_hops and local_branch_hops != computed_branch_hops:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Pipe-chain per-branch hop trace mismatch",
                    subject=subject,
                    details={"local": local_branch_hops, "computed": computed_branch_hops},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        local_merge_strategy = str(sealing.get("merge_strategy", "")).strip().lower()
        computed_merge_strategy = str(subject_map.get("merge_strategy", "")).strip().lower()
        if local_merge_strategy and computed_merge_strategy and local_merge_strategy != computed_merge_strategy:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Pipe-chain merge strategy mismatch",
                    subject=subject,
                    details={"local": local_merge_strategy, "computed": computed_merge_strategy},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        local_optimizer_identity_hash = str(sealing.get("optimizer_identity_hash", "")).strip()
        computed_optimizer_identity_hash = self._compute_hash(subject_map.get("optimizer_identity_payload"))
        if (
            local_optimizer_identity_hash
            and computed_optimizer_identity_hash
            and local_optimizer_identity_hash != computed_optimizer_identity_hash
        ):
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Optimizer identity hash mismatch",
                    subject=subject,
                    details={"local": local_optimizer_identity_hash, "computed": computed_optimizer_identity_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        local_optimizer_trace = self._normalise_optimizer_trace(sealing.get("optimizer_trace"))
        computed_optimizer_trace = self._normalise_optimizer_trace(subject_map.get("optimizer_trace"))
        if local_optimizer_trace and not computed_optimizer_trace:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Missing optimizer metadata in replay subject",
                    subject=subject,
                    details={"local": local_optimizer_trace, "computed": computed_optimizer_trace},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))
        if local_optimizer_trace and computed_optimizer_trace and local_optimizer_trace != computed_optimizer_trace:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Optimizer rule sequence mismatch",
                    subject=subject,
                    details={"local": local_optimizer_trace, "computed": computed_optimizer_trace},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        local_optimized_hops = self._normalise_string_list(sealing.get("optimized_hop_list"))
        computed_optimized_hops = self._normalise_string_list(subject_map.get("optimized_hop_list"))
        if local_optimized_hops and computed_optimized_hops and local_optimized_hops != computed_optimized_hops:
            diagnostics.append(
                self._diag(
                    code="X7R64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Optimized hop list mismatch",
                    subject=subject,
                    details={"local": local_optimized_hops, "computed": computed_optimized_hops},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 4) Replay divergence detection.
        replay_divergence = bool(subject_map.get("replay_divergence", False))
        if replay_divergence:
            diagnostics.append(
                self._diag(
                    code="X7R40",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Replay divergence detected",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # If scena and registry are stable but replay envelope differs, this is divergence.
        if scena_hash and registry_hash and replay_envelope_hash and replay_envelope_hash != envelope_hash:
            diagnostics.append(
                self._diag(
                    code="X7R41",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Replay divergence: stable scena/registry with divergent envelope hash",
                    subject=subject,
                    details={"envelope_hash": envelope_hash, "replay_envelope_hash": replay_envelope_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 5) Tamper detection.
        tamper_flags = (
            "scena_mutated",
            "metadata_mutated",
            "capability_mutated",
            "provenance_mutated",
            "registry_mutated",
            "federated_mutated",
            "envelope_mutated",
        )
        detected_tamper = sorted(flag for flag in tamper_flags if bool(subject_map.get(flag, False)))
        if detected_tamper:
            diagnostics.append(
                self._diag(
                    code="X7R50",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Tamper or mutation indicators detected",
                    subject=subject,
                    details={"flags": detected_tamper},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 6) Federated sealing checks.
        is_federated = bool(subject_map.get("is_federated", False))
        federated = self._as_map(sealing.get("federated_sealing_metadata"))
        if is_federated:
            fed_scena_hash = str(federated.get("scena_hash", "")).strip()
            fed_registry_hash = str(federated.get("registry_hash", "")).strip()
            fed_envelope_hash = str(federated.get("envelope_hash", "")).strip()
            fed_core_identity_hash = str(federated.get("core_identity_hash", "")).strip()
            core_identity_hash = str(sealing.get("core_identity_hash", "")).strip()
            fed_pipe_identity_hash = str(federated.get("pipe_identity_hash", "")).strip()
            pipe_identity_hash = str(sealing.get("pipe_identity_hash", "")).strip()
            fed_chain_identity_hash = str(federated.get("chain_identity_hash", "")).strip()
            chain_identity_hash = str(sealing.get("chain_identity_hash", "")).strip()
            fed_merge_strategy = str(federated.get("merge_strategy", "")).strip().lower()
            merge_strategy = str(sealing.get("merge_strategy", "")).strip().lower()
            fed_optimizer_identity_hash = str(federated.get("optimizer_identity_hash", "")).strip()
            optimizer_identity_hash = str(sealing.get("optimizer_identity_hash", "")).strip()

            if fed_scena_hash and fed_scena_hash != scena_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R60",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated scena hash mismatch",
                        subject=subject,
                        details={"local": scena_hash, "federated": fed_scena_hash},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if fed_registry_hash and fed_registry_hash != registry_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R61",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated registry hash mismatch",
                        subject=subject,
                        details={"local": registry_hash, "federated": fed_registry_hash},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if fed_envelope_hash and fed_envelope_hash != envelope_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R62",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated envelope hash mismatch",
                        subject=subject,
                        details={"local": envelope_hash, "federated": fed_envelope_hash},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if core_identity_hash and fed_core_identity_hash and fed_core_identity_hash != core_identity_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R64",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated protected-core identity hash mismatch",
                        subject=subject,
                        details={"local": core_identity_hash, "federated": fed_core_identity_hash},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if pipe_identity_hash and fed_pipe_identity_hash and fed_pipe_identity_hash != pipe_identity_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R64",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated pipe identity hash mismatch",
                        subject=subject,
                        details={"local": pipe_identity_hash, "federated": fed_pipe_identity_hash},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if chain_identity_hash and fed_chain_identity_hash and fed_chain_identity_hash != chain_identity_hash:
                diagnostics.append(
                    self._diag(
                        code="X7R64",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated pipe-chain identity hash mismatch",
                        subject=subject,
                        details={"local": chain_identity_hash, "federated": fed_chain_identity_hash},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if merge_strategy and fed_merge_strategy and fed_merge_strategy != merge_strategy:
                diagnostics.append(
                    self._diag(
                        code="X7R64",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated pipe-chain merge strategy mismatch",
                        subject=subject,
                        details={"local": merge_strategy, "federated": fed_merge_strategy},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if (
                optimizer_identity_hash
                and fed_optimizer_identity_hash
                and fed_optimizer_identity_hash != optimizer_identity_hash
            ):
                diagnostics.append(
                    self._diag(
                        code="X7R64",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Federated optimizer identity hash mismatch",
                        subject=subject,
                        details={"local": optimizer_identity_hash, "federated": fed_optimizer_identity_hash},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            fed_provenance = self._as_map(federated.get("provenance"))
            if not fed_provenance:
                diagnostics.append(
                    self._diag(
                        code="X7R63",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Missing federated provenance for federated sealing",
                        subject=subject,
                        details={},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 7) Sealing version / posture / provenance checks.
        sealing_version = str(sealing.get("sealing_version", "")).strip()
        supported_versions = self._as_str_set(sealing.get("supported_sealing_versions"))
        if supported_versions:
            supported = supported_versions
        else:
            supported = self._policy.supported_sealing_versions
        if sealing_version and sealing_version not in supported:
            diagnostics.append(
                self._diag(
                    code="X7R70",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Unsupported sealing version",
                    subject=subject,
                    details={"sealing_version": sealing_version, "supported_versions": sorted(supported)},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        sealing_posture = str(sealing.get("sealing_posture", "")).strip().lower()
        context_posture = context.posture.strip().lower()
        if sealing_posture and context_posture and sealing_posture != context_posture:
            diagnostics.append(
                self._diag(
                    code="X7R71",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Sealing posture mismatch",
                    subject=subject,
                    details={"sealing_posture": sealing_posture, "context_posture": context_posture},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        sealing_provenance = self._as_map(sealing.get("sealing_provenance"))
        provenance = self._as_map(metadata.provenance_metadata)
        for key in ("source_type", "source_id", "workspace_id"):
            sealed = str(sealing_provenance.get(key, "")).strip()
            observed = str(provenance.get(key, "")).strip()
            if sealed and observed and sealed != observed:
                diagnostics.append(
                    self._diag(
                        code="X7R72",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Sealing provenance mismatch",
                        subject=subject,
                        details={"field": key, "sealed": sealed, "observed": observed},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # Optional soft concern for stale seal (non-blocking warning).
        if bool(subject_map.get("sealing_stale", False)):
            diagnostics.append(
                self._diag(
                    code="X7R80",
                    severity=EvaluatorSeverity.WARN,
                    message="Sealing metadata marked as stale",
                    subject=subject,
                    details={},
                )
            )

        diagnostics.append(
            self._diag(
                code="X7R90",
                severity=EvaluatorSeverity.INFO,
                message="Replay sealing evaluation passed",
                subject=subject,
                details={
                    "sealing_version": sealing_version,
                    "posture": context_posture,
                },
            )
        )

        return EvaluatorResult(allowed=True, diagnostics=tuple(diagnostics))

    def _validate_contract_shape(
        self,
        sealing: Mapping[str, Any],
        subject: EvaluatorSubject,
    ) -> list[EvaluatorDiagnostic]:
        diagnostics: list[EvaluatorDiagnostic] = []
        required_fields = (
            "scena_canonical_hash",
            "registry_canonical_hash",
            "execution_envelope_hash",
            "sealing_timestamp",
            "sealing_posture",
            "sealing_provenance",
            "sealing_version",
            "federated_sealing_metadata",
        )
        missing = [field for field in required_fields if field not in sealing]
        if missing:
            diagnostics.append(
                self._diag(
                    code="X7R03",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed replay sealing metadata: missing required fields",
                    subject=subject,
                    details={"missing_fields": missing},
                )
            )

        map_fields = ("sealing_provenance", "federated_sealing_metadata")
        for field_name in map_fields:
            if field_name in sealing and not isinstance(sealing.get(field_name), Mapping):
                diagnostics.append(
                    self._diag(
                        code="X7R04",
                        severity=EvaluatorSeverity.ERROR,
                        message="Malformed replay sealing metadata: field must be a mapping",
                        subject=subject,
                        details={"field": field_name, "field_type": type(sealing.get(field_name)).__name__},
                    )
                )

        return diagnostics

    @staticmethod
    def _as_map(value: Any) -> Mapping[str, Any]:
        return value if isinstance(value, Mapping) else {}

    @staticmethod
    def _normalise_hop_trace(value: Any) -> list[tuple[int, str, str]]:
        if not isinstance(value, list):
            return []
        normalised: list[tuple[int, str, str]] = []
        for item in value:
            if not isinstance(item, Mapping):
                continue
            normalised.append(
                (
                    int(item.get("hop_index", 0)),
                    str(item.get("pipe_name", "")).strip(),
                    str(item.get("pipe_identity_hash", "")).strip(),
                )
            )
        return normalised

    @staticmethod
    def _normalise_branch_ids(value: Any) -> tuple[str, ...]:
        if not isinstance(value, list):
            return tuple()
        return tuple(str(item).strip() for item in value if str(item).strip())

    @classmethod
    def _normalise_branch_hop_traces(cls, value: Any) -> dict[str, list[tuple[int, str, str]]]:
        if not isinstance(value, Mapping):
            return {}
        normalised: dict[str, list[tuple[int, str, str]]] = {}
        for branch_id, branch_trace in value.items():
            branch_key = str(branch_id).strip()
            if not branch_key:
                continue
            normalised[branch_key] = cls._normalise_hop_trace(branch_trace)
        return normalised

    @staticmethod
    def _normalise_string_list(value: Any) -> tuple[str, ...]:
        if not isinstance(value, list):
            return tuple()
        return tuple(str(item).strip() for item in value if str(item).strip())

    @staticmethod
    def _normalise_optimizer_trace(value: Any) -> tuple[tuple[str, str], ...]:
        if not isinstance(value, list):
            return tuple()
        normalised: list[tuple[str, str]] = []
        for item in value:
            if not isinstance(item, Mapping):
                continue
            normalised.append(
                (
                    str(item.get("rule", "")).strip(),
                    str(item.get("action", "")).strip(),
                )
            )
        return tuple(normalised)

    @staticmethod
    def _as_str_set(value: Any) -> frozenset[str]:
        if not isinstance(value, (list, tuple, set, frozenset)):
            return frozenset()
        return frozenset(str(v).strip() for v in value if str(v).strip())

    @staticmethod
    def _compute_hash(payload: Any) -> str:
        if payload is None:
            return ""
        return compute_identity_hash(payload)

    def _diag(
        self,
        *,
        code: str,
        severity: EvaluatorSeverity,
        message: str,
        subject: EvaluatorSubject,
        details: Mapping[str, Any],
    ) -> EvaluatorDiagnostic:
        entry_id = "*"
        category = "scenas"
        if isinstance(subject, Mapping):
            entry_id = str(subject.get("id") or subject.get("run_id") or subject.get("name") or "*")
            category = str(subject.get("category") or "scenas")
        return EvaluatorDiagnostic(
            code=code,
            severity=severity,
            evaluator_name=self.evaluator_name,
            message=message,
            boundary="x82h_replay_sealing_evaluator",
            category=category,
            entry_id=entry_id,
            details=dict(details),
        )


__all__ = [
    "ReplaySealingEvaluator",
    "ReplaySealingPolicy",
]
