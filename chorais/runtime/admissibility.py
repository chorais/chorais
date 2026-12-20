"""Runtime Admissibility Engine (RAE) — X.5.8.1

Implements the RuntimeAdmissibilityEngine responsible for determining whether
a persona, cluster, assembly, chorus, or scena may execute under a given
Runtime Governance Envelope (RGE).

This is the runtime equivalent of compile-time governance validation (X.5.7),
but with runtime ceilings, provider capabilities, overrides, and audit surfaces.
"""

from __future__ import annotations

import hashlib
import json
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any, Mapping, TYPE_CHECKING
from chord.ir.types import GovernanceEnvelopeIR, ValueIR

# WS-7 M1 (DP-1, commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-...-01 §9):
# additive governance-evidence carriage on the RAE decision. Both imports are
# cycle-safe: runtime_classes is a leaf contract module and
# accepted_output_journal imports only stdlib plus execution_identity.
from .accepted_output_journal import output_digest
from .runtime_classes import governance_evidence_record, governance_policy_attribution

if TYPE_CHECKING:
    from chord.ir.effective_builder import GovernanceDiagnostic as _GovernanceDiagnostic


def GovernanceDiagnostic(*args: Any, **kwargs: Any) -> Any:
    from chord.ir.effective_builder import GovernanceDiagnostic as _GovernanceDiagnostic

    return _GovernanceDiagnostic(*args, **kwargs)


#: Fixed logical epoch for deterministic audit timestamps (RA-24).
#: Audit timestamps are derived from a per-engine logical clock rather than
#: wall-clock so that admissibility diagnostics are reproducible across replays.
_LOGICAL_EPOCH = datetime(2026, 1, 1, tzinfo=timezone.utc)
_LOGICAL_STEP = timedelta(milliseconds=1)


def _logical_timestamp(tick: int) -> datetime:
    """Return a deterministic logical timestamp for the given tick (RA-24)."""
    return _LOGICAL_EPOCH + tick * _LOGICAL_STEP


@dataclass(frozen=True, slots=True)
class RuntimeCeilings:
    """Runtime governance ceilings — maximum allowances for execution.
    
    All fields are inclusive upper bounds. If a requirement exceeds any ceiling,
    admissibility is denied. Zero means no execution allowed. Negative values forbidden.
    
    Structure defined in X.5.8.0; enforcement implemented in X.5.8.2.
    """
    max_recursion_depth: int = 10
    max_persona_hops: int = 5
    max_cluster_fanout: int = 50
    max_assembly_depth: int = 10
    max_chorus_concurrency: int = 50
    max_scena_parallelism: int = 20
    max_active_tasks: int = 1000
    max_spawned_personas: int = 100
    max_spawned_clusters: int = 50


@dataclass(frozen=True, slots=True)
class ProviderCapabilityEnvelope:
    """Provider capability constraints for runtime selection and execution.

    Empty tuples mean no capability is allowed for that surface.
    Values are normalized to deterministic sorted tuples.
    """
    allowed_providers: tuple[str, ...] = field(default_factory=tuple)
    allowed_model_families: tuple[str, ...] = field(default_factory=tuple)
    allowed_model_versions: tuple[str, ...] = field(default_factory=tuple)
    allowed_tool_classes: tuple[str, ...] = field(default_factory=tuple)
    allowed_tool_capabilities: tuple[str, ...] = field(default_factory=tuple)
    allowed_memory_types: tuple[str, ...] = field(default_factory=tuple)
    allowed_embedding_providers: tuple[str, ...] = field(default_factory=tuple)
    allowed_external_api_classes: tuple[str, ...] = field(default_factory=tuple)
    allowed_plugin_compatibility_classes: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        object.__setattr__(self, "allowed_providers", _sorted_unique(self.allowed_providers))
        object.__setattr__(self, "allowed_model_families", _sorted_unique(self.allowed_model_families))
        object.__setattr__(self, "allowed_model_versions", _sorted_unique(self.allowed_model_versions))
        object.__setattr__(self, "allowed_tool_classes", _sorted_unique(self.allowed_tool_classes))
        object.__setattr__(self, "allowed_tool_capabilities", _sorted_unique(self.allowed_tool_capabilities))
        object.__setattr__(self, "allowed_memory_types", _sorted_unique(self.allowed_memory_types))
        object.__setattr__(self, "allowed_embedding_providers", _sorted_unique(self.allowed_embedding_providers))
        object.__setattr__(self, "allowed_external_api_classes", _sorted_unique(self.allowed_external_api_classes))
        object.__setattr__(
            self,
            "allowed_plugin_compatibility_classes",
            _sorted_unique(self.allowed_plugin_compatibility_classes),
        )


def _sorted_unique(values: tuple[str, ...] | list[str] | set[str]) -> tuple[str, ...]:
    return tuple(sorted(set(values)))


@dataclass(frozen=True, slots=True)
class WorkspaceRuntimeDefaults:
    """Workspace-level runtime governance defaults.
    
    Provides base policy that scena/operator overrides may not exceed.
    Merge precedence: Registry ceilings → Workspace defaults → Scena overrides → Operator overrides.
    """
    ceilings: RuntimeCeilings = field(default_factory=RuntimeCeilings)
    provider_capabilities: ProviderCapabilityEnvelope = field(default_factory=ProviderCapabilityEnvelope)
    allow_unsafe_operations: bool = False
    require_audit_logging: bool = True


@dataclass(frozen=True, slots=True)
class ScenaRuntimeOverrides:
    """Scena-level governance overrides.
    
    Must not exceed workspace defaults or registry ceilings.
    Allows individual scena to tighten (not expand) runtime policy.
    """
    ceilings: RuntimeCeilings | None = None
    provider_capabilities: ProviderCapabilityEnvelope | None = None


@dataclass(frozen=True, slots=True)
class OperatorRuntimeOverrides:
    """Operator-level governance overrides.
    
    Must not exceed registry ceilings.
    Logged and auditable.
    """
    ceilings: RuntimeCeilings | None = None
    provider_capabilities: ProviderCapabilityEnvelope | None = None


@dataclass(frozen=True, slots=True)
class RuntimeAuditMetadata:
    """Audit metadata attached to RGE.
    
    Traces provenance, override sources, and policy decisions.
    """
    created_at: datetime = field(default_factory=lambda: _LOGICAL_EPOCH)
    created_by: str = ""
    policy_source: str = ""  # "registry", "workspace", "operator"
    override_history: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True, slots=True)
class RuntimeGovernanceEnvelope:
    """Runtime Governance Envelope (RGE) — executable runtime policy.
    
    Defines what entities are allowed to execute in a given runtime context.
    Computed at scena entry by merging:
      1. Registry ceilings (hardest constraint)
      2. Workspace defaults
      3. Scena overrides
      4. Operator overrides
    
    The RGE is compared against EffectiveIR.governance via the admissibility relation:
        EffectiveIR.governance ≤ RGE
    
    This means every required field in EffectiveIR must be allowed by RGE.
    """
    runtime_version: str
    ceilings: RuntimeCeilings
    provider_capabilities: ProviderCapabilityEnvelope
    workspace_defaults: WorkspaceRuntimeDefaults
    scena_overrides: ScenaRuntimeOverrides
    operator_overrides: OperatorRuntimeOverrides
    audit: RuntimeAuditMetadata


@dataclass(slots=True)
class AdmissibilityResult:
    """Result of an admissibility check.
    
    - allowed=true: execution may proceed.
    - allowed=false: execution must abort; reasons explain why.
    - envelope_hash: deterministic hash of (EffectiveIR.governance, RGE)
      used for audit and replay.
    - evaluated_at: UTC timestamp of evaluation.
    """
    allowed: bool
    reasons: list[GovernanceDiagnostic] = field(default_factory=list)
    envelope_hash: str = ""
    evaluated_at: datetime = field(default_factory=lambda: _LOGICAL_EPOCH)


@dataclass(slots=True)
class RuntimeIdentityEnvelope:
    execution_id: str
    scena_id: str
    workspace_id: str
    initiator_identity: str
    owner_identity: str
    effective_execution_identity: str
    operator_id: str | None
    persona_id: str | None
    cluster_id: str | None
    assembly_id: str | None
    chorus_id: str | None
    timestamp_started: datetime

    def __setattr__(self, name: str, value: object) -> None:
        if name == "initiator_identity" and hasattr(self, "initiator_identity"):
            current = getattr(self, "initiator_identity")
            if current != value:
                raise AttributeError("initiator_identity is immutable")
        object.__setattr__(self, name, value)

    def transfer_ownership(
        self,
        *,
        new_owner_identity: str,
        new_effective_execution_identity: str | None = None,
    ) -> None:
        self.owner_identity = new_owner_identity
        if new_effective_execution_identity is not None:
            self.effective_execution_identity = new_effective_execution_identity

    def set_effective_execution_identity(self, identity: str) -> None:
        self.effective_execution_identity = identity


@dataclass(frozen=True, slots=True)
class ProviderSelectionRecord:
    provider: str | None
    model_family: str | None
    model_version: str | None
    tool_classes: tuple[str, ...]
    tool_capabilities: tuple[str, ...]
    memory_type: str | None
    embedding_provider: str | None
    external_api_class: str | None
    plugin_compatibility_class: str | None


@dataclass(frozen=True, slots=True)
class CeilingStateRecord:
    recursion_depth: int
    persona_hops: int
    cluster_fanout: int
    assembly_depth: int
    chorus_concurrency: int
    scena_parallelism: int
    active_tasks: int
    spawned_personas: int
    spawned_clusters: int


@dataclass(frozen=True, slots=True)
class RuntimeAuditEvent:
    timestamp: datetime
    event_type: str
    details: dict[str, object]


@dataclass(frozen=True, slots=True)
class RuntimeFailure:
    code: str
    message: str
    fatal: bool
    stage: str
    diagnostics: tuple[GovernanceDiagnostic, ...] = field(default_factory=tuple)


@dataclass(frozen=True, slots=True)
class OperationalError:
    code: str
    message: str
    retryable: bool
    retry_count: int
    backoff_seconds: int


@dataclass(frozen=True, slots=True)
class RuntimeStasisEvent:
    reason: str
    retry_at: datetime
    backoff_seconds: int


@dataclass(frozen=True, slots=True)
class ExecutionTraceGovernanceOverlay:
    rge_hash: str
    effective_ir_hash: str
    admissibility_decision: bool
    diagnostics: tuple[GovernanceDiagnostic, ...]


@dataclass(frozen=True, slots=True)
class RuntimeAuditRecord:
    execution_id: str
    rge_hash: str
    effective_ir_hash: str
    admissibility: AdmissibilityResult
    provider_selection: ProviderSelectionRecord
    ceiling_state: CeilingStateRecord
    identity: RuntimeIdentityEnvelope
    events: tuple[RuntimeAuditEvent, ...]
    provenance_hash: str = ""


@dataclass(slots=True)
class ExecutionContextEnvelope:
    """Execution Context Envelope (ECE) — pairing of governance structures.
    
    Bundles the EffectiveIR governance envelope (requirements) with
    the RGE (allowances) and the admissibility decision.
    """
    rge: RuntimeGovernanceEnvelope
    effective_ir_governance: GovernanceEnvelopeIR
    admissibility: AdmissibilityResult


@dataclass(slots=True)
class RuntimeContext:
    """Runtime Execution Context — tracks current execution state and limits.
    
    Used by CeilingEvaluationEngine to enforce safety limits during execution.
    All fields represent current runtime state (not upper bounds).
    """
    recursion_depth: int = 0
    persona_hop_count: int = 0
    cluster_fanout: int = 0
    assembly_depth: int = 0
    concurrent_assemblies: int = 0
    parallel_choruses: int = 0
    active_task_count: int = 0
    spawned_persona_count: int = 0
    spawned_cluster_count: int = 0
    selected_provider: str | None = None
    selected_model_family: str | None = None
    selected_model_version: str | None = None
    selected_tool_classes: tuple[str, ...] = field(default_factory=tuple)
    selected_tool_capabilities: tuple[str, ...] = field(default_factory=tuple)
    selected_memory_type: str | None = None
    selected_embedding_provider: str | None = None
    selected_external_api_class: str | None = None
    selected_plugin_compatibility_class: str | None = None
    owner_identity_active: bool = True
    effective_execution_identity_active: bool = True
    permissions_epoch: int = 0
    workspace_governance_epoch: int = 0
    provider_capability_epoch: int = 0
    scena_override_epoch: int = 0
    retry_count: int = 0
    max_retries: int = 3


class ProviderCapabilityEvaluationEngine:
    """Provider capability evaluation engine for runtime provider safety enforcement."""

    def __init__(self) -> None:
        self.events: list[RuntimeAuditEvent] = []
        self._logical_tick = 0

    def _next_audit_timestamp(self) -> datetime:
        ts = _logical_timestamp(self._logical_tick)
        self._logical_tick += 1
        return ts

    def evaluate_provider_capabilities(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
    ) -> list[GovernanceDiagnostic]:
        self.events = []
        diagnostics: list[GovernanceDiagnostic] = []

        self._resolve_deterministic_selection(
            effective_ir_governance=effective_ir_governance,
            rge=rge,
            runtime_context=runtime_context,
        )

        self.events.append(
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="provider_selected",
                details={
                    "provider": runtime_context.selected_provider,
                    "model_family": runtime_context.selected_model_family,
                    "model_version": runtime_context.selected_model_version,
                    "tool_classes": list(runtime_context.selected_tool_classes),
                    "tool_capabilities": list(runtime_context.selected_tool_capabilities),
                    "memory_type": runtime_context.selected_memory_type,
                    "embedding_provider": runtime_context.selected_embedding_provider,
                    "external_api_class": runtime_context.selected_external_api_class,
                    "plugin_compatibility_class": runtime_context.selected_plugin_compatibility_class,
                },
            )
        )

        provider_diag = self._check_provider_allowed(runtime_context, rge)
        if provider_diag is not None:
            diagnostics.append(provider_diag)
            self._emit_violation_event(provider_diag)

        family_diag = self._check_model_family_allowed(runtime_context, rge)
        if family_diag is not None:
            diagnostics.append(family_diag)
            self._emit_violation_event(family_diag)

        version_diag = self._check_model_version_allowed(runtime_context, rge)
        if version_diag is not None:
            diagnostics.append(version_diag)
            self._emit_violation_event(version_diag)

        for diag in self._check_tool_classes_allowed(runtime_context, rge):
            diagnostics.append(diag)
            self._emit_violation_event(diag)
        for diag in self._check_tool_capabilities_allowed(runtime_context, rge):
            diagnostics.append(diag)
            self._emit_violation_event(diag)

        memory_diag = self._check_memory_type_allowed(runtime_context, rge)
        if memory_diag is not None:
            diagnostics.append(memory_diag)
            self._emit_violation_event(memory_diag)

        embedding_diag = self._check_embedding_provider_allowed(runtime_context, rge)
        if embedding_diag is not None:
            diagnostics.append(embedding_diag)
            self._emit_violation_event(embedding_diag)

        api_diag = self._check_external_api_class_allowed(runtime_context, rge)
        if api_diag is not None:
            diagnostics.append(api_diag)
            self._emit_violation_event(api_diag)

        plugin_diag = self._check_plugin_compatibility_class_allowed(runtime_context, rge)
        if plugin_diag is not None:
            diagnostics.append(plugin_diag)
            self._emit_violation_event(plugin_diag)

        return diagnostics

    def _resolve_deterministic_selection(
        self,
        *,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
    ) -> None:
        """Resolve unset provider surfaces deterministically from effective runtime envelope.

        This does not perform fallback for explicit invalid selections. If a selection is
        provided and invalid, diagnostics will be emitted by capability checks.
        """
        caps = rge.provider_capabilities
        required_caps = RuntimeAdmissibilityEngine._to_string_set(
            effective_ir_governance.compatibility.get("required_tool_capabilities")
        )

        if runtime_context.selected_provider is None and caps.allowed_providers:
            runtime_context.selected_provider = caps.allowed_providers[0]
        if runtime_context.selected_model_family is None and caps.allowed_model_families:
            runtime_context.selected_model_family = caps.allowed_model_families[0]
        if runtime_context.selected_model_version is None and caps.allowed_model_versions:
            runtime_context.selected_model_version = caps.allowed_model_versions[0]
        if runtime_context.selected_memory_type is None and caps.allowed_memory_types:
            runtime_context.selected_memory_type = caps.allowed_memory_types[0]
        if runtime_context.selected_embedding_provider is None and caps.allowed_embedding_providers:
            runtime_context.selected_embedding_provider = caps.allowed_embedding_providers[0]
        if runtime_context.selected_external_api_class is None and caps.allowed_external_api_classes:
            runtime_context.selected_external_api_class = caps.allowed_external_api_classes[0]
        if (
            runtime_context.selected_plugin_compatibility_class is None
            and caps.allowed_plugin_compatibility_classes
        ):
            runtime_context.selected_plugin_compatibility_class = (
                caps.allowed_plugin_compatibility_classes[0]
            )

        runtime_context.selected_tool_classes = tuple(sorted(set(runtime_context.selected_tool_classes)))
        if runtime_context.selected_tool_capabilities:
            runtime_context.selected_tool_capabilities = tuple(
                sorted(set(runtime_context.selected_tool_capabilities))
            )
        elif required_caps:
            runtime_context.selected_tool_capabilities = tuple(sorted(required_caps))

    def _emit_violation_event(self, diagnostic: GovernanceDiagnostic) -> None:
        self.events.append(
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="provider_capability_violation",
                details={
                    "code": diagnostic.code,
                    "details": diagnostic.details,
                },
            )
        )

    def _check_provider_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        selected = runtime_context.selected_provider
        allowed = rge.provider_capabilities.allowed_providers
        if selected is not None and selected not in allowed:
            return _provider_capability_diagnostic(
                code="runtime_provider_capabilities.provider_not_allowed",
                field="allowed_providers",
                expected=list(allowed),
                actual=selected,
            )
        return None

    def _check_model_family_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        selected = runtime_context.selected_model_family
        allowed = rge.provider_capabilities.allowed_model_families
        if selected is not None and selected not in allowed:
            return _provider_capability_diagnostic(
                code="runtime_provider_capabilities.model_family_not_allowed",
                field="allowed_model_families",
                expected=list(allowed),
                actual=selected,
            )
        return None

    def _check_model_version_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        selected = runtime_context.selected_model_version
        allowed = rge.provider_capabilities.allowed_model_versions
        if selected is not None and selected not in allowed:
            return _provider_capability_diagnostic(
                code="runtime_provider_capabilities.model_version_not_allowed",
                field="allowed_model_versions",
                expected=list(allowed),
                actual=selected,
            )
        return None

    def _check_tool_classes_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> list[GovernanceDiagnostic]:
        allowed = set(rge.provider_capabilities.allowed_tool_classes)
        diagnostics: list[GovernanceDiagnostic] = []
        for tool_class in sorted(set(runtime_context.selected_tool_classes)):
            if tool_class not in allowed:
                diagnostics.append(
                    _provider_capability_diagnostic(
                        code="runtime_provider_capabilities.tool_class_not_allowed",
                        field="allowed_tool_classes",
                        expected=sorted(allowed),
                        actual=tool_class,
                    )
                )
        return diagnostics

    def _check_tool_capabilities_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> list[GovernanceDiagnostic]:
        allowed = set(rge.provider_capabilities.allowed_tool_capabilities)
        diagnostics: list[GovernanceDiagnostic] = []
        for capability in sorted(set(runtime_context.selected_tool_capabilities)):
            if capability not in allowed:
                diagnostics.append(
                    _provider_capability_diagnostic(
                        code="runtime_provider_capabilities.tool_capability_not_allowed",
                        field="allowed_tool_capabilities",
                        expected=sorted(allowed),
                        actual=capability,
                    )
                )
        return diagnostics

    def _check_memory_type_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        selected = runtime_context.selected_memory_type
        allowed = rge.provider_capabilities.allowed_memory_types
        if selected is not None and selected not in allowed:
            return _provider_capability_diagnostic(
                code="runtime_provider_capabilities.memory_type_not_allowed",
                field="allowed_memory_types",
                expected=list(allowed),
                actual=selected,
            )
        return None

    def _check_embedding_provider_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        selected = runtime_context.selected_embedding_provider
        allowed = rge.provider_capabilities.allowed_embedding_providers
        if selected is not None and selected not in allowed:
            return _provider_capability_diagnostic(
                code="runtime_provider_capabilities.embedding_provider_not_allowed",
                field="allowed_embedding_providers",
                expected=list(allowed),
                actual=selected,
            )
        return None

    def _check_external_api_class_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        selected = runtime_context.selected_external_api_class
        allowed = rge.provider_capabilities.allowed_external_api_classes
        if selected is not None and selected not in allowed:
            return _provider_capability_diagnostic(
                code="runtime_provider_capabilities.external_api_class_not_allowed",
                field="allowed_external_api_classes",
                expected=list(allowed),
                actual=selected,
            )
        return None

    def _check_plugin_compatibility_class_allowed(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        selected = runtime_context.selected_plugin_compatibility_class
        allowed = rge.provider_capabilities.allowed_plugin_compatibility_classes
        if selected is not None and selected not in allowed:
            return _provider_capability_diagnostic(
                code="runtime_provider_capabilities.plugin_compatibility_class_not_allowed",
                field="allowed_plugin_compatibility_classes",
                expected=list(allowed),
                actual=selected,
            )
        return None


def _provider_capability_diagnostic(
    *,
    code: str,
    field: str,
    expected: list[str],
    actual: str,
) -> GovernanceDiagnostic:
    return GovernanceDiagnostic(
        code=code,
        message=f"Provider capability violation for {field}: {actual!r} not allowed",
        stage="runtime_provider_capabilities",
        entity_kind="execution",
        entity_name_version="<runtime>",
        source_file="<runtime>",
        source_span="<runtime>",
        profiles=(),
        posture_ref=None,
        details={
            "field": field,
            "expected": expected,
            "actual": actual,
        },
    )


# ECOS-A WU-3D D3: authoritative recovery-action vocabulary, assimilated from
# the dormant recovery-engine ladder so the vocabulary has one authority.
# Alignment with RuntimeFailureSemanticsEngine (documented, not behavioural):
#   FAIL_STOP                     <-> governance-fatal codes (terminal)
#   DETERMINISTIC_RETRY           <-> operational retryable prefixes
#   DETERMINISTIC_FALLBACK_ROUTE  <-> provider fallback classes
#   COMPENSATING_ACTIONS_ONLY     <-> compensation-required outcomes
RECOVERY_ACTION_FAIL_STOP = "FAIL_STOP"
RECOVERY_ACTION_DETERMINISTIC_FALLBACK_ROUTE = "DETERMINISTIC_FALLBACK_ROUTE"
RECOVERY_ACTION_DETERMINISTIC_RETRY = "DETERMINISTIC_RETRY"
RECOVERY_ACTION_COMPENSATING_ACTIONS_ONLY = "COMPENSATING_ACTIONS_ONLY"

RECOVERY_ACTION_LADDER: tuple[str, ...] = (
    RECOVERY_ACTION_FAIL_STOP,
    RECOVERY_ACTION_DETERMINISTIC_FALLBACK_ROUTE,
    RECOVERY_ACTION_DETERMINISTIC_RETRY,
    RECOVERY_ACTION_COMPENSATING_ACTIONS_ONLY,
)


class RuntimeFailureSemanticsEngine:
    """Identity-aware runtime failure model for governance, operational, and stasis outcomes."""

    GOVERNANCE_FATAL_CODES: frozenset[str] = frozenset(
        {
            "runtime_admissibility.scena_override_exceeds_workspace",
            "runtime_admissibility.scena_provider_override_exceeds_workspace",
            "runtime_admissibility.operator_override_exceeds_registry",
            "runtime_admissibility.provider_capability_override_exceeds_registry",
            "runtime_ceilings.recursion_depth_exceeded",
            "runtime_ceilings.persona_hops_exceeded",
            "runtime_ceilings.cluster_fanout_exceeded",
            "runtime_ceilings.assembly_depth_exceeded",
            "runtime_ceilings.chorus_concurrency_exceeded",
            "runtime_ceilings.scena_parallelism_exceeded",
            "runtime_ceilings.active_task_count_exceeded",
            "runtime_ceilings.spawned_personas_exceeded",
            "runtime_ceilings.spawned_clusters_exceeded",
            "runtime_provider_capabilities.provider_not_allowed",
            "runtime_provider_capabilities.model_family_not_allowed",
            "runtime_provider_capabilities.model_version_not_allowed",
            "runtime_provider_capabilities.tool_class_not_allowed",
            "runtime_provider_capabilities.tool_capability_not_allowed",
            "runtime_provider_capabilities.memory_type_not_allowed",
            "runtime_provider_capabilities.embedding_provider_not_allowed",
            "runtime_provider_capabilities.external_api_class_not_allowed",
            "runtime_provider_capabilities.plugin_compatibility_class_not_allowed",
            "RESTART_AUTHORIZATION_LEVEL_CHANGED",
        }
    )

    OPERATIONAL_RETRYABLE_PREFIXES: tuple[str, ...] = (
        "network.",
        "provider.transient.",
        "provider.rate_limit.",
        "provider.timeout.",
        "external_api.timeout.",
        "memory_store.transient.",
    )

    def classify_outcome(
        self,
        *,
        diagnostics: list[GovernanceDiagnostic],
        runtime_context: RuntimeContext,
    ) -> RuntimeFailure | OperationalError | RuntimeStasisEvent | None:
        for diagnostic in diagnostics:
            if diagnostic.code in self.GOVERNANCE_FATAL_CODES:
                return RuntimeFailure(
                    code=diagnostic.code,
                    message=diagnostic.message,
                    fatal=True,
                    stage="runtime_failure",
                    diagnostics=tuple(diagnostics),
                )

        for diagnostic in diagnostics:
            if diagnostic.code.startswith(self.OPERATIONAL_RETRYABLE_PREFIXES):
                backoff_seconds = self.compute_backoff_seconds(runtime_context.retry_count)
                if runtime_context.retry_count >= runtime_context.max_retries:
                    return RuntimeFailure(
                        code="OPERATIONAL_MAX_RETRIES_EXCEEDED",
                        message="Operational retries exceeded deterministic retry policy",
                        fatal=True,
                        stage="runtime_failure",
                        diagnostics=tuple(diagnostics),
                    )
                return OperationalError(
                    code=diagnostic.code,
                    message=diagnostic.message,
                    retryable=True,
                    retry_count=runtime_context.retry_count,
                    backoff_seconds=backoff_seconds,
                )

        if runtime_context.retry_count > 0:
            backoff_seconds = self.compute_backoff_seconds(runtime_context.retry_count)
            return RuntimeStasisEvent(
                reason="retry_backoff_window_active",
                retry_at=datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=backoff_seconds),
                backoff_seconds=backoff_seconds,
            )
        return None

    @staticmethod
    def compute_backoff_seconds(retry_count: int, base_seconds: int = 2, max_seconds: int = 300) -> int:
        return min(max_seconds, base_seconds * (2**max(0, retry_count)))


class CeilingEvaluationEngine:
    """Ceiling Evaluation Engine — enforces runtime safety limits.
    
    Implements all 8 ceiling checks:
      1. Recursion depth
      2. Persona hop count
      3. Cluster fan-out
      4. Assembly depth
      5. Chorus concurrency
      6. Scena parallelism
      7. Active task count
      8. Spawned persona/cluster count
    
    Called by RAE during admissibility evaluation (Step 3).
    All violations are hard-stop conditions.
    """

    def __init__(self) -> None:
        self.events: list[RuntimeAuditEvent] = []
        self._logical_tick = 0

    def _next_audit_timestamp(self) -> datetime:
        ts = _logical_timestamp(self._logical_tick)
        self._logical_tick += 1
        return ts

    def evaluate_ceilings(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
    ) -> list[GovernanceDiagnostic]:
        """Evaluate all ceiling constraints.
        
        Args:
            effective_ir_governance: EffectiveIR governance envelope (for context/metadata)
            rge: Runtime Governance Envelope containing ceilings
            runtime_context: Current execution context with actual values
        
        Returns:
            List of GovernanceDiagnostic violations (empty = all pass)
        """
        self.events = []
        diagnostics: list[GovernanceDiagnostic] = []
        
        # Check each ceiling in sequence
        rec_violation = self._check_recursion_depth(runtime_context, rge)
        if rec_violation:
            diagnostics.append(rec_violation)
            self._emit_violation_event(rec_violation)
        
        hop_violation = self._check_persona_hops(runtime_context, rge)
        if hop_violation:
            diagnostics.append(hop_violation)
            self._emit_violation_event(hop_violation)
        
        fanout_violation = self._check_cluster_fanout(runtime_context, rge)
        if fanout_violation:
            diagnostics.append(fanout_violation)
            self._emit_violation_event(fanout_violation)
        
        depth_violation = self._check_assembly_depth(runtime_context, rge)
        if depth_violation:
            diagnostics.append(depth_violation)
            self._emit_violation_event(depth_violation)
        
        conc_violation = self._check_chorus_concurrency(runtime_context, rge)
        if conc_violation:
            diagnostics.append(conc_violation)
            self._emit_violation_event(conc_violation)
        
        par_violation = self._check_scena_parallelism(runtime_context, rge)
        if par_violation:
            diagnostics.append(par_violation)
            self._emit_violation_event(par_violation)
        
        task_violation = self._check_active_task_count(runtime_context, rge)
        if task_violation:
            diagnostics.append(task_violation)
            self._emit_violation_event(task_violation)
        
        spawn_violation = self._check_spawned_count(runtime_context, rge)
        if spawn_violation:
            diagnostics.extend(spawn_violation)  # May produce multiple diagnostics
            for diag in spawn_violation:
                self._emit_violation_event(diag)
        
        return diagnostics

    def _emit_violation_event(self, diagnostic: GovernanceDiagnostic) -> None:
        self.events.append(
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="ceiling_violation",
                details={
                    "code": diagnostic.code,
                    "details": diagnostic.details,
                },
            )
        )

    def _check_recursion_depth(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        """Check 5.1: if recursion_depth > max_recursion_depth → violation"""
        if runtime_context.recursion_depth > rge.ceilings.max_recursion_depth:
            return GovernanceDiagnostic(
                code="runtime_ceilings.recursion_depth_exceeded",
                message=f"Recursion depth {runtime_context.recursion_depth} exceeds ceiling {rge.ceilings.max_recursion_depth}",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={
                    "field": "max_recursion_depth",
                    "expected": rge.ceilings.max_recursion_depth,
                    "actual": runtime_context.recursion_depth,
                },
            )
        return None

    def _check_persona_hops(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        """Check 5.2: if persona_hops > max_persona_hops → violation
        
        A persona hop is: persona→persona, persona→cluster→persona, persona→assembly→persona
        """
        if runtime_context.persona_hop_count > rge.ceilings.max_persona_hops:
            return GovernanceDiagnostic(
                code="runtime_ceilings.persona_hops_exceeded",
                message=f"Persona hop count {runtime_context.persona_hop_count} exceeds ceiling {rge.ceilings.max_persona_hops}",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={
                    "field": "max_persona_hops",
                    "expected": rge.ceilings.max_persona_hops,
                    "actual": runtime_context.persona_hop_count,
                },
            )
        return None

    def _check_cluster_fanout(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        """Check 5.3: if cluster spawns N personas/clusters and N > max_cluster_fanout → violation"""
        if runtime_context.cluster_fanout > rge.ceilings.max_cluster_fanout:
            return GovernanceDiagnostic(
                code="runtime_ceilings.cluster_fanout_exceeded",
                message=f"Cluster fan-out {runtime_context.cluster_fanout} exceeds ceiling {rge.ceilings.max_cluster_fanout}",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={
                    "field": "max_cluster_fanout",
                    "expected": rge.ceilings.max_cluster_fanout,
                    "actual": runtime_context.cluster_fanout,
                },
            )
        return None

    def _check_assembly_depth(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        """Check 5.4: if assembly_depth > max_assembly_depth → violation
        
        Assembly depth is longest chain of assembly→assembly→assembly nesting.
        """
        if runtime_context.assembly_depth > rge.ceilings.max_assembly_depth:
            return GovernanceDiagnostic(
                code="runtime_ceilings.assembly_depth_exceeded",
                message=f"Assembly depth {runtime_context.assembly_depth} exceeds ceiling {rge.ceilings.max_assembly_depth}",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={
                    "field": "max_assembly_depth",
                    "expected": rge.ceilings.max_assembly_depth,
                    "actual": runtime_context.assembly_depth,
                },
            )
        return None

    def _check_chorus_concurrency(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        """Check 5.5: if chorus launches concurrent_assemblies and count > max_chorus_concurrency → violation"""
        if runtime_context.concurrent_assemblies > rge.ceilings.max_chorus_concurrency:
            return GovernanceDiagnostic(
                code="runtime_ceilings.chorus_concurrency_exceeded",
                message=f"Chorus concurrency {runtime_context.concurrent_assemblies} exceeds ceiling {rge.ceilings.max_chorus_concurrency}",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={
                    "field": "max_chorus_concurrency",
                    "expected": rge.ceilings.max_chorus_concurrency,
                    "actual": runtime_context.concurrent_assemblies,
                },
            )
        return None

    def _check_scena_parallelism(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        """Check 5.6: if scena runs parallel_choruses and count > max_scena_parallelism → violation"""
        if runtime_context.parallel_choruses > rge.ceilings.max_scena_parallelism:
            return GovernanceDiagnostic(
                code="runtime_ceilings.scena_parallelism_exceeded",
                message=f"Scena parallelism {runtime_context.parallel_choruses} exceeds ceiling {rge.ceilings.max_scena_parallelism}",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={
                    "field": "max_scena_parallelism",
                    "expected": rge.ceilings.max_scena_parallelism,
                    "actual": runtime_context.parallel_choruses,
                },
            )
        return None

    def _check_active_task_count(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> GovernanceDiagnostic | None:
        """Check 5.7: if active_tasks > max_active_tasks → violation"""
        if runtime_context.active_task_count > rge.ceilings.max_active_tasks:
            return GovernanceDiagnostic(
                code="runtime_ceilings.active_task_count_exceeded",
                message=f"Active task count {runtime_context.active_task_count} exceeds ceiling {rge.ceilings.max_active_tasks}",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={
                    "field": "max_active_tasks",
                    "expected": rge.ceilings.max_active_tasks,
                    "actual": runtime_context.active_task_count,
                },
            )
        return None

    def _check_spawned_count(
        self,
        runtime_context: RuntimeContext,
        rge: RuntimeGovernanceEnvelope,
    ) -> list[GovernanceDiagnostic]:
        """Check 5.8: spawned_personas and spawned_clusters against respective ceilings.
        
        Returns:
            List of 0, 1, or 2 diagnostics (one for each violation, if any)
        """
        diagnostics: list[GovernanceDiagnostic] = []
        
        if runtime_context.spawned_persona_count > rge.ceilings.max_spawned_personas:
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_ceilings.spawned_personas_exceeded",
                    message=f"Spawned persona count {runtime_context.spawned_persona_count} exceeds ceiling {rge.ceilings.max_spawned_personas}",
                    stage="runtime_ceilings",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=(),
                    posture_ref=None,
                    details={
                        "field": "max_spawned_personas",
                        "expected": rge.ceilings.max_spawned_personas,
                        "actual": runtime_context.spawned_persona_count,
                    },
                )
            )
        
        if runtime_context.spawned_cluster_count > rge.ceilings.max_spawned_clusters:
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_ceilings.spawned_clusters_exceeded",
                    message=f"Spawned cluster count {runtime_context.spawned_cluster_count} exceeds ceiling {rge.ceilings.max_spawned_clusters}",
                    stage="runtime_ceilings",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=(),
                    posture_ref=None,
                    details={
                        "field": "max_spawned_clusters",
                        "expected": rge.ceilings.max_spawned_clusters,
                        "actual": runtime_context.spawned_cluster_count,
                    },
                )
            )
        
        return diagnostics


class RuntimeAdmissibilityEngine:
    """Runtime Admissibility Engine (RAE) — evaluates execution admissibility.
    
    Implements the 7-step admissibility algorithm:
      1. Compare governance blocks (identity, governance, etc.)
      2. Check posture requirements
      3. Check runtime ceilings
      4. Check provider capabilities
      5. Check scena overrides
      6. Check operator overrides
      7. Produce AdmissibilityResult
    
    All checks are deterministic and hard-stop: any violation denies execution.
    """

    def __init__(self) -> None:
        self.last_audit_record: RuntimeAuditRecord | None = None
        self.last_trace_overlay: ExecutionTraceGovernanceOverlay | None = None
        self.last_provenance_bundle: object | None = None
        # WS-7 M1 (DP-1): additive governance-evidence carriage from the most
        # recent evaluate_admissibility decision. The RAE has no journal, so
        # the evidence is exposed as engine attributes (precedent:
        # last_audit_record) rather than journalled; consumers decide whether
        # to persist it.
        self.last_governance_evidence: Mapping[str, Any] | None = None
        self.last_governance_evidence_digest: str | None = None
        self.failure_engine = RuntimeFailureSemanticsEngine()
        self._logical_tick = 0

    def _next_audit_timestamp(self) -> datetime:
        ts = _logical_timestamp(self._logical_tick)
        self._logical_tick += 1
        return ts

    def evaluate_admissibility(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext | None = None,
        identity: RuntimeIdentityEnvelope | None = None,
        enforcement_point: str = "runtime_admission",
    ) -> AdmissibilityResult:
        """Evaluate whether an entity may execute under the RGE.
        
        Args:
            effective_ir_governance: Governance envelope from EffectiveIR (requirements).
            rge: Runtime Governance Envelope (allowances).
            runtime_context: Current execution context (optional; defaults to empty context).
        
        Returns:
            AdmissibilityResult with allowed=true/false and diagnostic reasons.
        """
        if runtime_context is None:
            runtime_context = RuntimeContext()
        
        diagnostics: list[GovernanceDiagnostic] = []
        effective_ir_hash = self._compute_effective_ir_hash(effective_ir_governance)
        rge_hash = self._compute_rge_hash(rge)
        if identity is None:
            identity = self._build_runtime_identity(
                effective_ir_hash=effective_ir_hash,
                rge=rge,
            )
        audit_events: list[RuntimeAuditEvent] = [
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="execution_started",
                details={
                    "execution_id": identity.execution_id,
                    "scena_id": identity.scena_id,
                },
            )
        ]
        if identity.operator_id is not None:
            audit_events.append(
                RuntimeAuditEvent(
                    timestamp=self._next_audit_timestamp(),
                    event_type="operator_override_used",
                    details={"operator_id": identity.operator_id},
                )
            )
        
        # Step 1: Compare governance blocks
        block_violations = self._check_governance_blocks(effective_ir_governance, rge)
        diagnostics.extend(block_violations)
        
        # Step 2: Check posture requirements
        posture_violations = self._check_posture_requirements(effective_ir_governance, rge)
        diagnostics.extend(posture_violations)

        identity_violations = self._check_identity_requirements(
            effective_ir_governance=effective_ir_governance,
            identity=identity,
            runtime_context=runtime_context,
        )
        diagnostics.extend(identity_violations)
        
        # Step 3: Check runtime ceilings
        ceiling_violations, ceiling_events = self._check_runtime_ceilings(
            effective_ir_governance,
            rge,
            runtime_context,
        )
        diagnostics.extend(ceiling_violations)
        audit_events.extend(ceiling_events)
        
        # Step 4: Check provider capabilities
        provider_violations, provider_events = self._check_provider_capabilities(
            effective_ir_governance,
            rge,
            runtime_context,
        )
        diagnostics.extend(provider_violations)
        audit_events.extend(provider_events)
        
        # Step 5: Check scena overrides
        scena_override_violations = self._check_scena_overrides(effective_ir_governance, rge)
        diagnostics.extend(scena_override_violations)
        
        # Step 6: Check operator overrides
        operator_override_violations = self._check_operator_overrides(effective_ir_governance, rge)
        diagnostics.extend(operator_override_violations)
        
        # Step 7: Produce AdmissibilityResult
        allowed = len(diagnostics) == 0
        envelope_hash = self._compute_envelope_hash(effective_ir_governance, rge)
        audit_events.append(
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="admissibility_pass" if allowed else "admissibility_fail",
                details={
                    "diagnostic_count": len(diagnostics),
                    "envelope_hash": envelope_hash,
                },
            )
        )
        audit_events.append(
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="execution_finished" if allowed else "execution_aborted",
                details={"execution_id": identity.execution_id},
            )
        )
        audit_events.append(
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="trace_emitted",
                details={
                    "execution_id": identity.execution_id,
                    "diagnostic_count": len(diagnostics),
                },
            )
        )
        surfaced = self.failure_engine.classify_outcome(
            diagnostics=diagnostics,
            runtime_context=runtime_context,
        )
        if isinstance(surfaced, RuntimeFailure):
            audit_events.append(
                RuntimeAuditEvent(
                    timestamp=self._next_audit_timestamp(),
                    event_type="runtime_failure_surfaced",
                    details={"code": surfaced.code, "fatal": surfaced.fatal},
                )
            )
        elif isinstance(surfaced, OperationalError):
            audit_events.append(
                RuntimeAuditEvent(
                    timestamp=self._next_audit_timestamp(),
                    event_type="operational_error_surfaced",
                    details={
                        "code": surfaced.code,
                        "retry_count": surfaced.retry_count,
                        "backoff_seconds": surfaced.backoff_seconds,
                    },
                )
            )
        elif isinstance(surfaced, RuntimeStasisEvent):
            audit_events.append(
                RuntimeAuditEvent(
                    timestamp=self._next_audit_timestamp(),
                    event_type="runtime_stasis_event",
                    details={
                        "reason": surfaced.reason,
                        "retry_at": surfaced.retry_at.isoformat(),
                        "backoff_seconds": surfaced.backoff_seconds,
                    },
                )
            )
        
        result = AdmissibilityResult(
            allowed=allowed,
            reasons=diagnostics,
            envelope_hash=envelope_hash,
            evaluated_at=self._next_audit_timestamp(),
        )
        self.last_trace_overlay = ExecutionTraceGovernanceOverlay(
            rge_hash=rge_hash,
            effective_ir_hash=effective_ir_hash,
            admissibility_decision=result.allowed,
            diagnostics=tuple(result.reasons),
        )
        self.last_audit_record = RuntimeAuditRecord(
            execution_id=identity.execution_id,
            rge_hash=rge_hash,
            effective_ir_hash=effective_ir_hash,
            admissibility=result,
            provider_selection=self._provider_selection_record(runtime_context),
            ceiling_state=self._ceiling_state_record(runtime_context),
            identity=identity,
            events=tuple(audit_events),
        )
        self._refresh_last_provenance_bundle(final_outcome="success" if allowed else "failed")
        # WS-7 M1 (DP-1): the RAE decision itself is one governance
        # enforcement act. Evidence-only — the decision, ordering and
        # diagnostics are unchanged; the evidence is additive carriage.
        # Policy attribution: the governing instrument here is the RGE; its
        # identity is the envelope instrument, its version is the RGE
        # runtime_version, and the audit metadata's policy_source classifies
        # the evidence source. runtime_version is a required RGE field, so
        # absence is only recorded when it is blank.
        policy_source = str(getattr(rge.audit, "policy_source", "") or "")
        policy = governance_policy_attribution(
            identity="runtime_governance_envelope",
            version=str(rge.runtime_version or "").strip() or None,
            absence_reason=(
                None if str(rge.runtime_version or "").strip() else "no_runtime_version_available"
            ),
            evidence_source=(f"runtime_audit:{policy_source}" if policy_source else None),
        )
        execution_id = str(identity.execution_id or "")
        subject_id = str(
            getattr(identity, "initiator_identity", "")
            or getattr(identity, "effective_execution_identity", "")
            or ""
        )
        decision_id = f"governance:{execution_id}:::{enforcement_point}"
        payload = governance_evidence_record(
            decision_id=decision_id,
            execution_id=execution_id,
            enforcement_point=enforcement_point,
            decision="admitted" if result.allowed else "refused",
            execution_disposition="dispatch_permitted" if result.allowed else "not_dispatched",
            policy=policy,
            subject_id=subject_id or None,
            resource_id=f"rge:{rge_hash}",
        )
        self.last_governance_evidence = payload
        self.last_governance_evidence_digest = output_digest(dict(payload))
        return result

    def restart_from_stasis(
        self,
        *,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
        identity: RuntimeIdentityEnvelope,
        previous_permissions_epoch: int,
        previous_workspace_governance_epoch: int,
        previous_provider_capability_epoch: int,
        previous_scena_override_epoch: int,
    ) -> AdmissibilityResult:
        restart_events: list[RuntimeAuditEvent] = [
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="restart_triggered",
                details={"execution_id": identity.execution_id},
            )
        ]

        identity_valid = self._revalidate_restart_identity(identity=identity, runtime_context=runtime_context)
        if not identity_valid:
            diagnostic = self._restart_authorization_diagnostic(
                message="Restart denied: owner or effective execution identity is no longer valid"
            )
            restart_events.append(
                RuntimeAuditEvent(
                    timestamp=self._next_audit_timestamp(),
                    event_type="admissibility_fail",
                    details={"code": diagnostic.code},
                )
            )
            result = AdmissibilityResult(
                allowed=False,
                reasons=[diagnostic],
                envelope_hash=self._compute_envelope_hash(effective_ir_governance, rge),
                evaluated_at=self._next_audit_timestamp(),
            )
            self._finalize_restart_audit(
                result=result,
                effective_ir_governance=effective_ir_governance,
                rge=rge,
                runtime_context=runtime_context,
                identity=identity,
                events=restart_events,
            )
            return result

        drift_detected = self._detect_permission_drift(
            runtime_context=runtime_context,
            previous_permissions_epoch=previous_permissions_epoch,
            previous_workspace_governance_epoch=previous_workspace_governance_epoch,
            previous_provider_capability_epoch=previous_provider_capability_epoch,
            previous_scena_override_epoch=previous_scena_override_epoch,
        )
        if drift_detected:
            restart_events.append(
                RuntimeAuditEvent(
                    timestamp=self._next_audit_timestamp(),
                    event_type="permission_drift_detected",
                    details={"drift_detected": True},
                )
            )

        result = self.evaluate_admissibility(
            effective_ir_governance,
            rge,
            runtime_context,
            identity=identity,
        )
        if not result.allowed and drift_detected:
            result.reasons.append(
                self._restart_authorization_diagnostic(
                    message="Restart denied after permission drift: scena no longer admissible"
                )
            )
            result.allowed = False
            if self.last_audit_record is not None:
                self._append_audit_events(
                    [
                        RuntimeAuditEvent(
                            timestamp=self._next_audit_timestamp(),
                            event_type="runtime_failure_surfaced",
                            details={"code": "RESTART_AUTHORIZATION_LEVEL_CHANGED", "fatal": True},
                        )
                    ]
                )
        if self.last_audit_record is not None:
            self._append_audit_events(restart_events)
            if result.allowed:
                self._refresh_last_provenance_bundle(final_outcome="success")
            else:
                self._refresh_last_provenance_bundle(final_outcome="failed")
        return result

    def transfer_ownership(
        self,
        *,
        identity: RuntimeIdentityEnvelope,
        new_owner_identity: str,
        new_effective_execution_identity: str | None,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
    ) -> AdmissibilityResult:
        identity.transfer_ownership(
            new_owner_identity=new_owner_identity,
            new_effective_execution_identity=new_effective_execution_identity,
        )
        if self.last_audit_record is not None:
            events = list(self.last_audit_record.events)
        else:
            events = []
        events.append(
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="ownership_transfer",
                details={
                    "execution_id": identity.execution_id,
                    "new_owner_identity": new_owner_identity,
                    "new_effective_execution_identity": new_effective_execution_identity,
                },
            )
        )
        result = self.evaluate_admissibility(
            effective_ir_governance,
            rge,
            runtime_context,
            identity=identity,
        )
        if self.last_audit_record is not None:
            self._append_audit_events(events)
            if result.allowed:
                self._refresh_last_provenance_bundle(final_outcome="success")
            else:
                self._refresh_last_provenance_bundle(final_outcome="failed")
        return result

    def evaluate_scena_lowering(
        self,
        *,
        effective_ir_governance: GovernanceEnvelopeIR,
        previous_rge: RuntimeGovernanceEnvelope,
        lowered_rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
        identity: RuntimeIdentityEnvelope,
    ) -> AdmissibilityResult:
        lowered = self._is_lowered_envelope(previous_rge=previous_rge, lowered_rge=lowered_rge)
        lowering_events: list[RuntimeAuditEvent] = [
            RuntimeAuditEvent(
                timestamp=self._next_audit_timestamp(),
                event_type="scena_lowering_detected",
                details={"lowered": lowered},
            )
        ]
        result = self.evaluate_admissibility(
            effective_ir_governance,
            lowered_rge,
            runtime_context,
            identity=identity,
        )
        if not result.allowed:
            result.reasons.append(
                GovernanceDiagnostic(
                    code="runtime_failure.scena_lowering_incompatible",
                    message="Scena lowering caused non-admissible runtime governance envelope",
                    stage="runtime_failure",
                    entity_kind="scena",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=(),
                    posture_ref=None,
                    details={"fatal": True},
                )
            )
            lowering_events.append(
                RuntimeAuditEvent(
                    timestamp=self._next_audit_timestamp(),
                    event_type="runtime_failure_surfaced",
                    details={"code": "runtime_failure.scena_lowering_incompatible", "fatal": True},
                )
            )
        if self.last_audit_record is not None:
            self._append_audit_events(lowering_events)
            if result.allowed:
                self._refresh_last_provenance_bundle(final_outcome="success")
            else:
                self._refresh_last_provenance_bundle(final_outcome="failed")
        return result

    @staticmethod
    def _is_lowered_envelope(
        *,
        previous_rge: RuntimeGovernanceEnvelope,
        lowered_rge: RuntimeGovernanceEnvelope,
    ) -> bool:
        return not RuntimeAdmissibilityEngine._ceilings_within_bounds(
            previous_rge.ceilings,
            lowered_rge.ceilings,
        ) or not RuntimeAdmissibilityEngine._provider_capabilities_within_bounds(
            previous_rge.provider_capabilities,
            lowered_rge.provider_capabilities,
        )

    @staticmethod
    def _revalidate_restart_identity(
        *,
        identity: RuntimeIdentityEnvelope,
        runtime_context: RuntimeContext,
    ) -> bool:
        if not identity.owner_identity or not identity.effective_execution_identity:
            return False
        if not runtime_context.owner_identity_active:
            return False
        if not runtime_context.effective_execution_identity_active:
            return False
        return True

    @staticmethod
    def _detect_permission_drift(
        *,
        runtime_context: RuntimeContext,
        previous_permissions_epoch: int,
        previous_workspace_governance_epoch: int,
        previous_provider_capability_epoch: int,
        previous_scena_override_epoch: int,
    ) -> bool:
        return any(
            (
                runtime_context.permissions_epoch != previous_permissions_epoch,
                runtime_context.workspace_governance_epoch != previous_workspace_governance_epoch,
                runtime_context.provider_capability_epoch != previous_provider_capability_epoch,
                runtime_context.scena_override_epoch != previous_scena_override_epoch,
            )
        )

    @staticmethod
    def _restart_authorization_diagnostic(*, message: str) -> GovernanceDiagnostic:
        return GovernanceDiagnostic(
            code="RESTART_AUTHORIZATION_LEVEL_CHANGED",
            message=message,
            stage="runtime_failure",
            entity_kind="scena",
            entity_name_version="<runtime>",
            source_file="<runtime>",
            source_span="<runtime>",
            profiles=(),
            posture_ref=None,
            details={"fatal": True},
        )

    def _finalize_restart_audit(
        self,
        *,
        result: AdmissibilityResult,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
        identity: RuntimeIdentityEnvelope,
        events: list[RuntimeAuditEvent],
    ) -> None:
        effective_ir_hash = self._compute_effective_ir_hash(effective_ir_governance)
        rge_hash = self._compute_rge_hash(rge)
        self.last_trace_overlay = ExecutionTraceGovernanceOverlay(
            rge_hash=rge_hash,
            effective_ir_hash=effective_ir_hash,
            admissibility_decision=result.allowed,
            diagnostics=tuple(result.reasons),
        )
        self.last_audit_record = RuntimeAuditRecord(
            execution_id=identity.execution_id,
            rge_hash=rge_hash,
            effective_ir_hash=effective_ir_hash,
            admissibility=result,
            provider_selection=self._provider_selection_record(runtime_context),
            ceiling_state=self._ceiling_state_record(runtime_context),
            identity=identity,
            events=tuple(events),
        )
        self._refresh_last_provenance_bundle(final_outcome="success" if result.allowed else "failed")

    def _check_governance_blocks(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
    ) -> list[GovernanceDiagnostic]:
        """Step 1: Check governance block shapes and compatibility requirements.

        Enforces deterministic runtime checks over EffectiveIR governance blocks:
          - block keys must be non-empty strings
          - block values must be non-null
          - compatibility.required_tool_capabilities must be within RGE provider capabilities
          - compatibility.provider_tier must align with selected providers (enterprise/standard)

        Returns list of GovernanceDiagnostic violations (empty = all pass).
        """
        diagnostics: list[GovernanceDiagnostic] = []

        blocks: dict[str, dict[str, ValueIR]] = {
            "identity": effective_ir_governance.identity,
            "governance": effective_ir_governance.governance,
            "behavioral": effective_ir_governance.behavioral,
            "lifecycle": effective_ir_governance.lifecycle,
            "forensics": effective_ir_governance.forensics,
            "ethics": effective_ir_governance.ethics,
            "compatibility": effective_ir_governance.compatibility,
            "metadata": effective_ir_governance.metadata,
        }

        for block_name, block_values in blocks.items():
            for key, value in block_values.items():
                if not isinstance(key, str) or not key.strip():
                    diagnostics.append(
                        GovernanceDiagnostic(
                            code="runtime_admissibility.governance_block_key_invalid",
                            message=f"Governance block {block_name!r} contains invalid key",
                            stage="runtime_admissibility",
                            entity_kind="execution",
                            entity_name_version="<runtime>",
                            source_file="<runtime>",
                            source_span="<runtime>",
                            profiles=tuple(effective_ir_governance.profiles),
                            posture_ref=effective_ir_governance.posture_ref,
                            details={"block": block_name, "key": key},
                        )
                    )
                if value is None:
                    diagnostics.append(
                        GovernanceDiagnostic(
                            code="runtime_admissibility.governance_block_value_null",
                            message=f"Governance block {block_name!r} key {key!r} has null value",
                            stage="runtime_admissibility",
                            entity_kind="execution",
                            entity_name_version="<runtime>",
                            source_file="<runtime>",
                            source_span="<runtime>",
                            profiles=tuple(effective_ir_governance.profiles),
                            posture_ref=effective_ir_governance.posture_ref,
                            details={"block": block_name, "key": key},
                        )
                    )

        required_caps = self._to_string_set(
            effective_ir_governance.compatibility.get("required_tool_capabilities")
        )
        if required_caps:
            allowed_caps = set(rge.provider_capabilities.allowed_tool_capabilities)
            missing_caps = sorted(required_caps - allowed_caps)
            if missing_caps:
                diagnostics.append(
                    GovernanceDiagnostic(
                        code="runtime_admissibility.governance_block_requirement_exceeds_provider_capabilities",
                        message="Compatibility required tool capabilities exceed runtime provider envelope",
                        stage="runtime_admissibility",
                        entity_kind="execution",
                        entity_name_version="<runtime>",
                        source_file="<runtime>",
                        source_span="<runtime>",
                        profiles=tuple(effective_ir_governance.profiles),
                        posture_ref=effective_ir_governance.posture_ref,
                        details={
                            "block": "compatibility",
                            "field": "required_tool_capabilities",
                            "required": sorted(required_caps),
                            "allowed": sorted(allowed_caps),
                            "missing": missing_caps,
                        },
                    )
                )

        compatibility_to_provider_field: dict[str, tuple[str, tuple[str, ...]]] = {
            "required_providers": ("allowed_providers", rge.provider_capabilities.allowed_providers),
            "required_model_families": (
                "allowed_model_families",
                rge.provider_capabilities.allowed_model_families,
            ),
            "required_model_versions": (
                "allowed_model_versions",
                rge.provider_capabilities.allowed_model_versions,
            ),
            "required_memory_types": ("allowed_memory_types", rge.provider_capabilities.allowed_memory_types),
            "required_embedding_providers": (
                "allowed_embedding_providers",
                rge.provider_capabilities.allowed_embedding_providers,
            ),
            "required_external_api_classes": (
                "allowed_external_api_classes",
                rge.provider_capabilities.allowed_external_api_classes,
            ),
            "required_plugin_compatibility_classes": (
                "allowed_plugin_compatibility_classes",
                rge.provider_capabilities.allowed_plugin_compatibility_classes,
            ),
        }
        for compatibility_key, (provider_field, allowed_values) in compatibility_to_provider_field.items():
            required = self._to_string_set(effective_ir_governance.compatibility.get(compatibility_key))
            if not required:
                continue
            allowed = set(allowed_values)
            missing = sorted(required - allowed)
            if missing:
                diagnostics.append(
                    GovernanceDiagnostic(
                        code="runtime_admissibility.governance_block_requirement_exceeds_provider_capabilities",
                        message=(
                            f"Compatibility {compatibility_key} exceeds runtime provider field "
                            f"{provider_field}"
                        ),
                        stage="runtime_admissibility",
                        entity_kind="execution",
                        entity_name_version="<runtime>",
                        source_file="<runtime>",
                        source_span="<runtime>",
                        profiles=tuple(effective_ir_governance.profiles),
                        posture_ref=effective_ir_governance.posture_ref,
                        details={
                            "block": "compatibility",
                            "field": compatibility_key,
                            "provider_field": provider_field,
                            "required": sorted(required),
                            "allowed": sorted(allowed),
                            "missing": missing,
                        },
                    )
                )

        if self._to_bool(effective_ir_governance.governance.get("require_audit_logging")) and not rge.workspace_defaults.require_audit_logging:
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_admissibility.governance_block_runtime_policy_mismatch",
                    message="EffectiveIR requires audit logging but runtime policy disables it",
                    stage="runtime_admissibility",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=tuple(effective_ir_governance.profiles),
                    posture_ref=effective_ir_governance.posture_ref,
                    details={"field": "governance.require_audit_logging"},
                )
            )


        return diagnostics

    def _check_posture_requirements(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
    ) -> list[GovernanceDiagnostic]:
        """Step 2: Enforce posture guardrails against runtime envelope policy."""
        diagnostics: list[GovernanceDiagnostic] = []

        posture_ref = effective_ir_governance.posture_ref
        if posture_ref is None or not posture_ref.strip():
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_admissibility.posture_requirement_violation",
                    message="EffectiveIR posture_ref is required for runtime admissibility",
                    stage="runtime_admissibility",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=tuple(effective_ir_governance.profiles),
                    posture_ref=posture_ref,
                    details={"reason": "missing_posture_ref"},
                )
            )
            return diagnostics

        posture = posture_ref.casefold()
        if "strict" in posture:
            if not rge.workspace_defaults.require_audit_logging:
                diagnostics.append(
                    GovernanceDiagnostic(
                        code="runtime_admissibility.posture_requirement_violation",
                        message="Strict posture requires workspace audit logging to be enabled",
                        stage="runtime_admissibility",
                        entity_kind="execution",
                        entity_name_version="<runtime>",
                        source_file="<runtime>",
                        source_span="<runtime>",
                        profiles=tuple(effective_ir_governance.profiles),
                        posture_ref=posture_ref,
                        details={"require_audit_logging": False},
                    )
                )
            if rge.workspace_defaults.allow_unsafe_operations:
                diagnostics.append(
                    GovernanceDiagnostic(
                        code="runtime_admissibility.posture_requirement_violation",
                        message="Strict posture forbids unsafe runtime operations",
                        stage="runtime_admissibility",
                        entity_kind="execution",
                        entity_name_version="<runtime>",
                        source_file="<runtime>",
                        source_span="<runtime>",
                        profiles=tuple(effective_ir_governance.profiles),
                        posture_ref=posture_ref,
                        details={"allow_unsafe_operations": True},
                    )
                )

        if "raise-aligned" in posture and rge.workspace_defaults.allow_unsafe_operations:
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_admissibility.posture_requirement_violation",
                    message="Raise-aligned posture forbids unsafe runtime operations",
                    stage="runtime_admissibility",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=tuple(effective_ir_governance.profiles),
                    posture_ref=posture_ref,
                    details={"allow_unsafe_operations": True},
                )
            )

        risk_class = self._to_first_string(effective_ir_governance.governance.get("risk_class"))
        if "strict" in posture and risk_class not in {"high", "critical"}:
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_admissibility.posture_requirement_violation",
                    message="Strict posture requires governance risk_class high or critical",
                    stage="runtime_admissibility",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=tuple(effective_ir_governance.profiles),
                    posture_ref=posture_ref,
                    details={"risk_class": risk_class},
                )
            )

        if "strict" in posture and "regulated@1.0" not in set(effective_ir_governance.profiles):
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_admissibility.posture_requirement_violation",
                    message="Strict posture requires regulated@1.0 profile for runtime compatibility",
                    stage="runtime_admissibility",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=tuple(effective_ir_governance.profiles),
                    posture_ref=posture_ref,
                    details={"required_profile": "regulated@1.0"},
                )
            )
        
        return diagnostics

    def _check_identity_requirements(
        self,
        *,
        effective_ir_governance: GovernanceEnvelopeIR,
        identity: RuntimeIdentityEnvelope,
        runtime_context: RuntimeContext,
    ) -> list[GovernanceDiagnostic]:
        diagnostics: list[GovernanceDiagnostic] = []

        required_owner = self._to_first_string(effective_ir_governance.identity.get("owner"))
        if required_owner is not None and not identity.owner_identity:
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_failure.identity_propagation_failed",
                    message="Runtime owner identity is missing while EffectiveIR requires owner attribution",
                    stage="runtime_failure",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=tuple(effective_ir_governance.profiles),
                    posture_ref=effective_ir_governance.posture_ref,
                    details={"required_owner": required_owner},
                )
            )

        if not runtime_context.owner_identity_active or not runtime_context.effective_execution_identity_active:
            diagnostics.append(
                self._restart_authorization_diagnostic(
                    message="Owner or execution identity is inactive in runtime context"
                )
            )

        chain_fields = (
            ("persona_id", identity.persona_id),
            ("cluster_id", identity.cluster_id),
            ("assembly_id", identity.assembly_id),
            ("chorus_id", identity.chorus_id),
            ("scena_id", identity.scena_id),
        )
        if any(value is None for _, value in chain_fields[:-1]) and identity.scena_id != "<unknown_scena>":
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_failure.identity_propagation_failed",
                    message="Identity propagation chain is incomplete for execution scope",
                    stage="runtime_failure",
                    entity_kind="execution",
                    entity_name_version="<runtime>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=tuple(effective_ir_governance.profiles),
                    posture_ref=effective_ir_governance.posture_ref,
                    details={name: value for name, value in chain_fields},
                )
            )

        return diagnostics

    @staticmethod
    def _to_string_set(value: object) -> set[str]:
        if value is None:
            return set()
        if isinstance(value, str):
            return {value}
        if isinstance(value, (tuple, list, set)):
            return {str(item) for item in value}
        inner = getattr(value, "value", None)
        if inner is not None:
            if isinstance(inner, str):
                return {inner}
            if isinstance(inner, (tuple, list, set)):
                return {str(item) for item in inner}
        items = getattr(value, "items", None)
        if isinstance(items, list):
            return {str(item) for item in items}
        return {str(value)}

    @staticmethod
    def _to_first_string(value: object) -> str | None:
        values = RuntimeAdmissibilityEngine._to_string_set(value)
        if not values:
            return None
        return sorted(values)[0]

    @staticmethod
    def _to_bool(value: object) -> bool:
        if isinstance(value, bool):
            return value
        inner = getattr(value, "value", None)
        if isinstance(inner, bool):
            return inner
        if isinstance(inner, str):
            return inner.casefold() in {"1", "true", "yes", "on"}
        if isinstance(value, str):
            return value.casefold() in {"1", "true", "yes", "on"}
        return False

    def _append_audit_events(self, events: list[RuntimeAuditEvent]) -> None:
        if self.last_audit_record is None or not events:
            return
        self.last_audit_record = RuntimeAuditRecord(
            execution_id=self.last_audit_record.execution_id,
            rge_hash=self.last_audit_record.rge_hash,
            effective_ir_hash=self.last_audit_record.effective_ir_hash,
            admissibility=self.last_audit_record.admissibility,
            provider_selection=self.last_audit_record.provider_selection,
            ceiling_state=self.last_audit_record.ceiling_state,
            identity=self.last_audit_record.identity,
            events=tuple(list(self.last_audit_record.events) + events),
        )

    def _refresh_last_provenance_bundle(self, *, final_outcome: str) -> None:
        if self.last_audit_record is None:
            self.last_provenance_bundle = None
            return
        from chorais.runtime.provenance_chain import build_provenance_bundle_from_audit
        from chorais.runtime.replay_contract import (
            ScenaOutcome as ReplayScenaOutcome,
            hash_provenance_bundle,
        )

        outcome = ReplayScenaOutcome(final_outcome)
        self.last_provenance_bundle = build_provenance_bundle_from_audit(
            audit_record=self.last_audit_record,
            diagnostics=self.last_audit_record.admissibility.reasons,
            final_outcome=outcome,
        )
        provenance_hash = hash_provenance_bundle(self.last_provenance_bundle)
        self.last_audit_record = RuntimeAuditRecord(
            execution_id=self.last_audit_record.execution_id,
            rge_hash=self.last_audit_record.rge_hash,
            effective_ir_hash=self.last_audit_record.effective_ir_hash,
            admissibility=self.last_audit_record.admissibility,
            provider_selection=self.last_audit_record.provider_selection,
            ceiling_state=self.last_audit_record.ceiling_state,
            identity=self.last_audit_record.identity,
            events=self.last_audit_record.events,
            provenance_hash=provenance_hash,
        )


    def _check_runtime_ceilings(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
    ) -> tuple[list[GovernanceDiagnostic], list[RuntimeAuditEvent]]:
        """Step 3: Check runtime ceilings (X.5.8.2).
        
        Calls CeilingEvaluationEngine to verify all 8 ceiling constraints.
        
        Returns:
            List of GovernanceDiagnostic violations.
        """
        ceiling_engine = CeilingEvaluationEngine()
        diagnostics = ceiling_engine.evaluate_ceilings(
            effective_ir_governance, 
            rge, 
            runtime_context
        )
        return diagnostics, list(ceiling_engine.events)

    def _check_provider_capabilities(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        runtime_context: RuntimeContext,
    ) -> tuple[list[GovernanceDiagnostic], list[RuntimeAuditEvent]]:
        """Step 4: Check provider capability envelope (X.5.8.3)."""
        engine = ProviderCapabilityEvaluationEngine()
        diagnostics = engine.evaluate_provider_capabilities(
            effective_ir_governance,
            rge,
            runtime_context,
        )
        return diagnostics, list(engine.events)

    def _check_scena_overrides(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
    ) -> list[GovernanceDiagnostic]:
        """Step 5: Check scena overrides.
        
        Scena overrides must not exceed workspace defaults or registry ceilings.
        If scena tries to raise a ceiling → deny.
        
        Returns:
            List of GovernanceDiagnostic violations.
        """
        diagnostics: list[GovernanceDiagnostic] = []
        
        if not rge.scena_overrides:
            return diagnostics
        
        # Check that scena ceilings do not exceed workspace defaults
        if rge.scena_overrides.ceilings:
            if not self._ceilings_within_bounds(
                rge.scena_overrides.ceilings,
                rge.workspace_defaults.ceilings
            ):
                diagnostics.append(
                    GovernanceDiagnostic(
                        code="runtime_admissibility.scena_override_exceeds_workspace",
                        message="Scena overrides exceed workspace default ceilings",
                        stage="runtime_admissibility",
                        entity_kind="scena",
                        entity_name_version="<unknown>",
                        source_file="<runtime>",
                        source_span="<runtime>",
                        profiles=(),
                        posture_ref=None,
                        details={"scena_ceilings": str(rge.scena_overrides.ceilings)},
                    )
                )

        if rge.scena_overrides.provider_capabilities:
            if not self._provider_capabilities_within_bounds(
                rge.scena_overrides.provider_capabilities,
                rge.workspace_defaults.provider_capabilities,
            ):
                diagnostics.append(
                    GovernanceDiagnostic(
                        code="runtime_admissibility.scena_provider_override_exceeds_workspace",
                        message="Scena provider capability overrides exceed workspace defaults",
                        stage="runtime_admissibility",
                        entity_kind="scena",
                        entity_name_version="<unknown>",
                        source_file="<runtime>",
                        source_span="<runtime>",
                        profiles=(),
                        posture_ref=None,
                        details={
                            "scena_provider_capabilities": str(rge.scena_overrides.provider_capabilities)
                        },
                    )
                )
        
        return diagnostics

    def _check_operator_overrides(
        self,
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
    ) -> list[GovernanceDiagnostic]:
        """Step 6: Check operator overrides.
        
        Operator overrides must not exceed registry ceilings.
        All operator overrides are logged and auditable.
        
        Returns:
            List of GovernanceDiagnostic violations.
        """
        diagnostics: list[GovernanceDiagnostic] = []
        
        if not rge.operator_overrides:
            return diagnostics
        
        # Check that operator ceilings do not exceed registry (hardest constraint)
        if rge.operator_overrides.ceilings:
            if not self._ceilings_within_bounds(
                rge.operator_overrides.ceilings,
                rge.ceilings
            ):
                diagnostics.append(
                    GovernanceDiagnostic(
                        code="runtime_admissibility.operator_override_exceeds_registry",
                        message="Operator overrides exceed registry ceilings",
                        stage="runtime_admissibility",
                        entity_kind="operator",
                        entity_name_version="<unknown>",
                        source_file="<runtime>",
                        source_span="<runtime>",
                        profiles=(),
                        posture_ref=None,
                        details={"operator_ceilings": str(rge.operator_overrides.ceilings)},
                    )
                )

        if rge.operator_overrides.provider_capabilities and not self._provider_capabilities_within_bounds(
            rge.operator_overrides.provider_capabilities,
            rge.provider_capabilities,
        ):
            diagnostics.append(
                GovernanceDiagnostic(
                    code="runtime_admissibility.provider_capability_override_exceeds_registry",
                    message="Provider capability overrides exceed registry envelope",
                    stage="runtime_admissibility",
                    entity_kind="operator",
                    entity_name_version="<unknown>",
                    source_file="<runtime>",
                    source_span="<runtime>",
                    profiles=(),
                    posture_ref=None,
                    details={
                        "provider_capabilities": str(rge.operator_overrides.provider_capabilities),
                    },
                )
            )
        
        return diagnostics

    @staticmethod
    def _ceilings_within_bounds(
        candidate: RuntimeCeilings,
        limit: RuntimeCeilings,
    ) -> bool:
        """Check if candidate ceilings are within limit bounds.
        
        Returns True if all candidate values ≤ limit values (inclusive).
        """
        return (
            candidate.max_recursion_depth <= limit.max_recursion_depth
            and candidate.max_persona_hops <= limit.max_persona_hops
            and candidate.max_cluster_fanout <= limit.max_cluster_fanout
            and candidate.max_assembly_depth <= limit.max_assembly_depth
            and candidate.max_chorus_concurrency <= limit.max_chorus_concurrency
            and candidate.max_scena_parallelism <= limit.max_scena_parallelism
            and candidate.max_active_tasks <= limit.max_active_tasks
            and candidate.max_spawned_personas <= limit.max_spawned_personas
            and candidate.max_spawned_clusters <= limit.max_spawned_clusters
        )

    @staticmethod
    def _provider_capabilities_within_bounds(
        candidate: ProviderCapabilityEnvelope,
        limit: ProviderCapabilityEnvelope,
    ) -> bool:
        return (
            set(candidate.allowed_providers).issubset(set(limit.allowed_providers))
            and set(candidate.allowed_model_families).issubset(set(limit.allowed_model_families))
            and set(candidate.allowed_model_versions).issubset(set(limit.allowed_model_versions))
            and set(candidate.allowed_tool_classes).issubset(set(limit.allowed_tool_classes))
            and set(candidate.allowed_tool_capabilities).issubset(set(limit.allowed_tool_capabilities))
            and set(candidate.allowed_memory_types).issubset(set(limit.allowed_memory_types))
            and set(candidate.allowed_embedding_providers).issubset(
                set(limit.allowed_embedding_providers)
            )
            and set(candidate.allowed_external_api_classes).issubset(
                set(limit.allowed_external_api_classes)
            )
            and set(candidate.allowed_plugin_compatibility_classes).issubset(
                set(limit.allowed_plugin_compatibility_classes)
            )
        )

    @staticmethod
    def _compute_envelope_hash(
        effective_ir_governance: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
    ) -> str:
        """Compute deterministic hash of governance envelopes.
        
        Used for audit and replay identification.
        
        Returns:
            Hex-encoded SHA256 hash.
        """
        content = f"{effective_ir_governance.pretty()}|{rge.runtime_version}|{rge.ceilings}"
        return hashlib.sha256(content.encode()).hexdigest()

    @staticmethod
    def _stable_json_hash(payload: object) -> str:
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str).encode()
        return hashlib.sha256(encoded).hexdigest()

    def _compute_rge_hash(self, rge: RuntimeGovernanceEnvelope) -> str:
        return self._stable_json_hash(
            {
                "runtime_version": rge.runtime_version,
                "ceilings": asdict(rge.ceilings),
                "provider_capabilities": asdict(rge.provider_capabilities),
                "workspace_defaults": {
                    "ceilings": asdict(rge.workspace_defaults.ceilings),
                    "provider_capabilities": asdict(rge.workspace_defaults.provider_capabilities),
                    "allow_unsafe_operations": rge.workspace_defaults.allow_unsafe_operations,
                    "require_audit_logging": rge.workspace_defaults.require_audit_logging,
                },
                "scena_overrides": {
                    "ceilings": None
                    if rge.scena_overrides.ceilings is None
                    else asdict(rge.scena_overrides.ceilings),
                    "provider_capabilities": None
                    if rge.scena_overrides.provider_capabilities is None
                    else asdict(rge.scena_overrides.provider_capabilities),
                },
                "operator_overrides": {
                    "ceilings": None
                    if rge.operator_overrides.ceilings is None
                    else asdict(rge.operator_overrides.ceilings),
                    "provider_capabilities": None
                    if rge.operator_overrides.provider_capabilities is None
                    else asdict(rge.operator_overrides.provider_capabilities),
                },
            }
        )

    def _compute_effective_ir_hash(self, effective_ir_governance: GovernanceEnvelopeIR) -> str:
        return self._stable_json_hash(
            {
                "posture_ref": effective_ir_governance.posture_ref,
                "profiles": effective_ir_governance.profiles,
                "identity": effective_ir_governance.identity,
                "governance": effective_ir_governance.governance,
                "behavioral": effective_ir_governance.behavioral,
                "lifecycle": effective_ir_governance.lifecycle,
                "forensics": effective_ir_governance.forensics,
                "ethics": effective_ir_governance.ethics,
                "compatibility": effective_ir_governance.compatibility,
                "metadata": effective_ir_governance.metadata,
            }
        )

    def _build_runtime_identity(
        self,
        *,
        effective_ir_hash: str,
        rge: RuntimeGovernanceEnvelope,
    ) -> RuntimeIdentityEnvelope:
        timestamp_started = datetime.now(timezone.utc)
        scena_id = "<unknown_scena>"
        workspace_id = rge.audit.policy_source or "<unknown_workspace>"
        operator_id = rge.audit.created_by or None
        # execution_id must be deterministic across executions (GRE-01).
        # It is derived from scena_id + effective_ir_hash only, NOT from the
        # per-execution wall-clock timestamp_started. (Batch J.0-REMEDIATION)
        seed = f"{scena_id}|{effective_ir_hash}"
        execution_id = str(uuid.uuid5(uuid.NAMESPACE_URL, seed))
        initiator_identity = rge.audit.created_by or "<unknown_initiator>"
        owner_identity = initiator_identity
        effective_execution_identity = "runtime.service.default"
        return RuntimeIdentityEnvelope(
            execution_id=execution_id,
            scena_id=scena_id,
            workspace_id=workspace_id,
            initiator_identity=initiator_identity,
            owner_identity=owner_identity,
            effective_execution_identity=effective_execution_identity,
            operator_id=operator_id,
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            chorus_id=None,
            timestamp_started=timestamp_started,
        )

    @staticmethod
    def _provider_selection_record(runtime_context: RuntimeContext) -> ProviderSelectionRecord:
        return ProviderSelectionRecord(
            provider=runtime_context.selected_provider,
            model_family=runtime_context.selected_model_family,
            model_version=runtime_context.selected_model_version,
            tool_classes=tuple(sorted(set(runtime_context.selected_tool_classes))),
            tool_capabilities=tuple(sorted(set(runtime_context.selected_tool_capabilities))),
            memory_type=runtime_context.selected_memory_type,
            embedding_provider=runtime_context.selected_embedding_provider,
            external_api_class=runtime_context.selected_external_api_class,
            plugin_compatibility_class=runtime_context.selected_plugin_compatibility_class,
        )

    @staticmethod
    def _ceiling_state_record(runtime_context: RuntimeContext) -> CeilingStateRecord:
        return CeilingStateRecord(
            recursion_depth=runtime_context.recursion_depth,
            persona_hops=runtime_context.persona_hop_count,
            cluster_fanout=runtime_context.cluster_fanout,
            assembly_depth=runtime_context.assembly_depth,
            chorus_concurrency=runtime_context.concurrent_assemblies,
            scena_parallelism=runtime_context.parallel_choruses,
            active_tasks=runtime_context.active_task_count,
            spawned_personas=runtime_context.spawned_persona_count,
            spawned_clusters=runtime_context.spawned_cluster_count,
        )
