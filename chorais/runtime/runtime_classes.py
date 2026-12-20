from __future__ import annotations

import json
from dataclasses import InitVar, dataclass, field, fields, is_dataclass
from types import MappingProxyType
from typing import Any, Iterable, Literal, Mapping, NotRequired, Protocol, TypedDict

from .governance_defaults import resolve_runtime_governance_posture
from .governance_provider_pipe_contract import PipeMetadata, ProviderMetadata

RuntimeTraceEventKind = Literal[
    "runtime_start",
    "runtime_end",
    "runtime_loop_start",
    "runtime_loop_terminated",
    "runtime_loop_observability_start",
    "runtime_loop_observability_end",
    "stage_start",
    "stage_end",
    "stage_execution_start",
    "stage_execution_end",
    "stage_observability_start",
    "stage_observability_end",
    "tool_invocation",
    "tool_result",
    "tool_invocation_start",
    "tool_invocation_governance_preflight",
    "tool_invocation_provider_binding",
    "tool_invocation_provider_call",
    "tool_invocation_governance_postflight",
    "tool_invocation_end",
    "tool_invocation_error",
    "memory_read",
    "memory_write",
    "memory_search",
    "memory_delete",
    "memory_operation_start",
    "memory_governance_preflight",
    "memory_adapter_call",
    "memory_governance_postflight",
    "memory_operation_end",
    "transition_decision",
    "routing_start",
    "predicate_evaluated",
    "decision_evaluated",
    "routing_selected",
    "routing_terminated",
    "routing_observability",
    "binding_resolved",
    "binding_refused",
    "policy_violation",
    "error_raised",
    "error_handled",
]

RUNTIME_TRACE_EVENT_KINDS: tuple[RuntimeTraceEventKind, ...] = (
    "runtime_start",
    "runtime_end",
    "runtime_loop_start",
    "runtime_loop_terminated",
    "runtime_loop_observability_start",
    "runtime_loop_observability_end",
    "stage_start",
    "stage_end",
    "stage_execution_start",
    "stage_execution_end",
    "stage_observability_start",
    "stage_observability_end",
    "tool_invocation",
    "tool_result",
    "tool_invocation_start",
    "tool_invocation_governance_preflight",
    "tool_invocation_provider_binding",
    "tool_invocation_provider_call",
    "tool_invocation_governance_postflight",
    "tool_invocation_end",
    "tool_invocation_error",
    "memory_read",
    "memory_write",
    "memory_search",
    "memory_delete",
    "memory_operation_start",
    "memory_governance_preflight",
    "memory_adapter_call",
    "memory_governance_postflight",
    "memory_operation_end",
    "transition_decision",
    "routing_start",
    "predicate_evaluated",
    "decision_evaluated",
    "routing_selected",
    "routing_terminated",
    "routing_observability",
    "binding_resolved",
    "binding_refused",
    "policy_violation",
    "error_raised",
    "error_handled",
)

StageResultStatus = Literal["success", "error", "handled_error"]
NextStepKind = Literal["next_stage", "terminate_success", "terminate_error"]
ToolInvocationStatus = Literal["success", "error"]
ExecutableStageType = Literal[
    "prompt",
    "tool",
    "decision",
    "composite",
    "terminal",
    "error",
]
CanonicalErrorSeverity = Literal["info", "warning", "error", "critical"]
CanonicalErrorOrigin = Literal[
    "stage_executor",
    "predicate_evaluator",
    "tool_invoker",
    "provider_adapter",
    "workspace_adapter",
    "memory_adapter",
    "memory_governance",
    "governance_resolver",
    "trace_governance",
    "policy_violation_handler",
    "router",
    "runtime",
]

RuntimeTraceEventSource = Literal[
    "runtime",
    "runtime_loop",
    "planner",
    "stage_executor",
    "router",
    "tool_invoker",
    "provider_adapter",
    "memory_adapter",
    "policy_violation_handler",
]

RUNTIME_TRACE_EVENT_SOURCES: tuple[RuntimeTraceEventSource, ...] = (
    "memory_adapter",
    "planner",
    "policy_violation_handler",
    "provider_adapter",
    "router",
    "runtime",
    "runtime_loop",
    "stage_executor",
    "tool_invoker",
)

SensitivityLabel = Literal["public", "internal", "confidential", "restricted"]


class RuntimeTraceEvent(TypedDict):
    event_id: str
    event_kind: RuntimeTraceEventKind
    source: RuntimeTraceEventSource
    logical_time: int
    metadata: dict[str, Any]


class CanonicalError(TypedDict):
    severity: CanonicalErrorSeverity
    code: str
    message: str
    origin: CanonicalErrorOrigin
    metadata: dict[str, Any]


# ---------------------------------------------------------------------------
# WS-7 W7-M1 canonical governance-evidence contract (W7-M1 evidence identity).
# Additive evidence-only vocabulary: describes actual governance enforcement,
# it does not change any admission/refusal decision, ordering or eligibility.
# ---------------------------------------------------------------------------

GovernanceEnforcementPoint = Literal[
    "authoring_validation",
    "runtime_admission",
    "dispatch_validation",
    "replay_revalidation",
]

GOVERNANCE_ENFORCEMENT_POINTS: tuple[GovernanceEnforcementPoint, ...] = (
    "authoring_validation",
    "runtime_admission",
    "dispatch_validation",
    "replay_revalidation",
)

GovernanceDecisionValue = Literal["admitted", "refused", "excluded"]

GOVERNANCE_DECISION_VALUES: tuple[GovernanceDecisionValue, ...] = (
    "admitted",
    "refused",
    "excluded",
)

GOVERNANCE_EVIDENCE_SCHEMA_VERSION = "ws7-governance-evidence:1.0"


class GovernancePolicyAttribution(TypedDict):
    """Policy identity/version attribution block with explicit presence indicators.

    Absent optional values are omitted (never fabricated); when identity or
    version is unavailable, ``identity_present``/``version_present`` are False
    and an ``absence_reason`` is recorded instead of a default value.
    """

    identity_present: bool
    version_present: bool
    identity: NotRequired[str]
    version: NotRequired[str]
    absence_reason: NotRequired[str]
    evidence_source: NotRequired[str]


class GovernanceEvidenceRecord(TypedDict):
    """Canonical governance-evidence record (W7-M1 §3.1 logical shape).

    Illustrative-only in the commission; the authoritative executable shape is
    this TypedDict plus the journal-level frozen dataclass in
    ``accepted_output_journal.py``. Optional values are omitted when absent.
    """

    schema_version: str
    decision_id: str
    enforcement_point: GovernanceEnforcementPoint
    decision: GovernanceDecisionValue
    execution_id: str
    policy: GovernancePolicyAttribution
    execution_disposition: str
    stage_id: NotRequired[str]
    invocation_id: NotRequired[str]
    subject_id: NotRequired[str]
    resource_id: NotRequired[str]
    evidence_digest: NotRequired[str]


def governance_policy_attribution(
    *,
    identity: str | None,
    version: str | None,
    absence_reason: str | None = None,
    evidence_source: str | None = None,
) -> GovernancePolicyAttribution:
    """Build explicit policy attribution with presence indicators (no fabrication)."""

    attribution: GovernancePolicyAttribution = {
        "identity_present": bool(identity and str(identity).strip()),
        "version_present": bool(version and str(version).strip()),
    }
    if identity and str(identity).strip():
        attribution["identity"] = str(identity).strip()
    if version and str(version).strip():
        attribution["version"] = str(version).strip()
    if not (identity and str(identity).strip()) or not (version and str(version).strip()):
        if absence_reason and str(absence_reason).strip():
            attribution["absence_reason"] = str(absence_reason).strip()
    if evidence_source and str(evidence_source).strip():
        attribution["evidence_source"] = str(evidence_source).strip()
    return attribution


def governance_evidence_record(
    *,
    decision_id: str,
    execution_id: str,
    enforcement_point: str,
    decision: str,
    execution_disposition: str,
    policy: GovernancePolicyAttribution,
    stage_id: str | None = None,
    invocation_id: str | None = None,
    subject_id: str | None = None,
    resource_id: str | None = None,
    evidence_digest: str | None = None,
) -> GovernanceEvidenceRecord:
    """Authoritative governance-evidence record constructor (W7-M1).

    Keyword-only, additive evidence-only builder mirroring ``canonical_error``
    style. Enforces the closed enforcement-point and decision vocabularies at
    construction time (unknown values fail typed validation) and omits absent
    optional values rather than fabricating them.
    """

    if enforcement_point not in GOVERNANCE_ENFORCEMENT_POINTS:
        raise ValueError(
            "governance enforcement_point must be one of "
            f"{GOVERNANCE_ENFORCEMENT_POINTS}, got {enforcement_point!r}"
        )
    if decision not in GOVERNANCE_DECISION_VALUES:
        raise ValueError(
            "governance decision must be one of "
            f"{GOVERNANCE_DECISION_VALUES}, got {decision!r}"
        )
    _require_evidence_string("decision_id", decision_id)
    _require_evidence_string("execution_id", execution_id)
    _require_evidence_string("execution_disposition", execution_disposition)
    if not isinstance(policy, Mapping):
        raise TypeError("policy attribution must be a mapping")
    record: GovernanceEvidenceRecord = {
        "schema_version": GOVERNANCE_EVIDENCE_SCHEMA_VERSION,
        "decision_id": decision_id.strip(),
        "enforcement_point": enforcement_point,
        "decision": decision,
        "execution_id": execution_id.strip(),
        "policy": policy,
        "execution_disposition": execution_disposition.strip(),
    }
    if stage_id and str(stage_id).strip():
        record["stage_id"] = str(stage_id).strip()
    if invocation_id and str(invocation_id).strip():
        record["invocation_id"] = str(invocation_id).strip()
    if subject_id and str(subject_id).strip():
        record["subject_id"] = str(subject_id).strip()
    if resource_id and str(resource_id).strip():
        record["resource_id"] = str(resource_id).strip()
    if evidence_digest and str(evidence_digest).strip():
        record["evidence_digest"] = str(evidence_digest).strip()
    return record


def _require_evidence_string(field_name: str, value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"governance evidence {field_name} must be a non-empty string")


@dataclass(frozen=True, slots=True)
class CapabilityProfile:
    tools: tuple[str, ...] = ()
    providers: tuple[str, ...] = ()
    memory_scopes: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "tools", tuple(self.tools))
        object.__setattr__(self, "providers", tuple(self.providers))
        object.__setattr__(self, "memory_scopes", tuple(self.memory_scopes))


@dataclass(frozen=True, slots=True)
class RuntimeClock:
    logical_time: int = 0

    def __post_init__(self) -> None:
        if self.logical_time < 0:
            raise ValueError("runtime logical_time must be >= 0")

    def tick(self, step: int = 1) -> RuntimeClock:
        if step <= 0:
            raise ValueError("runtime clock step must be > 0")
        return RuntimeClock(logical_time=self.logical_time + step)


def has_governance_schema_version(metadata: Mapping[str, Any] | None) -> bool:
    if not isinstance(metadata, Mapping):
        return False
    return bool(str(metadata.get("governance_schema_version") or "").strip())


@dataclass(frozen=True, slots=True)
class PersonaRuntimeContext:
    # G-P1 governance-profile remediation canonical contract:
    # - governance_profile_id: explicit profile identity
    # - governanceMetadata: explicit runtime governance metadata mapping
    # - no implicit defaults or snake_case promotion
    persona_id: str
    correlation_id: str
    governance_profile_id: str
    initial_payload: Mapping[str, Any] = field(default_factory=dict)
    initial_memory_handles: tuple[str, ...] = ()
    capability_profile: CapabilityProfile = field(default_factory=CapabilityProfile)
    provider_registry_ref: str = ""
    randomness_seed: str = ""
    runtime_clock: RuntimeClock = field(default_factory=RuntimeClock)
    trace_id: str = ""
    execution_limits: Mapping[str, Any] = field(default_factory=dict)
    provider_bindings: Mapping[str, str] = field(default_factory=dict)
    memory_bindings: Mapping[str, str] = field(default_factory=dict)
    governanceMetadata: Mapping[str, Any] = field(default_factory=dict)
    # G3-H2 default governance posture injection: defaults are consulted only
    # when the artefact is ungoverned and never override explicit governance.
    default_governance_schema_version: str | None = None
    default_governanceMetadata: Mapping[str, Any] = field(default_factory=dict)
    governance_metadata: InitVar[Mapping[str, Any] | None] = None

    def __post_init__(self, governance_metadata: Mapping[str, Any] | None) -> None:
        if isinstance(governance_metadata, property):
            governance_metadata = None
        if not self.persona_id:
            raise ValueError("persona_id must be non-empty")
        if not self.correlation_id:
            raise ValueError("correlation_id must be non-empty")
        if not self.governance_profile_id:
            raise ValueError("governance_profile_id must be non-empty")
        if not self.trace_id:
            raise ValueError("trace_id must be non-empty")
        object.__setattr__(self, "initial_payload", _freeze_mapping(self.initial_payload))
        object.__setattr__(self, "initial_memory_handles", tuple(self.initial_memory_handles))
        object.__setattr__(self, "execution_limits", _freeze_mapping(self.execution_limits))
        object.__setattr__(self, "provider_bindings", _freeze_mapping(self.provider_bindings))
        object.__setattr__(self, "memory_bindings", _freeze_mapping(self.memory_bindings))
        object.__setattr__(self, "default_governanceMetadata", _freeze_mapping(self.default_governanceMetadata))
        metadata = self.governanceMetadata
        if governance_metadata is not None and len(self.governanceMetadata) == 0:
            metadata = governance_metadata
        if not isinstance(metadata, Mapping):
            raise ValueError("governanceMetadata must be a mapping")
        metadata_map = dict(metadata)
        explicit_schema_version = str(metadata_map.get("governance_schema_version") or "").strip() or None

        if explicit_schema_version and not metadata_map:
            raise ValueError("governanceMetadata must be a non-empty mapping for governed flows")

        if not metadata_map:
            posture = resolve_runtime_governance_posture(
                explicit_governance_schema_version=None,
                explicit_governance_metadata=None,
                defaults={
                    "default_governance_schema_version": self.default_governance_schema_version,
                    "default_governanceMetadata": dict(self.default_governanceMetadata),
                },
                governance_profile_id=self.governance_profile_id,
                namespace="runtime",
                policy_set=self.governance_profile_id,
            )
            if posture.governance_schema_version:
                # G3-R1 runtime context compatibility: defaults are only applied
                # when the incoming flow is ungoverned.
                metadata_map = dict(posture.governanceMetadata)

        object.__setattr__(self, "governanceMetadata", _freeze_mapping(metadata_map))

    @property
    def governance_metadata(self) -> Mapping[str, Any]:
        """Backward-compatible alias for legacy runtime callsites."""

        return self.governanceMetadata

    def to_canonical_dict(self) -> dict[str, Any]:
        return to_canonical_dict(self)

    def to_canonical_json(self) -> str:
        return to_canonical_json(self)


# ---------------------------------------------------------------------------
# X.8.14 Canonical Runtime Object Specification (CRoS)
# Governance-only data shapes consumed by X.8.17 (evaluator -> runtime)
# and enforced in runtime paths by X.9.x.
# ---------------------------------------------------------------------------

# X.8.14R remediation:
# Runtime-facing governance metadata uses the explicit RuntimeGovernanceMetadata
# namespace. Legacy GovernanceMetadata remains as a compatibility alias.


@dataclass(frozen=True, slots=True)
class RuntimeGovernanceMetadata:
    # X.8.14 canonical governance identifier; no implicit derivation allowed.
    governanceId: str
    # G-T1 governance schema versioning: runtime uses semantic schema version.
    governance_schema_version: str
    # Canonical namespace carrier from prior X.8 conformance work.
    namespace: str
    # Canonical policy set identity that runtime will consume as-is in X.8.17.
    policySet: str


# Backward-compatible runtime alias retained during X.8.14R migration.
GovernanceMetadata = RuntimeGovernanceMetadata


def adapt_registry_governance_metadata_to_runtime(
    metadata: Mapping[str, Any],
) -> RuntimeGovernanceMetadata:
    """Structural adapter from registry governance payload to runtime metadata."""

    return RuntimeGovernanceMetadata(
        governanceId=_require_string(metadata, "governanceId"),
        governance_schema_version=_require_string(metadata, "governance_schema_version"),
        namespace=_require_string(metadata, "namespace"),
        policySet=_require_string(metadata, "policySet"),
    )


@dataclass(frozen=True, slots=True)
class ProviderRef:
    # Canonical provider identifier (lowerCamelCase field per X.8 naming rules).
    name: str
    # Namespace is explicit to prevent cross-namespace ambiguity.
    namespace: str
    # Optional X.8.16 governance metadata contract; no behavior at this surface.
    metadata: ProviderMetadata | None = None


@dataclass(frozen=True, slots=True)
class PipeRef:
    # Canonical pipe identifier (no behavioral payload on ref objects).
    name: str
    # Namespace is explicit to keep resolution governance-only and deterministic.
    namespace: str
    # Optional X.8.16 governance metadata contract; no behavior at this surface.
    metadata: PipeMetadata | None = None


@dataclass(frozen=True, slots=True)
class PersonaContext:
    # Canonical persona identifier; used directly by X.8.17 projection.
    id: str
    # Canonical provenance-carrying namespace; no inferred fallback.
    namespace: str
    # G3-R1 runtime context compatibility: persona contexts may be ungoverned.
    governanceMetadata: RuntimeGovernanceMetadata | None


@dataclass(frozen=True, slots=True)
class ClusterContext:
    # Canonical cluster identifier; immutable governance surface only.
    id: str
    # Explicit namespace prevents implicit cluster scope transitions.
    namespace: str
    # G3-R1 runtime context compatibility: cluster contexts may be ungoverned.
    governanceMetadata: RuntimeGovernanceMetadata | None


@dataclass(frozen=True, slots=True)
class RuntimeStep:
    # G-C1 runtime_steps contract remediation:
    # - step_id is represented by field `id` (legacy-compatible) and property `step_id`
    # - stage_id is mandatory and must map to an executable plan stage
    # - no implicit defaults at this structural layer
    # Canonical deterministic step identity produced by evaluator in X.8.17.
    id: str
    # Canonical stage identity consumed by runtime observability/determinism traces.
    stage_id: str
    # Step namespace for strict canonical routing and conformance checks.
    namespace: str
    # G3-R1 runtime context compatibility: governed steps carry governance
    # metadata; ungoverned steps omit it.
    governanceMetadata: RuntimeGovernanceMetadata | None
    # Optional structural refs only; no provider/pipe behavior at this layer.
    providerRef: ProviderRef | None = None
    pipeRef: PipeRef | None = None
    # Context anchors are structural only; transition semantics are out of scope.
    personaContext: PersonaContext | None = None
    clusterContext: ClusterContext | None = None

    def __post_init__(self) -> None:
        if not isinstance(self.id, str) or not self.id.strip():
            raise ValueError("RuntimeStep.id must be a non-empty string")
        if not isinstance(self.stage_id, str) or not self.stage_id.strip():
            raise ValueError("RuntimeStep.stage_id must be a non-empty string")
        if not isinstance(self.namespace, str) or not self.namespace.strip():
            raise ValueError("RuntimeStep.namespace must be a non-empty string")

    @property
    def step_id(self) -> str:
        """Canonical alias for runtime step identity in G-C1 contract docs."""

        return self.id


@dataclass(frozen=True, slots=True)
class ExecutableStage:
    stage_id: str
    stage_kind: ExecutableStageType | str
    payload: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.stage_id:
            raise ValueError("stage_id must be non-empty")
        if not self.stage_kind:
            raise ValueError("stage_kind must be non-empty")
        object.__setattr__(self, "payload", _freeze_mapping(self.payload))

    @property
    def stage_type(self) -> str:
        return str(self.stage_kind)

    @property
    def config(self) -> Mapping[str, Any]:
        return self.payload


@dataclass(frozen=True, slots=True)
class Transition:
    from_stage_id: str
    to_stage_id: str
    transition_id: str
    priority: int = 0
    condition_id: str | None = None

    def __post_init__(self) -> None:
        if not self.from_stage_id or not self.to_stage_id:
            raise ValueError("transition stages must be non-empty")
        if not self.transition_id:
            raise ValueError("transition_id must be non-empty")


@dataclass(frozen=True, slots=True)
class ExecutablePlan:
    entry_stage_id: str
    stages_by_id: Mapping[str, ExecutableStage]
    transition_graph: Mapping[str, tuple[Transition, ...]]
    stage_policies: Mapping[str, Any] = field(default_factory=dict)
    tool_policies: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.entry_stage_id:
            raise ValueError("entry_stage_id must be non-empty")
        if self.entry_stage_id not in self.stages_by_id:
            raise ValueError("entry_stage_id must exist in stages_by_id")

        frozen_stages: dict[str, ExecutableStage] = dict(self.stages_by_id)
        frozen_graph: dict[str, tuple[Transition, ...]] = {}
        for stage_id, transitions in self.transition_graph.items():
            frozen_graph[stage_id] = tuple(transitions)

        object.__setattr__(self, "stages_by_id", MappingProxyType(frozen_stages))
        object.__setattr__(self, "transition_graph", MappingProxyType(frozen_graph))
        object.__setattr__(self, "stage_policies", _freeze_mapping(self.stage_policies))
        object.__setattr__(self, "tool_policies", _freeze_mapping(self.tool_policies))


@dataclass(slots=True)
class RuntimeState:
    current_stage_id: str
    logical_time: int = 0
    stage_counter: int = 0
    tool_invocation_counter: int = 0
    recursion_depth: int = 0
    accumulated_outputs: dict[str, Any] = field(default_factory=dict)
    memory_deltas: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    stage_locals: dict[str, Any] = field(default_factory=dict)
    terminated: bool = False

    def __post_init__(self) -> None:
        if not self.current_stage_id:
            raise ValueError("current_stage_id must be non-empty")
        if self.logical_time < 0:
            raise ValueError("logical_time must be >= 0")
        if self.stage_counter < 0:
            raise ValueError("stage_counter must be >= 0")
        if self.tool_invocation_counter < 0:
            raise ValueError("tool_invocation_counter must be >= 0")
        if self.recursion_depth < 0:
            raise ValueError("recursion_depth must be >= 0")


@dataclass(frozen=True, slots=True)
class ToolInvocationRequest:
    tool_id: str
    provider_id: str
    arguments: Mapping[str, Any] = field(default_factory=dict)
    stage_id: str = ""
    invocation_index: int = 0
    call_kind: Literal["model", "tool", "workspace"] = "tool"
    persona_id: str = ""
    policies: Mapping[str, Any] = field(default_factory=dict)
    redaction_metadata: Mapping[str, str] | None = None

    def __post_init__(self) -> None:
        if not self.tool_id:
            raise ValueError("tool_id must be non-empty")
        if not self.provider_id:
            raise ValueError("provider_id must be non-empty")
        if self.invocation_index < 0:
            raise ValueError("invocation_index must be >= 0")
        if self.call_kind not in ("model", "tool", "workspace"):
            raise ValueError("call_kind must be 'model', 'tool', or 'workspace'")
        if not self.persona_id:
            raise ValueError("persona_id must be non-empty")
        object.__setattr__(self, "arguments", _freeze_mapping(self.arguments))
        object.__setattr__(self, "policies", _freeze_mapping(self.policies))
        if self.redaction_metadata is not None:
            object.__setattr__(self, "redaction_metadata", _freeze_mapping(self.redaction_metadata))


@dataclass(frozen=True, slots=True)
class ToolInvocationResult:
    tool_id: str
    status: ToolInvocationStatus
    payload: Mapping[str, Any] = field(default_factory=dict)
    error: Mapping[str, Any] | None = None
    raw_response: Mapping[str, Any] | None = None
    events: tuple[RuntimeTraceEvent, ...] = ()

    def __post_init__(self) -> None:
        if not self.tool_id:
            raise ValueError("tool_id must be non-empty")
        if self.status not in ("success", "error"):
            raise ValueError("status must be 'success' or 'error'")
        if self.status == "success" and self.error is not None:
            raise ValueError("error must be None when status is 'success'")
        if self.status == "error" and self.error is None:
            raise ValueError("error must be provided when status is 'error'")
        object.__setattr__(self, "payload", _freeze_mapping(self.payload))
        if self.error is not None:
            object.__setattr__(self, "error", _freeze_mapping(self.error))
        if self.raw_response is not None:
            object.__setattr__(self, "raw_response", _freeze_mapping(self.raw_response))
        object.__setattr__(self, "events", tuple(self.events))

    @property
    def success(self) -> bool:
        return self.status == "success"

    @property
    def output(self) -> Mapping[str, Any] | None:
        return self.payload if self.status == "success" else None

    @property
    def errors(self) -> list[CanonicalError]:
        if self.error is None:
            return []
        return [
            {
                "severity": str(self.error.get("severity") or "error"),
                "code": str(self.error.get("code") or "runtime.tool.error"),
                "message": str(self.error.get("message") or "Tool invocation failed"),
                "origin": str(self.error.get("origin") or "tool_invoker"),
                "metadata": to_canonical_dict({"value": self.error.get("metadata") or {}})["value"],
            }
        ]


@dataclass(slots=True)
class StageResult:
    status: StageResultStatus
    outputs: dict[str, Any] = field(default_factory=dict)
    tool_results: list[ToolInvocationResult] = field(default_factory=list)
    errors: list[CanonicalError] = field(default_factory=list)
    events: list[RuntimeTraceEvent] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.status not in ("success", "error", "handled_error"):
            raise ValueError("invalid StageResult status")


@dataclass(frozen=True, slots=True)
class NextStep:
    kind: NextStepKind
    next_stage_id: str | None = None
    termination_reason: str | None = None
    routing_metadata: Mapping[str, Any] = field(default_factory=dict)
    termination_payload: Mapping[str, Any] | None = None

    def __post_init__(self) -> None:
        if self.kind not in ("next_stage", "terminate_success", "terminate_error"):
            raise ValueError("invalid NextStep kind")
        if self.kind == "next_stage" and not self.next_stage_id:
            raise ValueError("next_stage_id is required when kind is 'next_stage'")
        if self.kind != "next_stage" and self.next_stage_id is not None:
            raise ValueError("next_stage_id must be None for termination kinds")
        object.__setattr__(self, "routing_metadata", _freeze_mapping(self.routing_metadata))
        if self.termination_payload is not None:
            object.__setattr__(self, "termination_payload", _freeze_mapping(self.termination_payload))


@dataclass(frozen=True, slots=True)
class ProviderResponse:
    capability_id: str
    payload: Mapping[str, Any] = field(default_factory=dict)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.capability_id:
            raise ValueError("capability_id must be non-empty")
        object.__setattr__(self, "payload", _freeze_mapping(self.payload))
        object.__setattr__(self, "metadata", _freeze_mapping(self.metadata))


@dataclass(frozen=True, slots=True)
class MemoryReadResult:
    scope: str
    records: tuple[dict[str, Any], ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "records", tuple(_canonicalise(record) for record in self.records))


@dataclass(frozen=True, slots=True)
class MemoryWriteResult:
    scope: str
    key: str
    acknowledged: bool
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.scope:
            raise ValueError("scope must be non-empty")
        if not self.key:
            raise ValueError("key must be non-empty")
        object.__setattr__(self, "metadata", _freeze_mapping(self.metadata))


@dataclass(frozen=True, slots=True)
class MemorySearchResult:
    scope: str
    matches: tuple[dict[str, Any], ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "matches", tuple(_canonicalise(match) for match in self.matches))


class ProviderAdapter(Protocol):
    def capabilities(self) -> list[str]:
        ...

    def invoke(
        self,
        capability_id: str,
        payload: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> ProviderResponse:
        ...


class MemoryAdapter(Protocol):
    def read(
        self,
        scope: str,
        query: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> MemoryReadResult:
        ...

    def write(
        self,
        scope: str,
        key: str,
        value: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> MemoryWriteResult:
        ...

    def search(
        self,
        scope: str,
        query: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> MemorySearchResult:
        ...


def sort_runtime_trace_events(events: Iterable[RuntimeTraceEvent]) -> list[RuntimeTraceEvent]:
    return sorted(events, key=lambda event: (event["logical_time"], event["event_id"]))


def build_runtime_step(payload: Mapping[str, Any]) -> RuntimeStep:
    """Build a canonical RuntimeStep from evaluator-projected payload (X.8.17 input shape)."""

    governance_metadata: RuntimeGovernanceMetadata | None = None
    if payload.get("governanceMetadata") is not None:
        governance_payload = _require_mapping(payload, "governanceMetadata")
        governance_metadata = RuntimeGovernanceMetadata(
            governanceId=_require_string(governance_payload, "governanceId"),
            governance_schema_version=_require_string(
                governance_payload,
                "governance_schema_version",
            ),
            namespace=_require_string(governance_payload, "namespace"),
            policySet=_require_string(governance_payload, "policySet"),
        )

    provider_ref = _build_provider_ref(payload.get("providerRef"))
    pipe_ref = _build_pipe_ref(payload.get("pipeRef"))
    persona_context = _build_persona_context(payload.get("personaContext"))
    cluster_context = _build_cluster_context(payload.get("clusterContext"))

    return RuntimeStep(
        id=_require_string(payload, "id"),
        stage_id=_require_string(payload, "stage_id"),
        namespace=_require_string(payload, "namespace"),
        governanceMetadata=governance_metadata,
        providerRef=provider_ref,
        pipeRef=pipe_ref,
        personaContext=persona_context,
        clusterContext=cluster_context,
    )


def build_runtime_steps(payloads: Iterable[Mapping[str, Any]]) -> tuple[RuntimeStep, ...]:
    """Build canonical RuntimeStep tuples with stable input-order preservation."""

    return tuple(build_runtime_step(payload) for payload in payloads)


def build_runtime_steps_from_plan(
    *,
    plan: ExecutablePlan,
    governance: RuntimeGovernanceMetadata | None,
    persona_id: str,
    cluster_id: str,
) -> tuple[RuntimeStep, ...]:
    """Build canonical runtime_steps directly from executable plan structure.

    G-C1 runtime_steps contract remediation: this builder is explicit-only and
    derives step entries from real plan stage ids. It does not infer provider or
    pipe references and it does not synthesize governance defaults.
    """

    persona_context = PersonaContext(
        id=_require_string({"id": persona_id}, "id"),
        namespace=governance.namespace if governance is not None else "runtime",
        governanceMetadata=governance,
    )
    cluster_context = ClusterContext(
        id=_require_string({"id": cluster_id}, "id"),
        namespace=governance.namespace if governance is not None else "runtime",
        governanceMetadata=governance,
    )

    steps: list[RuntimeStep] = []
    for stage_id in plan.stages_by_id.keys():
        if not isinstance(stage_id, str) or not stage_id.strip():
            raise ValueError("plan contains invalid empty stage_id for runtime_steps")
        canonical_stage_id = stage_id.strip()
        steps.append(
            RuntimeStep(
                id=f"plan:{canonical_stage_id}",
                stage_id=canonical_stage_id,
                namespace=governance.namespace if governance is not None else "runtime",
                governanceMetadata=governance,
                personaContext=persona_context,
                clusterContext=cluster_context,
            )
        )
    return tuple(steps)


def to_canonical_json(value: Any) -> str:
    return json.dumps(_canonicalise(value), sort_keys=True, indent=2)


def to_canonical_dict(value: Any) -> dict[str, Any]:
    canonical = _canonicalise(value)
    if not isinstance(canonical, dict):
        raise TypeError("value must canonicalise to a JSON object")
    return canonical


def canonical_payload(payload: Any) -> dict[str, Any]:
    """Authoritative payload canonicalisation for runtime error/trace surfaces.

    ECOS-A WU-3D D1: single implementation consolidating the identical helpers
    previously duplicated across ``DefaultRuntimeLoop``,
    ``DefaultTransitionRouter`` and ``DefaultStageExecutor``. Output form is
    unchanged: mappings canonicalise via :func:`to_canonical_dict`, non-mapping
    payloads wrap as ``{"value": ...}``.
    """
    if isinstance(payload, Mapping):
        return to_canonical_dict({"value": payload})["value"]
    return {"value": payload}


def canonical_error(
    *,
    code: str,
    message: str,
    origin: str,
    metadata: Mapping[str, Any],
    severity: str = "error",
) -> CanonicalError:
    """Authoritative canonical error record constructor (ECOS-A WU-3D D1).

    Consolidates the ``_canonical_error`` helpers previously duplicated across
    the runtime loop, transition router and stage executor. ``origin`` carries
    the emitting surface (e.g. ``"runtime"``, ``"router"``,
    ``"stage_executor"``).
    """
    return {
        "severity": severity,
        "code": code,
        "message": message,
        "origin": origin,
        "metadata": canonical_payload(metadata),
    }


def _freeze_mapping(mapping: Mapping[str, Any]) -> Mapping[str, Any]:
    frozen: dict[str, Any] = {}
    for key, value in mapping.items():
        if not isinstance(key, str):
            raise TypeError("mapping keys must be strings")
        frozen[key] = _freeze_value(value)
    return MappingProxyType(frozen)


def _freeze_value(value: Any) -> Any:
    if is_dataclass(value):
        return value
    if isinstance(value, Mapping):
        return _freeze_mapping(value)
    if isinstance(value, (list, tuple)):
        # D2-L4 (COMMISSION-02 §9): conditional payload shapes (if-statement
        # trees with ``then_branch``/``else_branch`` statement lists) must
        # survive ExecutableStage deep-freeze, so lists freeze deeply to
        # tuples exactly as the D2-L3 binding-decl payloads already do.
        return tuple(_freeze_value(item) for item in value)
    return value


def _canonicalise(value: Any) -> Any:
    if is_dataclass(value):
        return {
            item.name: _canonicalise(getattr(value, item.name))
            for item in fields(value)
        }
    if isinstance(value, Mapping):
        return {str(key): _canonicalise(value[key]) for key in sorted(value.keys(), key=str)}
    if isinstance(value, tuple):
        return [_canonicalise(item) for item in value]
    if isinstance(value, list):
        return [_canonicalise(item) for item in value]
    return value


def _build_provider_ref(value: Any) -> ProviderRef | None:
    if value is None:
        return None
    if not isinstance(value, Mapping):
        raise TypeError("providerRef must be a mapping when provided")
    return ProviderRef(
        name=_require_string(value, "name"),
        namespace=_require_string(value, "namespace"),
        metadata=_build_provider_metadata(value.get("metadata")),
    )


def _build_pipe_ref(value: Any) -> PipeRef | None:
    if value is None:
        return None
    if not isinstance(value, Mapping):
        raise TypeError("pipeRef must be a mapping when provided")
    return PipeRef(
        name=_require_string(value, "name"),
        namespace=_require_string(value, "namespace"),
        metadata=_build_pipe_metadata(value.get("metadata")),
    )


def _build_provider_metadata(value: Any) -> ProviderMetadata | None:
    if value is None:
        return None
    if not isinstance(value, Mapping):
        raise TypeError("providerRef.metadata must be a mapping when provided")
    return ProviderMetadata(
        providerName=_require_string(value, "providerName"),
        governance_schema_version=_require_string(value, "governance_schema_version"),
        namespace=_require_string(value, "namespace"),
        governanceId=_require_string(value, "governanceId"),
        capabilityTags=_require_string_tuple(value, "capabilityTags", allow_missing=True),
        safetyLevel=_require_string(value, "safetyLevel"),
        personaCompatibility=_require_string_tuple(
            value,
            "personaCompatibility",
            allow_missing=True,
        ),
        clusterCompatibility=_optional_string_tuple(value, "clusterCompatibility"),
        policySet=_require_string_tuple(value, "policySet", allow_missing=True),
    )


def _build_pipe_metadata(value: Any) -> PipeMetadata | None:
    if value is None:
        return None
    if not isinstance(value, Mapping):
        raise TypeError("pipeRef.metadata must be a mapping when provided")
    return PipeMetadata(
        pipeName=_require_string(value, "pipeName"),
        governance_schema_version=_require_string(value, "governance_schema_version"),
        namespace=_require_string(value, "namespace"),
        governanceId=_require_string(value, "governanceId"),
        capabilityTags=_require_string_tuple(value, "capabilityTags", allow_missing=True),
        safetyLevel=_require_string(value, "safetyLevel"),
        personaCompatibility=_require_string_tuple(
            value,
            "personaCompatibility",
            allow_missing=True,
        ),
        clusterCompatibility=_optional_string_tuple(value, "clusterCompatibility"),
        policySet=_require_string_tuple(value, "policySet", allow_missing=True),
    )


def _build_persona_context(value: Any) -> PersonaContext | None:
    if value is None:
        return None
    if not isinstance(value, Mapping):
        raise TypeError("personaContext must be a mapping when provided")
    governance_metadata: RuntimeGovernanceMetadata | None = None
    if value.get("governanceMetadata") is not None:
        governance_payload = _require_mapping(value, "governanceMetadata")
        governance_metadata = RuntimeGovernanceMetadata(
            governanceId=_require_string(governance_payload, "governanceId"),
            governance_schema_version=_require_string(
                governance_payload,
                "governance_schema_version",
            ),
            namespace=_require_string(governance_payload, "namespace"),
            policySet=_require_string(governance_payload, "policySet"),
        )
    return PersonaContext(
        id=_require_string(value, "id"),
        namespace=_require_string(value, "namespace"),
        governanceMetadata=governance_metadata,
    )


def _build_cluster_context(value: Any) -> ClusterContext | None:
    if value is None:
        return None
    if not isinstance(value, Mapping):
        raise TypeError("clusterContext must be a mapping when provided")
    governance_metadata: RuntimeGovernanceMetadata | None = None
    if value.get("governanceMetadata") is not None:
        governance_payload = _require_mapping(value, "governanceMetadata")
        governance_metadata = RuntimeGovernanceMetadata(
            governanceId=_require_string(governance_payload, "governanceId"),
            governance_schema_version=_require_string(
                governance_payload,
                "governance_schema_version",
            ),
            namespace=_require_string(governance_payload, "namespace"),
            policySet=_require_string(governance_payload, "policySet"),
        )
    return ClusterContext(
        id=_require_string(value, "id"),
        namespace=_require_string(value, "namespace"),
        governanceMetadata=governance_metadata,
    )


def _require_mapping(payload: Mapping[str, Any], key: str) -> Mapping[str, Any]:
    value = payload.get(key)
    if not isinstance(value, Mapping):
        raise TypeError(f"{key} must be a mapping")
    return value


def _require_string(payload: Mapping[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str):
        raise TypeError(f"{key} must be a string")
    candidate = value.strip()
    if not candidate:
        raise ValueError(f"{key} must be non-empty")
    return candidate


def _require_string_tuple(
    payload: Mapping[str, Any],
    key: str,
    *,
    allow_missing: bool = False,
) -> tuple[str, ...]:
    value = payload.get(key)
    if value is None:
        if allow_missing:
            return ()
        raise TypeError(f"{key} must be a sequence of strings")
    if not isinstance(value, (list, tuple)):
        raise TypeError(f"{key} must be a sequence of strings")
    result: list[str] = []
    for item in value:
        if not isinstance(item, str):
            raise TypeError(f"{key} must contain only strings")
        candidate = item.strip()
        if not candidate:
            raise ValueError(f"{key} must not contain empty strings")
        result.append(candidate)
    return tuple(result)


def _optional_string_tuple(payload: Mapping[str, Any], key: str) -> tuple[str, ...] | None:
    value = payload.get(key)
    if value is None:
        return None
    if not isinstance(value, (list, tuple)):
        raise TypeError(f"{key} must be a sequence of strings when provided")
    result: list[str] = []
    for item in value:
        if not isinstance(item, str):
            raise TypeError(f"{key} must contain only strings")
        candidate = item.strip()
        if not candidate:
            raise ValueError(f"{key} must not contain empty strings")
        result.append(candidate)
    return tuple(result)


__all__ = [
    "adapt_registry_governance_metadata_to_runtime",
    "build_runtime_step",
    "build_runtime_steps",
    "build_runtime_steps_from_plan",
    "CanonicalError",
    "CanonicalErrorOrigin",
    "CanonicalErrorSeverity",
    "canonical_error",
    "canonical_payload",
    "ClusterContext",
    "CapabilityProfile",
    "ExecutableStageType",
    "ExecutablePlan",
    "ExecutableStage",
    "GovernanceMetadata",
    "GovernanceDecisionValue",
    "GovernanceEnforcementPoint",
    "GovernanceEvidenceRecord",
    "GovernancePolicyAttribution",
    "GOVERNANCE_DECISION_VALUES",
    "GOVERNANCE_ENFORCEMENT_POINTS",
    "GOVERNANCE_EVIDENCE_SCHEMA_VERSION",
    "governance_evidence_record",
    "governance_policy_attribution",
    "PipeMetadata",
    "MemoryAdapter",
    "MemoryReadResult",
    "MemorySearchResult",
    "MemoryWriteResult",
    "NextStep",
    "NextStepKind",
    "PersonaContext",
    "PersonaRuntimeContext",
    "PipeRef",
    "ProviderMetadata",
    "ProviderRef",
    "ProviderAdapter",
    "ProviderResponse",
    "RUNTIME_TRACE_EVENT_KINDS",
    "RUNTIME_TRACE_EVENT_SOURCES",
    "RuntimeStep",
    "RuntimeClock",
    "RuntimeGovernanceMetadata",
    "RuntimeState",
    "RuntimeTraceEvent",
    "RuntimeTraceEventKind",
    "RuntimeTraceEventSource",
    "SensitivityLabel",
    "StageResult",
    "StageResultStatus",
    "has_governance_schema_version",
    "ToolInvocationRequest",
    "ToolInvocationResult",
    "ToolInvocationStatus",
    "Transition",
    "sort_runtime_trace_events",
    "to_canonical_dict",
    "to_canonical_json",
]
