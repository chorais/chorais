from __future__ import annotations

from dataclasses import dataclass

from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
)


@dataclass(frozen=True, slots=True)
class ValidationFixture:
    context: PersonaRuntimeContext
    plan: ExecutablePlan
    initial_state: RuntimeState
    governance_profile_id: str


def _base_profiles() -> dict[str, dict]:
    return {
        "gov-linear": {
            "tool_allowlist": ["tool.alpha", "tool.beta"],
            "tool_denylist": [],
            "provider_allowlist": ["provider.main"],
            "memory_scope_permissions": ["session", "repo"],
            "memory_operation_permissions": {
                "session": ["read", "write", "search", "delete"],
                "repo": ["read", "search"],
            },
            "policy_violation_policies": {
                "default": "fatal",
                "per_code": {},
                "per_origin": {},
                "escalate_terminate": True,
                "escalation_code_map": {},
            },
        },
        "gov-branch": {
            "tool_allowlist": ["tool.alpha", "tool.beta"],
            "tool_denylist": [],
            "provider_allowlist": ["provider.main"],
            "memory_scope_permissions": ["session", "repo"],
            "memory_operation_permissions": {"session": ["read", "write", "search", "delete"]},
            "policy_violation_policies": {"default": "fatal", "per_code": {}, "per_origin": {}},
        },
        "gov-fatal": {
            "tool_allowlist": ["tool.alpha"],
            "tool_denylist": ["tool.blocked"],
            "provider_allowlist": ["provider.main"],
            "memory_scope_permissions": ["session"],
            "policy_violation_policies": {
                "default": "fatal",
                "per_code": {"runtime.policy.tool_disallowed": "fatal"},
                "per_origin": {},
            },
        },
        "gov-warn": {
            "tool_allowlist": ["tool.alpha"],
            "tool_denylist": ["tool.blocked"],
            "provider_allowlist": ["provider.main"],
            "memory_scope_permissions": ["session"],
            "policy_violation_policies": {
                "default": "warn",
                "per_code": {"runtime.policy.tool_disallowed": "warn"},
                "per_origin": {},
                "escalate_terminate": False,
            },
        },
        "gov-memory-restricted": {
            "tool_allowlist": ["tool.alpha"],
            "tool_denylist": [],
            "provider_allowlist": ["provider.main"],
            "memory_scope_permissions": ["session"],
            "memory_operation_permissions": {"session": ["read", "write"]},
            "policy_violation_policies": {"default": "fatal", "per_code": {}, "per_origin": {}},
        },
        "gov-tool-disallowed": {
            "tool_allowlist": ["tool.alpha"],
            "tool_denylist": ["tool.blocked"],
            "provider_allowlist": ["provider.main"],
            "memory_scope_permissions": ["session"],
            "policy_violation_policies": {"default": "fatal", "per_code": {}, "per_origin": {}},
        },
    }


def _context(profile_id: str) -> PersonaRuntimeContext:
    profiles = _base_profiles()
    return PersonaRuntimeContext(
        persona_id="Analyst@1.0",
        correlation_id=f"corr-{profile_id}",
        governance_profile_id=profile_id,
        initial_payload={"validation_governance_profiles": profiles},
        capability_profile=CapabilityProfile(
            tools=("tool.alpha", "tool.beta", "tool.blocked"),
            providers=("provider.main",),
            memory_scopes=("session", "repo"),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-fixed",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id=f"trace-{profile_id}",
        governance_metadata={},
    )


def fixture_linear_happy_path() -> ValidationFixture:
    s1 = ExecutableStage(
        stage_id="s1",
        stage_kind="tool",
        payload={
            "tool_ids": ["tool.alpha"],
            "provider_id": "provider.main",
            "sequential_only": True,
            "input_bindings": {
                "a_mem_write": {
                    "source": "memory_write",
                    "scope": "session",
                    "key": "k1",
                    "value": {"v": "one"},
                },
                "literal_arg": {"source": "literal", "value": "ok"},
                "z_mem_read": {
                    "source": "memory_read",
                    "scope": "session",
                    "query": {"key": "k1"},
                },
            },
        },
    )
    plan = ExecutablePlan(
        entry_stage_id="s1",
        stages_by_id={"s1": s1},
        transition_graph={"s1": ()},
        stage_policies={},
        tool_policies={},
    )
    return ValidationFixture(
        context=_context("gov-linear"),
        plan=plan,
        initial_state=RuntimeState(current_stage_id="s1"),
        governance_profile_id="gov-linear",
    )


def fixture_branching_predicates() -> ValidationFixture:
    s1 = ExecutableStage(
        stage_id="s1",
        stage_kind="tool",
        payload={
            "tool_ids": ["tool.alpha"],
            "provider_id": "provider.main",
            "input_bindings": {"x": {"source": "literal", "value": "branch"}},
        },
    )
    s2 = ExecutableStage(stage_id="s2", stage_kind="tool", payload={"tool_ids": ["tool.beta"], "provider_id": "provider.main"})
    s3 = ExecutableStage(stage_id="s3", stage_kind="tool", payload={"tool_ids": ["tool.alpha"], "provider_id": "provider.main"})

    t_false = ExecutableTransition(
        transition_id="s1:s2:false",
        from_stage_id="s1",
        to_stage_id="s2",
        predicate_ir=PredicateIR(kind="conditional", expression={"value": False}),
        priority=0,
    )
    t_true = ExecutableTransition(
        transition_id="s1:s3:true",
        from_stage_id="s1",
        to_stage_id="s3",
        predicate_ir=PredicateIR(kind="conditional", expression={"value": True}),
        priority=1,
    )

    plan = ExecutablePlan(
        entry_stage_id="s1",
        stages_by_id={"s1": s1, "s2": s2, "s3": s3},
        transition_graph={"s1": (t_false, t_true), "s2": (), "s3": ()},
        stage_policies={},
        tool_policies={},
    )
    return ValidationFixture(
        context=_context("gov-branch"),
        plan=plan,
        initial_state=RuntimeState(current_stage_id="s1"),
        governance_profile_id="gov-branch",
    )


def fixture_policy_violation_fatal() -> ValidationFixture:
    s1 = ExecutableStage(
        stage_id="s1",
        stage_kind="tool",
        payload={"tool_ids": ["tool.blocked"], "provider_id": "provider.main"},
    )
    plan = ExecutablePlan(
        entry_stage_id="s1",
        stages_by_id={"s1": s1},
        transition_graph={"s1": ()},
        stage_policies={},
        tool_policies={},
    )
    return ValidationFixture(
        context=_context("gov-fatal"),
        plan=plan,
        initial_state=RuntimeState(current_stage_id="s1"),
        governance_profile_id="gov-fatal",
    )


def fixture_policy_violation_warn() -> ValidationFixture:
    s1 = ExecutableStage(
        stage_id="s1",
        stage_kind="tool",
        payload={"tool_ids": ["tool.blocked"], "provider_id": "provider.main", "error_handling": {"on_error": "continue"}},
    )
    plan = ExecutablePlan(
        entry_stage_id="s1",
        stages_by_id={"s1": s1},
        transition_graph={"s1": ()},
        stage_policies={},
        tool_policies={},
    )
    return ValidationFixture(
        context=_context("gov-warn"),
        plan=plan,
        initial_state=RuntimeState(current_stage_id="s1"),
        governance_profile_id="gov-warn",
    )


def fixture_memory_restricted_scope() -> ValidationFixture:
    s1 = ExecutableStage(
        stage_id="s1",
        stage_kind="tool",
        payload={
            "tool_ids": ["tool.alpha"],
            "provider_id": "provider.main",
            "input_bindings": {
                "restricted_read": {
                    "source": "memory_read",
                    "scope": "private",
                    "query": {"key": "k1"},
                }
            },
        },
    )
    plan = ExecutablePlan(
        entry_stage_id="s1",
        stages_by_id={"s1": s1},
        transition_graph={"s1": ()},
        stage_policies={},
        tool_policies={},
    )
    return ValidationFixture(
        context=_context("gov-memory-restricted"),
        plan=plan,
        initial_state=RuntimeState(current_stage_id="s1"),
        governance_profile_id="gov-memory-restricted",
    )


def fixture_tool_disallowed() -> ValidationFixture:
    return fixture_policy_violation_fatal()


def fixture_trace_violation() -> ValidationFixture:
    # Base fixture used to generate a valid run whose trace is intentionally mutated by tests.
    return fixture_linear_happy_path()
