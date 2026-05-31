from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from chorais.runtime.determinism_contract import (
    DefaultDeterminismContractValidator,
    DeterminismContractReport,
)
from chorais.runtime.executable_plan import PredicateIR
from chorais.runtime.governance_profile_resolver import DefaultGovernanceProfileResolver
from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.predicate_evaluator import DefaultPredicateEvaluator
from chorais.runtime.provider_adapter import DefaultProviderAdapter, ProviderWorkspaceProtocol
from chorais.runtime.runtime_classes import (
    ExecutablePlan,
    PersonaRuntimeContext,
    RuntimeGovernanceMetadata,
    RuntimeState,
    RuntimeTraceEvent,
    build_runtime_steps_from_plan,
    to_canonical_dict,
)
from chorais.runtime.runtime_loop import DefaultRuntimeLoop, RuntimeResult
from chorais.runtime.runtime_loop_observability import RuntimeObservabilityReport
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.runtime.tool_invoker import DefaultToolInvoker
from chorais.runtime.trace_auditor import AuditReport, DefaultTraceAuditor
from chorais.runtime.trace_governance import DefaultTraceGovernanceValidator, TraceGovernanceReport
from chorais.runtime.transition_router import DefaultTransitionRouter


@dataclass(frozen=True, slots=True)
class ValidationRunResult:
    result: RuntimeResult
    trace: list[RuntimeTraceEvent]
    observability: RuntimeObservabilityReport
    audit: AuditReport
    determinism_report: DeterminismContractReport
    trace_governance_report: TraceGovernanceReport


class _DeterministicWorkspaceAdapter(ProviderWorkspaceProtocol):
    def execute_tool(
        self,
        *,
        tool_id: str,
        provider_id: str,
        arguments: Mapping[str, Any],
        context: PersonaRuntimeContext,
    ) -> Any:
        if tool_id.startswith("tool.fail"):
            raise RuntimeError("forced tool failure")
        return {
            "tool_id": tool_id,
            "provider_id": provider_id,
            "arguments": to_canonical_dict({"value": dict(arguments)})["value"],
            "persona_id": context.persona_id,
        }

    def discover_provider(self, provider_id: str, *, context: PersonaRuntimeContext) -> Mapping[str, Any] | None:
        return {
            "supported_tools": list(context.capability_profile.tools),
            "supported_models": ["model.default"],
            "supports_streaming": False,
            "supports_structured_output": True,
            "metadata": {"provider_id": provider_id},
        }


_DEFAULT_GLOBAL_GOVERNANCE: dict[str, Any] = {
    "tool_policies": {},
    "memory_policies": {},
    "trace_policies": {},
    "routing_policies": {},
    "termination_policies": {},
    "sensitive_data_rules": [],
    "max_stages_executed": 20,
    "max_tool_calls": 5,
    "memory_scope_permissions": ["session", "repo"],
    "memory_operation_permissions": {
        "session": ["read", "write", "search", "delete"],
        "repo": ["read", "search"],
    },
    "tool_allowlist": [],
    "tool_denylist": [],
    "provider_allowlist": [],
    "policy_violation_policies": {
        "default": "fatal",
        "per_code": {},
        "per_origin": {},
        "escalate_terminate": True,
        "escalation_code_map": {},
    },
}


def _state_clone(state: RuntimeState) -> RuntimeState:
    return RuntimeState(
        current_stage_id=str(state.current_stage_id),
        logical_time=int(state.logical_time),
        stage_counter=int(state.stage_counter),
        tool_invocation_counter=int(state.tool_invocation_counter),
        recursion_depth=int(state.recursion_depth),
        accumulated_outputs=to_canonical_dict({"value": dict(state.accumulated_outputs)})["value"],
        memory_deltas=to_canonical_dict({"value": dict(state.memory_deltas)})["value"],
        stage_locals=to_canonical_dict({"value": dict(state.stage_locals)})["value"],
        terminated=bool(state.terminated),
    )


def _governance_registry_from_context(context: PersonaRuntimeContext) -> Mapping[str, Any]:
    def _normalize(value: Any) -> Any:
        if isinstance(value, Mapping):
            return {str(k): _normalize(v) for k, v in value.items()}
        if isinstance(value, tuple):
            return [_normalize(v) for v in value]
        if isinstance(value, list):
            return [_normalize(v) for v in value]
        return value

    payload = dict(context.initial_payload)
    registry = payload.get("validation_governance_profiles")
    if isinstance(registry, Mapping):
        normalized = _normalize(registry)
        if isinstance(normalized, Mapping):
            return dict(normalized)
    return {}


def run_validated(
    *,
    context: PersonaRuntimeContext,
    plan: ExecutablePlan,
    initial_state: RuntimeState,
    governance_profile_id: str,
) -> ValidationRunResult:
    governance_registry = _governance_registry_from_context(context)
    resolver = DefaultGovernanceProfileResolver(
        registry_loader=lambda profile_id: governance_registry.get(profile_id),
        runtime_version="1.0.0",
        global_defaults=_DEFAULT_GLOBAL_GOVERNANCE,
    )
    resolution = resolver.resolve(governance_profile_id, context=context)
    resolved_context = context
    if resolution.success and resolution.merged_policies is not None:
        resolved_context = resolver.apply_to_context(context, resolution)

    workspace_adapter = _DeterministicWorkspaceAdapter()
    provider_adapter = DefaultProviderAdapter(workspace_adapter=workspace_adapter)
    tool_governance = DefaultToolGovernanceEnforcer()
    tool_invoker = DefaultToolInvoker(
        provider_adapter=provider_adapter,
        governance_enforcer=tool_governance,
    )

    memory_backend = InMemoryBackend(data={"session": {}, "repo": {}, "short_term": {}, "long_term": {}, "persona": {}})
    memory_adapter = DefaultMemoryAdapter(backend=memory_backend)
    predicate_evaluator = DefaultPredicateEvaluator(memory_adapter=memory_adapter)
    stage_executor = DefaultStageExecutor(
        tool_invoker=tool_invoker,
        memory_adapter=memory_adapter,
        predicate_evaluator=predicate_evaluator,
    )
    transition_router = DefaultTransitionRouter(predicate_evaluator=predicate_evaluator)
    runtime_loop = DefaultRuntimeLoop(
        stage_executor=stage_executor,
        transition_router=transition_router,
    )

    run_state = _state_clone(initial_state)
    initial_snapshot = _state_clone(initial_state)

    result = runtime_loop.run(
        context=resolved_context,
        plan=plan,
        state=run_state,
        runtime_steps=build_runtime_steps_from_plan(
            plan=plan,
            governance=RuntimeGovernanceMetadata(
                governanceId=governance_profile_id,
                governance_schema_version="chorais-governance:1.0.0",
                namespace="runtime.validation",
                policySet=governance_profile_id,
            ),
            persona_id=resolved_context.persona_id,
            cluster_id="runtime-validation-cluster",
        ),
    )

    trace = list(result.trace)
    observability = result.observability_report

    trace_governance_report = DefaultTraceGovernanceValidator().validate(trace)
    audit = DefaultTraceAuditor().audit(trace=trace, observability=observability)
    determinism_report = DefaultDeterminismContractValidator().validate(
        trace=trace,
        result=result,
        context=resolved_context,
        plan=plan,
        initial_state=initial_snapshot,
    )

    return ValidationRunResult(
        result=result,
        trace=trace,
        observability=observability,
        audit=audit,
        determinism_report=determinism_report,
        trace_governance_report=trace_governance_report,
    )
