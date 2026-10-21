"""X.8.3.1/X.8.3.2 — Runtime evaluator invocation and metadata/context model.

Defines how evaluators run during scena execution and the canonical runtime
metadata/context structures used for deterministic evaluator invocation.

A6 boundary (WU-2 §3.3): this module is the dispatch-side consumer of
evaluators inside stage execution. It does not define action semantics and
performs no registry admission — admission is ``execution/evaluators/``
(X.8.2).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from types import MappingProxyType
from typing import Any, Literal, Mapping
from uuid import NAMESPACE_URL, uuid5

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
)
from chorais.execution.evaluators.behavioral import run_behavioural_matrix
from chorais.execution.security_diagnostics import (
    SECURITY_EVALUATOR_ORDER,
    SECURITY_SEVERITY_ORDER,
    normalize_security_severity,
)
from chorais.execution.diagnostics.behavioral_trace import emit_behavioural_trace
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    EvaluatorPipelineTrace,
    run_evaluator_pipeline,
)
from chorais.execution.precedence_engine import (
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceArbitrationResult,
)
from chorais.execution.runtime_cache import (
    RuntimeEvaluatorCacheValue,
    RuntimeExecutionCacheStore,
    build_runtime_cache_scope,
    build_runtime_evaluator_cache_key,
    canonical_runtime_cache_fingerprint,
)
from chorais.governance_metadata_family import (
    ensure_canonical_governance_metadata,
    find_legacy_governance_fields,
)
from chorais.runtime.canonicalization import canonicalize_evaluator_output_to_runtime_steps
from chorais.runtime.context import ExecutionContext
from chorais.runtime.governance_defaults import (
    resolve_runtime_governance_posture,
    runtime_governance_defaults_from_mapping,
)
from chorais.runtime.governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
    assert_governance_schema_compatible,
    parse_governance_schema_version,
)
from chorais.runtime.runtime_classes import RuntimeStep
from chorais.runtime.replay_contract import canonical_hash


RuntimeMode = Literal["local", "federated"]

GovernanceMode = Literal["strict", "standard", "permissive"]
CompatibilityMode = Literal["strict", "standard", "permissive"]
SecurityLevel = Literal["trusted", "guest", "untrusted"]
RoutingPolicy = Literal["local", "remote", "hybrid"]
TrustScale = Literal[0, 1, 2]


_TRUST_RANK: dict[str, int] = {
    "untrusted": 0,
    "guest": 1,
    "external": 2,
    "partner": 3,
    "authorized": 4,
    "trusted": 5,
    "high_trust": 6,
}

_EVALUATOR_ORDER: dict[str, int] = {
    "security": 0,
    "governance": 1,
    "precedence": 2,
    "federation": 3,
    "compatibility": 4,
    "replay_sealing": 5,
}

_DIAGNOSTIC_SEVERITY_ORDER: dict[str, int] = {
    EvaluatorSeverity.BLOCK.value: 0,
    EvaluatorSeverity.ERROR.value: 1,
    EvaluatorSeverity.WARN.value: 2,
    EvaluatorSeverity.INFO.value: 3,
}


class RuntimeEvaluatorInvocationError(RuntimeError):
    """Base error for runtime evaluator invocation failures."""


class RuntimeEvaluatorMetadataConstructionError(RuntimeEvaluatorInvocationError):
    """Raised when runtime metadata construction fails."""


class RuntimeEvaluatorContextConstructionError(RuntimeEvaluatorInvocationError):
    """Raised when runtime context construction fails."""


class RuntimePostureConstructionError(RuntimeEvaluatorInvocationError):
    """Raised when runtime posture cannot be constructed or validated."""


class RuntimeDeterminismError(RuntimeEvaluatorInvocationError):
    """Raised when deterministic runtime guarantees are violated."""


class GovernanceValidationError(RuntimeEvaluatorInvocationError):
    """Raised when canonical governance metadata is invalid for a governed runtime flow."""


@dataclass(frozen=True, slots=True)
class RuntimeDeterminismEvidence:
    """Stable determinism evidence for runtime invocation and replay surfaces."""

    phase: str
    invocation_context: str
    input_fingerprint: str
    output_fingerprint: str

    def canonical_payload(self) -> dict[str, str]:
        return {
            "phase": self.phase,
            "invocation_context": self.invocation_context,
            "input_fingerprint": self.input_fingerprint,
            "output_fingerprint": self.output_fingerprint,
        }


@dataclass(frozen=True, slots=True)
class RuntimeDiagnostic:
    """Canonical runtime diagnostic model for scena execution (X.8.3.7)."""

    code: str
    severity: str
    message: str
    evaluator: str
    posture_domain: str
    provenance: tuple[str, ...] = ()
    timestamp_recorded: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "provenance", tuple(self.provenance))
        object.__setattr__(self, "severity", normalize_security_severity(self.severity))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "code": self.code,
            "severity": self.severity,
            "message": self.message,
            "evaluator": self.evaluator,
            "posture_domain": self.posture_domain,
            "provenance": list(self.provenance),
            "timestamp_recorded": self.timestamp_recorded,
        }


@dataclass(frozen=True, slots=True)
class GovernanceRuntimePosture:
    governance_mode: GovernanceMode
    workspace_governance_level: int
    scena_governance_level: int
    governance_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "governance_provenance", tuple(self.governance_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "governance_mode": self.governance_mode,
            "workspace_governance_level": self.workspace_governance_level,
            "scena_governance_level": self.scena_governance_level,
            "governance_provenance": list(self.governance_provenance),
        }


@dataclass(frozen=True, slots=True)
class SecurityRuntimePosture:
    security_level: SecurityLevel
    loader_trust: TrustScale = 2
    provider_trust: TrustScale = 2
    persona_trust: TrustScale = 2
    pipe_trust: TrustScale = 2
    federated_trust: TrustScale = 2
    allowed_providers: tuple[str, ...] = ()
    allowed_personas: tuple[str, ...] = ()
    allowed_pipes: tuple[str, ...] = ()
    allowed_federated_nodes: tuple[str, ...] = ()
    provenance: tuple[str, ...] = ()
    security_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "allowed_providers", tuple(sorted(set(self.allowed_providers))))
        object.__setattr__(self, "allowed_personas", tuple(sorted(set(self.allowed_personas))))
        object.__setattr__(self, "allowed_pipes", tuple(sorted(set(self.allowed_pipes))))
        object.__setattr__(self, "allowed_federated_nodes", tuple(sorted(set(self.allowed_federated_nodes))))
        object.__setattr__(self, "provenance", tuple(sorted(set(self.provenance))))
        object.__setattr__(self, "security_provenance", tuple(self.security_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "security_level": self.security_level,
            "loader_trust": int(self.loader_trust),
            "provider_trust": int(self.provider_trust),
            "persona_trust": int(self.persona_trust),
            "pipe_trust": int(self.pipe_trust),
            "federated_trust": int(self.federated_trust),
            "allowed_providers": list(self.allowed_providers),
            "allowed_personas": list(self.allowed_personas),
            "allowed_pipes": list(self.allowed_pipes),
            "allowed_federated_nodes": list(self.allowed_federated_nodes),
            "provenance": list(self.provenance),
            "security_provenance": list(self.security_provenance),
        }

    def canonical_hash(self) -> str:
        return canonical_hash(self.canonical_payload())


@dataclass(frozen=True, slots=True)
class TrustRuntimePosture:
    scena_trust: str
    registry_trust: str
    binding_trust: str
    federated_trust: str
    trust_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "trust_provenance", tuple(self.trust_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "scena_trust": self.scena_trust,
            "registry_trust": self.registry_trust,
            "binding_trust": self.binding_trust,
            "federated_trust": self.federated_trust,
            "trust_provenance": list(self.trust_provenance),
        }


@dataclass(frozen=True, slots=True)
class SecurityProvenanceRuntimePosture:
    """X.8.4.6 — Security provenance chain tracking."""
    security_provenance_chain: tuple[str, ...] = ()
    loader_provenance: tuple[str, ...] = ()
    provider_provenance: tuple[str, ...] = ()
    persona_provenance: tuple[str, ...] = ()
    pipe_provenance: tuple[str, ...] = ()
    binding_provenance: tuple[str, ...] = ()
    federated_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "security_provenance_chain", tuple(self.security_provenance_chain))
        object.__setattr__(self, "loader_provenance", tuple(sorted(set(self.loader_provenance))))
        object.__setattr__(self, "provider_provenance", tuple(sorted(set(self.provider_provenance))))
        object.__setattr__(self, "persona_provenance", tuple(sorted(set(self.persona_provenance))))
        object.__setattr__(self, "pipe_provenance", tuple(sorted(set(self.pipe_provenance))))
        object.__setattr__(self, "binding_provenance", tuple(sorted(set(self.binding_provenance))))
        object.__setattr__(self, "federated_provenance", tuple(sorted(set(self.federated_provenance))))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "security_provenance_chain": list(self.security_provenance_chain),
            "loader_provenance": list(self.loader_provenance),
            "provider_provenance": list(self.provider_provenance),
            "persona_provenance": list(self.persona_provenance),
            "pipe_provenance": list(self.pipe_provenance),
            "binding_provenance": list(self.binding_provenance),
            "federated_provenance": list(self.federated_provenance),
        }

    def canonical_hash(self) -> str:
        return canonical_hash(self.canonical_payload())


@dataclass(frozen=True, slots=True)
class FederationRuntimePosture:
    federated: bool
    allowed_nodes: tuple[str, ...] = ()
    federated_trust_level: str = "authorized"
    routing_policy: RoutingPolicy = "local"
    federation_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "allowed_nodes", tuple(sorted(set(self.allowed_nodes))))
        object.__setattr__(self, "federation_provenance", tuple(self.federation_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "federated": self.federated,
            "allowed_nodes": list(self.allowed_nodes),
            "federated_trust_level": self.federated_trust_level,
            "routing_policy": self.routing_policy,
            "federation_provenance": list(self.federation_provenance),
        }


@dataclass(frozen=True, slots=True)
class CompatibilityRuntimePosture:
    compatibility_mode: CompatibilityMode
    required_capabilities: tuple[str, ...] = ()
    provided_capabilities: tuple[str, ...] = ()
    version_matrix: Mapping[str, str] = field(default_factory=dict)
    compatibility_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "required_capabilities", tuple(sorted(set(self.required_capabilities))))
        object.__setattr__(self, "provided_capabilities", tuple(sorted(set(self.provided_capabilities))))
        object.__setattr__(
            self,
            "version_matrix",
            MappingProxyType({k: str(v) for k, v in sorted(dict(self.version_matrix).items())}),
        )
        object.__setattr__(self, "compatibility_provenance", tuple(self.compatibility_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "compatibility_mode": self.compatibility_mode,
            "required_capabilities": list(self.required_capabilities),
            "provided_capabilities": list(self.provided_capabilities),
            "version_matrix": dict(self.version_matrix),
            "compatibility_provenance": list(self.compatibility_provenance),
        }


@dataclass(frozen=True, slots=True)
class RuntimePosture:
    governance: GovernanceRuntimePosture
    security: SecurityRuntimePosture
    trust: TrustRuntimePosture
    federation: FederationRuntimePosture
    compatibility: CompatibilityRuntimePosture

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "governance": self.governance.canonical_payload(),
            "security": self.security.canonical_payload(),
            "trust": self.trust.canonical_payload(),
            "federation": self.federation.canonical_payload(),
            "compatibility": self.compatibility.canonical_payload(),
        }

    def canonical_hash(self) -> str:
        return canonical_hash(self.canonical_payload())


class RuntimePostureBuilder:
    """Build and validate canonical runtime posture (X.8.3.4)."""

    @staticmethod
    def build(
        *,
        metadata: Mapping[str, Any],
        provider_metadata: Mapping[str, Any],
        persona_metadata: Mapping[str, Any],
        pipe_metadata: Mapping[str, Any],
        required_capabilities: tuple[str, ...],
        provided_capabilities: tuple[str, ...],
        capability_versions: Mapping[str, str],
    ) -> RuntimePosture:
        governance = GovernanceRuntimePosture(
            governance_mode=str(metadata.get("governance_mode") or "standard").strip().lower(),
            workspace_governance_level=int(metadata.get("workspace_governance_level") or 1),
            scena_governance_level=int(metadata.get("scena_governance_level") or 1),
            governance_provenance=_normalize_chain(metadata.get("governance_provenance")),
        )
        security = SecurityRuntimePosture(
            security_level=_normalize_security_level(
                str(metadata.get("security_level") or metadata.get("trust_level") or "trusted")
            ),
            loader_trust=_resolve_loader_trust_scale(metadata),
            provider_trust=_resolve_category_trust_scale(provider_metadata),
            persona_trust=_resolve_category_trust_scale(persona_metadata),
            pipe_trust=_resolve_category_trust_scale(pipe_metadata),
            federated_trust=_trust_scale_from_value(
                metadata.get("federated_trust")
                or metadata.get("federated_trust_level")
                or metadata.get("trust_level")
                or "trusted"
            ),
            allowed_providers=_resolve_allowed_collection(
                metadata,
                "allowed_providers",
                tuple(provider_metadata.keys()),
            ),
            allowed_personas=_resolve_allowed_collection(
                metadata,
                "allowed_personas",
                tuple(persona_metadata.keys()),
            ),
            allowed_pipes=_resolve_allowed_collection(
                metadata,
                "allowed_pipes",
                tuple(pipe_metadata.keys()),
            ),
            allowed_federated_nodes=_resolve_allowed_collection(
                metadata,
                "allowed_nodes",
                (),
            ),
            provenance=tuple(
                sorted(
                    set(
                        _normalize_chain(metadata.get("security_provenance"))
                        + _normalize_chain(metadata.get("trust_provenance"))
                        + _normalize_chain(metadata.get("binding_provenance"))
                    )
                )
            ),
            security_provenance=_normalize_chain(metadata.get("security_provenance")),
        )
        trust = TrustRuntimePosture(
            scena_trust=str(metadata.get("scena_trust") or metadata.get("trust_level") or "trusted").strip().lower(),
            binding_trust=str(metadata.get("binding_trust") or metadata.get("trust_level") or "trusted").strip().lower(),
            registry_trust=str(metadata.get("registry_trust") or metadata.get("trust_level") or "trusted").strip().lower(),
            federated_trust=str(metadata.get("federated_trust") or metadata.get("trust_level") or "trusted").strip().lower(),
            trust_provenance=_normalize_chain(metadata.get("trust_provenance")),
        )
        federation = FederationRuntimePosture(
            federated=bool(metadata.get("federated") or metadata.get("federated_node_id")),
            allowed_nodes=tuple(metadata.get("allowed_nodes") or ()),
            federated_trust_level=str(metadata.get("federated_trust_level") or trust.federated_trust).strip().lower(),
            routing_policy=str(metadata.get("routing_policy") or "local").strip().lower(),
            federation_provenance=_normalize_chain(metadata.get("federation_provenance")),
        )
        compatibility = CompatibilityRuntimePosture(
            compatibility_mode=str(metadata.get("compatibility_mode") or "standard").strip().lower(),
            required_capabilities=required_capabilities,
            provided_capabilities=provided_capabilities,
            version_matrix=capability_versions,
            compatibility_provenance=_normalize_chain(metadata.get("compatibility_provenance")),
        )
        posture = RuntimePosture(
            governance=governance,
            security=security,
            trust=trust,
            federation=federation,
            compatibility=compatibility,
        )
        RuntimePostureBuilder.validate(
            posture,
            provider_metadata=provider_metadata,
            persona_metadata=persona_metadata,
            pipe_metadata=pipe_metadata,
            federated_node_id=str(metadata.get("federated_node_id") or "").strip() or None,
        )
        return posture

    @staticmethod
    def validate(
        posture: RuntimePosture,
        *,
        provider_metadata: Mapping[str, Any],
        persona_metadata: Mapping[str, Any],
        pipe_metadata: Mapping[str, Any],
        federated_node_id: str | None,
    ) -> None:
        if posture.governance.scena_governance_level > posture.governance.workspace_governance_level:
            raise RuntimePostureConstructionError(
                "Scena governance level must not exceed workspace governance level"
            )

        provider_names = set(str(name) for name in provider_metadata)
        if provider_names and not provider_names.issubset(set(posture.security.allowed_providers)):
            raise RuntimePostureConstructionError("Provider set violates security allowed_providers")

        persona_names = set(str(name) for name in persona_metadata)
        if persona_names and not persona_names.issubset(set(posture.security.allowed_personas)):
            raise RuntimePostureConstructionError("Persona set violates security allowed_personas")

        pipe_names = set(str(name) for name in pipe_metadata)
        if pipe_names and not pipe_names.issubset(set(posture.security.allowed_pipes)):
            raise RuntimePostureConstructionError("Pipe set violates security allowed_pipes")

        trust_rank = _TRUST_RANK
        scena_rank = trust_rank.get(posture.trust.scena_trust, -1)
        binding_rank = trust_rank.get(posture.trust.binding_trust, -1)
        registry_rank = trust_rank.get(posture.trust.registry_trust, -1)
        if not (0 <= scena_rank <= binding_rank <= registry_rank):
            raise RuntimePostureConstructionError(
                "Trust levels must be monotonic: scena <= binding <= registry"
            )

        if not (
            int(posture.security.loader_trust)
            >= int(posture.security.provider_trust)
            >= int(posture.security.persona_trust)
            >= int(posture.security.pipe_trust)
        ):
            raise RuntimePostureConstructionError(
                "Security posture trust must be monotonic: loader >= provider >= persona >= pipe"
            )

        if posture.security.security_level == "untrusted":
            raise RuntimePostureConstructionError(
                "Security posture cannot be constructed as untrusted in authoritative mode"
            )

        if posture.federation.federated:
            if federated_node_id and federated_node_id not in posture.federation.allowed_nodes:
                raise RuntimePostureConstructionError("Federated node is not allowed by posture")
            fed_rank = trust_rank.get(posture.federation.federated_trust_level, -1)
            if fed_rank < scena_rank:
                raise RuntimePostureConstructionError(
                    "Federated trust must be >= scena trust"
                )
        elif posture.federation.routing_policy in {"remote", "hybrid"}:
            raise RuntimePostureConstructionError(
                "Remote/hybrid routing policy requires federated posture"
            )

        required = set(posture.compatibility.required_capabilities)
        provided = set(posture.compatibility.provided_capabilities)
        if not required.issubset(provided):
            raise RuntimePostureConstructionError(
                "Compatibility posture requires required_capabilities subset of provided_capabilities"
            )


def _canonicalize(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {k: _canonicalize(value[k]) for k in sorted(value)}
    if isinstance(value, tuple):
        return tuple(_canonicalize(v) for v in value)
    if isinstance(value, list):
        return [_canonicalize(v) for v in value]
    return value


def _freeze_mapping(value: Mapping[str, Any] | None) -> Mapping[str, Any]:
    payload = dict(value or {})
    return MappingProxyType(_canonicalize(payload))


def _normalize_chain(chain: Any) -> tuple[str, ...]:
    if chain is None:
        return ()
    if isinstance(chain, str):
        text = chain.strip()
        return (text,) if text else ()
    if isinstance(chain, Mapping):
        payload = _canonicalize(dict(chain))
        return (canonical_hash(payload),)

    normalized = []
    for value in chain:
        text = str(value).strip()
        if text:
            normalized.append(text)
    return tuple(sorted(set(normalized)))


def _resolve_allowed_collection(
    metadata: Mapping[str, Any],
    key: str,
    fallback: tuple[str, ...],
) -> tuple[str, ...]:
    if key in metadata:
        raw = metadata.get(key)
        if raw is None:
            return ()
        return tuple(str(item).strip() for item in raw if str(item).strip())
    return tuple(str(item).strip() for item in fallback if str(item).strip())


@dataclass(frozen=True, slots=True)
class ExecutionMetadata:
    execution_id: str
    timestamp_recorded: str
    workspace_id: str
    runtime_posture: str
    runtime_trust_level: str
    runtime_security_level: str
    runtime_mode: RuntimeMode
    runtime_node: str | None
    runtime_version: str

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "execution_id": self.execution_id,
            "timestamp_recorded": self.timestamp_recorded,
            "workspace_id": self.workspace_id,
            "runtime_posture": self.runtime_posture,
            "runtime_trust_level": self.runtime_trust_level,
            "runtime_security_level": self.runtime_security_level,
            "runtime_mode": self.runtime_mode,
            "runtime_node": self.runtime_node,
            "runtime_version": self.runtime_version,
        }


@dataclass(frozen=True, slots=True)
class ScenaRuntimeMetadata:
    scena_id: str
    scena_hash: str
    scena_config: Mapping[str, Any] = field(default_factory=dict)
    scena_parameters: Mapping[str, Any] = field(default_factory=dict)
    scena_provenance: tuple[str, ...] = ()
    scena_lifecycle_state: str = "ACTIVE"

    def __post_init__(self) -> None:
        object.__setattr__(self, "scena_config", _freeze_mapping(self.scena_config))
        object.__setattr__(self, "scena_parameters", _freeze_mapping(self.scena_parameters))
        object.__setattr__(self, "scena_provenance", tuple(self.scena_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "scena_id": self.scena_id,
            "scena_hash": self.scena_hash,
            "scena_config": dict(self.scena_config),
            "scena_parameters": dict(self.scena_parameters),
            "scena_provenance": list(self.scena_provenance),
            "scena_lifecycle_state": self.scena_lifecycle_state,
        }


@dataclass(frozen=True, slots=True)
class RegistryRuntimeMetadata:
    registry_hash: str
    registry_version: str
    registry_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "registry_provenance", tuple(self.registry_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "registry_hash": self.registry_hash,
            "registry_version": self.registry_version,
            "registry_provenance": list(self.registry_provenance),
        }


@dataclass(frozen=True, slots=True)
class BindingRuntimeMetadata:
    provider_metadata: Mapping[str, Any] = field(default_factory=dict)
    persona_metadata: Mapping[str, Any] = field(default_factory=dict)
    pipe_metadata: Mapping[str, Any] = field(default_factory=dict)
    binding_provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "provider_metadata", _freeze_mapping(self.provider_metadata))
        object.__setattr__(self, "persona_metadata", _freeze_mapping(self.persona_metadata))
        object.__setattr__(self, "pipe_metadata", _freeze_mapping(self.pipe_metadata))
        object.__setattr__(self, "binding_provenance", tuple(self.binding_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "provider_metadata": dict(self.provider_metadata),
            "persona_metadata": dict(self.persona_metadata),
            "pipe_metadata": dict(self.pipe_metadata),
            "binding_provenance": list(self.binding_provenance),
        }


@dataclass(frozen=True, slots=True)
class FederationRuntimeMetadata:
    federated: bool
    federated_node: str | None
    federated_trust: str
    federated_provenance: tuple[str, ...] = ()
    routing_policy: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "federated_provenance", tuple(self.federated_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "federated": self.federated,
            "federated_node": self.federated_node,
            "federated_trust": self.federated_trust,
            "federated_provenance": list(self.federated_provenance),
            "routing_policy": self.routing_policy,
        }


@dataclass(frozen=True, slots=True)
class CapabilityRuntimeMetadata:
    required_capabilities: tuple[str, ...] = ()
    provided_capabilities: tuple[str, ...] = ()
    capability_versions: Mapping[str, str] = field(default_factory=dict)
    capability_compatibility_matrix: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "required_capabilities",
            tuple(sorted(set(self.required_capabilities))),
        )
        object.__setattr__(
            self,
            "provided_capabilities",
            tuple(sorted(set(self.provided_capabilities))),
        )
        object.__setattr__(
            self,
            "capability_versions",
            MappingProxyType({k: str(v) for k, v in sorted(dict(self.capability_versions).items())}),
        )
        object.__setattr__(
            self,
            "capability_compatibility_matrix",
            _freeze_mapping(self.capability_compatibility_matrix),
        )

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "required_capabilities": list(self.required_capabilities),
            "provided_capabilities": list(self.provided_capabilities),
            "capability_versions": dict(self.capability_versions),
            "capability_compatibility_matrix": dict(self.capability_compatibility_matrix),
        }


@dataclass(frozen=True, slots=True)
class RuntimeMetadata:
    execution: ExecutionMetadata
    scena: ScenaRuntimeMetadata
    registry: RegistryRuntimeMetadata
    bindings: BindingRuntimeMetadata
    federation: FederationRuntimeMetadata
    capabilities: CapabilityRuntimeMetadata
    posture: RuntimePosture

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "execution": self.execution.canonical_payload(),
            "scena": self.scena.canonical_payload(),
            "registry": self.registry.canonical_payload(),
            "bindings": self.bindings.canonical_payload(),
            "federation": self.federation.canonical_payload(),
            "capabilities": self.capabilities.canonical_payload(),
            "posture": self.posture.canonical_payload(),
        }

    def canonical_hash(self) -> str:
        return canonical_hash(self.canonical_payload())

    def to_evaluator_metadata(self) -> EvaluatorMetadata:
        security_posture_payload = self.posture.security.canonical_payload()
        return EvaluatorMetadata(
            metadata_extensions={
                "runtime_metadata": self.canonical_payload(),
                "runtime_posture_model": self.posture.canonical_payload(),
                "authoritative_security_posture": security_posture_payload,
                "execution_posture": self.execution.runtime_posture,
                "execution_trust_level": self.execution.runtime_trust_level,
                "workspace_id": self.execution.workspace_id,
                "federated_node_id": self.execution.runtime_node,
            },
            capability_contracts={
                "required_capabilities": list(self.capabilities.required_capabilities),
                "provided_capabilities": list(self.capabilities.provided_capabilities),
                "capability_versions": dict(self.capabilities.capability_versions),
                "capability_compatibility_matrix": dict(self.capabilities.capability_compatibility_matrix),
            },
            lifecycle_metadata={
                "execution_timestamp": self.execution.timestamp_recorded,
                "scena_lifecycle_state": self.scena.scena_lifecycle_state,
            },
            provenance_metadata={
                "scena_hash": self.scena.scena_hash,
                "registry_hash": self.registry.registry_hash,
                "scena_provenance": list(self.scena.scena_provenance),
                "registry_provenance": list(self.registry.registry_provenance),
                "binding_provenance": list(self.bindings.binding_provenance),
                "federated_provenance": list(self.federation.federated_provenance),
            },
            posture_metadata={
                "posture": self.execution.runtime_posture,
                "trust_level": self.execution.runtime_trust_level,
                "security_level": self.execution.runtime_security_level,
                "security_posture_level": self.posture.security.security_level,
                "security_posture_hash": self.posture.security.canonical_hash(),
                "governance_mode": self.posture.governance.governance_mode,
                "compatibility_mode": self.posture.compatibility.compatibility_mode,
                "posture_hash": self.posture.canonical_hash(),
            },
            workspace_metadata={
                "workspace_id": self.execution.workspace_id,
                "runtime_mode": self.execution.runtime_mode,
                "runtime_node": self.execution.runtime_node,
                "runtime_version": self.execution.runtime_version,
            },
        )


@dataclass(frozen=True, slots=True)
class FederatedContext:
    federated: bool
    node_id: str | None
    trust_level: str
    routing_policy: str | None

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "federated": self.federated,
            "node_id": self.node_id,
            "trust_level": self.trust_level,
            "routing_policy": self.routing_policy,
        }


@dataclass(frozen=True, slots=True)
class RuntimeContext:
    workspace_id: str
    posture: str
    trust_level: str
    federated_context: FederatedContext | None
    scena_hash: str
    registry_hash: str
    envelope_hash: str | None
    posture_hash: str | None = None
    security_posture_hash: str | None = None
    provenance: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "provenance", tuple(self.provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "workspace_id": self.workspace_id,
            "posture": self.posture,
            "trust_level": self.trust_level,
            "federated_context": (
                self.federated_context.canonical_payload()
                if self.federated_context is not None
                else None
            ),
            "scena_hash": self.scena_hash,
            "registry_hash": self.registry_hash,
            "envelope_hash": self.envelope_hash,
            "posture_hash": self.posture_hash,
            "security_posture_hash": self.security_posture_hash,
            "provenance": list(self.provenance),
        }

    def canonical_hash(self) -> str:
        return canonical_hash(self.canonical_payload())

    def to_evaluator_context(
        self,
        *,
        timestamp: datetime | None,
        security_level: str,
    ) -> EvaluatorContext:
        federated_payload = {}
        if self.federated_context is not None:
            federated_payload = {
                "federated": self.federated_context.federated,
                "node_id": self.federated_context.node_id,
                "trust_level": self.federated_context.trust_level,
                "routing_policy": self.federated_context.routing_policy,
            }

        return EvaluatorContext(
            workspace_id=self.workspace_id,
            posture=self.posture,
            security_level=security_level,
            federated_context=federated_payload,
            timestamp=timestamp,
            registry_canonical_hash=self.registry_hash,
            scena_canonical_hash=self.scena_hash,
        )


class RuntimeMetadataBuilder:
    """Build canonical X.8.3.2 RuntimeMetadata from execution context."""

    @staticmethod
    def build(
        execution_context: ExecutionContext,
        *,
        scena_canonical_hash: str | None = None,
        registry_canonical_hash: str | None = None,
        scena_id: str | None = None,
        scena_config: Mapping[str, Any] | None = None,
        scena_parameters: Mapping[str, Any] | None = None,
        scena_provenance: Any = None,
        scena_lifecycle_state: str | None = None,
        registry_version: str | None = None,
        registry_provenance: Any = None,
        provider_metadata: Mapping[str, Any] | None = None,
        persona_metadata: Mapping[str, Any] | None = None,
        pipe_metadata: Mapping[str, Any] | None = None,
        binding_provenance: Any = None,
        federated: bool | None = None,
        federated_node: str | None = None,
        federated_trust: str | None = None,
        federated_provenance: Any = None,
        routing_policy: str | None = None,
        required_capabilities: list[str] | tuple[str, ...] | None = None,
        provided_capabilities: list[str] | tuple[str, ...] | None = None,
        capability_versions: Mapping[str, str] | None = None,
        capability_compatibility_matrix: Mapping[str, Any] | None = None,
    ) -> RuntimeMetadata:
        try:
            metadata = dict(execution_context.metadata)

            workspace_id = str(
                metadata.get("workspace_id")
                or getattr(execution_context.scena_context, "workspace_id", "")
                or "default-workspace"
            )
            posture = str(metadata.get("posture") or "default")
            trust_level = str(metadata.get("trust_level") or "authorized")
            security_level = str(metadata.get("security_level") or trust_level)
            timestamp_recorded = str(metadata.get("timestamp_recorded") or execution_context.timestamp.isoformat())

            resolved_scena_hash = str(scena_canonical_hash or metadata.get("scena_hash") or "")
            if not resolved_scena_hash:
                resolved_scena_hash = canonical_hash({"request_id": execution_context.request_id})

            resolved_registry_hash = str(registry_canonical_hash or metadata.get("registry_hash") or "")
            if not resolved_registry_hash:
                resolved_registry_hash = canonical_hash({"workspace_id": workspace_id, "posture": posture})

            node = str(
                federated_node
                or metadata.get("federated_node_id")
                or metadata.get("runtime_node")
                or ""
            ).strip() or None
            is_federated = bool(federated if federated is not None else node is not None)
            mode: RuntimeMode = "federated" if is_federated else "local"

            lifecycle_state = str(
                scena_lifecycle_state or metadata.get("scena_lifecycle_state") or "ACTIVE"
            ).upper()
            if lifecycle_state != "ACTIVE":
                raise RuntimeEvaluatorMetadataConstructionError(
                    "Scena lifecycle must be ACTIVE for execution"
                )

            execution_id = str(
                uuid5(
                    NAMESPACE_URL,
                    f"{resolved_scena_hash}|{timestamp_recorded}",
                )
            )

            execution = ExecutionMetadata(
                execution_id=execution_id,
                timestamp_recorded=timestamp_recorded,
                workspace_id=workspace_id,
                runtime_posture=posture,
                runtime_trust_level=trust_level,
                runtime_security_level=security_level,
                runtime_mode=mode,
                runtime_node=node,
                runtime_version=str(metadata.get("runtime_version") or "1.0.0"),
            )
            scena = ScenaRuntimeMetadata(
                scena_id=str(scena_id or metadata.get("scena_id") or execution_context.request_id),
                scena_hash=resolved_scena_hash,
                scena_config=dict(scena_config or metadata.get("scena_config") or {}),
                scena_parameters=dict(scena_parameters or metadata.get("scena_parameters") or {}),
                scena_provenance=_normalize_chain(scena_provenance or metadata.get("scena_provenance")),
                scena_lifecycle_state=lifecycle_state,
            )
            registry = RegistryRuntimeMetadata(
                registry_hash=resolved_registry_hash,
                registry_version=str(registry_version or metadata.get("registry_version") or "1.0.0"),
                registry_provenance=_normalize_chain(
                    registry_provenance or metadata.get("registry_provenance")
                ),
            )
            bindings = BindingRuntimeMetadata(
                provider_metadata=dict(provider_metadata or metadata.get("provider_metadata") or {}),
                persona_metadata=dict(persona_metadata or metadata.get("persona_metadata") or {}),
                pipe_metadata=dict(pipe_metadata or metadata.get("pipe_metadata") or {}),
                binding_provenance=_normalize_chain(
                    binding_provenance or metadata.get("binding_provenance")
                ),
            )
            federation = FederationRuntimeMetadata(
                federated=is_federated,
                federated_node=node,
                federated_trust=str(federated_trust or metadata.get("federated_trust") or trust_level),
                federated_provenance=_normalize_chain(
                    federated_provenance or metadata.get("federated_provenance")
                ),
                routing_policy=(
                    routing_policy
                    or metadata.get("federated_routing_policy")
                    or metadata.get("routing_policy")
                ),
            )
            capabilities = CapabilityRuntimeMetadata(
                required_capabilities=tuple(required_capabilities or metadata.get("required_capabilities") or ()),
                provided_capabilities=tuple(provided_capabilities or metadata.get("provided_capabilities") or ()),
                capability_versions=dict(capability_versions or metadata.get("capability_versions") or {}),
                capability_compatibility_matrix=dict(
                    capability_compatibility_matrix
                    or metadata.get("capability_compatibility_matrix")
                    or {}
                ),
            )
            posture_model = RuntimePostureBuilder.build(
                metadata=metadata,
                provider_metadata=bindings.provider_metadata,
                persona_metadata=bindings.persona_metadata,
                pipe_metadata=bindings.pipe_metadata,
                required_capabilities=capabilities.required_capabilities,
                provided_capabilities=capabilities.provided_capabilities,
                capability_versions=capabilities.capability_versions,
            )

            return RuntimeMetadata(
                execution=execution,
                scena=scena,
                registry=registry,
                bindings=bindings,
                federation=federation,
                capabilities=capabilities,
                posture=posture_model,
            )
        except RuntimeEvaluatorMetadataConstructionError:
            raise
        except RuntimePostureConstructionError:
            raise
        except Exception as exc:
            raise RuntimeEvaluatorMetadataConstructionError(
                f"Failed to construct runtime metadata: {exc}"
            ) from exc


class RuntimeContextBuilder:
    """Build canonical X.8.3.2 RuntimeContext."""

    @staticmethod
    def build(
        runtime_metadata: RuntimeMetadata,
        *,
        envelope_hash: str | None = None,
    ) -> RuntimeContext:
        provenance = tuple(
            sorted(
                set(
                    runtime_metadata.scena.scena_provenance
                    + runtime_metadata.registry.registry_provenance
                    + runtime_metadata.bindings.binding_provenance
                    + runtime_metadata.federation.federated_provenance
                )
            )
        )
        federated_context = None
        if runtime_metadata.federation.federated:
            federated_context = FederatedContext(
                federated=True,
                node_id=runtime_metadata.federation.federated_node,
                trust_level=runtime_metadata.federation.federated_trust,
                routing_policy=runtime_metadata.federation.routing_policy,
            )

        return RuntimeContext(
            workspace_id=runtime_metadata.execution.workspace_id,
            posture=runtime_metadata.execution.runtime_posture,
            trust_level=runtime_metadata.execution.runtime_trust_level,
            federated_context=federated_context,
            scena_hash=runtime_metadata.scena.scena_hash,
            registry_hash=runtime_metadata.registry.registry_hash,
            envelope_hash=envelope_hash,
            posture_hash=runtime_metadata.posture.canonical_hash(),
            security_posture_hash=runtime_metadata.posture.security.canonical_hash(),
            provenance=provenance,
        )


def _normalize_security_level(value: str) -> SecurityLevel:
    normalized = str(value or "").strip().lower()
    if normalized in {"trusted", "authorized", "high_trust", "hardened", "production"}:
        return "trusted"
    if normalized in {"guest", "permissive", "open"}:
        return "guest"
    return "untrusted"


def _trust_scale_from_value(value: Any) -> TrustScale:
    normalized = str(value or "").strip().lower()
    if normalized in {"trusted", "authorized", "high_trust", "partner", "external", "2"}:
        return 2
    if normalized in {"guest", "permissive", "open", "1"}:
        return 1
    return 0


def _resolve_loader_trust_scale(metadata: Mapping[str, Any]) -> TrustScale:
    explicit = metadata.get("loader_trust")
    if explicit is not None:
        return _trust_scale_from_value(explicit)

    binding_sources = []
    for key in ("provider_metadata", "persona_metadata", "pipe_metadata"):
        value = metadata.get(key)
        if isinstance(value, Mapping):
            binding_sources.append(value)
    trust_scales: list[int] = []
    for mapping in binding_sources:
        for payload in mapping.values():
            if isinstance(payload, Mapping):
                trust_scales.append(
                    int(
                        _trust_scale_from_value(
                            payload.get("loader_trust_level")
                            or payload.get("trust_level")
                            or "trusted"
                        )
                    )
                )
    if not trust_scales:
        return 2
    return 2 if min(trust_scales) >= 2 else 1 if min(trust_scales) == 1 else 0


def _resolve_category_trust_scale(category_metadata: Mapping[str, Any]) -> TrustScale:
    if not category_metadata:
        return 2
    scales: list[int] = []
    for payload in category_metadata.values():
        if not isinstance(payload, Mapping):
            scales.append(2)
            continue
        scales.append(
            int(
                _trust_scale_from_value(
                    payload.get("loader_trust_level")
                    or payload.get("trust_level")
                    or payload.get("loader_trust_classification")
                    or "untrusted"
                )
            )
        )
    minimum = min(scales) if scales else 0
    return 2 if minimum >= 2 else 1 if minimum == 1 else 0


# Backward-compatible aliases from X.8.3.1 implementation shape.
RuntimeEvaluatorMetadata = RuntimeMetadata
RuntimeEvaluatorMetadataBuilder = RuntimeMetadataBuilder
RuntimeEvaluatorContextBuilder = RuntimeContextBuilder


@dataclass(frozen=True, slots=True)
class RuntimeEvaluatorInvocationResult:
    """Result of runtime evaluator invocation during execution."""

    allowed: bool
    blocked: bool
    diagnostics: tuple[RuntimeDiagnostic, ...] = ()
    pipeline_trace: EvaluatorPipelineTrace | None = None
    runtime_metadata: RuntimeMetadata | None = None
    runtime_context: RuntimeContext | None = None
    determinism_evidence: RuntimeDeterminismEvidence | None = None
    precedence_arbitration: PrecedenceArbitrationResult | None = None
    behavioural_matrix_binding: Mapping[str, Any] | None = None
    behavioural_matrix_result: Mapping[str, Any] | None = None
    behavioural_trace: Mapping[str, Any] | None = None
    # X.8.17 canonical runtime handoff payload (construction only, no enforcement).
    canonical_runtime_steps: tuple[RuntimeStep, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "diagnostics", tuple(self.diagnostics))
        object.__setattr__(
            self,
            "behavioural_matrix_binding",
            MappingProxyType(dict(self.behavioural_matrix_binding or {}))
            if self.behavioural_matrix_binding is not None
            else None,
        )
        object.__setattr__(
            self,
            "behavioural_matrix_result",
            MappingProxyType(dict(self.behavioural_matrix_result or {}))
            if self.behavioural_matrix_result is not None
            else None,
        )
        object.__setattr__(
            self,
            "behavioural_trace",
            MappingProxyType(dict(self.behavioural_trace or {}))
            if self.behavioural_trace is not None
            else None,
        )
        object.__setattr__(self, "canonical_runtime_steps", tuple(self.canonical_runtime_steps))


class RuntimeEvaluatorInvocation:
    """Run evaluators during scena execution using X.8.3.2 runtime models."""

    @staticmethod
    def invoke_pre_execution(
        execution_context: ExecutionContext,
        scena_canonical_hash: str | None = None,
        registry_canonical_hash: str | None = None,
        cache_store: Any | None = None,
        envelope_canonical_hash: str | None = None,
    ) -> RuntimeEvaluatorInvocationResult:
        return RuntimeEvaluatorInvocation._run_evaluators(
            execution_context=execution_context,
            scena_canonical_hash=scena_canonical_hash,
            registry_canonical_hash=registry_canonical_hash,
            envelope_canonical_hash=envelope_canonical_hash,
            phase="pre-execution",
            cache_store=cache_store,
        )

    @staticmethod
    def invoke_envelope_construction(
        execution_context: ExecutionContext,
        scena_canonical_hash: str | None = None,
        registry_canonical_hash: str | None = None,
        provider_metadata: Mapping[str, Any] | None = None,
        persona_metadata: Mapping[str, Any] | None = None,
        pipe_metadata: Mapping[str, Any] | None = None,
        cache_store: Any | None = None,
        envelope_canonical_hash: str | None = None,
    ) -> RuntimeEvaluatorInvocationResult:
        return RuntimeEvaluatorInvocation._run_evaluators(
            execution_context=execution_context,
            scena_canonical_hash=scena_canonical_hash,
            registry_canonical_hash=registry_canonical_hash,
            envelope_canonical_hash=envelope_canonical_hash,
            provider_metadata=provider_metadata,
            persona_metadata=persona_metadata,
            pipe_metadata=pipe_metadata,
            phase="envelope-construction",
            cache_store=cache_store,
        )

    @staticmethod
    def invoke_execution(
        execution_context: ExecutionContext,
        scena_canonical_hash: str | None = None,
        registry_canonical_hash: str | None = None,
        cache_store: Any | None = None,
        envelope_canonical_hash: str | None = None,
    ) -> RuntimeEvaluatorInvocationResult:
        return RuntimeEvaluatorInvocation._run_evaluators(
            execution_context=execution_context,
            scena_canonical_hash=scena_canonical_hash,
            registry_canonical_hash=registry_canonical_hash,
            envelope_canonical_hash=envelope_canonical_hash,
            phase="execution",
            cache_store=cache_store,
        )

    @staticmethod
    def invoke_post_execution(
        execution_context: ExecutionContext,
        scena_canonical_hash: str | None = None,
        registry_canonical_hash: str | None = None,
        envelope_canonical_hash: str | None = None,
        cache_store: Any | None = None,
    ) -> RuntimeEvaluatorInvocationResult:
        return RuntimeEvaluatorInvocation._run_evaluators(
            execution_context=execution_context,
            scena_canonical_hash=scena_canonical_hash,
            registry_canonical_hash=registry_canonical_hash,
            envelope_canonical_hash=envelope_canonical_hash,
            phase="post-execution",
            cache_store=cache_store,
        )

    @staticmethod
    def _resolve_invocation_context(phase: str) -> EvaluatorInvocationContext:
        # X.8.3.1 requires canonical order for runtime execution surfaces.
        if phase == "post-execution":
            return EvaluatorInvocationContext.SCENA_REPLAY_SEALING
        return EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE

    @staticmethod
    def _resolve_evaluators(
        execution_context: ExecutionContext,
        invocation_context: EvaluatorInvocationContext,
    ) -> tuple[BaseEvaluator, ...]:
        registry_hub = getattr(execution_context, "registry_hub", None)
        if registry_hub is None:
            registry_hub = getattr(execution_context, "registry", None)

        canonical = getattr(registry_hub, "_canonical_evaluators", None)
        if callable(canonical):
            evaluators = tuple(canonical(invocation_context))
            if evaluators:
                return evaluators

        raise RuntimeEvaluatorInvocationError(
            "Runtime evaluator invocation requires canonical evaluators from registry_hub"
        )

    @staticmethod
    def _run_evaluators(
        execution_context: ExecutionContext,
        scena_canonical_hash: str | None = None,
        registry_canonical_hash: str | None = None,
        envelope_canonical_hash: str | None = None,
        provider_metadata: Mapping[str, Any] | None = None,
        persona_metadata: Mapping[str, Any] | None = None,
        pipe_metadata: Mapping[str, Any] | None = None,
        phase: str = "execution",
        cache_store: Any | None = None,
    ) -> RuntimeEvaluatorInvocationResult:
        try:
            runtime_cache = _resolve_runtime_cache_store(
                execution_context=execution_context,
                cache_store=cache_store,
            )
            runtime_metadata = RuntimeMetadataBuilder.build(
                execution_context=execution_context,
                scena_canonical_hash=scena_canonical_hash,
                registry_canonical_hash=registry_canonical_hash,
                provider_metadata=provider_metadata,
                persona_metadata=persona_metadata,
                pipe_metadata=pipe_metadata,
            )
            runtime_context = RuntimeContextBuilder.build(
                runtime_metadata,
                envelope_hash=envelope_canonical_hash,
            )
            invocation_context = RuntimeEvaluatorInvocation._resolve_invocation_context(phase)
            evaluators = RuntimeEvaluatorInvocation._resolve_evaluators(
                execution_context,
                invocation_context,
            )
            # X.8.17 evaluator -> runtime canonicalization path.
            canonicalization_payload = _build_runtime_canonicalization_payload(
                execution_context=execution_context,
                runtime_metadata=runtime_metadata,
                phase=phase,
            )
            canonical_runtime_steps = canonicalize_evaluator_output_to_runtime_steps(
                canonicalization_payload
            )

            subject: Any = envelope_canonical_hash or scena_canonical_hash or {
                "request_id": execution_context.request_id,
                "workspace_id": runtime_metadata.execution.workspace_id,
            }

            _enforce_runtime_determinism_inputs(
                runtime_metadata=runtime_metadata,
                runtime_context=runtime_context,
                subject=subject,
                evaluators=evaluators,
                invocation_context=invocation_context,
            )
            input_fingerprint = _runtime_determinism_fingerprint(
                invocation_context=invocation_context,
                subject=subject,
                runtime_metadata=runtime_metadata,
                runtime_context=runtime_context,
                evaluators=evaluators,
            )

            result, trace = run_evaluator_pipeline(
                invocation_context=invocation_context,
                evaluators=evaluators,
                subject=subject,
                metadata=runtime_metadata.to_evaluator_metadata(),
                context=runtime_context.to_evaluator_context(
                    timestamp=execution_context.timestamp,
                    security_level=runtime_metadata.execution.runtime_security_level,
                ),
                cache_store=cache_store,
            )

            _record_runtime_evaluator_cache_entries(
                runtime_cache=runtime_cache,
                runtime_metadata=runtime_metadata,
                runtime_context=runtime_context,
                result=result,
                trace=trace,
            )

            runtime_diagnostics = project_runtime_diagnostics(
                diagnostics=result.diagnostics,
                runtime_metadata=runtime_metadata,
            )

            precedence_arbitration = _run_precedence_arbitration(
                trace=trace,
                result=result,
                runtime_metadata=runtime_metadata,
                runtime_context=runtime_context,
                execution_context=execution_context,
            )
            behavioural_matrix_binding = _bind_behavioural_matrix_input(precedence_arbitration)
            behavioural_matrix_result = run_behavioural_matrix(
                runtime_metadata=runtime_metadata.canonical_payload(),
                runtime_context=runtime_context.canonical_payload(),
                behavioural_matrix_binding=behavioural_matrix_binding,
                replay_payload={
                    "phase": phase,
                    "invocation_context": invocation_context.value,
                    "envelope_hash": runtime_context.envelope_hash,
                }
                if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING
                else None,
            )
            behavioural_trace = emit_behavioural_trace(
                phase=phase,
                behavioural_matrix_result=behavioural_matrix_result,
                runtime_metadata=runtime_metadata.canonical_payload(),
                runtime_context=runtime_context.canonical_payload(),
            )

            output_fingerprint = canonical_hash(
                {
                    "allowed": result.allowed,
                    "diagnostics": [d.canonical_payload() for d in runtime_diagnostics],
                    "transformed_subject": _canonicalize(result.transformed_subject),
                    "trace": {
                        "invocation_context": trace.invocation_context.value,
                        "executed_evaluators": list(trace.executed_evaluators),
                        "cross_interaction_validated": trace.cross_interaction_validated,
                        "subject_fingerprint": trace.subject_fingerprint,
                        "metadata_fingerprint": trace.metadata_fingerprint,
                        "context_fingerprint": trace.context_fingerprint,
                    },
                    "precedence": {
                        "terminal_state": precedence_arbitration.terminal_state.value,
                        "behavioural_mode": precedence_arbitration.behavioural_matrix_input.mode,
                    },
                    "behavioural_matrix": {
                        "determinism_hash": behavioural_matrix_result.get("behavioral_determinism_hash"),
                        "equivalence_class": behavioural_matrix_result.get("equivalence_class"),
                        "trace_id": behavioural_trace.get("trace_id"),
                    },
                }
            )
            if not output_fingerprint:
                raise RuntimeDeterminismError("Runtime determinism output fingerprint missing")
            evidence = RuntimeDeterminismEvidence(
                phase=phase,
                invocation_context=invocation_context.value,
                input_fingerprint=input_fingerprint,
                output_fingerprint=output_fingerprint,
            )

            return RuntimeEvaluatorInvocationResult(
                allowed=result.allowed,
                blocked=result.blocked,
                diagnostics=runtime_diagnostics,
                pipeline_trace=trace,
                runtime_metadata=runtime_metadata,
                runtime_context=runtime_context,
                determinism_evidence=evidence,
                precedence_arbitration=precedence_arbitration,
                behavioural_matrix_binding=behavioural_matrix_binding,
                behavioural_matrix_result=behavioural_matrix_result,
                behavioural_trace=behavioural_trace,
                canonical_runtime_steps=canonical_runtime_steps,
            )
        except RuntimeDeterminismError:
            raise
        except RuntimeEvaluatorInvocationError:
            raise
        except Exception as exc:
            raise RuntimeEvaluatorInvocationError(
                f"Runtime evaluator invocation failed during {phase} phase: {exc}"
            ) from exc


def _build_runtime_canonicalization_payload(
    *,
    execution_context: ExecutionContext,
    runtime_metadata: RuntimeMetadata,
    phase: str,
) -> dict[str, Any]:
    metadata = dict(getattr(execution_context, "metadata", {}) or {})
    legacy_metadata_fields = list(find_legacy_governance_fields(metadata))
    if "governanceProfileEnvelope" in metadata:
        legacy_metadata_fields.append("governanceProfileEnvelope")
    if legacy_metadata_fields:
        raise GovernanceValidationError(
            "Legacy governance metadata fields are not allowed in execution_context.metadata: "
            f"{', '.join(sorted(set(legacy_metadata_fields)))}"
        )

    governance_profile_id_raw = (
        metadata.get("governance_profile_id")
        or metadata.get("governance_profile")
        or metadata.get("profile_id")
        or runtime_metadata.execution.runtime_posture
    )
    if not isinstance(governance_profile_id_raw, str) or not governance_profile_id_raw.strip():
        raise RuntimeEvaluatorInvocationError(
            "Missing governance_profile_id in execution_context.metadata"
        )
    governance_profile_id = governance_profile_id_raw.strip()

    if "governance_metadata" in metadata:
        raise RuntimeEvaluatorInvocationError(
            "Deprecated governance_metadata field detected in execution_context.metadata"
        )
    governance_metadata = metadata.get("governanceMetadata")
    namespace = str(metadata.get("namespace") or "scena").strip()
    if not namespace:
        raise RuntimeEvaluatorInvocationError("Missing runtime namespace for governance projection")
    defaults = runtime_governance_defaults_from_mapping(metadata)
    explicit_schema_version = None
    if isinstance(governance_metadata, Mapping):
        legacy_fields = find_legacy_governance_fields(governance_metadata)
        if "governanceProfileEnvelope" in governance_metadata:
            legacy_fields = tuple(sorted({*legacy_fields, "governanceProfileEnvelope"}))
        if legacy_fields:
            raise GovernanceValidationError(
                "Legacy governance metadata fields are not allowed in execution_context.metadata: "
                f"{', '.join(legacy_fields)}"
            )
        try:
            # G3-C2 compatibility surface cleanup: explicit runtime governance
            # metadata must already be canonical and is not auto-upgraded.
            canonical_governance = ensure_canonical_governance_metadata(
                governance_metadata,
                context="runtime_evaluator_invocation.execution_context",
            )
        except ValueError as exc:
            raise GovernanceValidationError(str(exc)) from exc
        explicit_schema_version = str(canonical_governance.get("governance_schema_version") or "").strip() or None
        if not explicit_schema_version:
            raise GovernanceValidationError(
                "governanceMetadata.governance_schema_version is required for governed runtime flows"
            )
        try:
            parse_governance_schema_version(explicit_schema_version)
            assert_governance_schema_compatible(
                runtime_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
                artifact_version=explicit_schema_version,
            )
        except ValueError as exc:
            raise GovernanceValidationError(
                f"Invalid or incompatible governance_schema_version: {explicit_schema_version}"
            ) from exc
        posture = resolve_runtime_governance_posture(
            explicit_governance_schema_version=explicit_schema_version,
            explicit_governance_metadata=canonical_governance,
            defaults=defaults,
            governance_profile_id=governance_profile_id,
            namespace=namespace,
            policy_set=governance_profile_id,
        )
    else:
        metadata_schema_version = metadata.get("governance_schema_version")
        if isinstance(metadata_schema_version, str) and metadata_schema_version.strip():
            # P0-Trust trust-binding remediation: top-level schema mirrors are
            # deprecated and must not be accepted as governed runtime posture.
            raise GovernanceValidationError(
                "Top-level governance_schema_version is not allowed; use governanceMetadata.governance_schema_version"
            )
        # G3-T2 governance schema version convergence: runtime invocation must
        # not infer governed schema posture from profile id or other legacy
        # signals when explicit/default schema metadata is absent.
        posture = resolve_runtime_governance_posture(
            explicit_governance_schema_version=explicit_schema_version,
            explicit_governance_metadata=None,
            defaults=defaults,
            governance_profile_id=governance_profile_id,
            namespace=namespace,
            policy_set=governance_profile_id,
        )
    stage_governance: dict[str, str] | None
    if posture.governance_schema_version:
        resolved_metadata = dict(posture.governanceMetadata)
        stage_governance = {
            "governanceId": _require_non_empty_string(resolved_metadata, "governanceId"),
            "governance_schema_version": _require_non_empty_string(
                resolved_metadata,
                "governance_schema_version",
            ),
            "namespace": _require_non_empty_string(resolved_metadata, "namespace"),
            "policySet": _require_non_empty_string(resolved_metadata, "policySet"),
        }
    else:
        # G3-R1 runtime context compatibility: ungoverned flows are valid when
        # neither explicit metadata nor defaults provide a governance schema.
        stage_governance = None
    if stage_governance is not None and stage_governance["governanceId"] != governance_profile_id:
        raise RuntimeEvaluatorInvocationError(
            "governanceMetadata.governanceId must match governance_profile_id"
        )

    provider_name = _first_binding_name(runtime_metadata.bindings.provider_metadata)
    pipe_name = _first_binding_name(runtime_metadata.bindings.pipe_metadata)

    provider_payload = None
    if provider_name is not None and stage_governance is not None:
        provider_payload = _normalize_binding_payload(
            bindings=runtime_metadata.bindings.provider_metadata,
            binding_name=provider_name,
            stage_governance=stage_governance,
            safety_level=runtime_metadata.execution.runtime_security_level,
        )
    pipe_payload = None
    if pipe_name is not None and stage_governance is not None:
        pipe_payload = _normalize_binding_payload(
            bindings=runtime_metadata.bindings.pipe_metadata,
            binding_name=pipe_name,
            stage_governance=stage_governance,
            safety_level=runtime_metadata.execution.runtime_security_level,
        )

    # G-C1 runtime_steps contract remediation:
    # project explicit canonical runtime step identity and stage linkage.
    runtime_step_payload: dict[str, Any] = {
        "step_id": f"{phase}:{execution_context.request_id}",
        "id": f"{phase}:{execution_context.request_id}",
        "stage_id": f"{phase}:runtime_evaluator",
        "namespace": namespace,
        "governance_profile_id": governance_profile_id,
        "personaId": execution_context.persona_id,
        "clusterId": execution_context.cluster_id,
    }
    if stage_governance is not None:
        runtime_step_payload["governanceMetadata"] = dict(stage_governance)
    if provider_name is not None and provider_payload is not None:
        runtime_step_payload["providerName"] = provider_name
    if pipe_name is not None and pipe_payload is not None:
        runtime_step_payload["pipeName"] = pipe_name
    runtime_steps = [runtime_step_payload]

    runtime_payload = runtime_metadata.canonical_payload()
    if stage_governance is not None:
        runtime_payload["governanceMetadata"] = dict(stage_governance)
    elif "governanceMetadata" in runtime_payload:
        runtime_payload.pop("governanceMetadata", None)
    bindings_payload = runtime_payload.get("bindings")
    if not isinstance(bindings_payload, dict):
        bindings_payload = {}
    if provider_name is not None and provider_payload is not None:
        bindings_payload["provider_metadata"] = {provider_name: provider_payload}
    if pipe_name is not None and pipe_payload is not None:
        bindings_payload["pipe_metadata"] = {pipe_name: pipe_payload}
    runtime_payload["bindings"] = bindings_payload
    return {
        "governance_profile_id": governance_profile_id,
        "runtime_metadata": runtime_payload,
        "runtime_steps": runtime_steps,
    }


def _first_binding_name(bindings: Mapping[str, Any]) -> str | None:
    keys = sorted(str(key).strip() for key in bindings.keys() if str(key).strip())
    if not keys:
        return None
    return keys[0]


def _normalize_binding_payload(
    *,
    bindings: Mapping[str, Any],
    binding_name: str,
    stage_governance: Mapping[str, str] | None,
    safety_level: str,
) -> dict[str, Any]:
    raw = bindings.get(binding_name)
    source = raw if isinstance(raw, Mapping) else {}

    safety = str(source.get("safetyLevel") or "").strip().lower()
    if safety not in {"safe", "restricted", "forbidden"}:
        safety = "restricted" if safety_level.lower() != "trusted" else "safe"

    payload = {
        "namespace": str(source.get("namespace") or (stage_governance or {}).get("namespace") or "runtime"),
        "governanceId": str(
            source.get("governanceId")
            or (stage_governance or {}).get("governanceId")
            or "ungoverned"
        ),
        "capabilityTags": list(source.get("capabilityTags") or []),
        "safetyLevel": safety,
        "personaCompatibility": list(source.get("personaCompatibility") or []),
        "clusterCompatibility": source.get("clusterCompatibility"),
        "policySet": list(
            source.get("policySet")
            or ([stage_governance["policySet"]] if stage_governance is not None else [])
        ),
    }
    return payload


def _require_non_empty_string(source: Mapping[str, Any], key: str) -> str:
    value = source.get(key)
    if isinstance(value, str):
        candidate = value.strip()
        if candidate:
            return candidate
    raise RuntimeEvaluatorInvocationError(f"Missing or invalid governanceMetadata.{key}")


def _enforce_runtime_determinism_inputs(
    *,
    runtime_metadata: RuntimeMetadata,
    runtime_context: RuntimeContext,
    subject: Any,
    evaluators: tuple[BaseEvaluator, ...],
    invocation_context: EvaluatorInvocationContext,
) -> None:
    if runtime_metadata.scena.scena_lifecycle_state != "ACTIVE":
        raise RuntimeDeterminismError("Determinism violation: scena lifecycle must be ACTIVE")

    if runtime_metadata.execution.runtime_mode == "federated":
        node_id = runtime_metadata.federation.federated_node
        if not node_id:
            raise RuntimeDeterminismError(
                "Determinism violation: federated runtime mode requires federated node"
            )

    if runtime_metadata.execution.timestamp_recorded.strip() == "":
        raise RuntimeDeterminismError(
            "Determinism violation: timestamp_recorded must be present"
        )

    if not runtime_context.scena_hash or not runtime_context.registry_hash:
        raise RuntimeDeterminismError(
            "Determinism violation: scena_hash and registry_hash are required"
        )

    if any(getattr(e, "evaluator_name", "") == "" for e in evaluators):
        raise RuntimeDeterminismError(
            "Determinism violation: unnamed evaluator in pipeline"
        )

    if invocation_context.value == "scena_replay_sealing" and runtime_context.envelope_hash is None:
        raise RuntimeDeterminismError(
            "Determinism violation: replay sealing requires envelope_hash"
        )

    # Guard against obvious nondeterministic payload markers entering runtime.
    payload = _canonicalize(
        {
            "subject": subject,
            "metadata": runtime_metadata.canonical_payload(),
            "context": runtime_context.canonical_payload(),
        }
    )
    serialized = str(payload).lower()
    for token in ("random", "randint", "uuid4", "os.environ"):
        if token in serialized:
            raise RuntimeDeterminismError(
                f"Determinism violation: nondeterministic token detected ({token})"
            )


def _runtime_determinism_fingerprint(
    *,
    invocation_context: EvaluatorInvocationContext,
    subject: Any,
    runtime_metadata: RuntimeMetadata,
    runtime_context: RuntimeContext,
    evaluators: tuple[BaseEvaluator, ...],
) -> str:
    payload = {
        "invocation_context": invocation_context.value,
        "subject": _canonicalize(subject),
        "runtime_metadata": runtime_metadata.canonical_payload(),
        "runtime_context": runtime_context.canonical_payload(),
        "evaluators": [getattr(e, "evaluator_name", "") for e in evaluators],
    }
    return canonical_hash(payload)


def _resolve_runtime_cache_store(
    *,
    execution_context: ExecutionContext,
    cache_store: Any | None,
) -> RuntimeExecutionCacheStore | None:
    if isinstance(cache_store, RuntimeExecutionCacheStore):
        return cache_store

    registry_hub = getattr(execution_context, "registry_hub", None)
    if registry_hub is None:
        registry_hub = getattr(execution_context, "registry", None)
    runtime_cache = getattr(registry_hub, "_runtime_cache", None)
    if isinstance(runtime_cache, RuntimeExecutionCacheStore):
        return runtime_cache
    return None


def _record_runtime_evaluator_cache_entries(
    *,
    runtime_cache: RuntimeExecutionCacheStore | None,
    runtime_metadata: RuntimeMetadata,
    runtime_context: RuntimeContext,
    result: EvaluatorResult,
    trace: EvaluatorPipelineTrace,
) -> None:
    if runtime_cache is None:
        return

    capability_versions_hash = canonical_runtime_cache_fingerprint(
        dict(runtime_metadata.capabilities.capability_versions)
    )
    binding_metadata_hash = canonical_runtime_cache_fingerprint(
        runtime_metadata.bindings.canonical_payload()
    )
    scena_parameters_hash = canonical_runtime_cache_fingerprint(
        dict(runtime_metadata.scena.scena_parameters)
    )
    runtime_posture_hash = runtime_context.posture_hash or runtime_metadata.posture.canonical_hash()
    trust_level = runtime_metadata.execution.runtime_trust_level
    scope = build_runtime_cache_scope(
        scena_hash=runtime_context.scena_hash,
        registry_hash=runtime_context.registry_hash,
        envelope_hash=runtime_context.envelope_hash,
        metadata_hash=runtime_metadata.canonical_hash(),
        posture_hash=runtime_posture_hash,
        trust_level=trust_level,
        federated_node_id=runtime_metadata.federation.federated_node,
        federated_trust=runtime_metadata.federation.federated_trust,
        routing_policy=runtime_metadata.federation.routing_policy,
        lifecycle_state=runtime_metadata.scena.scena_lifecycle_state,
    )
    runtime_diagnostics = project_runtime_diagnostics(
        diagnostics=result.diagnostics,
        runtime_metadata=runtime_metadata,
    )
    diagnostics_payload = tuple(
        diagnostic.canonical_payload()
        for diagnostic in runtime_diagnostics
    )
    sealing_metadata = (
        _canonicalize(
            runtime_metadata.federation.canonical_payload()
            if trace.invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING
            else {}
        )
    )
    executed = tuple(trace.executed_evaluators)
    for evaluator_name in executed:
        key = build_runtime_evaluator_cache_key(
            evaluator_name=evaluator_name,
            scena_hash=runtime_context.scena_hash,
            registry_hash=runtime_context.registry_hash,
            envelope_hash=runtime_context.envelope_hash,
            runtime_posture_hash=runtime_posture_hash,
            runtime_trust_level=trust_level,
            federated_node_id=runtime_metadata.federation.federated_node,
            capability_version_matrix_hash=capability_versions_hash,
            binding_metadata_hash=binding_metadata_hash,
            scena_parameters_hash=scena_parameters_hash,
        )
        payload = {
            "evaluator_name": evaluator_name,
            "result_allowed": result.allowed,
            "result_transformed_subject": _canonicalize(result.transformed_subject),
            "diagnostics": diagnostics_payload,
            "trace_subject": trace.subject_fingerprint,
            "trace_metadata": trace.metadata_fingerprint,
            "trace_context": trace.context_fingerprint,
        }
        value = RuntimeEvaluatorCacheValue(
            evaluator_name=evaluator_name,
            evaluator_result_hash=canonical_hash(payload),
            allowed=result.allowed,
            diagnostics=diagnostics_payload,
            evaluator_provenance=tuple(
                sorted({
                    next((part for part in d.get("provenance", []) if str(part).startswith("scena:")), "")
                    for d in diagnostics_payload
                    if next((part for part in d.get("provenance", []) if str(part).startswith("scena:")), "")
                })
            ),
            transformed_subject=_canonicalize(result.transformed_subject),
            sealing_metadata=sealing_metadata,
        )
        existing = runtime_cache.get_evaluator_runtime(key)
        if existing is not None and existing != value:
            raise RuntimeDeterminismError(
                "Runtime caching determinism violation: evaluator cache value mismatch"
            )
        runtime_cache.set_evaluator_runtime(key, value, scope=scope)


def _run_precedence_arbitration(
    *,
    trace: EvaluatorPipelineTrace,
    result: EvaluatorResult,
    runtime_metadata: RuntimeMetadata,
    runtime_context: RuntimeContext,
    execution_context: ExecutionContext,
) -> PrecedenceArbitrationResult:
    signals = _build_precedence_signals(
        trace=trace,
        result=result,
        runtime_metadata=runtime_metadata,
        runtime_context=runtime_context,
    )
    engine = PrecedenceArbitrationEngine()
    return engine.arbitrate(
        signals=signals,
        metadata=runtime_metadata.to_evaluator_metadata(),
        context=runtime_context.to_evaluator_context(
            timestamp=execution_context.timestamp,
            security_level=runtime_metadata.execution.runtime_security_level,
        ),
    )


def _build_precedence_signals(
    *,
    trace: EvaluatorPipelineTrace,
    result: EvaluatorResult,
    runtime_metadata: RuntimeMetadata,
    runtime_context: RuntimeContext,
) -> tuple[EvaluatorSignal, ...]:
    diagnostics_by_evaluator: dict[str, list[EvaluatorDiagnostic]] = {}
    for diagnostic in result.diagnostics:
        diagnostics_by_evaluator.setdefault(diagnostic.evaluator_name, []).append(diagnostic)

    signals: list[EvaluatorSignal] = []
    for evaluator_name in trace.executed_evaluators:
        evaluator_diags = diagnostics_by_evaluator.get(evaluator_name, [])
        if not evaluator_diags:
            signals.append(
                EvaluatorSignal(
                    evaluator_name=evaluator_name,
                    diagnostics=(),
                    provider_id=_default_provider_id(runtime_metadata),
                    persona_id=_default_persona_id(runtime_metadata),
                    node_id=_default_node_id(runtime_metadata, runtime_context),
                    transformed_subject=result.transformed_subject,
                )
            )
            continue

        grouped: dict[tuple[str | None, str | None, str | None], list[EvaluatorDiagnostic]] = {}
        for diagnostic in evaluator_diags:
            provider_id = _diag_provider_id(diagnostic, runtime_metadata)
            persona_id = _diag_persona_id(diagnostic, runtime_metadata)
            node_id = _diag_node_id(diagnostic, runtime_metadata, runtime_context)
            grouped.setdefault((provider_id, persona_id, node_id), []).append(diagnostic)

        for (provider_id, persona_id, node_id), diag_group in sorted(
            grouped.items(),
            key=lambda item: (
                item[0][0] or "",
                item[0][1] or "",
                item[0][2] or "",
            ),
        ):
            signals.append(
                EvaluatorSignal(
                    evaluator_name=evaluator_name,
                    diagnostics=tuple(diag_group),
                    provider_id=provider_id,
                    persona_id=persona_id,
                    node_id=node_id,
                    transformed_subject=result.transformed_subject,
                )
            )

    return tuple(signals)


def _bind_behavioural_matrix_input(arbitration: PrecedenceArbitrationResult) -> dict[str, Any]:
    if arbitration.behavioural_matrix_input.mode == "authoritative":
        payload = dict(arbitration.behavioural_matrix_input.authoritative_outcome or {})
        payload["terminal_state"] = arbitration.terminal_state.value
        return {
            "mode": "authoritative",
            "authoritative_outcome": payload,
        }

    escalation_payload = dict(arbitration.behavioural_matrix_input.escalation or {})
    if arbitration.escalation_metadata is not None:
        escalation_payload["suppressed_candidates"] = list(arbitration.escalation_metadata.suppressed_candidates)
        escalation_payload["ambiguous_candidates"] = list(arbitration.escalation_metadata.ambiguous_candidates)
        escalation_payload["conflicting_metadata_keys"] = list(arbitration.escalation_metadata.conflicting_metadata_keys)
    return {
        "mode": "escalate",
        "escalation": escalation_payload,
    }


def _default_provider_id(runtime_metadata: RuntimeMetadata) -> str | None:
    keys = sorted(str(key) for key in runtime_metadata.bindings.provider_metadata.keys())
    return keys[0] if keys else None


def _default_persona_id(runtime_metadata: RuntimeMetadata) -> str | None:
    keys = sorted(str(key) for key in runtime_metadata.bindings.persona_metadata.keys())
    return keys[0] if keys else None


def _default_node_id(runtime_metadata: RuntimeMetadata, runtime_context: RuntimeContext) -> str | None:
    if runtime_metadata.federation.federated_node:
        return runtime_metadata.federation.federated_node
    if runtime_context.federated_context is not None:
        return runtime_context.federated_context.node_id
    return None


def _diag_provider_id(diagnostic: EvaluatorDiagnostic, runtime_metadata: RuntimeMetadata) -> str | None:
    details = diagnostic.details
    for key in ("provider_id", "provider", "provider_name"):
        value = str(details.get(key, "")).strip()
        if value:
            return value
    return _default_provider_id(runtime_metadata)


def _diag_persona_id(diagnostic: EvaluatorDiagnostic, runtime_metadata: RuntimeMetadata) -> str | None:
    details = diagnostic.details
    for key in ("persona_id", "persona", "persona_name"):
        value = str(details.get(key, "")).strip()
        if value:
            return value
    return _default_persona_id(runtime_metadata)


def _diag_node_id(
    diagnostic: EvaluatorDiagnostic,
    runtime_metadata: RuntimeMetadata,
    runtime_context: RuntimeContext,
) -> str | None:
    details = diagnostic.details
    for key in ("node_id", "federated_node_id", "remote_node_id"):
        value = str(details.get(key, "")).strip()
        if value:
            return value
    if diagnostic.provenance.federated_node_id:
        return diagnostic.provenance.federated_node_id
    return _default_node_id(runtime_metadata, runtime_context)


def project_runtime_diagnostics(
    *,
    diagnostics: tuple[EvaluatorDiagnostic, ...] | list[EvaluatorDiagnostic],
    runtime_metadata: RuntimeMetadata,
) -> tuple[RuntimeDiagnostic, ...]:
    """Project evaluator diagnostics onto canonical runtime diagnostics."""
    timestamp_recorded = runtime_metadata.execution.timestamp_recorded
    projected = [
        RuntimeDiagnostic(
            code=diagnostic.code,
            severity=diagnostic.severity.value,
            message=diagnostic.message,
            evaluator=diagnostic.evaluator_name,
            posture_domain=_diagnostic_posture_domain(diagnostic.evaluator_name),
            provenance=_build_runtime_diagnostic_provenance(diagnostic, runtime_metadata),
            timestamp_recorded=timestamp_recorded,
        )
        for diagnostic in diagnostics
    ]
    return tuple(sorted(projected, key=_runtime_diagnostic_sort_key))


def _runtime_diagnostic_sort_key(diagnostic: RuntimeDiagnostic) -> tuple[int, int, str, str]:
    return (
        SECURITY_EVALUATOR_ORDER.get(diagnostic.evaluator, _EVALUATOR_ORDER.get(diagnostic.evaluator, 999)),
        SECURITY_SEVERITY_ORDER.get(diagnostic.severity, _DIAGNOSTIC_SEVERITY_ORDER.get(diagnostic.severity, 999)),
        diagnostic.code,
        diagnostic.timestamp_recorded,
    )


def _diagnostic_posture_domain(evaluator_name: str) -> str:
    return {
        "governance": "governance",
        "security": "security",
        "precedence": "precedence",
        "federation": "federation",
        "compatibility": "compatibility",
        "replay_sealing": "sealing",
    }.get(evaluator_name, "unknown")


def _build_runtime_diagnostic_provenance(
    diagnostic: EvaluatorDiagnostic,
    runtime_metadata: RuntimeMetadata,
) -> tuple[str, ...]:
    parts = {
        f"evaluator:{diagnostic.evaluator_name}",
        "evaluator_version:1.0.0",
        f"scena:{runtime_metadata.scena.scena_hash}",
        f"registry:{runtime_metadata.registry.registry_hash}",
        f"execution:{runtime_metadata.execution.execution_id}",
        f"workspace:{runtime_metadata.execution.workspace_id}",
    }
    parts.update(runtime_metadata.scena.scena_provenance)
    parts.update(runtime_metadata.registry.registry_provenance)
    parts.update(runtime_metadata.bindings.binding_provenance)
    parts.update(runtime_metadata.federation.federated_provenance)
    parts.update(
        str(value).strip()
        for value in diagnostic.provenance.canonical_payload().values()
        if str(value).strip()
    )
    return tuple(sorted(parts))
