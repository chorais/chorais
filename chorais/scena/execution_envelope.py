"""X.8.1.N — Scena execution envelope and runtime binding contract.

This module defines the canonical execution envelope for scenas:
- deterministic provider/persona/pipe binding from RuntimeRegistryHub
- immutable execution context construction
- governance/security/precedence/federation enforcement at bind time
- replay-deterministic provenance and sealing hashes
- diagnostic emission for blocked or invalid execution attempts

Out of scope and delegated:
- lifecycle semantics: ADR-0058
- creation/ingestion/materialization: X.8.1.L
- persistence/retrieval semantics: X.8.1.M
"""

from __future__ import annotations

from dataclasses import dataclass, field, is_dataclass, replace
from datetime import datetime, timezone
from enum import Enum
import re
from types import MappingProxyType
from typing import TYPE_CHECKING, Any, Callable, Mapping
from uuid import NAMESPACE_URL, uuid5

from chorais.execution.evaluators.contract import EvaluatorResult
from chorais.execution.evaluators.pipeline import EvaluatorPipelineTrace
from chorais.execution.runtime_cache import (
    RuntimeEnvelopeCacheValue,
    RuntimeExecutionCacheStore,
    RuntimeReplayCacheValue,
    build_runtime_cache_scope,
    build_runtime_envelope_cache_key,
    build_runtime_replay_cache_key,
    canonical_runtime_cache_fingerprint,
)
from chorais.execution.runtime_security_enforcement import enforce_security_posture
from chorais.execution.security_diagnostics import project_to_security_diagnostics
from chorais.designation import LEGACY_BOOTSTRAP_DESIGNATION_TOKENS
from chorais.execution.admission_runtime import run_admission_gate_with_decision_log
from chorais.execution.admission_runtime import (
    begin_admission_trace_collection,
    end_admission_trace_collection,
    get_admission_trace_snapshot,
    validate_admission_replay_oracle,
)
from chorais.governance_metadata_family import ensure_canonical_governance_metadata, find_legacy_governance_fields
from chorais.runtime.governance_provider_pipe_contract import (
    RUNTIME_GOVERNANCE_SCHEMA_VERSION,
    assert_governance_schema_compatible,
    parse_governance_schema_version,
)
from chorais.runtime.replay_contract import canonical_hash
from chorais.scena.persistence import RetrievalGovernanceContext, load_scena
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig

if TYPE_CHECKING:
    from chorais.execution.runtime_evaluator_invocation import RuntimeDiagnostic


AttachDiagnosticFn = Callable[[dict[str, Any]], None]


class ScenaExecutionEnvelopeError(RuntimeError):
    """Raised when an execution envelope cannot be constructed safely."""


class GovernanceValidationError(ScenaExecutionEnvelopeError):
    """Raised when canonical governance metadata is invalid for a governed binding."""


@dataclass(frozen=True, slots=True)
class ExecutionContext:
    """Immutable execution-time context for a scena run (X.8.1.N §5).

    Invariants:
    - immutable after construction
    - parameters/environment are read-only mapping proxies
    - timestamp is recorded for replay; callers can inject a fixed timestamp
      to force deterministic test/runtime construction
    """

    run_id: str
    workspace_id: str | None
    posture: str
    security_level: str
    timestamp: datetime
    parameters: Mapping[str, Any] = field(default_factory=dict)
    environment: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "parameters", MappingProxyType(dict(self.parameters)))
        object.__setattr__(self, "environment", MappingProxyType(dict(self.environment)))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "workspace_id": self.workspace_id,
            "posture": self.posture,
            "security_level": self.security_level,
            "timestamp": self.timestamp.isoformat(),
            "parameters": dict(self.parameters),
            "environment": dict(self.environment),
        }


@dataclass(frozen=True, slots=True)
class ExecutionProvenance:
    """Deterministic provenance bundle for execution envelope replay checks."""

    scena_hash: str
    registry_hash: str
    bound_asset_hashes: Mapping[str, str]
    execution_context_hash: str
    envelope_hash: str
    bound_asset_provenance: Mapping[str, Mapping[str, Any]]

    def __post_init__(self) -> None:
        object.__setattr__(self, "bound_asset_hashes", MappingProxyType(dict(self.bound_asset_hashes)))
        object.__setattr__(
            self,
            "bound_asset_provenance",
            MappingProxyType({k: dict(v) for k, v in self.bound_asset_provenance.items()}),
        )


@dataclass(frozen=True, slots=True)
class ExecutionEnvelopeSeal:
    """Replay seal for a constructed execution envelope (X.8.1.N §7)."""

    run_id: str
    envelope_hash: str
    execution_context_hash: str
    bound_asset_hashes: Mapping[str, str]
    sealed_at: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "bound_asset_hashes", MappingProxyType(dict(self.bound_asset_hashes)))


@dataclass(frozen=True, slots=True)
class EnvelopeSealingMetadata:
    """Canonical envelope sealing metadata (X.8.3.3 §8)."""

    sealing_version: str
    sealing_timestamp: str
    sealing_posture: str
    sealing_provenance: tuple[str, ...] = ()
    scena_hash: str = ""
    registry_hash: str = ""
    envelope_hash: str = ""
    security_posture_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "sealing_provenance", tuple(self.sealing_provenance))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "sealing_version": self.sealing_version,
            "sealing_timestamp": self.sealing_timestamp,
            "sealing_posture": self.sealing_posture,
            "sealing_provenance": list(self.sealing_provenance),
            "scena_hash": self.scena_hash,
            "registry_hash": self.registry_hash,
            "envelope_hash": self.envelope_hash,
            "security_posture_hash": self.security_posture_hash,
        }


@dataclass(frozen=True, slots=True)
class EvaluatorEnvelopeResult:
    """Deterministic evaluator output projection included in execution envelope."""

    evaluator_name: str
    allowed: bool
    diagnostics: tuple[RuntimeDiagnostic, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "diagnostics", tuple(self.diagnostics))

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "evaluator_name": self.evaluator_name,
            "allowed": self.allowed,
            "diagnostics": [d.canonical_payload() for d in self.diagnostics],
        }


@dataclass(frozen=True, slots=True)
class ScenaExecutionEnvelope:
    """Canonical immutable execution envelope for one scena run (X.8.1.N §3)."""

    envelope_id: str
    run_id: str
    scena_config: ScenaConfig
    bound_providers: Mapping[str, Any]
    bound_personas: Mapping[str, Any]
    bound_pipes: Mapping[str, Any]
    execution_context: ExecutionContext
    provenance: ExecutionProvenance
    evaluator_results: tuple[EvaluatorEnvelopeResult, ...] = ()
    evaluator_diagnostics: tuple[RuntimeDiagnostic, ...] = ()
    provenance_chain: tuple[str, ...] = ()
    envelope_hash: str = ""
    sealing: EnvelopeSealingMetadata | None = None
    enforcement_decisions: tuple[dict[str, Any], ...] = ()
    enforcement_diagnostics: tuple[dict[str, Any], ...] = ()
    runtime_metadata: Mapping[str, Any] = field(default_factory=dict)
    runtime_context: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "bound_providers", MappingProxyType(dict(self.bound_providers)))
        object.__setattr__(self, "bound_personas", MappingProxyType(dict(self.bound_personas)))
        object.__setattr__(self, "bound_pipes", MappingProxyType(dict(self.bound_pipes)))
        object.__setattr__(self, "evaluator_results", tuple(self.evaluator_results))
        object.__setattr__(
            self,
            "evaluator_diagnostics",
            tuple(self.evaluator_diagnostics),
        )
        object.__setattr__(self, "provenance_chain", tuple(self.provenance_chain))
        metadata_map = dict(self.runtime_metadata) if isinstance(self.runtime_metadata, Mapping) else {}
        decisions_seed = (
            self.enforcement_decisions
            if self.enforcement_decisions
            else tuple(metadata_map.get("enforcement_decisions") or ())
        )
        diagnostics_seed = (
            self.enforcement_diagnostics
            if self.enforcement_diagnostics
            else tuple(metadata_map.get("enforcement_diagnostics") or ())
        )
        object.__setattr__(
            self,
            "enforcement_decisions",
            tuple(dict(item) for item in decisions_seed),
        )
        object.__setattr__(
            self,
            "enforcement_diagnostics",
            tuple(dict(item) for item in diagnostics_seed),
        )
        object.__setattr__(self, "runtime_metadata", MappingProxyType(dict(self.runtime_metadata)))
        object.__setattr__(self, "runtime_context", MappingProxyType(dict(self.runtime_context)))


@dataclass(slots=True)
class RuntimeBindingContext:
    """Policy and environment context for deterministic runtime binding."""

    hub: Any
    attach_diagnostic: AttachDiagnosticFn | None = None
    workspace_id: str | None = None
    posture: str = "default"
    security_level: str = "authorized"
    allow_cross_workspace: bool = False
    allow_remote_execution: bool = False
    allow_untrusted_assets: bool = True
    expected_registry_hash: str | None = None
    parameters: dict[str, Any] = field(default_factory=dict)
    environment: dict[str, Any] = field(default_factory=dict)
    timestamp: datetime | None = None
    persistence_store: Any | None = None


class BindingTrustClass(str, Enum):
    TRUSTED = "trusted"
    GUEST = "guest"
    UNTRUSTED = "untrusted"
    UNKNOWN = "unknown"


class BindingTrustAction(str, Enum):
    ACCEPT = "accept"
    WARN = "warn"
    BLOCK = "block"
    FAIL_CLOSED = "fail_closed"


@dataclass(frozen=True, slots=True)
class BindingTrustAssessment:
    trust_class: BindingTrustClass
    action: BindingTrustAction
    binding_trust_level: str
    registry_trust_level: str
    signature_status: str
    trust_authority: str
    trust_version: str
    provenance_chain: tuple[str, ...]
    provenance_hash: str
    diagnostics: tuple[dict[str, Any], ...] = ()


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def build_scena_execution_envelope(run_id: str, *, binding_context: RuntimeBindingContext) -> ScenaExecutionEnvelope:
    """Construct immutable ScenaExecutionEnvelope with deterministic runtime bindings.

    Flow:
    1. Resolve scena from hub HOT registry.
    2. Optional persistence integrity check via load_scena (X.8.1.M).
    3. Deterministic binding of providers/personas/pipes.
    4. Governance/security/precedence/federation enforcement gates.
    5. Construct immutable ExecutionContext.
    6. Construct deterministic provenance and replay hashes.

    Raises:
        ScenaExecutionEnvelopeError on any hard violation.
    """
    begin_admission_trace_collection(trace_envelope_ref=f"trace:scena:{run_id}")
    hub = binding_context.hub
    try:
        scena_entry = _safe_get_entry(hub, "scenas", run_id, binding_context)
        scena_adapter = scena_entry.adapter_config.get("adapter")
        if not isinstance(scena_adapter, ScenaConfig):
            _emit_diag(
                binding_context,
                code="X7C60",
                severity="error",
                boundary="scena_execution_envelope",
                entry_id=run_id,
                message="Scena entry adapter is not ScenaConfig",
                details={"adapter_type": type(scena_adapter).__name__},
            )
            raise ScenaExecutionEnvelopeError(f"Scena '{run_id}' is not bound to ScenaConfig (X7C60)")

        _run_admission_for_envelope(
            run_id=run_id,
            binding_context=binding_context,
            metadata_extensions=dict(scena_entry.metadata_extensions),
        )

        if binding_context.persistence_store is not None:
            try:
                load_scena(
                    run_id,
                    binding_context.persistence_store,
                    governance_context=RetrievalGovernanceContext(
                        attach_diagnostic=binding_context.attach_diagnostic,
                        workspace_id=binding_context.workspace_id,
                        posture=binding_context.posture,
                        trust_level=binding_context.security_level,
                        allow_cross_workspace=binding_context.allow_cross_workspace,
                        allow_untrusted_promotion=binding_context.allow_untrusted_assets,
                        allow_purged_retrieval=False,
                    ),
                )
            except Exception as exc:
                _emit_diag(
                    binding_context,
                    code="X7C68",
                    severity="error",
                    boundary="scena_execution_envelope",
                    entry_id=run_id,
                    message="Scena integrity verification failed before execution",
                    details={"reason": str(exc)},
                )
                raise ScenaExecutionEnvelopeError(
                    f"Scena '{run_id}' failed persistence integrity preflight (X7C68)"
                ) from exc

        scena_caps = _get_scena_capabilities(hub, run_id)
        scena_security = _as_mapping(_as_mapping(scena_entry.metadata_extensions).get("security_contract"))
        scena_required_trust = _normalize_trust_level(
            scena_security.get("trust_level")
            or binding_context.security_level
            or "authorized"
        )
        required_providers = sorted(scena_caps.required_providers)
        required_personas = sorted(scena_caps.required_personas)
        required_pipes = sorted(scena_caps.required_pipes)

        provider_entries = _bind_category_assets(
            hub=hub,
            category="providers",
            names=required_providers,
            run_id=run_id,
            scena_required_trust=scena_required_trust,
            binding_context=binding_context,
        )
        persona_entries = _bind_category_assets(
            hub=hub,
            category="personas",
            names=required_personas,
            run_id=run_id,
            scena_required_trust=scena_required_trust,
            binding_context=binding_context,
        )
        pipe_entries = _bind_category_assets(
            hub=hub,
            category="pipes",
            names=required_pipes,
            run_id=run_id,
            scena_required_trust=scena_required_trust,
            binding_context=binding_context,
        )

        binding_trust_posture = _collect_binding_trust_posture(
            provider_entries=provider_entries,
            persona_entries=persona_entries,
            pipe_entries=pipe_entries,
            scena_required_trust=scena_required_trust,
        )

        bound_providers = {
            name: provider_entries[name].adapter_config.get("adapter")
            for name in required_providers
        }
        bound_personas = {
            name: persona_entries[name].adapter_config.get("adapter")
            for name in required_personas
        }
        bound_pipes = {
            name: pipe_entries[name].adapter_config.get("adapter")
            for name in required_pipes
        }

        context_timestamp = (
            binding_context.timestamp
            or binding_context.environment.get("timestamp_recorded")
            or scena_adapter.created_at
        )
        if isinstance(context_timestamp, str):
            normalized = context_timestamp[:-1] + "+00:00" if context_timestamp.endswith("Z") else context_timestamp
            context_timestamp = datetime.fromisoformat(normalized)
        if not isinstance(context_timestamp, datetime):
            raise ScenaExecutionEnvelopeError(
                "Determinism violation: execution timestamp must be recorded and deterministic"
            )
        execution_context = ExecutionContext(
            run_id=run_id,
            workspace_id=binding_context.workspace_id,
            posture=binding_context.posture,
            security_level=binding_context.security_level,
            timestamp=context_timestamp,
            parameters=dict(binding_context.parameters),
            environment=dict(binding_context.environment),
        )

        scena_hash = _compute_scena_hash(scena_adapter, scena_entry.metadata_extensions, scena_caps)
        registry_hash = _compute_registry_hash(
            run_id=run_id,
            scena_hash=scena_hash,
            bound_entries={
                **{f"provider:{k}": v for k, v in provider_entries.items()},
                **{f"persona:{k}": v for k, v in persona_entries.items()},
                **{f"pipe:{k}": v for k, v in pipe_entries.items()},
            },
            posture=binding_context.posture,
            security_level=binding_context.security_level,
        )

        if (
            binding_context.expected_registry_hash is not None
            and registry_hash != binding_context.expected_registry_hash
        ):
            _emit_diag(
                binding_context,
                code="X7C67",
                severity="error",
                boundary="scena_execution_envelope",
                entry_id=run_id,
                message="Non-deterministic binding detected (registry hash mismatch)",
                details={
                    "expected_registry_hash": binding_context.expected_registry_hash,
                    "actual_registry_hash": registry_hash,
                },
            )
            raise ScenaExecutionEnvelopeError(
                f"Binding for scena '{run_id}' diverged from expected registry hash (X7C67)"
            )

        bound_asset_hashes = {
            key: _entry_hash(entry)
            for key, entry in {
                **{f"provider:{k}": v for k, v in provider_entries.items()},
                **{f"persona:{k}": v for k, v in persona_entries.items()},
                **{f"pipe:{k}": v for k, v in pipe_entries.items()},
            }.items()
        }

        execution_context_hash = canonical_hash(execution_context.canonical_payload())
        bound_asset_provenance = {
            key: _extract_provenance(entry.metadata_extensions)
            for key, entry in {
                **{f"provider:{k}": v for k, v in provider_entries.items()},
                **{f"persona:{k}": v for k, v in persona_entries.items()},
                **{f"pipe:{k}": v for k, v in pipe_entries.items()},
            }.items()
        }

        envelope_hash = canonical_hash(
            {
                "run_id": run_id,
                "scena_hash": scena_hash,
                "registry_hash": registry_hash,
                "bound_asset_hashes": dict(sorted(bound_asset_hashes.items())),
                "execution_context_hash": execution_context_hash,
            }
        )

        evaluate_execution = getattr(hub, "evaluate_scena_execution_envelope", None)
        runtime_metadata_payload: dict[str, Any] = {}
        runtime_context_payload: dict[str, Any] = {}

        from chorais.execution.diagnostics.behavioral_trace import emit_behavioural_trace
        from chorais.execution.evaluators.behavioral import run_behavioural_matrix
        from chorais.execution.runtime_evaluator_invocation import RuntimeContextBuilder, RuntimeMetadataBuilder
        from chorais.runtime.context import ExecutionContext as RuntimeExecutionContext

        runtime_execution_context = RuntimeExecutionContext(
            request_id=run_id,
            timestamp=context_timestamp,
            persona_id=None,
            cluster_id=None,
            assembly_id=getattr(scena_adapter, "assembly_id", None),
            metadata={
                "workspace_id": binding_context.workspace_id,
                "posture": binding_context.posture,
                "trust_level": binding_trust_posture["binding_trust_level"],
                "scena_trust": binding_trust_posture["scena_required_trust"],
                "binding_trust": binding_trust_posture["binding_trust_level"],
                "registry_trust": binding_trust_posture["registry_trust_level"],
                "trust_provenance": binding_trust_posture["trust_provenance"],
                "security_level": binding_context.security_level,
                "runtime_version": str(binding_context.environment.get("runtime_version") or "1.0.0"),
                "timestamp_recorded": context_timestamp.isoformat(),
                "scena_lifecycle_state": "ACTIVE",
            },
        )
        security_posture_overrides = binding_context.environment.get("security_posture_overrides")
        if isinstance(security_posture_overrides, Mapping):
            merged_metadata = dict(runtime_execution_context.metadata)
            for key, value in security_posture_overrides.items():
                merged_metadata[str(key)] = value
            runtime_execution_context = RuntimeExecutionContext(
                request_id=runtime_execution_context.request_id,
                timestamp=runtime_execution_context.timestamp,
                persona_id=runtime_execution_context.persona_id,
                cluster_id=runtime_execution_context.cluster_id,
                assembly_id=runtime_execution_context.assembly_id,
                metadata=merged_metadata,
            )
        provider_binding_metadata = {
            name: _build_runtime_binding_metadata(provider_entries[name])
            for name in sorted(required_providers)
            if name in provider_entries
        }
        persona_binding_metadata = {
            name: _build_runtime_binding_metadata(persona_entries[name])
            for name in sorted(required_personas)
            if name in persona_entries
        }
        pipe_binding_metadata = {
            name: _build_runtime_binding_metadata(pipe_entries[name])
            for name in sorted(required_pipes)
            if name in pipe_entries
        }
        runtime_metadata = RuntimeMetadataBuilder.build(
            runtime_execution_context,
            scena_canonical_hash=scena_hash,
            registry_canonical_hash=registry_hash,
            scena_id=run_id,
            scena_parameters=dict(binding_context.parameters),
            provider_metadata=provider_binding_metadata,
            persona_metadata=persona_binding_metadata,
            pipe_metadata=pipe_binding_metadata,
            binding_provenance=tuple(binding_trust_posture["trust_provenance"]),
            federated=bool(binding_context.allow_remote_execution),
            federated_node=(
                str(binding_context.environment.get("federated_node_id")).strip()
                if binding_context.environment.get("federated_node_id") is not None
                else None
            ),
            required_capabilities=sorted(required_providers + required_personas + required_pipes),
            provided_capabilities=sorted(required_providers + required_personas + required_pipes),
        )
        runtime_context = RuntimeContextBuilder.build(
            runtime_metadata,
            envelope_hash=envelope_hash,
        )
        runtime_metadata_payload = runtime_metadata.canonical_payload()
        runtime_context_payload = runtime_context.canonical_payload()

        admission_trace_snapshot = get_admission_trace_snapshot()
        enforcement_decisions = tuple(
            dict(item) for item in list(admission_trace_snapshot.get("enforcement_decisions") or [])
        )
        enforcement_diagnostics = tuple(
            dict(item) for item in list(admission_trace_snapshot.get("enforcement_diagnostics") or [])
        )
        runtime_metadata_payload["enforcement_decisions"] = [
            _stable_meta(item) for item in enforcement_decisions
        ]
        runtime_metadata_payload["enforcement_diagnostics"] = [
            _stable_meta(item) for item in enforcement_diagnostics
        ]
        runtime_metadata_payload["enforcement_trace_hash"] = canonical_hash(
            {
                "enforcement_decisions": runtime_metadata_payload["enforcement_decisions"],
                "enforcement_diagnostics": runtime_metadata_payload["enforcement_diagnostics"],
            }
        )

        behavioral_binding = {
            "mode": "authoritative",
            "authoritative_outcome": {
                "evaluator_name": "execution_envelope",
                "severity": "PASS",
                "boundary_class": "runtime",
                "terminal_state": "dominant",
            },
        }
        behavioral_matrix = run_behavioural_matrix(
            runtime_metadata=runtime_metadata_payload,
            runtime_context=runtime_context_payload,
            behavioural_matrix_binding=behavioral_binding,
        )
        behavioral_trace = emit_behavioural_trace(
            phase="envelope-construction",
            behavioural_matrix_result=behavioral_matrix,
            runtime_metadata=runtime_metadata_payload,
            runtime_context=runtime_context_payload,
        )
        runtime_metadata_payload["behavioral_matrix"] = behavioral_matrix
        runtime_metadata_payload["behavioral_trace"] = behavioral_trace

        posture_payload = _as_mapping(runtime_metadata_payload.get("posture"))
        if not posture_payload:
            posture_payload = {}
        security_domain = dict(_as_mapping(posture_payload.get("security")))
        security_level = str(security_domain.get("security_level") or "").strip()
        if not security_level:
            security_domain["security_level"] = binding_context.security_level
        provenance = security_domain.get("provenance")
        normalized_provenance = ()
        if isinstance(provenance, str):
            text = provenance.strip()
            normalized_provenance = (text,) if text else ()
        elif provenance is not None:
            normalized_provenance = tuple(
                str(item).strip() for item in provenance if str(item).strip()
            )
        if not normalized_provenance:
            security_domain["provenance"] = [f"runtime:{run_id}"]
        posture_payload = {**posture_payload, "security": security_domain}
        posture_payload.setdefault("posture", binding_context.posture)

        enforcement_result = enforce_security_posture(
            {
                "run_id": run_id,
                "required_providers": required_providers,
                "required_personas": required_personas,
                "required_pipes": required_pipes,
                "remote_execution": bool(binding_context.allow_remote_execution),
            },
            runtime_metadata_payload,
            runtime_context_payload,
            posture_payload,
        )
        for diagnostic in enforcement_result.diagnostics:
            _emit_diag(
                binding_context,
                code=diagnostic.code,
                severity=diagnostic.severity,
                boundary="runtime_security_enforcement",
                entry_id=run_id,
                message=diagnostic.message,
                details=dict(diagnostic.details),
            )
        if enforcement_result.blocked:
            blocked_codes = sorted(
                {
                    str(diagnostic.code)
                    for diagnostic in enforcement_result.diagnostics
                    if str(getattr(diagnostic, "severity", "")).strip().lower() == "block"
                }
            )
            suffix = f" codes={blocked_codes}" if blocked_codes else ""
            raise ScenaExecutionEnvelopeError(
                f"Runtime security posture enforcement blocked scena execution (X8440){suffix}"
            )

        evaluator_result: EvaluatorResult | None = None
        evaluator_trace: EvaluatorPipelineTrace | None = None
        if callable(evaluate_execution):
            scena_eval_metadata = dict(scena_entry.metadata_extensions)
            scena_eval_security = dict(_as_mapping(scena_eval_metadata.get("security_contract")))
            scena_eval_security["asset_trust_levels"] = dict(binding_trust_posture["asset_trust_levels"])
            scena_eval_security["binding_trust"] = binding_trust_posture["binding_trust_level"]
            scena_eval_security["registry_trust"] = binding_trust_posture["registry_trust_level"]
            scena_eval_security["trust_provenance"] = list(binding_trust_posture["trust_provenance"])
            scena_eval_metadata["security_contract"] = scena_eval_security
            evaluate_result = evaluate_execution(
                run_id=run_id,
                metadata_extensions=scena_eval_metadata,
                workspace_id=binding_context.workspace_id,
                posture=binding_context.posture,
                security_level=binding_context.security_level,
                scenario_payload={
                    "required_providers": required_providers,
                    "required_personas": required_personas,
                    "required_pipes": required_pipes,
                    "execution_location": "local",
                    "remote_execution": bool(binding_context.allow_remote_execution),
                    "provider_capabilities": ["streaming"] if scena_caps.supports_streaming else [],
                    "persona_capabilities": ["multi_turn_memory"],
                    "pipe_capabilities": ["json"],
                    "scena_steps": [],
                    "scena_parameters": dict(binding_context.parameters),
                    "scena_metadata": dict(scena_entry.metadata_extensions),
                    "provider_metadata": provider_binding_metadata,
                    "persona_metadata": persona_binding_metadata,
                    "pipe_metadata": pipe_binding_metadata,
                    "federated_metadata": {},
                    "execution_environment": {
                        "capabilities": sorted(str(k) for k in binding_context.environment.keys()),
                        **dict(binding_context.environment),
                    },
                    "scena_payload": {
                        "run_id": run_id,
                        "scena_hash": scena_hash,
                        "registry_hash": registry_hash,
                        "required_providers": required_providers,
                        "required_personas": required_personas,
                        "required_pipes": required_pipes,
                    },
                    "registry_payload": {
                        "registry_hash": registry_hash,
                        "bound_asset_hashes": dict(bound_asset_hashes),
                    },
                    "execution_envelope_payload": {
                        "run_id": run_id,
                        "envelope_hash": envelope_hash,
                        "execution_context_hash": execution_context_hash,
                    },
                    "runtime_metadata": runtime_metadata_payload,
                    "runtime_context": runtime_context_payload,
                    "is_federated": False,
                },
            )
            if isinstance(evaluate_result, tuple) and len(evaluate_result) == 2:
                evaluator_result, evaluator_trace = evaluate_result

        projected_results, projected_diagnostics = _project_evaluator_outputs(
            evaluator_result,
            evaluator_trace,
            runtime_metadata,
        )
        provenance_chain = _build_envelope_provenance_chain(
            bound_asset_provenance=bound_asset_provenance,
            runtime_metadata_payload=runtime_metadata_payload,
            evaluator_results=projected_results,
        )
        runtime_version = str(
            ((runtime_metadata_payload.get("execution") or {}).get("runtime_version"))
            or binding_context.environment.get("runtime_version")
            or "1.0.0"
        )
        binding_provenance_hash = canonical_hash(_stable_meta(bound_asset_provenance))
        envelope_id = str(
            uuid5(
                NAMESPACE_URL,
                f"{scena_hash}|{registry_hash}|{runtime_version}|{binding_provenance_hash}",
            )
        )
        envelope_hash = canonical_hash(
            _envelope_payload_without_sealing(
                envelope_id=envelope_id,
                run_id=run_id,
                scena_config=scena_adapter,
                bound_asset_hashes=bound_asset_hashes,
                execution_context=execution_context,
                runtime_metadata_payload=runtime_metadata_payload,
                runtime_context_payload=runtime_context_payload,
                evaluator_results=projected_results,
                evaluator_diagnostics=projected_diagnostics,
                enforcement_decisions=enforcement_decisions,
                enforcement_diagnostics=enforcement_diagnostics,
                provenance_chain=provenance_chain,
                scena_hash=scena_hash,
                registry_hash=registry_hash,
                execution_context_hash=execution_context_hash,
                bound_asset_provenance=bound_asset_provenance,
            )
        )
        sealing = EnvelopeSealingMetadata(
            sealing_version="1.0.0",
            sealing_timestamp=str(
                binding_context.environment.get("sealing_timestamp")
                or binding_context.environment.get("timestamp_recorded")
                or context_timestamp.isoformat()
            ),
            sealing_posture=str(
                ((runtime_metadata_payload.get("execution") or {}).get("runtime_posture"))
                or binding_context.posture
            ),
            sealing_provenance=tuple(provenance_chain),
            scena_hash=scena_hash,
            registry_hash=registry_hash,
            envelope_hash=envelope_hash,
            security_posture_hash=str(runtime_context_payload.get("security_posture_hash") or ""),
        )
        provenance = ExecutionProvenance(
            scena_hash=scena_hash,
            registry_hash=registry_hash,
            bound_asset_hashes=bound_asset_hashes,
            execution_context_hash=execution_context_hash,
            envelope_hash=envelope_hash,
            bound_asset_provenance=bound_asset_provenance,
        )

        envelope = ScenaExecutionEnvelope(
            envelope_id=envelope_id,
            run_id=run_id,
            scena_config=scena_adapter,
            bound_providers=bound_providers,
            bound_personas=bound_personas,
            bound_pipes=bound_pipes,
            execution_context=execution_context,
            provenance=provenance,
            evaluator_results=projected_results,
            evaluator_diagnostics=projected_diagnostics,
            provenance_chain=provenance_chain,
            envelope_hash=envelope_hash,
            sealing=sealing,
            enforcement_decisions=enforcement_decisions,
            enforcement_diagnostics=enforcement_diagnostics,
            runtime_metadata=runtime_metadata_payload,
            runtime_context=runtime_context_payload,
        )
        validate_runtime_determinism(envelope)
        runtime_cache = getattr(hub, "_runtime_cache", None)
        if isinstance(runtime_cache, RuntimeExecutionCacheStore):
            _sync_runtime_envelope_cache(runtime_cache, envelope)
        return envelope
    finally:
        end_admission_trace_collection()


def seal_execution_envelope(envelope: ScenaExecutionEnvelope) -> ExecutionEnvelopeSeal:
    """Create replay seal for an existing immutable execution envelope."""
    return ExecutionEnvelopeSeal(
        run_id=envelope.run_id,
        envelope_hash=envelope.envelope_hash or envelope.provenance.envelope_hash,
        execution_context_hash=envelope.provenance.execution_context_hash,
        bound_asset_hashes=envelope.provenance.bound_asset_hashes,
        sealed_at=(
            envelope.sealing.sealing_timestamp
            if envelope.sealing is not None
            else envelope.execution_context.timestamp.isoformat()
        ),
    )


def replay_equivalent(left: ScenaExecutionEnvelope, right: ScenaExecutionEnvelope) -> bool:
    """Return True iff two envelopes are replay-equivalent by envelope hash."""
    return (left.envelope_hash or left.provenance.envelope_hash) == (
        right.envelope_hash or right.provenance.envelope_hash
    )


def validate_replay_envelope(
    envelope: ScenaExecutionEnvelope,
    *,
    cache_store: RuntimeExecutionCacheStore | None = None,
) -> None:
    """Validate envelope replay invariants; raise on divergence (BLOCK semantics)."""
    if envelope.sealing is None:
        raise ScenaExecutionEnvelopeError("Replay divergence: missing envelope sealing metadata")
    expected = canonical_hash(
        _envelope_payload_without_sealing(
            envelope_id=envelope.envelope_id,
            run_id=envelope.run_id,
            scena_config=envelope.scena_config,
            bound_asset_hashes=envelope.provenance.bound_asset_hashes,
            execution_context=envelope.execution_context,
            runtime_metadata_payload=dict(envelope.runtime_metadata),
            runtime_context_payload=dict(envelope.runtime_context),
            evaluator_results=envelope.evaluator_results,
            evaluator_diagnostics=envelope.evaluator_diagnostics,
            enforcement_decisions=envelope.enforcement_decisions,
            enforcement_diagnostics=envelope.enforcement_diagnostics,
            provenance_chain=envelope.provenance_chain,
            scena_hash=envelope.provenance.scena_hash,
            registry_hash=envelope.provenance.registry_hash,
            execution_context_hash=envelope.provenance.execution_context_hash,
            bound_asset_provenance=envelope.provenance.bound_asset_provenance,
        )
    )
    if expected != (envelope.envelope_hash or envelope.provenance.envelope_hash):
        raise ScenaExecutionEnvelopeError("Replay divergence: envelope hash mismatch")
    if envelope.sealing.envelope_hash != expected:
        raise ScenaExecutionEnvelopeError("Replay divergence: sealing envelope hash mismatch")
    if envelope.sealing.scena_hash != envelope.provenance.scena_hash:
        raise ScenaExecutionEnvelopeError("Replay divergence: sealing scena hash mismatch")
    if envelope.sealing.registry_hash != envelope.provenance.registry_hash:
        raise ScenaExecutionEnvelopeError("Replay divergence: sealing registry hash mismatch")
    runtime_posture = str(
        ((dict(envelope.runtime_metadata).get("execution") or {}).get("runtime_posture"))
        or envelope.execution_context.posture
    )
    if envelope.sealing.sealing_posture != runtime_posture:
        raise ScenaExecutionEnvelopeError("Replay divergence: sealing posture mismatch")
    expected_security_posture_hash = str(
        (dict(envelope.runtime_context).get("security_posture_hash")
         or dict(envelope.runtime_context).get("posture_hash")
         or "")
    ).strip()
    if expected_security_posture_hash and envelope.sealing.security_posture_hash != expected_security_posture_hash:
        raise ScenaExecutionEnvelopeError("Replay divergence: sealing security posture hash mismatch")

    runtime_metadata_payload = dict(envelope.runtime_metadata)
    bindings_meta = _as_mapping(runtime_metadata_payload.get("bindings"))
    replay_posture_payload = _as_mapping(runtime_metadata_payload.get("posture"))
    if not replay_posture_payload:
        replay_posture_payload = {}
    replay_security_domain = dict(_as_mapping(replay_posture_payload.get("security")))
    replay_security_level = str(replay_security_domain.get("security_level") or "").strip()
    if not replay_security_level:
        replay_security_domain["security_level"] = envelope.execution_context.security_level
    replay_provenance = replay_security_domain.get("provenance")
    replay_normalized_provenance = ()
    if isinstance(replay_provenance, str):
        text = replay_provenance.strip()
        replay_normalized_provenance = (text,) if text else ()
    elif replay_provenance is not None:
        replay_normalized_provenance = tuple(
            str(item).strip() for item in replay_provenance if str(item).strip()
        )
    if not replay_normalized_provenance:
        replay_security_domain["provenance"] = [f"runtime:{envelope.run_id}"]
    replay_posture_payload = {**replay_posture_payload, "security": replay_security_domain}
    replay_posture_payload.setdefault("posture", envelope.execution_context.posture)

    replay_enforcement = enforce_security_posture(
        {
            "run_id": envelope.run_id,
            "required_providers": sorted(_as_mapping(bindings_meta.get("provider_metadata")).keys()),
            "required_personas": sorted(_as_mapping(bindings_meta.get("persona_metadata")).keys()),
            "required_pipes": sorted(_as_mapping(bindings_meta.get("pipe_metadata")).keys()),
            "remote_execution": bool(_as_mapping(runtime_metadata_payload.get("federation")).get("federated")),
        },
        runtime_metadata_payload,
        dict(envelope.runtime_context),
        replay_posture_payload,
    )
    if replay_enforcement.blocked:
        raise ScenaExecutionEnvelopeError("Replay divergence: security posture enforcement blocked envelope")

    _validate_admission_replay(envelope)

    if cache_store is not None:
        _sync_runtime_replay_cache(cache_store, envelope)


def validate_runtime_determinism(envelope: ScenaExecutionEnvelope) -> None:
    """Validate hard runtime determinism invariants; raise on any violation."""
    if envelope.execution_context.timestamp.tzinfo is None:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: execution timestamp must be timezone-aware"
        )
    if not envelope.runtime_metadata:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: runtime metadata is required"
        )
    if not envelope.runtime_context:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: runtime context is required"
        )
    if envelope.runtime_context.get("posture_hash") in {None, ""}:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: runtime posture hash is required"
        )
    runtime_execution = _as_mapping(_as_mapping(envelope.runtime_metadata).get("execution"))
    timestamp_recorded = str(runtime_execution.get("timestamp_recorded") or "").strip()
    if timestamp_recorded == "":
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: runtime timestamp_recorded is required"
        )
    if runtime_execution.get("runtime_mode") == "federated":
        federation = _as_mapping(_as_mapping(envelope.runtime_metadata).get("federation"))
        if str(federation.get("federated_node") or "").strip() == "":
            raise ScenaExecutionEnvelopeError(
                "Determinism violation: federated mode requires federated_node"
            )
    admission_decisions = list(envelope.enforcement_decisions)
    admission_diagnostics = list(envelope.enforcement_diagnostics)
    if not admission_decisions:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: enforcement decisions are required in trace envelope"
        )
    recorded_trace_hash = str(
        _as_mapping(envelope.runtime_metadata).get("enforcement_trace_hash") or ""
    ).strip()
    computed_trace_hash = canonical_hash(
        {
            "enforcement_decisions": [_stable_meta(item) for item in admission_decisions],
            "enforcement_diagnostics": [_stable_meta(item) for item in admission_diagnostics],
        }
    )
    if recorded_trace_hash != computed_trace_hash:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: enforcement trace hash mismatch"
        )
    # Hard replay-equivalence guard for self-consistency.
    validate_replay_envelope(envelope)


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------


def _project_evaluator_outputs(
    result: EvaluatorResult | None,
    trace: EvaluatorPipelineTrace | None,
    runtime_metadata: Any,
) -> tuple[tuple[EvaluatorEnvelopeResult, ...], tuple[RuntimeDiagnostic, ...]]:
    if result is None:
        return (), ()

    from chorais.execution.runtime_evaluator_invocation import project_runtime_diagnostics

    diagnostics_projected = project_runtime_diagnostics(
        diagnostics=result.diagnostics,
        runtime_metadata=runtime_metadata,
    )
    diagnostics_by_evaluator: dict[str, list[RuntimeDiagnostic]] = {}
    all_diagnostics: list[RuntimeDiagnostic] = []
    for diagnostic in diagnostics_projected:
        diagnostics_by_evaluator.setdefault(diagnostic.evaluator, []).append(diagnostic)
        all_diagnostics.append(diagnostic)

    executed = tuple(trace.executed_evaluators) if trace is not None else tuple(
        sorted(diagnostics_by_evaluator)
    )
    if not executed and result.diagnostics:
        executed = tuple(sorted(diagnostics_by_evaluator))

    evaluator_results: list[EvaluatorEnvelopeResult] = []
    for index, evaluator_name in enumerate(executed):
        diagnostics = tuple(diagnostics_by_evaluator.get(evaluator_name, []))
        allowed = True
        if not result.allowed and index == len(executed) - 1:
            allowed = False
        evaluator_results.append(
            EvaluatorEnvelopeResult(
                evaluator_name=evaluator_name,
                allowed=allowed,
                diagnostics=diagnostics,
            )
        )

    return tuple(evaluator_results), tuple(all_diagnostics)


def _build_envelope_provenance_chain(
    *,
    bound_asset_provenance: Mapping[str, Mapping[str, Any]],
    runtime_metadata_payload: Mapping[str, Any],
    evaluator_results: tuple[EvaluatorEnvelopeResult, ...],
) -> tuple[str, ...]:
    chain: list[str] = []
    for key in sorted(bound_asset_provenance):
        provenance = _stable_meta(bound_asset_provenance[key])
        source_id = str(provenance.get("source_id") or f"asset:{key}").strip()
        if source_id:
            chain.append(source_id)
    runtime_execution = _stable_meta(dict(runtime_metadata_payload.get("execution") or {}))
    runtime_posture = _stable_meta(dict(runtime_metadata_payload.get("posture") or {}))
    execution_id = str(runtime_execution.get("execution_id") or "").strip()
    if execution_id:
        chain.append(f"execution:{execution_id}")
    for projected in evaluator_results:
        chain.append(f"evaluator:{projected.evaluator_name}")
    return tuple(sorted(set(chain)))


def _envelope_payload_without_sealing(
    *,
    envelope_id: str,
    run_id: str,
    scena_config: ScenaConfig,
    bound_asset_hashes: Mapping[str, str],
    execution_context: ExecutionContext,
    runtime_metadata_payload: Mapping[str, Any],
    runtime_context_payload: Mapping[str, Any],
    evaluator_results: tuple[EvaluatorEnvelopeResult, ...],
    evaluator_diagnostics: tuple[RuntimeDiagnostic, ...],
    enforcement_decisions: tuple[dict[str, Any], ...],
    enforcement_diagnostics: tuple[dict[str, Any], ...],
    provenance_chain: tuple[str, ...],
    scena_hash: str,
    registry_hash: str,
    execution_context_hash: str,
    bound_asset_provenance: Mapping[str, Mapping[str, Any]],
) -> dict[str, Any]:
    runtime_posture = _stable_meta(dict(runtime_metadata_payload.get("posture") or {}))
    security_diagnostics = project_to_security_diagnostics(evaluator_diagnostics)
    return {
        "envelope_id": envelope_id,
        "run_id": run_id,
        "scena": {
            "run_id": scena_config.run_id,
            "assembly_id": scena_config.assembly_id,
            "parameters_hash": scena_config.parameters_hash,
            "version": scena_config.version,
            "posture": scena_config.posture,
        },
        "registry": {
            "registry_hash": registry_hash,
            "bound_asset_hashes": dict(sorted(bound_asset_hashes.items())),
        },
        "bindings": {
            "providers": sorted(k for k in bound_asset_hashes if k.startswith("provider:")),
            "personas": sorted(k for k in bound_asset_hashes if k.startswith("persona:")),
            "pipes": sorted(k for k in bound_asset_hashes if k.startswith("pipe:")),
        },
        "runtime": _stable_meta(dict(runtime_metadata_payload.get("execution") or {})),
        "security_posture": _stable_meta(dict(runtime_posture.get("security") or {})),
        "trust_posture": _stable_meta(dict(runtime_posture.get("trust") or {})),
        "context": _stable_meta(dict(runtime_context_payload)),
        "evaluators": [item.canonical_payload() for item in evaluator_results],
        "diagnostics": [item.canonical_payload() for item in evaluator_diagnostics],
        "enforcement_decisions": [_stable_meta(item) for item in enforcement_decisions],
        "enforcement_diagnostics": [_stable_meta(item) for item in enforcement_diagnostics],
        "security_diagnostics": [item.canonical_payload() for item in security_diagnostics],
        "provenance": {
            "scena_hash": scena_hash,
            "registry_hash": registry_hash,
            "execution_context_hash": execution_context_hash,
            "bound_asset_provenance": {
                key: _stable_meta(value)
                for key, value in sorted(bound_asset_provenance.items())
            },
            "provenance_chain": list(provenance_chain),
        },
        "execution_context": execution_context.canonical_payload(),
    }


def _sync_runtime_envelope_cache(
    runtime_cache: RuntimeExecutionCacheStore,
    envelope: ScenaExecutionEnvelope,
) -> None:
    runtime_metadata = dict(envelope.runtime_metadata)
    execution_meta = dict(runtime_metadata.get("execution") or {})
    capabilities_meta = dict(runtime_metadata.get("capabilities") or {})
    federation_meta = dict(runtime_metadata.get("federation") or {})

    runtime_posture_hash = str((envelope.runtime_context.get("posture_hash") or "")).strip()
    runtime_trust_hash = canonical_runtime_cache_fingerprint(
        {
            "trust_level": execution_meta.get("runtime_trust_level"),
            "security_level": execution_meta.get("runtime_security_level"),
        }
    )
    binding_metadata_hash = canonical_runtime_cache_fingerprint(
        {
            "bound_asset_hashes": dict(envelope.provenance.bound_asset_hashes),
            "bound_asset_provenance": {
                key: _stable_meta(value)
                for key, value in sorted(envelope.provenance.bound_asset_provenance.items())
            },
        }
    )
    federated_metadata_hash = canonical_runtime_cache_fingerprint(federation_meta)
    capability_matrix_hash = canonical_runtime_cache_fingerprint(
        capabilities_meta.get("capability_compatibility_matrix") or {}
    )
    key = build_runtime_envelope_cache_key(
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
        binding_metadata_hash=binding_metadata_hash,
        runtime_posture_hash=runtime_posture_hash,
        runtime_trust_hash=runtime_trust_hash,
        federated_metadata_hash=federated_metadata_hash,
        capability_matrix_hash=capability_matrix_hash,
    )
    payload = _envelope_payload_without_sealing(
        envelope_id=envelope.envelope_id,
        run_id=envelope.run_id,
        scena_config=envelope.scena_config,
        bound_asset_hashes=envelope.provenance.bound_asset_hashes,
        execution_context=envelope.execution_context,
        runtime_metadata_payload=dict(envelope.runtime_metadata),
        runtime_context_payload=dict(envelope.runtime_context),
        evaluator_results=envelope.evaluator_results,
        evaluator_diagnostics=envelope.evaluator_diagnostics,
        enforcement_decisions=envelope.enforcement_decisions,
        enforcement_diagnostics=envelope.enforcement_diagnostics,
        provenance_chain=envelope.provenance_chain,
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
        execution_context_hash=envelope.provenance.execution_context_hash,
        bound_asset_provenance=envelope.provenance.bound_asset_provenance,
    )
    serialization = canonical_hash(payload)
    value = RuntimeEnvelopeCacheValue(
        envelope_hash=envelope.envelope_hash,
        canonical_serialization=serialization,
        envelope_payload=_stable_meta(payload),
    )
    scope = build_runtime_cache_scope(
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
        envelope_hash=envelope.envelope_hash,
        metadata_hash=canonical_runtime_cache_fingerprint(runtime_metadata),
        posture_hash=runtime_posture_hash,
        trust_level=str(execution_meta.get("runtime_trust_level") or ""),
        federated_node_id=(
            str(federation_meta.get("federated_node") or "").strip() or None
        ),
        federated_trust=(
            str(federation_meta.get("federated_trust") or "").strip() or None
        ),
        routing_policy=(
            str(federation_meta.get("routing_policy") or "").strip() or None
        ),
        lifecycle_state=(
            str(((runtime_metadata.get("scena") or {}).get("scena_lifecycle_state") or "")).strip().upper()
            or None
        ),
    )
    existing = runtime_cache.get_envelope_runtime(key)
    if existing is not None and existing != value:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: envelope cache value mismatch"
        )
    runtime_cache.set_envelope_runtime(key, value, scope=scope)


def _sync_runtime_replay_cache(
    runtime_cache: RuntimeExecutionCacheStore,
    envelope: ScenaExecutionEnvelope,
) -> None:
    sealing_hash = canonical_runtime_cache_fingerprint(
        envelope.sealing.canonical_payload() if envelope.sealing is not None else {}
    )
    key = build_runtime_replay_cache_key(
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
        envelope_hash=envelope.envelope_hash,
        sealing_metadata_hash=sealing_hash,
    )
    diagnostics = tuple(item.canonical_payload() for item in envelope.evaluator_diagnostics) + tuple(
        _stable_meta(item) for item in envelope.enforcement_diagnostics
    )
    value = RuntimeReplayCacheValue(
        replay_hash=envelope.envelope_hash,
        replay_result=True,
        replay_diagnostics=diagnostics,
        replay_provenance=tuple(envelope.provenance_chain),
    )
    runtime_metadata = dict(envelope.runtime_metadata)
    execution_meta = dict(runtime_metadata.get("execution") or {})
    federation_meta = dict(runtime_metadata.get("federation") or {})
    scope = build_runtime_cache_scope(
        scena_hash=envelope.provenance.scena_hash,
        registry_hash=envelope.provenance.registry_hash,
        envelope_hash=envelope.envelope_hash,
        metadata_hash=canonical_runtime_cache_fingerprint(runtime_metadata),
        posture_hash=str((envelope.runtime_context.get("posture_hash") or "")).strip() or None,
        trust_level=str(execution_meta.get("runtime_trust_level") or "").strip() or None,
        federated_node_id=(
            str(federation_meta.get("federated_node") or "").strip() or None
        ),
        federated_trust=(
            str(federation_meta.get("federated_trust") or "").strip() or None
        ),
        routing_policy=(
            str(federation_meta.get("routing_policy") or "").strip() or None
        ),
        lifecycle_state=(
            str(((runtime_metadata.get("scena") or {}).get("scena_lifecycle_state") or "")).strip().upper()
            or None
        ),
    )
    existing = runtime_cache.get_replay_runtime(key)
    if existing is not None and existing != value:
        raise ScenaExecutionEnvelopeError(
            "Determinism violation: replay cache value mismatch"
        )
    runtime_cache.set_replay_runtime(key, value, scope=scope)


def _safe_get_entry(hub: Any, category: str, name: str, binding_context: RuntimeBindingContext) -> Any:
    try:
        registry = hub.get_registry(category)
        getter = getattr(registry, "get_entry", None)
        if callable(getter):
            return getter(name)
        return hub.get_entry(category, name)
    except Exception as exc:
        _emit_diag(
            binding_context,
            code="X7C61",
            severity="error",
            boundary="scena_execution_binding",
            entry_id=name,
            message=f"Missing or invalid {category.rstrip('s')} reference",
            details={"category": category, "name": name, "reason": str(exc)},
        )
        raise ScenaExecutionEnvelopeError(
            f"Failed to bind {category.rstrip('s')} '{name}' for scena execution (X7C61)"
        ) from exc


def _get_scena_capabilities(hub: Any, run_id: str) -> ScenaCapabilityContract:
    scena_registry = hub.get_registry("scenas")
    caps = scena_registry.capabilities(run_id)
    if caps is None:
        return ScenaCapabilityContract()
    return caps


def _bind_category_assets(
    *,
    hub: Any,
    category: str,
    names: list[str],
    run_id: str,
    scena_required_trust: str,
    binding_context: RuntimeBindingContext,
) -> dict[str, Any]:
    bound: dict[str, Any] = {}
    for name in sorted(set(names)):
        entry = _safe_get_entry(hub, category, name, binding_context)
        _enforce_binding_policies(
            run_id=run_id,
            category=category,
            name=name,
            metadata=entry.metadata_extensions,
            scena_required_trust=scena_required_trust,
            binding_context=binding_context,
        )
        bound[name] = entry
    return bound


def _enforce_binding_policies(
    *,
    run_id: str,
    category: str,
    name: str,
    metadata: Mapping[str, Any],
    scena_required_trust: str,
    binding_context: RuntimeBindingContext,
) -> None:
    governance = _as_mapping(metadata.get("governance_contract"))
    security = _as_mapping(metadata.get("security_contract"))
    precedence = _as_mapping(metadata.get("precedence_contract"))
    federation = _as_mapping(metadata.get("federation_contract"))

    # Governance workspace and execution checks.
    if governance.get("execution_allowed") is False:
        _emit_diag(
            binding_context,
            code="X7C62",
            severity="error",
            boundary="scena_execution_binding",
            entry_id=name,
            message="Governance policy blocks execution of bound asset",
            details={"run_id": run_id, "category": category},
        )
        raise ScenaExecutionEnvelopeError(
            f"{category.rstrip('s').title()} '{name}' blocked by governance policy (X7C62)"
        )

    asset_workspace = str(governance.get("workspace_id", ""))
    if (
        binding_context.workspace_id is not None
        and asset_workspace
        and asset_workspace != binding_context.workspace_id
        and not binding_context.allow_cross_workspace
    ):
        _emit_diag(
            binding_context,
            code="X7C63",
            severity="error",
            boundary="scena_execution_binding",
            entry_id=name,
            message="Cross-workspace binding blocked by governance rules",
            details={
                "run_id": run_id,
                "category": category,
                "asset_workspace": asset_workspace,
                "request_workspace": binding_context.workspace_id,
            },
        )
        raise ScenaExecutionEnvelopeError(
            f"{category.rstrip('s').title()} '{name}' is not visible in workspace '{binding_context.workspace_id}' (X7C63)"
        )

    # Security trust and posture checks.
    trust_level = str(security.get("trust_level", "authorized")).lower()
    posture = binding_context.posture.lower()
    if (
        trust_level in {"guest", "untrusted"}
        and posture in {"strict", "high_trust"}
        and not binding_context.allow_untrusted_assets
    ):
        _emit_diag(
            binding_context,
            code="X7C64",
            severity="error",
            boundary="scena_execution_binding",
            entry_id=name,
            message="Security policy blocks untrusted asset in current posture",
            details={
                "run_id": run_id,
                "category": category,
                "trust_level": trust_level,
                "posture": binding_context.posture,
            },
        )
        raise ScenaExecutionEnvelopeError(
            f"{category.rstrip('s').title()} '{name}' is untrusted in posture '{binding_context.posture}' (X7C64)"
        )

    trust_assessment = _assess_binding_trust(
        category=category,
        name=name,
        metadata=metadata,
        scena_required_trust=scena_required_trust,
    )
    for diag in trust_assessment.diagnostics:
        _emit_diag(
            binding_context,
            code=str(diag.get("code") or "X8420"),
            severity=str(diag.get("severity") or "info"),
            boundary="scena_execution_binding",
            entry_id=name,
            message=str(diag.get("message") or "binding trust diagnostic"),
            details=dict(diag.get("details") or {"run_id": run_id, "category": category}),
        )

    security_contract = metadata.get("security_contract")
    if isinstance(security_contract, dict):
        security_contract["trust_classification"] = trust_assessment.trust_class.value
        security_contract["trust_action"] = trust_assessment.action.value
        security_contract["trust_authority"] = trust_assessment.trust_authority
        security_contract["trust_version"] = trust_assessment.trust_version
        security_contract["signature_status"] = trust_assessment.signature_status
        security_contract["provenance_hash"] = trust_assessment.provenance_hash

    if trust_assessment.action in {BindingTrustAction.BLOCK, BindingTrustAction.FAIL_CLOSED}:
        code = "X8422" if trust_assessment.action == BindingTrustAction.BLOCK else "X8423"
        raise ScenaExecutionEnvelopeError(
            f"{category.rstrip('s').title()} '{name}' blocked by trust enforcement ({code})"
        )

    scena_rank = _trust_rank_for_policy(scena_required_trust)
    binding_rank = _trust_rank_for_policy(trust_assessment.binding_trust_level)
    registry_rank = _trust_rank_for_policy(trust_assessment.registry_trust_level)
    if not (scena_rank <= binding_rank <= registry_rank):
        _emit_diag(
            binding_context,
            code="X8424",
            severity="block",
            boundary="scena_execution_binding",
            entry_id=name,
            message="Trust ordering violation (scena <= binding <= registry)",
            details={
                "run_id": run_id,
                "category": category,
                "scena_required_trust": scena_required_trust,
                "binding_trust": trust_assessment.binding_trust_level,
                "registry_trust": trust_assessment.registry_trust_level,
            },
        )
        raise ScenaExecutionEnvelopeError(
            f"{category.rstrip('s').title()} '{name}' violates trust ordering constraints (X8424)"
        )

    # Precedence conflict checks.
    precedence_conflict = bool(precedence.get("conflict") or precedence.get("conflict_detected"))
    if precedence_conflict:
        _emit_diag(
            binding_context,
            code="X7C65",
            severity="error",
            boundary="scena_execution_binding",
            entry_id=name,
            message="Precedence conflict blocks deterministic binding",
            details={"run_id": run_id, "category": category, "precedence": dict(precedence)},
        )
        raise ScenaExecutionEnvelopeError(
            f"{category.rstrip('s').title()} '{name}' has precedence conflict (X7C65)"
        )

    # Federation boundary checks.
    boundary = str(federation.get("federation_boundary", "local")).lower()
    if boundary in {"remote", "federated"} and not binding_context.allow_remote_execution:
        _emit_diag(
            binding_context,
            code="X7C66",
            severity="error",
            boundary="scena_execution_binding",
            entry_id=name,
            message="Federation policy blocks remote asset binding",
            details={"run_id": run_id, "category": category, "federation_boundary": boundary},
        )
        raise ScenaExecutionEnvelopeError(
            f"{category.rstrip('s').title()} '{name}' is remote/federated and not allowed (X7C66)"
        )


def _compute_scena_hash(
    scena_config: ScenaConfig,
    scena_metadata: Mapping[str, Any],
    scena_caps: ScenaCapabilityContract,
) -> str:
    payload = {
        "run_id": scena_config.run_id,
        "assembly_id": scena_config.assembly_id,
        "parameters_hash": scena_config.parameters_hash,
        "created_at": scena_config.created_at.isoformat(),
        "owner": scena_config.owner,
        "version": scena_config.version,
        "posture": scena_config.posture,
        "metadata_extensions": _stable_meta(scena_metadata),
        "capabilities": {
            "required_providers": sorted(scena_caps.required_providers),
            "required_personas": sorted(scena_caps.required_personas),
            "required_pipes": sorted(scena_caps.required_pipes),
            "required_posture": scena_caps.required_posture,
            "supports_streaming": scena_caps.supports_streaming,
            "input_schema": scena_caps.input_schema,
            "output_schema": scena_caps.output_schema,
        },
    }
    return canonical_hash(payload)


def _compute_registry_hash(
    *,
    run_id: str,
    scena_hash: str,
    bound_entries: Mapping[str, Any],
    posture: str,
    security_level: str,
) -> str:
    payload = {
        "run_id": run_id,
        "scena_hash": scena_hash,
        "posture": posture,
        "security_level": security_level,
        "assets": {
            key: {
                "id": entry.id,
                "category": getattr(entry.category, "value", str(entry.category)),
                "namespace": entry.namespace,
                "version": str(entry.version),
                "entry_hash": _entry_hash(entry),
            }
            for key, entry in sorted(bound_entries.items())
        },
    }
    return canonical_hash(payload)


def _entry_hash(entry: Any) -> str:
    payload = {
        "id": entry.id,
        "category": getattr(entry.category, "value", str(entry.category)),
        "namespace": entry.namespace,
        "version": str(entry.version),
        "adapter_keys": sorted(entry.adapter_config.keys()),
        "metadata": _stable_meta(entry.metadata_extensions),
    }
    return canonical_hash(payload)


# Q-M2.1-4 (x8133): hub construction stamps RegistryLifecycleMetadata with
# wall-clock timestamps. They are audit/observability data but must not
# participate in deterministic replay identity, so lifecycle stamps are
# normalised to this sentinel for hashing purposes only. The sentinel renders
# as 1970-01-01T00:00:00Z in canonical JSON, keeping hashes auditable.
_LIFECYCLE_HASH_SENTINEL = datetime(1970, 1, 1, tzinfo=timezone.utc)


def _normalise_lifecycle_stamps(value: Any) -> Any:
    """Return a hash-stable projection of governance metadata carriers.

    Q-M2.1-4 (x8133 closure determination): lifecycle stamps — authored or
    hub-stamped — must not influence deterministic identity calculations.
    Frozen dataclasses are rebuilt via ``replace`` (no mutation); the caller's
    original object is never altered. Other datetimes (e.g. authored
    ``ScenaConfig.created_at``) remain in identity by design.
    """
    try:
        if not is_dataclass(value) or isinstance(value, type):
            return value
        lifecycle = getattr(value, "lifecycle", None)
        if (
            lifecycle is None
            or not is_dataclass(lifecycle)
            or isinstance(lifecycle, type)
        ):
            return value
        if isinstance(
            getattr(lifecycle, "creation_timestamp", None), datetime
        ) and isinstance(getattr(lifecycle, "update_timestamp", None), datetime):
            return replace(
                value,
                lifecycle=replace(
                    lifecycle,
                    creation_timestamp=_LIFECYCLE_HASH_SENTINEL,
                    update_timestamp=_LIFECYCLE_HASH_SENTINEL,
                ),
            )
        return value
    except (TypeError, ValueError):
        return value


def _stable_value(value: Any) -> Any:
    """Recursively normalise hash-payload values (Q-M2.1-4 Vector 3).

    Lifecycle-stamped governance dataclasses also reach deterministic identity
    nested inside dict values (e.g. enforcement_decisions[*].replay_metadata
    .governance_contract from the admission trace snapshot); the original shallow
    Mapping branch let them pass at depth. Lifecycle-stamp normalisation now
    applies at every level.
    """
    if isinstance(value, Mapping):
        return {k: _stable_value(value[k]) for k in sorted(value)}
    return _normalise_lifecycle_stamps(value)


def _stable_meta(metadata: Mapping[str, Any]) -> dict[str, Any]:
    normalized: dict[str, Any] = {}
    for key in sorted(metadata):
        value = metadata[key]
        if key == "runtime_context":
            continue
        normalized[key] = _stable_value(value)
    return normalized


def _extract_provenance(metadata: Mapping[str, Any]) -> dict[str, Any]:
    provenance = _as_mapping(metadata.get("provenance_contract"))
    security = _as_mapping(metadata.get("security_contract"))
    precedence = _as_mapping(metadata.get("precedence_contract"))
    federation = _as_mapping(metadata.get("federation_contract"))
    return {
        "source_type": provenance.get("source_type"),
        "source_id": provenance.get("source_id"),
        "source_uri": provenance.get("source_uri"),
        "trust_level": security.get("trust_level"),
        "signature_status": security.get("signature_status"),
        "trust_authority": security.get("trust_authority") or security.get("federation_trust_anchor"),
        "trust_version": security.get("trust_version"),
        "trust_classification": security.get("trust_classification"),
        "trust_action": security.get("trust_action"),
        "precedence_layer": precedence.get("layer"),
        "federation_boundary": federation.get("federation_boundary"),
    }


def _build_runtime_binding_metadata(entry: Any) -> dict[str, Any]:
    metadata = _as_mapping(getattr(entry, "metadata_extensions", {}))
    security = _as_mapping(metadata.get("security_contract"))
    provenance = _as_mapping(metadata.get("provenance_contract"))
    return {
        "bound": True,
        "loader_trust_level": security.get("trust_level", "unknown"),
        "loader_signature_status": security.get("signature_status", "missing"),
        "loader_trust_classification": security.get("trust_classification", "unknown"),
        "loader_trust_action": security.get("trust_action", "fail_closed"),
        "loader_source_type": security.get("source_type") or provenance.get("source_type") or "unknown",
    }


# PC-4 reconciliation (determination V-C3/U-4): declared legacy-bootstrap
# designations (chorais.designation). Designation grants nothing; the binding
# trust assessment below is unchanged — only the token set's declared source is
# aligned. Trust classification outcomes are byte-identical (REAL-CHO-04).
_TRUSTED_AUTHORITIES = LEGACY_BOOTSTRAP_DESIGNATION_TOKENS
_GUEST_AUTHORITIES = frozenset({"guest-ca", "external-ca", "third-party-ca"})
_TRUST_VERSION_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")
_KNOWN_SIGNATURE = frozenset({"verified", "missing", "invalid", "unverified"})
_KNOWN_TRUST = frozenset({"trusted", "authorized", "guest", "untrusted", "unknown"})


def _assess_binding_trust(
    *,
    category: str,
    name: str,
    metadata: Mapping[str, Any],
    scena_required_trust: str,
) -> BindingTrustAssessment:
    security = _as_mapping(metadata.get("security_contract"))
    provenance = _as_mapping(metadata.get("provenance_contract"))
    federation = _as_mapping(metadata.get("federation_contract"))
    governance_raw = metadata.get("governanceMetadata")
    legacy_root_fields = [
        key
        for key in ("governance_metadata", "governanceEnvelope", "governanceProfileEnvelope")
        if key in metadata
    ]

    source_type = str(
        security.get("source_type")
        or provenance.get("source_type")
        or "unknown"
    ).strip().lower()
    registry_trust = _normalize_trust_level(security.get("trust_level") or "unknown")
    trust_authority = str(
        security.get("trust_authority")
        or security.get("federation_trust_anchor")
        or federation.get("trust_anchor")
        or ""
    ).strip().lower()
    signature_status = str(security.get("signature_status") or "missing").strip().lower()
    # P0 replay/bind/registry remediation: trust binding must not consult the
    # legacy version_contract.schema_version fallback.
    trust_version = str(security.get("trust_version") or "").strip()
    canonical_governance: Mapping[str, Any] | None = None
    governed_flow = governance_raw is not None

    provenance_chain = _canonical_provenance_chain(provenance)
    provenance_hash = canonical_hash({"chain": list(provenance_chain)})
    recorded_hash = str(
        provenance.get("provenance_chain_hash")
        or provenance.get("chain_hash")
        or ""
    ).strip()

    diagnostics: list[dict[str, Any]] = []
    missing = False
    invalid = False

    # P0-Trust trust-binding remediation: enforce canonical-only governance
    # metadata and reject legacy envelope/schema mirrors.
    if legacy_root_fields:
        invalid = True
        diagnostics.append(
            {
                "code": "X8436",
                "severity": "block",
                "message": "Legacy governance fields are not allowed in binding metadata",
                "details": {
                    "category": category,
                    "entry": name,
                    "legacy_fields": sorted(legacy_root_fields),
                },
            }
        )

    if governed_flow and not isinstance(governance_raw, Mapping):
        invalid = True
        diagnostics.append(
            {
                "code": "X8437",
                "severity": "block",
                "message": "governanceMetadata must be a mapping for governed bindings",
                "details": {"category": category, "entry": name},
            }
        )
    elif isinstance(governance_raw, Mapping):
        legacy_governance_fields = list(find_legacy_governance_fields(governance_raw))
        if "governanceProfileEnvelope" in governance_raw:
            legacy_governance_fields.append("governanceProfileEnvelope")
        if legacy_governance_fields:
            invalid = True
            diagnostics.append(
                {
                    "code": "X8438",
                    "severity": "block",
                    "message": "Legacy governance metadata fields are not allowed for governed bindings",
                    "details": {
                        "category": category,
                        "entry": name,
                        "legacy_fields": sorted(set(legacy_governance_fields)),
                    },
                }
            )
        else:
            try:
                canonical_governance = ensure_canonical_governance_metadata(
                    governance_raw,
                    context=f"execution_envelope.binding:{category}:{name}",
                )
            except ValueError as exc:
                invalid = True
                diagnostics.append(
                    {
                        "code": "X8439",
                        "severity": "block",
                        "message": "Invalid canonical governance metadata for governed binding",
                        "details": {
                            "category": category,
                            "entry": name,
                            "error": str(exc),
                        },
                    }
                )

    governance_schema_version = ""
    if canonical_governance is not None:
        governance_schema_version = str(canonical_governance.get("governance_schema_version") or "").strip()
    if governed_flow and not governance_schema_version:
        missing = True
        diagnostics.append(
            {
                "code": "X8435",
                "severity": "block",
                "message": "Governed binding missing governance_schema_version",
                "details": {"category": category, "entry": name},
            }
        )
    elif governance_schema_version:
        try:
            parse_governance_schema_version(governance_schema_version)
            assert_governance_schema_compatible(
                runtime_version=RUNTIME_GOVERNANCE_SCHEMA_VERSION,
                artifact_version=governance_schema_version,
            )
        except ValueError as exc:
            invalid = True
            diagnostics.append(
                {
                    "code": "X8440",
                    "severity": "block",
                    "message": "Governance schema version is invalid or incompatible",
                    "details": {
                        "category": category,
                        "entry": name,
                        "governance_schema_version": governance_schema_version,
                        "error": str(exc),
                    },
                }
            )

    if signature_status not in _KNOWN_SIGNATURE:
        signature_status = "invalid"
        invalid = True

    if signature_status in {"missing", "unverified"}:
        missing = True
        diagnostics.append(
            {
                "code": "X8427",
                "severity": "block",
                "message": "Trust signature missing/unverified for bound asset",
                "details": {"category": category, "entry": name, "signature_status": signature_status},
            }
        )
    elif signature_status == "invalid":
        invalid = True
        diagnostics.append(
            {
                "code": "X8426",
                "severity": "block",
                "message": "Trust signature invalid for bound asset",
                "details": {"category": category, "entry": name},
            }
        )

    if not provenance_chain:
        missing = True
        diagnostics.append(
            {
                "code": "X8428",
                "severity": "block",
                "message": "Trust provenance chain missing for bound asset",
                "details": {"category": category, "entry": name},
            }
        )

    if recorded_hash and recorded_hash != provenance_hash:
        invalid = True
        diagnostics.append(
            {
                "code": "X8429",
                "severity": "block",
                "message": "Trust provenance divergence detected",
                "details": {
                    "category": category,
                    "entry": name,
                    "expected": recorded_hash,
                    "actual": provenance_hash,
                },
            }
        )

    if registry_trust not in _KNOWN_TRUST:
        invalid = True
        diagnostics.append(
            {
                "code": "X8430",
                "severity": "error",
                "message": "Trust metadata contains invalid trust_level",
                "details": {"category": category, "entry": name, "trust_level": registry_trust},
            }
        )

    if source_type == "unknown":
        missing = True
        diagnostics.append(
            {
                "code": "X8431",
                "severity": "block",
                "message": "Trust metadata missing source_type",
                "details": {"category": category, "entry": name},
            }
        )

    if not trust_version:
        missing = True
        diagnostics.append(
            {
                "code": "X8432",
                "severity": "block",
                "message": "Trust metadata missing trust/version field",
                "details": {"category": category, "entry": name},
            }
        )
    elif not _TRUST_VERSION_PATTERN.match(trust_version):
        invalid = True
        diagnostics.append(
            {
                "code": "X8433",
                "severity": "error",
                "message": "Trust metadata version is not semver",
                "details": {"category": category, "entry": name, "trust_version": trust_version},
            }
        )

    trust_compatibility = str(security.get("trust_compatibility") or "compatible").strip().lower()
    if trust_compatibility not in {"compatible", "strict", "permissive"}:
        invalid = True
        diagnostics.append(
            {
                "code": "X8434",
                "severity": "error",
                "message": "Trust compatibility metadata is invalid",
                "details": {"category": category, "entry": name, "trust_compatibility": trust_compatibility},
            }
        )
    elif trust_compatibility != "compatible":
        invalid = True
        diagnostics.append(
            {
                "code": "X8435",
                "severity": "block",
                "message": "Trust compatibility mismatch for bound asset",
                "details": {"category": category, "entry": name, "trust_compatibility": trust_compatibility},
            }
        )

    trust_class = BindingTrustClass.UNKNOWN
    action = BindingTrustAction.FAIL_CLOSED
    binding_trust = "unknown"

    if invalid:
        trust_class = BindingTrustClass.UNTRUSTED
        action = BindingTrustAction.BLOCK
        binding_trust = "untrusted"
    elif missing:
        trust_class = BindingTrustClass.UNKNOWN
        action = BindingTrustAction.FAIL_CLOSED
        binding_trust = "unknown"
    elif signature_status == "verified" and trust_authority in _TRUSTED_AUTHORITIES:
        trust_class = BindingTrustClass.TRUSTED
        action = BindingTrustAction.ACCEPT
        binding_trust = "trusted"
        diagnostics.append(
            {
                "code": "X8420",
                "severity": "info",
                "message": "Bound asset accepted with trusted posture",
                "details": {"category": category, "entry": name, "trust_authority": trust_authority},
            }
        )
    elif signature_status == "verified" and trust_authority in _GUEST_AUTHORITIES:
        trust_class = BindingTrustClass.GUEST
        action = BindingTrustAction.WARN
        binding_trust = "guest"
        diagnostics.append(
            {
                "code": "X8421",
                "severity": "warn",
                "message": "Bound asset accepted with guest posture",
                "details": {"category": category, "entry": name, "trust_authority": trust_authority},
            }
        )
    else:
        trust_class = BindingTrustClass.UNTRUSTED
        action = BindingTrustAction.BLOCK
        binding_trust = "untrusted"
        diagnostics.append(
            {
                "code": "X8422",
                "severity": "block",
                "message": "Bound asset rejected as untrusted",
                "details": {"category": category, "entry": name, "trust_authority": trust_authority or "unknown"},
            }
        )

    required_rank = _trust_rank_for_policy(scena_required_trust)
    binding_rank = _trust_rank_for_policy(binding_trust)
    if binding_rank < required_rank and action in {BindingTrustAction.ACCEPT, BindingTrustAction.WARN}:
        trust_class = BindingTrustClass.UNTRUSTED
        action = BindingTrustAction.BLOCK
        diagnostics.append(
            {
                "code": "X8425",
                "severity": "block",
                "message": "Binding trust does not meet scena trust requirement",
                "details": {
                    "category": category,
                    "entry": name,
                    "required": scena_required_trust,
                    "binding": binding_trust,
                },
            }
        )

    if governed_flow and (missing or invalid):
        raise GovernanceValidationError(
            f"Governed binding '{category}:{name}' failed canonical governance validation"
        )

    return BindingTrustAssessment(
        trust_class=trust_class,
        action=action,
        binding_trust_level=binding_trust,
        registry_trust_level=registry_trust,
        signature_status=signature_status,
        trust_authority=trust_authority or "unknown",
        trust_version=trust_version,
        provenance_chain=provenance_chain,
        provenance_hash=provenance_hash,
        diagnostics=tuple(sorted(diagnostics, key=lambda item: str(item.get("code", "")))),
    )


def _canonical_provenance_chain(provenance: Mapping[str, Any]) -> tuple[str, ...]:
    chain_value = provenance.get("provenance_chain")
    if isinstance(chain_value, str):
        text = chain_value.strip()
        if text:
            return (text,)
    if isinstance(chain_value, (list, tuple)):
        normalized = [str(item).strip() for item in chain_value if str(item).strip()]
        return tuple(sorted(set(normalized)))

    source_lineage = provenance.get("source_lineage")
    if isinstance(source_lineage, (list, tuple)):
        normalized = [str(item).strip() for item in source_lineage if str(item).strip()]
        if normalized:
            return tuple(sorted(set(normalized)))

    source_id = str(provenance.get("source_id") or "").strip()
    if source_id:
        return (source_id,)
    return ()


def _normalize_trust_level(value: Any) -> str:
    raw = str(value or "").strip().lower()
    if raw in {"trusted", "high_trust", "authorized", "partner", "external"}:
        return "trusted"
    if raw in {"guest", "permissive", "open"}:
        return "guest"
    if raw in {"untrusted", "blocked", "deny"}:
        return "untrusted"
    if raw == "unknown" or raw == "":
        return "unknown"
    return raw


def _trust_rank_for_policy(level: str) -> int:
    normalized = _normalize_trust_level(level)
    return {
        "unknown": -1,
        "untrusted": 0,
        "guest": 1,
        "trusted": 2,
    }.get(normalized, -1)


def _collect_binding_trust_posture(
    *,
    provider_entries: Mapping[str, Any],
    persona_entries: Mapping[str, Any],
    pipe_entries: Mapping[str, Any],
    scena_required_trust: str,
) -> dict[str, Any]:
    assets = {
        **{f"provider:{name}": entry for name, entry in provider_entries.items()},
        **{f"persona:{name}": entry for name, entry in persona_entries.items()},
        **{f"pipe:{name}": entry for name, entry in pipe_entries.items()},
    }
    asset_trust_levels: dict[str, str] = {}
    trust_provenance: list[str] = []
    binding_rank = 2
    registry_rank = 2

    for asset_key in sorted(assets):
        category, name = asset_key.split(":", 1)
        metadata = _as_mapping(getattr(assets[asset_key], "metadata_extensions", {}))
        assessed = _assess_binding_trust(
            category=category,
            name=name,
            metadata=metadata,
            scena_required_trust=scena_required_trust,
        )
        asset_trust_levels[asset_key] = assessed.binding_trust_level
        asset_trust_levels.setdefault(name, assessed.binding_trust_level)
        binding_rank = min(binding_rank, _trust_rank_for_policy(assessed.binding_trust_level))
        registry_rank = min(registry_rank, _trust_rank_for_policy(assessed.registry_trust_level))
        trust_provenance.append(assessed.provenance_hash)

    binding_trust = "trusted" if binding_rank >= 2 else "guest" if binding_rank == 1 else "untrusted"
    registry_trust = "trusted" if registry_rank >= 2 else "guest" if registry_rank == 1 else "untrusted"
    return {
        "scena_required_trust": _normalize_trust_level(scena_required_trust),
        "binding_trust_level": binding_trust,
        "registry_trust_level": registry_trust,
        "asset_trust_levels": dict(sorted(asset_trust_levels.items())),
        "trust_provenance": tuple(sorted(set(trust_provenance))),
    }


def _as_mapping(value: Any) -> Mapping[str, Any]:
    if isinstance(value, Mapping):
        return value
    return {}


def _emit_diag(
    ctx: RuntimeBindingContext,
    *,
    code: str,
    severity: str,
    boundary: str,
    entry_id: str,
    message: str,
    details: dict[str, Any],
) -> None:
    if ctx.attach_diagnostic is None:
        return
    ctx.attach_diagnostic(
        {
            "code": code,
            "severity": severity,
            "boundary": boundary,
            "category": "scenas",
            "entry_id": entry_id,
            "message": message,
            "details": details,
        }
    )


def _run_admission_for_envelope(
    *,
    run_id: str,
    binding_context: RuntimeBindingContext,
    metadata_extensions: Mapping[str, Any],
) -> None:
    admission_result = run_admission_gate_with_decision_log(
        call_site="envelope",
        category="scenas",
        entry_name=run_id,
        metadata=metadata_extensions,
        extra_context={
            "workspace_id": binding_context.workspace_id,
        },
    )
    if admission_result.allowed:
        return

    for diagnostic in admission_result.diagnostics:
        _emit_diag(
            binding_context,
            code=str(diagnostic.get("code") or admission_result.enforcement_code),
            severity=str(diagnostic.get("severity") or "block"),
            boundary="runtime_admission",
            entry_id=run_id,
            message=str(diagnostic.get("message") or admission_result.reason),
            details=dict(_as_mapping(diagnostic)),
        )

    raise ScenaExecutionEnvelopeError(
        f"admission gate blocked scena execution ({admission_result.enforcement_code}) reason={admission_result.reason}"
    )


def _validate_admission_replay(envelope: ScenaExecutionEnvelope) -> None:
    try:
        validate_admission_replay_oracle(
            enforcement_decisions=list(envelope.enforcement_decisions),
            enforcement_diagnostics=list(envelope.enforcement_diagnostics),
        )
    except ValueError as exc:
        raise ScenaExecutionEnvelopeError(str(exc)) from exc
