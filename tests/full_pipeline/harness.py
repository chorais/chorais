"""Reusable full-pipeline test harness for X.4.9."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from types import SimpleNamespace
from typing import Any, Mapping

from chorais.execution.orchestrator import OrchestratorStageCoordinator, ScenaOrchestratorRuntime
from chorais.orchestrator.models import OrchestratorSignal
from chorais.runtime.context import ExecutionContext

from tests.full_pipeline.assertions import (
    assert_decision_equal,
    assert_metadata_equal,
    assert_payload_equal,
)
from tests.full_pipeline.fixtures.clock import DEFAULT_FIXED_TIME, FixedClock
from tests.full_pipeline.fixtures.mocks import (
    FailureConfig,
    ViolationConfig,
    build_large_metadata_blob,
    build_subsystem_mocks,
)
from tests.full_pipeline.fixtures.registry import (
    build_deterministic_registry_fixture,
)
from tests.full_pipeline.fixtures.scena_loader import load_scena


_original_apply_persona_transition = ScenaOrchestratorRuntime._apply_persona_transition
_original_apply_cluster_transition = ScenaOrchestratorRuntime._apply_cluster_transition
_original_stage_summary = ScenaOrchestratorRuntime._stage_summary
_original_derive_ingress_input = ScenaOrchestratorRuntime._derive_ingress_input
_original_derive_memory_input = ScenaOrchestratorRuntime._derive_memory_input
_ORCHESTRATOR_FAILURES: dict[int, FailureConfig] = {}


def _metadata_dict(context: Any) -> dict[str, Any]:
    if hasattr(context, "metadata") and isinstance(context.metadata, dict):
        return context.metadata
    if isinstance(context, dict):
        raw = context.setdefault("metadata", {})
        if isinstance(raw, dict):
            return raw
    return {}


def _metadata_volume_enabled(signal: Any, context: Any) -> bool:
    signal_metadata = getattr(signal, "metadata", None)
    if isinstance(signal_metadata, Mapping) and signal_metadata.get("metadata_volume") is True:
        return True
    metadata = _metadata_dict(context)
    orchestrator_meta = metadata.get("orchestrator", {})
    return isinstance(orchestrator_meta, Mapping) and orchestrator_meta.get("metadata_volume") is True


def _transition_from(namespace: dict[str, Any]) -> str:
    state = namespace.get("state")
    if isinstance(state, str) and state:
        return state
    return "default"


def _resolve_transition_target(
    *,
    stage: Any,
    signal: Any,
    namespace: str,
    transition_from: str,
    fallback_hint: str | None = None,
) -> str | None:
    stage_target = stage.metadata.get("transition_to")
    if isinstance(stage_target, str) and stage_target:
        return stage_target

    signal_key = f"{namespace}_transition"
    signal_target = signal.metadata.get(signal_key)
    if isinstance(signal_target, str) and signal_target:
        return signal_target

    if isinstance(fallback_hint, str) and fallback_hint:
        return fallback_hint

    transitions = stage.metadata.get("transitions")
    if isinstance(transitions, dict):
        mapped = transitions.get(transition_from)
        if isinstance(mapped, str) and mapped:
            return mapped
        default_mapped = transitions.get("default")
        if isinstance(default_mapped, str) and default_mapped:
            return default_mapped

    return None


def _transition_failures(runtime: Any) -> FailureConfig:
    failures = _ORCHESTRATOR_FAILURES.get(id(runtime))
    if isinstance(failures, FailureConfig):
        return failures
    return FailureConfig()


def _maybe_raise_transition_failure(
    runtime: Any,
    context: Any,
    *,
    stage_type: str,
    transition_from: str,
    transition_to: str | None,
) -> None:
    failures = _transition_failures(runtime)
    if not failures.should_fail(stage_type):
        return

    metadata_dict = _metadata_dict(context)
    namespace = metadata_dict.setdefault(stage_type, {})
    namespace["call_count"] = namespace.get("call_count", 0) + 1
    namespace["transition_from"] = transition_from
    namespace["transition_to"] = transition_to
    namespace["owner"] = stage_type
    namespace["failed"] = True
    namespace["reason"] = failures.message_for(stage_type)
    raise RuntimeError(failures.message_for(stage_type))


def _patched_apply_persona_transition(self: Any, context: Any, stage: Any, signal: Any) -> str | None:
    """Apply persona transition by returning target without mutating immutable context."""
    metadata_dict = _metadata_dict(context)
    persona_meta = metadata_dict.setdefault("persona", {})
    transition_from = _transition_from(persona_meta)

    hints = metadata_dict.get("transition_hints", {})
    hinted_persona = hints.get("persona") if isinstance(hints, dict) else None
    target = _resolve_transition_target(
        stage=stage,
        signal=signal,
        namespace="persona",
        transition_from=transition_from,
        fallback_hint=hinted_persona if isinstance(hinted_persona, str) else None,
    )

    _maybe_raise_transition_failure(
        self,
        context,
        stage_type="persona",
        transition_from=transition_from,
        transition_to=target if isinstance(target, str) and target else None,
    )

    if target:
        persona_meta["call_count"] = persona_meta.get("call_count", 0) + 1
        persona_meta["transition_from"] = transition_from
        persona_meta["transition_to"] = target
        persona_meta["state"] = target
        persona_meta["owner"] = "persona"
        if _metadata_volume_enabled(signal, context):
            persona_meta["volume"] = build_large_metadata_blob(
                "persona",
                call_index=persona_meta["call_count"],
            )
        memory_meta = metadata_dict.get("memory", {})
        if isinstance(memory_meta, dict) and memory_meta.get("failed"):
            persona_meta["source"] = "memory_error"
            persona_meta["reason"] = memory_meta.get("reason")
        elif isinstance(hints, dict) and hints.get("source") == "custom_stage":
            persona_meta["source"] = "custom_stage"

        analytics = metadata_dict.get("analytics_result")
        if isinstance(analytics, str) and analytics:
            persona_meta["analytics"] = analytics

    return target if isinstance(target, str) and target else None


def _patched_apply_cluster_transition(self: Any, context: Any, stage: Any, signal: Any) -> str | None:
    """Apply cluster transition by returning target without mutating immutable context."""
    metadata_dict = _metadata_dict(context)
    cluster_meta = metadata_dict.setdefault("cluster", {})
    persona_meta = metadata_dict.get("persona", {})
    transition_from = _transition_from(cluster_meta)
    persona_state = persona_meta.get("state") if isinstance(persona_meta, dict) else None

    hints = metadata_dict.get("transition_hints", {})
    hinted_cluster = hints.get("cluster") if isinstance(hints, dict) else None

    target = _resolve_transition_target(
        stage=stage,
        signal=signal,
        namespace="cluster",
        transition_from=persona_state if isinstance(persona_state, str) and persona_state else transition_from,
        fallback_hint=hinted_cluster if isinstance(hinted_cluster, str) else None,
    )

    _maybe_raise_transition_failure(
        self,
        context,
        stage_type="cluster",
        transition_from=transition_from,
        transition_to=target if isinstance(target, str) and target else None,
    )

    if target:
        cluster_meta["call_count"] = cluster_meta.get("call_count", 0) + 1
        cluster_meta["transition_from"] = transition_from
        cluster_meta["transition_to"] = target
        cluster_meta["state"] = target
        cluster_meta["owner"] = "cluster"
        if _metadata_volume_enabled(signal, context):
            cluster_meta["volume"] = build_large_metadata_blob(
                "cluster",
                call_index=cluster_meta["call_count"],
            )
        memory_meta = metadata_dict.get("memory", {})
        if isinstance(memory_meta, dict) and memory_meta.get("failed"):
            cluster_meta["source"] = "memory_error"
            cluster_meta["reason"] = memory_meta.get("reason")
        elif isinstance(hints, dict) and hints.get("source") == "custom_stage":
            cluster_meta["source"] = "custom_stage"

        analytics = metadata_dict.get("analytics_result")
        if isinstance(analytics, str) and analytics:
            cluster_meta["analytics"] = analytics

        if signal.metadata.get("enable_transition_formatting") is True:
            provider_meta = metadata_dict.setdefault("provider", {})
            if isinstance(provider_meta, dict):
                persona_to = persona_meta.get("transition_to") if isinstance(persona_meta, dict) else None
                if not isinstance(persona_to, str) or not persona_to:
                    persona_to = "unknown_persona"
                provider_meta["final_output"] = f"[{target}] {persona_to}: structured-transition-output"

    return target if isinstance(target, str) and target else None


def _patched_stage_summary(self: Any, stage: Any, output: Any) -> dict[str, Any]:
    """Add transition_from details for persona/cluster stage summaries in tests."""
    summary = _original_stage_summary(self, stage, output)
    if stage.stage_type in {"persona", "cluster"} and isinstance(summary, dict):
        patched = dict(summary)
        raw_from = stage.metadata.get("transition_from")
        patched["transition_from"] = raw_from if isinstance(raw_from, str) and raw_from else "default"
        return patched
    return summary


def _patched_derive_ingress_input(self: Any, context: Any, signal: Any) -> str:
    """Allow preprocess custom stage output to feed ingress deterministically."""
    metadata_dict = _metadata_dict(context)
    preprocess = metadata_dict.get("custom:preprocess", {})
    if isinstance(preprocess, dict):
        output = preprocess.get("output")
        if isinstance(output, str) and output:
            return output
    return _original_derive_ingress_input(self, context, signal)


def _patched_derive_memory_input(self: Any, context: Any, signal: Any) -> dict[str, Any]:
    """Inject analytics custom-stage output into memory input when available."""
    memory_input = _original_derive_memory_input(self, context, signal)
    metadata_dict = _metadata_dict(context)
    analytics = metadata_dict.get("custom:analytics", {})
    if isinstance(analytics, dict):
        output = analytics.get("output")
        if isinstance(output, str) and output:
            return {
                "action": "retrieve",
                "query": output,
                "source": "custom:analytics",
                "reason": "analytics_result",
            }
    return memory_input


class _FullPipelineScenaOrchestratorRuntime(ScenaOrchestratorRuntime):
    """Scena orchestrator variant with full-pipeline transition/input shims."""

    _apply_persona_transition = _patched_apply_persona_transition
    _apply_cluster_transition = _patched_apply_cluster_transition
    _stage_summary = _patched_stage_summary
    _derive_ingress_input = _patched_derive_ingress_input
    _derive_memory_input = _patched_derive_memory_input


@dataclass(frozen=True)
class FullPipelineRun:
    decision: Any
    payload: Any
    context: ExecutionContext


def build_test_orchestrator(
    clock: Any | None = None,
    *,
    failures: FailureConfig | None = None,
    violations: ViolationConfig | None = None,
) -> ScenaOrchestratorRuntime:
    """Construct a fully wired deterministic orchestrator for X.4.9 tests."""

    resolved_clock = clock or FixedClock(DEFAULT_FIXED_TIME)
    calls: list[str] = []
    mocks = build_subsystem_mocks(calls=calls, failures=failures, violations=violations)

    orchestrator = _FullPipelineScenaOrchestratorRuntime(
        ingress_runtime=mocks["ingress"],
        safety_runtime=mocks["safety"],
        governor_runtime=mocks["governor"],
        provider_runtime=mocks["provider"],
        memory_runtime=mocks["memory"],
        custom_stage_handlers=mocks["custom_stage_handlers"],
        clock=resolved_clock,
    )
    _ORCHESTRATOR_FAILURES[id(orchestrator)] = failures or FailureConfig()
    return orchestrator


def build_test_context() -> ExecutionContext:
    """Return a fresh deterministic execution context for full-pipeline tests."""

    registry_fixture = build_deterministic_registry_fixture()
    scena_context = SimpleNamespace(
        resources_effective_ir=SimpleNamespace(name="MainScena"),
        orchestrator_response_mode="structured",
        orchestrator_error_policy={},
    )

    return ExecutionContext(
        request_id="x490-deterministic",
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
        persona_id="Persona@Test",
        cluster_id="Cluster@Test",
        assembly_id="Assembly@Test",
        execution_flags={},
        memory_state={},
        safety_state={},
        provider_info={},
        logs=[],
        metadata={
            "governance": {"profile_id": "default"},
        },
        scena_context=scena_context,
        registry=registry_fixture.hub,
        registry_hub=registry_fixture.hub,
    )


def run_full_pipeline(
    orchestrator: ScenaOrchestratorRuntime,
    context: ExecutionContext,
    signal: OrchestratorSignal,
    scena: dict[str, Any] | str,
) -> FullPipelineRun:
    """Build graph, run orchestrator, finalize payload, and return run bundle."""

    scena_config = load_scena(scena) if not isinstance(scena, dict) else load_scena(scena)
    _apply_scena_error_policy(context, scena_config)
    if isinstance(getattr(signal, "metadata", None), Mapping) and signal.metadata.get("metadata_volume") is True:
        context.metadata["metadata_volume"] = True
        context.metadata.setdefault("orchestrator", {})["metadata_volume"] = True
    coordinator = OrchestratorStageCoordinator()
    graph = coordinator.build_graph(scena_config)
    decision = orchestrator.run(context, signal, graph)

    if hasattr(orchestrator, "finalize") and callable(getattr(orchestrator, "finalize")):
        payload = orchestrator.finalize(context, decision)
    else:
        payload = orchestrator.finalization.finalize(context, decision)

    return FullPipelineRun(decision=decision, payload=payload, context=context)


def _apply_scena_error_policy(context: ExecutionContext, scena_config: dict[str, Any]) -> None:
    """Project known scena error-policy config into the execution context for tests."""

    scena_context = getattr(context, "scena_context", None)
    if scena_context is None:
        return

    existing = getattr(scena_context, "orchestrator_error_policy", None)
    policy: dict[str, bool] = dict(existing) if isinstance(existing, dict) else {}

    provider_config = scena_config.get("provider") if isinstance(scena_config, dict) else None
    if isinstance(provider_config, dict):
        if "continue_on_error" in provider_config:
            policy["continue_on_provider_error"] = bool(provider_config["continue_on_error"])
        elif bool(provider_config.get("halt_on_error")):
            policy["continue_on_provider_error"] = False

    memory_config = scena_config.get("memory") if isinstance(scena_config, dict) else None
    if isinstance(memory_config, dict):
        if "continue_on_error" in memory_config:
            policy["continue_on_memory_error"] = bool(memory_config["continue_on_error"])
        elif bool(memory_config.get("halt_on_error")):
            policy["continue_on_memory_error"] = False

    persona_config = scena_config.get("persona") if isinstance(scena_config, dict) else None
    if isinstance(persona_config, dict):
        if "continue_on_error" in persona_config:
            policy["continue_on_persona_error"] = bool(persona_config["continue_on_error"])
        elif bool(persona_config.get("halt_on_error")):
            policy["continue_on_persona_error"] = False

    cluster_config = scena_config.get("cluster") if isinstance(scena_config, dict) else None
    if isinstance(cluster_config, dict):
        if "continue_on_error" in cluster_config:
            policy["continue_on_cluster_error"] = bool(cluster_config["continue_on_error"])
        elif bool(cluster_config.get("halt_on_error")):
            policy["continue_on_cluster_error"] = False

    setattr(scena_context, "orchestrator_error_policy", policy)


def assert_full_pipeline_equal(run1: FullPipelineRun, run2: FullPipelineRun) -> None:
    """Assert deterministic equality across full-pipeline run outputs."""

    assert_decision_equal(run1.decision, run2.decision)
    assert_payload_equal(run1.payload, run2.payload)

    meta1 = run1.context.metadata
    meta2 = run2.context.metadata
    assert_metadata_equal(meta1, meta2)

    d1 = run1.decision.to_dict()
    d2 = run2.decision.to_dict()
    names1 = [item["stage"]["name"] for item in d1.get("stage_results", [])]
    names2 = [item["stage"]["name"] for item in d2.get("stage_results", [])]
    assert names1 == names2, "stage ordering differs"

    outputs1 = [item.get("output") for item in d1.get("stage_results", [])]
    outputs2 = [item.get("output") for item in d2.get("stage_results", [])]
    assert outputs1 == outputs2, "stage outputs differ"

    assert d1.get("persona_transition") == d2.get("persona_transition"), "persona transition differs"
    assert d1.get("cluster_transition") == d2.get("cluster_transition"), "cluster transition differs"
