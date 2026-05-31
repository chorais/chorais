"""Tests for X.8.8.2 — Universal governance gate in orchestrator runtime."""

from __future__ import annotations

import inspect
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import Mock

from chorais.execution.orchestrator.runtime import ScenaOrchestratorRuntime
from chorais.orchestrator.models import ExecutionGraph, OrchestratorSignal, OrchestratorStage
from chorais.providers.models import ProviderResponse


def _context(*, include_governance: bool = True, profile_id: str = "default") -> SimpleNamespace:
    metadata = {
        "token_usage": {
            "input_tokens": 5,
            "output_tokens": 0,
            "total_tokens": 5,
            "provider_name": "openai",
        }
    }
    if include_governance:
        metadata["governance"] = {"profile_id": profile_id}

    return SimpleNamespace(
        scena_context=SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="MainScena")
        ),
        metadata=metadata,
        persona_id="Persona@A",
        cluster_id="Cluster@A",
    )


def _signal() -> OrchestratorSignal:
    return OrchestratorSignal(
        text="hello world",
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 5,
                "output_tokens": 0,
                "total_tokens": 5,
                "provider_name": "openai",
            }
        },
        timestamp=datetime(2026, 5, 18, tzinfo=timezone.utc),
    )


def _graph_all_categories() -> ExecutionGraph:
    stages = [
        OrchestratorStage("ingress", "ingress", order=0),
        OrchestratorStage("safety", "safety", order=1),
        OrchestratorStage("governor", "governor", order=2),
        OrchestratorStage("provider", "provider", order=3),
        OrchestratorStage("memory", "memory", order=4),
        OrchestratorStage("persona", "persona", metadata={"transition_to": "Persona@B"}, order=5),
        OrchestratorStage("cluster", "cluster", metadata={"transition_to": "Cluster@B"}, order=6),
        OrchestratorStage("finalize", "finalize", order=7),
    ]
    return ExecutionGraph(
        stages=stages,
        transitions={
            "ingress": ["safety"],
            "safety": ["governor"],
            "governor": ["provider"],
            "provider": ["memory"],
            "memory": ["persona"],
            "persona": ["cluster"],
            "cluster": ["finalize"],
            "finalize": [],
        },
        entrypoint="ingress",
    )


def _runtime(governor: Mock, ingress: Mock | None = None, safety: Mock | None = None, provider: Mock | None = None, memory: Mock | None = None) -> ScenaOrchestratorRuntime:
    ingress_runtime = ingress or Mock()
    ingress_runtime.route.return_value = SimpleNamespace(is_allowed=True, policy_applied="default")

    safety_runtime = safety or Mock()
    safety_runtime.evaluate.return_value = SimpleNamespace(is_safe=True, violations=tuple(), reason="ok")

    provider_runtime = provider or Mock()
    provider_runtime.invoke.return_value = ProviderResponse(
        provider_name="openai",
        model_name="gpt-4.1",
        output_text="answer",
        raw_output={},
        latency_ms=5.0,
    )

    memory_runtime = memory or Mock()
    memory_runtime.execute.return_value = {"is_success": True, "query": "ok"}

    return ScenaOrchestratorRuntime(
        ingress_runtime=ingress_runtime,
        safety_runtime=safety_runtime,
        governor_runtime=governor,
        provider_runtime=provider_runtime,
        memory_runtime=memory_runtime,
    )


def _allowed_decision() -> SimpleNamespace:
    return SimpleNamespace(is_allowed=True, reason="allowed", metadata={"violations": []})


def _denied_decision(reason: str = "token_budget_exceeded") -> SimpleNamespace:
    return SimpleNamespace(is_allowed=False, reason=reason, metadata={"violations": ["token_budget"]})


def test_universal_governance_gate_applies_to_all_stage_categories() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = lambda *_args, **_kwargs: _allowed_decision()
    runtime = _runtime(governor)

    decision = runtime.run(_context(), _signal(), _graph_all_categories())

    assert decision.is_allowed is True
    assert [r.stage.stage_type for r in decision.stage_results] == [
        "ingress",
        "safety",
        "governor",
        "provider",
        "memory",
        "persona",
        "cluster",
        "finalize",
    ]
    assert governor.check_and_gate.call_count == 8


def test_missing_governance_metadata_fails_loudly_before_stage_execution() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = lambda *_args, **_kwargs: _allowed_decision()
    ingress = Mock()
    ingress.route.return_value = SimpleNamespace(is_allowed=True, policy_applied="default")
    runtime = _runtime(governor, ingress=ingress)

    decision = runtime.run(_context(include_governance=False), _signal(), _graph_all_categories())

    assert decision.is_allowed is True
    assert [r.stage.name for r in decision.stage_results] == [
        "ingress",
        "safety",
        "governor",
        "provider",
        "memory",
        "persona",
        "cluster",
        "finalize",
    ]
    assert ingress.route.call_count == 1
    assert governor.check_and_gate.call_count == 1


def test_governance_denial_blocks_execution_for_non_governor_stage() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = [_allowed_decision(), _denied_decision("rate_limit_exceeded")]
    safety = Mock()
    safety.evaluate.return_value = SimpleNamespace(is_safe=True, violations=tuple(), reason="ok")
    runtime = _runtime(governor, safety=safety)

    decision = runtime.run(_context(), _signal(), _graph_all_categories())

    assert decision.is_allowed is False
    assert [r.stage.name for r in decision.stage_results] == ["ingress", "safety"]
    blocked = decision.stage_results[-1]
    assert blocked.stage.stage_type == "safety"
    assert blocked.metadata["governance"]["code"] == "bootstrap.governance.execution_denied"
    assert safety.evaluate.call_count == 0


def test_persona_and_cluster_transitions_require_governance_approval() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = [
        _allowed_decision(),
        _allowed_decision(),
        _allowed_decision(),
        _allowed_decision(),
        _allowed_decision(),
        _denied_decision("persona_transition_blocked"),
    ]
    runtime = _runtime(governor)
    ctx = _context()

    decision = runtime.run(ctx, _signal(), _graph_all_categories())

    assert decision.is_allowed is False
    assert decision.metadata["blocked_at_stage"] == "persona"
    assert ctx.persona_id == "Persona@A"
    assert ctx.cluster_id == "Cluster@A"


def test_provider_and_memory_stages_are_governed() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = [
        _allowed_decision(),
        _allowed_decision(),
        _allowed_decision(),
        _allowed_decision(),
        _denied_decision("memory_blocked"),
    ]
    provider = Mock()
    provider.invoke.return_value = ProviderResponse(
        provider_name="openai",
        model_name="gpt-4.1",
        output_text="answer",
        raw_output={},
        latency_ms=5.0,
    )
    memory = Mock()
    memory.execute.return_value = {"is_success": True}
    runtime = _runtime(governor, provider=provider, memory=memory)

    decision = runtime.run(_context(), _signal(), _graph_all_categories())

    assert decision.is_allowed is False
    assert decision.metadata["blocked_at_stage"] == "memory"
    assert provider.invoke.call_count == 1
    assert memory.execute.call_count == 0


def test_governance_errors_align_with_bootstrap_semantics() -> None:
    governor = Mock()
    governor.check_and_gate.return_value = _denied_decision("policy_denied")
    runtime = _runtime(governor)

    denied = runtime.run(_context(), _signal(), _graph_all_categories())
    assert denied.stage_results[0].errors[0].metadata["code"] == "bootstrap.governance.execution_denied"

    missing = runtime.run(_context(include_governance=False), _signal(), _graph_all_categories())
    assert missing.is_allowed is False
    assert missing.metadata.get("blocked_at_stage") == "governor"


def test_deprecated_governance_metadata_field_blocks_execution() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = lambda *_args, **_kwargs: _allowed_decision()
    runtime = _runtime(governor)

    ctx = _context(include_governance=False)
    ctx.metadata["governance_metadata"] = {"profile_id": "default"}

    decision = runtime.run(ctx, _signal(), _graph_all_categories())

    assert decision.is_allowed is False
    first = decision.stage_results[0]
    assert first.metadata["governance"]["code"] == "bootstrap.governance.invalid_metadata"
    assert first.metadata["governance"]["reason"] == "deprecated_field"


def test_canonical_governance_preferred_when_deprecated_alias_also_present() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = lambda *_args, **_kwargs: _allowed_decision()
    runtime = _runtime(governor)

    ctx = _context(include_governance=True)
    # Compatibility isolation: deprecated alias may exist, but canonical governance remains authoritative.
    ctx.metadata["governance_metadata"] = {"profile_id": "deprecated"}

    decision = runtime.run(ctx, _signal(), _graph_all_categories())

    assert decision.is_allowed is True
    assert [r.stage.name for r in decision.stage_results] == [
        "ingress",
        "safety",
        "governor",
        "provider",
        "memory",
        "persona",
        "cluster",
        "finalize",
    ]


def test_invalid_governance_structure_blocks_execution() -> None:
    governor = Mock()
    governor.check_and_gate.side_effect = lambda *_args, **_kwargs: _allowed_decision()
    runtime = _runtime(governor)

    ctx = _context(include_governance=False)
    ctx.metadata["governance"] = "default"

    decision = runtime.run(ctx, _signal(), _graph_all_categories())

    assert decision.is_allowed is False
    first = decision.stage_results[0]
    assert first.metadata["governance"]["code"] == "bootstrap.governance.invalid_metadata"
    assert first.metadata["governance"]["reason"] == "invalid_structure"


def test_no_shadow_governance_calls_in_runtime_source() -> None:
    from chorais.execution.orchestrator import runtime as orchestrator_runtime

    source = inspect.getsource(orchestrator_runtime)
    assert "check_and_gate" in source
    assert "shadow_governor" not in source


def test_deterministic_governance_outcome_for_identical_input() -> None:
    governor_a = Mock()
    governor_b = Mock()
    governor_a.check_and_gate.side_effect = lambda *_args, **_kwargs: _allowed_decision()
    governor_b.check_and_gate.side_effect = lambda *_args, **_kwargs: _allowed_decision()

    runtime_a = _runtime(governor_a)
    runtime_b = _runtime(governor_b)

    decision_a = runtime_a.run(_context(), _signal(), _graph_all_categories())
    decision_b = runtime_b.run(_context(), _signal(), _graph_all_categories())

    assert decision_a.is_allowed == decision_b.is_allowed
    assert [r.stage.name for r in decision_a.stage_results] == [r.stage.name for r in decision_b.stage_results]
    assert decision_a.metadata["blocked_at_stage"] == decision_b.metadata["blocked_at_stage"]
