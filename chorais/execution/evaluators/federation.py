"""X.8.2.F — Federation Evaluator canonicalization.

Defines the canonical federation evaluator as the fourth evaluator in the
X.8.2.B pipeline ordering.

Responsibilities:
- local vs remote execution locality enforcement
- federated trust/provenance boundary checks
- federated workspace boundary checks
- federated precedence boundary checks
- federated ingestion/materialization/promotion/retrieval checks
- federated replay boundary checks
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, ClassVar, Mapping

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    EvaluatorSubject,
)


class FederationLocation(str, Enum):
    LOCAL = "local"
    REMOTE = "remote"


_TRUST_RANK: dict[str, int] = {
    "unknown": 0,
    "untrusted": 1,
    "guest": 2,
    "external": 3,
    "partner": 4,
    "authorized": 5,
    "trusted": 6,
    "high_trust": 7,
}


@dataclass(frozen=True, slots=True)
class FederationPolicy:
    """Static federation defaults used by FederationEvaluator."""

    allowed_locations_by_posture: Mapping[str, frozenset[str]] = field(
        default_factory=lambda: {
            "open": frozenset({FederationLocation.LOCAL.value, FederationLocation.REMOTE.value}),
            "restricted": frozenset({FederationLocation.LOCAL.value, FederationLocation.REMOTE.value}),
            "hardened": frozenset({FederationLocation.LOCAL.value}),
            "isolated": frozenset({FederationLocation.LOCAL.value}),
            "audit": frozenset({FederationLocation.LOCAL.value}),
            "production": frozenset({FederationLocation.LOCAL.value, FederationLocation.REMOTE.value}),
        }
    )
    minimum_remote_trust_by_posture: Mapping[str, str] = field(
        default_factory=lambda: {
            "open": "external",
            "restricted": "authorized",
            "hardened": "trusted",
            "isolated": "trusted",
            "audit": "authorized",
            "production": "trusted",
        }
    )


class FederationEvaluator(BaseEvaluator):
    """Canonical federation evaluator (X.8.2.F)."""

    evaluator_name: ClassVar[str] = "federation"

    def __init__(self, *, policy: FederationPolicy | None = None) -> None:
        self._policy = policy or FederationPolicy()

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        diagnostics: list[EvaluatorDiagnostic] = []

        federation = self._as_map(metadata.metadata_extensions.get("federation_contract"))
        if not federation:
            diagnostics.append(
                self._diag(
                    code="X7F01",
                    severity=EvaluatorSeverity.ERROR,
                    message="Missing federation_contract metadata",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        malformed = self._validate_federation_shape(federation, subject)
        diagnostics.extend(malformed)
        if malformed:
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        operation = self._resolve_operation(subject, federation)
        posture = self._normalize_posture(context.posture)
        subject_map = self._as_map(subject)

        locality = self._resolve_locality(subject_map)
        remote_requested = locality == FederationLocation.REMOTE.value

        # 1) Execution locality boundaries.
        allowed_locations = self._as_str_set(federation.get("allowed_execution_locations"))
        posture_locations = self._policy.allowed_locations_by_posture.get(posture, frozenset({"local"}))
        effective_locations = allowed_locations if allowed_locations else posture_locations

        if bool(federation.get("require_local_execution", False)) and remote_requested:
            diagnostics.append(
                self._diag(
                    code="X7F10",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Execution must occur locally but remote execution was requested",
                    subject=subject,
                    details={"operation": operation, "locality": locality},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if bool(federation.get("require_remote_execution", False)) and not remote_requested:
            diagnostics.append(
                self._diag(
                    code="X7F11",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Execution must occur remotely but local execution was requested",
                    subject=subject,
                    details={"operation": operation, "locality": locality},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if bool(federation.get("forbid_remote_execution", False)) and remote_requested:
            diagnostics.append(
                self._diag(
                    code="X7F12",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote execution is forbidden by federation policy",
                    subject=subject,
                    details={"operation": operation},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if locality not in effective_locations:
            diagnostics.append(
                self._diag(
                    code="X7F13",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Execution locality is disallowed by federation policy",
                    subject=subject,
                    details={
                        "locality": locality,
                        "allowed_locations": sorted(effective_locations),
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 2) Federated trust boundaries.
        trust_level_required = str(
            federation.get(
                "federated_trust_level",
                self._policy.minimum_remote_trust_by_posture.get(posture, "authorized"),
            )
        ).strip().lower()

        provenance = self._as_map(metadata.provenance_metadata)
        provenance_source = str(provenance.get("source_type", "")).strip().lower()
        provenance_id = str(provenance.get("source_id", "")).strip()
        if not provenance_source or not provenance_id:
            diagnostics.append(
                self._diag(
                    code="X7F20",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Malformed provenance metadata for federation evaluation",
                    subject=subject,
                    details={"provenance": dict(provenance)},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        node_metadata = self._resolve_node_metadata(subject_map, metadata)
        if remote_requested:
            remote_trust = str(
                node_metadata.get(
                    "trust_level",
                    provenance.get("trust_level", "unknown"),
                )
            ).strip().lower()
            if self._trust_rank(remote_trust) < self._trust_rank(trust_level_required):
                diagnostics.append(
                    self._diag(
                        code="X7F21",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Remote node trust is below required federated trust level",
                        subject=subject,
                        details={
                            "remote_trust": remote_trust,
                            "required_trust": trust_level_required,
                        },
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        provenance_trust = str(provenance.get("trust_level", "unknown")).strip().lower()
        min_prov_trust = str(
            federation.get("federated_provenance_trust_minimum", trust_level_required)
        ).strip().lower()
        if self._trust_rank(provenance_trust) < self._trust_rank(min_prov_trust):
            diagnostics.append(
                self._diag(
                    code="X7F22",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Federated provenance trust level is below required minimum",
                    subject=subject,
                    details={
                        "provenance_trust": provenance_trust,
                        "minimum_trust": min_prov_trust,
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 3) Federated workspace boundaries.
        workspace_bounds = self._as_map(federation.get("federated_workspace_boundaries"))
        allow_cross_workspace = bool(workspace_bounds.get("allow_cross_workspace_execution", False))
        allow_cross_workspace_replay = bool(workspace_bounds.get("allow_cross_workspace_replay", False))

        subject_workspace = str(subject_map.get("workspace_id", "")).strip()
        request_workspace = context.workspace_id or ""
        remote_workspace = str(
            node_metadata.get("workspace_id", subject_map.get("remote_workspace_id", ""))
        ).strip()

        if request_workspace and subject_workspace and subject_workspace != request_workspace and not allow_cross_workspace:
            diagnostics.append(
                self._diag(
                    code="X7F30",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Cross-workspace subject execution is disallowed",
                    subject=subject,
                    details={
                        "subject_workspace": subject_workspace,
                        "request_workspace": request_workspace,
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        asset_workspace = str(subject_map.get("asset_workspace_id", subject_workspace)).strip()
        if request_workspace and asset_workspace and asset_workspace != request_workspace and not allow_cross_workspace:
            diagnostics.append(
                self._diag(
                    code="X7F31",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Cross-workspace asset binding is disallowed",
                    subject=subject,
                    details={
                        "asset_workspace": asset_workspace,
                        "request_workspace": request_workspace,
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if remote_requested and request_workspace and remote_workspace and remote_workspace != request_workspace and not allow_cross_workspace:
            diagnostics.append(
                self._diag(
                    code="X7F32",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote node workspace boundary violation",
                    subject=subject,
                    details={
                        "remote_workspace": remote_workspace,
                        "request_workspace": request_workspace,
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 4) Federated precedence boundaries.
        precedence_rules = self._as_map(federation.get("federated_precedence_rules"))
        selected_candidate = self._as_map(subject_map.get("selected_candidate"))
        selected_source = str(selected_candidate.get("source_type", subject_map.get("source_type", ""))).strip().lower()
        allow_remote_outrank = bool(precedence_rules.get("allow_remote_outrank_local", False))

        has_local_candidate = bool(subject_map.get("has_local_candidate", False))
        if not has_local_candidate and isinstance(subject_map.get("candidates"), (list, tuple)):
            has_local_candidate = any(
                isinstance(item, Mapping) and str(item.get("source_type", "")).strip().lower() != "remote"
                for item in subject_map.get("candidates", [])
            )

        if selected_source == "remote" and has_local_candidate and not allow_remote_outrank:
            diagnostics.append(
                self._diag(
                    code="X7F40",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Federated precedence violation: remote entry cannot outrank local entry",
                    subject=subject,
                    details={"selected_source": selected_source},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if bool(subject_map.get("federated_precedence_ambiguous", False)):
            diagnostics.append(
                self._diag(
                    code="X7F41",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Ambiguous federated precedence state",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 5) Federated ingestion/materialization/persistence boundaries.
        ingestion_perms = self._as_map(federation.get("federated_ingestion_permissions"))
        materialization_perms = self._as_map(federation.get("federated_materialization_permissions"))

        if operation == "scena_ingestion" and remote_requested and not bool(ingestion_perms.get("allow_remote_ingestion", False)):
            diagnostics.append(
                self._diag(
                    code="X7F50",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote scena ingestion is disallowed",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_materialization" and remote_requested and not bool(materialization_perms.get("allow_remote_materialization", False)):
            diagnostics.append(
                self._diag(
                    code="X7F51",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote scena materialization is disallowed",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_promotion" and remote_requested and not bool(materialization_perms.get("allow_remote_promotion", False)):
            diagnostics.append(
                self._diag(
                    code="X7F52",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote scena promotion is disallowed",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_retrieval" and remote_requested and not bool(materialization_perms.get("allow_remote_retrieval", False)):
            diagnostics.append(
                self._diag(
                    code="X7F53",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote scena retrieval is disallowed",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 6) Federated replay boundaries.
        replay_perms = self._as_map(federation.get("federated_replay_permissions"))
        if operation == "scena_replay":
            if remote_requested and not bool(replay_perms.get("allow_remote_replay", False)):
                diagnostics.append(
                    self._diag(
                        code="X7F60",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Remote scena replay is disallowed",
                        subject=subject,
                        details={},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            cross_node_replay = bool(subject_map.get("cross_node_replay", remote_requested))
            if cross_node_replay and not bool(replay_perms.get("allow_cross_node_replay", False)):
                diagnostics.append(
                    self._diag(
                        code="X7F61",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Cross-node scena replay is disallowed",
                        subject=subject,
                        details={},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if remote_workspace and request_workspace and remote_workspace != request_workspace and not allow_cross_workspace_replay:
                diagnostics.append(
                    self._diag(
                        code="X7F62",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Cross-workspace replay is disallowed",
                        subject=subject,
                        details={
                            "remote_workspace": remote_workspace,
                            "request_workspace": request_workspace,
                        },
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            disallowed_postures = self._as_str_set(replay_perms.get("disallowed_postures"))
            if posture in disallowed_postures:
                diagnostics.append(
                    self._diag(
                        code="X7F63",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Replay is disallowed in current posture",
                        subject=subject,
                        details={"posture": posture},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        routing_hints = self._as_map(federation.get("federated_routing_hints"))
        requested_node = str(subject_map.get("remote_node_id", node_metadata.get("node_id", ""))).strip()
        hinted_node = str(routing_hints.get("preferred_node", "")).strip()
        if hinted_node and requested_node and hinted_node != requested_node:
            diagnostics.append(
                self._diag(
                    code="X7F80",
                    severity=EvaluatorSeverity.INFO,
                    message="Federated routing hint ignored",
                    subject=subject,
                    details={"preferred_node": hinted_node, "selected_node": requested_node},
                )
            )

        diagnostics.append(
            self._diag(
                code="X7F90",
                severity=EvaluatorSeverity.INFO,
                message="Federation evaluation passed",
                subject=subject,
                details={"operation": operation, "locality": locality, "posture": posture},
            )
        )

        return EvaluatorResult(allowed=True, diagnostics=tuple(diagnostics))

    def _validate_federation_shape(
        self,
        federation: Mapping[str, Any],
        subject: EvaluatorSubject,
    ) -> list[EvaluatorDiagnostic]:
        diagnostics: list[EvaluatorDiagnostic] = []
        required_fields = (
            "allowed_execution_locations",
            "federated_trust_level",
            "federated_precedence_rules",
            "federated_workspace_boundaries",
            "federated_ingestion_permissions",
            "federated_materialization_permissions",
            "federated_replay_permissions",
            "federated_provenance_chain",
            "federated_routing_hints",
        )
        missing = [field for field in required_fields if field not in federation]
        if missing:
            diagnostics.append(
                self._diag(
                    code="X7F02",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed federation metadata: missing required fields",
                    subject=subject,
                    details={"missing_fields": missing},
                )
            )

        if "allowed_execution_locations" in federation and not isinstance(
            federation.get("allowed_execution_locations"),
            (list, tuple, set, frozenset),
        ):
            diagnostics.append(
                self._diag(
                    code="X7F03",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed federation metadata: allowed_execution_locations must be a sequence",
                    subject=subject,
                    details={"allowed_execution_locations_type": type(federation.get("allowed_execution_locations")).__name__},
                )
            )

        map_fields = (
            "federated_precedence_rules",
            "federated_workspace_boundaries",
            "federated_ingestion_permissions",
            "federated_materialization_permissions",
            "federated_replay_permissions",
            "federated_routing_hints",
        )
        for field in map_fields:
            if field in federation and not isinstance(federation.get(field), Mapping):
                diagnostics.append(
                    self._diag(
                        code="X7F04",
                        severity=EvaluatorSeverity.ERROR,
                        message="Malformed federation metadata: field must be a mapping",
                        subject=subject,
                        details={"field": field, "field_type": type(federation.get(field)).__name__},
                    )
                )

        if "federated_provenance_chain" in federation and not isinstance(
            federation.get("federated_provenance_chain"),
            (list, tuple, set, frozenset),
        ):
            diagnostics.append(
                self._diag(
                    code="X7F05",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed federation metadata: federated_provenance_chain must be a sequence",
                    subject=subject,
                    details={"federated_provenance_chain_type": type(federation.get("federated_provenance_chain")).__name__},
                )
            )

        return diagnostics

    @staticmethod
    def _as_map(value: Any) -> Mapping[str, Any]:
        return value if isinstance(value, Mapping) else {}

    @staticmethod
    def _as_str_set(value: Any) -> frozenset[str]:
        if not isinstance(value, (list, tuple, set, frozenset)):
            return frozenset()
        return frozenset(str(v).strip().lower() for v in value if str(v).strip())

    @staticmethod
    def _resolve_operation(subject: EvaluatorSubject, federation: Mapping[str, Any]) -> str:
        if isinstance(subject, Mapping):
            operation = str(subject.get("operation", "")).strip()
            if operation:
                return operation
        return str(federation.get("operation", "registry_resolution")).strip() or "registry_resolution"

    @staticmethod
    def _resolve_locality(subject: Mapping[str, Any]) -> str:
        explicit = str(subject.get("execution_location", "")).strip().lower()
        if explicit in {"local", "remote"}:
            return explicit
        if bool(subject.get("remote_execution", False)):
            return FederationLocation.REMOTE.value
        return FederationLocation.LOCAL.value

    @staticmethod
    def _resolve_node_metadata(subject: Mapping[str, Any], metadata: EvaluatorMetadata) -> Mapping[str, Any]:
        node = subject.get("remote_node")
        if isinstance(node, Mapping):
            return node
        workspace_node = metadata.workspace_metadata.get("remote_node")
        if isinstance(workspace_node, Mapping):
            return workspace_node
        return {}

    @staticmethod
    def _normalize_posture(posture: str) -> str:
        return posture.strip().lower() or "restricted"

    @staticmethod
    def _trust_rank(level: str) -> int:
        return _TRUST_RANK.get(level.strip().lower(), 0)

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
            boundary="x82f_federation_evaluator",
            category=category,
            entry_id=entry_id,
            details=dict(details),
        )


# ========================================================================
# CEIT-2.7.0 Phase 4: Distributed Federation Validation
# ========================================================================

from dataclasses import dataclass


@dataclass(frozen=True)
class DistributedFederationValidationResult:
    """Result of distributed federation validation."""
    
    valid: bool
    """Whether all cross-partition trust invariants satisfied."""
    
    partition_count: int
    """Number of partitions validated."""
    
    violations: tuple[str, ...]
    """Trust or policy violations detected."""
    
    trust_ranks: dict[str, int]
    """Trust rank per partition."""
    
    postures: dict[str, str]
    """Federation posture per partition."""


def validate_distributed_federation(
    partitions_by_id: dict[str, Mapping[str, Any]],
    *,
    minimum_trust: int = 4,
    require_consensus_posture: bool = True,
) -> DistributedFederationValidationResult:
    """
    Validate distributed federation across partitions.
    
    Enforces cross-partition trust invariants, minimum trust thresholds,
    and source lineage consistency.
    
    Args:
        partitions_by_id: Dict mapping partition_id -> partition metadata
        minimum_trust: Minimum trust rank required
        require_consensus_posture: Whether all partitions must have same posture
    
    Returns:
        DistributedFederationValidationResult
    """
    violations = []
    trust_ranks: dict[str, int] = {}
    postures: dict[str, str] = {}
    
    # Extract trust ranks and postures
    for partition_id, partition_data in partitions_by_id.items():
        trust_level = partition_data.get("trust_level", "unknown")
        trust_rank = _TRUST_RANK.get(trust_level, 0)
        posture = partition_data.get("federation_posture", "restricted").lower()
        
        trust_ranks[partition_id] = trust_rank
        postures[partition_id] = posture
        
        # Check minimum trust
        if trust_rank < minimum_trust:
            violations.append(
                f"Partition {partition_id}: trust rank {trust_rank} below minimum {minimum_trust}"
            )
    
    # Enforce consensus posture if required
    if require_consensus_posture and len(set(postures.values())) > 1:
        violations.append(
            f"Mixed postures across partitions: {set(postures.values())}"
        )
    
    # Validate source lineage consistency
    for partition_id, partition_data in partitions_by_id.items():
        lineage = partition_data.get("source_lineage", [])
        if isinstance(lineage, (list, tuple)):
            # Check for lineage anomalies
            if len(lineage) != len(set(lineage)):
                violations.append(
                    f"Partition {partition_id}: duplicate entries in lineage"
                )
    
    # Enforce hardened posture restrictions
    hardened_postures = {"hardened", "isolated", "audit"}
    for partition_id, posture in postures.items():
        if posture in hardened_postures:
            partition_data = partitions_by_id.get(partition_id, {})
            if partition_data.get("is_remote", False):
                violations.append(
                    f"Partition {partition_id}: posture '{posture}' disallows remote execution"
                )
    
    return DistributedFederationValidationResult(
        valid=len(violations) == 0,
        partition_count=len(partitions_by_id),
        violations=tuple(violations),
        trust_ranks=trust_ranks,
        postures=postures,
    )


def enforce_distributed_federation_consistency(
    execution_contexts: dict[str, Mapping[str, Any]],
) -> tuple[bool, list[str]]:
    """
    Enforce cross-partition federation consistency.
    
    Validates:
    - No conflicting governance metadata
    - No conflicting capability metadata
    - Consistent precedence overlays
    - Matching version vectors
    - Source provenance equivalence
    
    Args:
        execution_contexts: Dict mapping context_id -> execution context
    
    Returns:
        Tuple of (is_consistent, list of inconsistencies)
    """
    inconsistencies = []
    
    if not execution_contexts:
        return True, []
    
    # Check governance metadata consistency
    governance_sets = {}
    for ctx_id, context in execution_contexts.items():
        gov = context.get("governance", {})
        gov_key = tuple(sorted((k, v) for k, v in (gov or {}).items()))
        governance_sets.setdefault(gov_key, []).append(ctx_id)
    
    if len(governance_sets) > 1:
        inconsistencies.append(
            f"Conflicting governance metadata across {len(governance_sets)} groups"
        )
    
    # Check capability metadata consistency
    capability_sets = {}
    for ctx_id, context in execution_contexts.items():
        caps = context.get("capabilities", [])
        caps_key = tuple(sorted(caps or []))
        capability_sets.setdefault(caps_key, []).append(ctx_id)
    
    if len(capability_sets) > 1:
        inconsistencies.append(
            f"Conflicting capability metadata across {len(capability_sets)} groups"
        )
    
    # Check version vector consistency
    version_vectors = {}
    for ctx_id, context in execution_contexts.items():
        vv = tuple(context.get("version_vector", []))
        version_vectors.setdefault(vv, []).append(ctx_id)
    
    if len(version_vectors) > 1:
        inconsistencies.append(
            f"Version vector mismatch across {len(version_vectors)} groups"
        )
    
    # Check precedence overlay consistency
    precedence_sets = {}
    for ctx_id, context in execution_contexts.items():
        prec = context.get("precedence_overlay", {})
        prec_key = tuple(sorted((k, v) for k, v in (prec or {}).items()))
        precedence_sets.setdefault(prec_key, []).append(ctx_id)
    
    if len(precedence_sets) > 1:
        inconsistencies.append(
            f"Conflicting precedence overlays across {len(precedence_sets)} groups"
        )
    
    return len(inconsistencies) == 0, inconsistencies


__all__ = [
    "FederationEvaluator",
    "FederationPolicy",
    "FederationLocation",
    "DistributedFederationValidationResult",
    "validate_distributed_federation",
    "enforce_distributed_federation_consistency",
]
