"""Unit tests for X.4.8.1 — ScenaOrchestratorRuntime stage execution engine."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import Mock

from chorais.orchestrator.models import (
    ExecutionGraph,
    ExecutionGraphCursor,
    OrchestratorGraphError,
    OrchestratorSignal,
    OrchestratorStage,
    OrchestratorStageResult,
    OrchestratorTransitionError,
)
from chorais.execution.orchestrator import ScenaOrchestratorRuntime
from chorais.providers.models import ProviderErrorModel, ProviderResponse


class _FakeMemoryRuntime:
    def __init__(self, _context):
        pass

    def retrieve(self, query: str):
        return {"memory_query": query}


def _context() -> SimpleNamespace:
    return SimpleNamespace(
        scena_context=SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="MainScena")
        ),
        metadata={"governance": {"profile_id": "default"}},
        persona_id="Persona@A",
        cluster_id="Cluster@A",
    )


def _signal(text: str = "hello") -> OrchestratorSignal:
    return OrchestratorSignal(
        text=text,
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 10,
                "output_tokens": 0,
                "total_tokens": 10,
                "provider_name": "openai",
                "model_name": "gpt-4.1",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _graph() -> ExecutionGraph:
    ingress = OrchestratorStage("ingress", "ingress", order=0)
    safety = OrchestratorStage("safety", "safety", order=1)
    governor = OrchestratorStage("governor", "governor", order=2)
    provider = OrchestratorStage("provider", "provider", order=3)
    finalize = OrchestratorStage("finalize", "finalize", order=4)
    return ExecutionGraph(
        stages=[ingress, safety, governor, provider, finalize],  # type: ignore[arg-type]
        transitions={
            "ingress": ["safety"],
            "safety": ["governor"],
            "governor": ["provider"],
            "provider": ["finalize"],
            "finalize": [],
        },
        entrypoint="ingress",
    )


class TestScenaOrchestratorRuntimeX481(unittest.TestCase):
    def test_run_executes_stages_deterministically(self) -> None:
        ingress = Mock()
        ingress.route.return_value = SimpleNamespace(is_allowed=True, policy_applied="default")
        safety = Mock()
        safety.evaluate.return_value = SimpleNamespace(is_safe=True, violations=tuple())
        governor = Mock()
        governor.check_and_gate.return_value = SimpleNamespace(is_allowed=True)
        provider = Mock()
        provider.invoke.return_value = ProviderResponse(
            provider_name="openai",
            model_name="gpt-4.1",
            output_text="final answer",
            raw_output={},
            latency_ms=12.0,
        )

        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=ingress,
            safety_runtime=safety,
            governor_runtime=governor,
            provider_runtime=provider,
            memory_runtime_cls=_FakeMemoryRuntime,
        )
        ctx = _context()

        decision = runtime.run(ctx, _signal(), _graph())

        self.assertTrue(decision.is_allowed)
        self.assertEqual(decision.final_output, "final answer")
        self.assertEqual(
            [r.stage.name for r in decision.stage_results],
            ["ingress", "safety", "governor", "provider", "finalize"],
        )
        self.assertIn("orchestrator", ctx.metadata)
        meta = ctx.metadata["orchestrator"]
        self.assertIn("graph_id", meta)
        self.assertIn("stages_executed", meta)
        self.assertIn("final_decision", meta)

    def test_run_terminates_early_on_blocking_ingress(self) -> None:
        ingress = Mock()
        ingress.route.return_value = SimpleNamespace(is_allowed=False, policy_applied="default")
        safety = Mock()
        governor = Mock()
        provider = Mock()

        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=ingress,
            safety_runtime=safety,
            governor_runtime=governor,
            provider_runtime=provider,
            memory_runtime_cls=_FakeMemoryRuntime,
        )
        ctx = _context()

        decision = runtime.run(ctx, _signal(), _graph())

        self.assertFalse(decision.is_allowed)
        self.assertEqual([r.stage.name for r in decision.stage_results], ["ingress"])
        self.assertEqual(ctx.metadata["orchestrator"]["blocked_at_stage"], "ingress")

    def test_run_stage_constructs_stage_result_provider_error(self) -> None:
        stage = OrchestratorStage("provider", "provider", order=0)
        cursor = ExecutionGraphCursor(current_stage=stage, visited=("provider",))

        provider = Mock()
        provider.invoke.return_value = ProviderErrorModel(
            provider_name="openai",
            model_name="gpt-4.1",
            error_type="backend_error",
            message="boom",
        )

        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=Mock(),
            safety_runtime=Mock(),
            governor_runtime=Mock(),
            provider_runtime=provider,
            memory_runtime_cls=_FakeMemoryRuntime,
        )
        result = runtime.run_stage(_context(), cursor, _signal())

        self.assertIsInstance(result, OrchestratorStageResult)
        self.assertFalse(result.is_success)
        self.assertEqual(len(result.errors), 1)

    def test_next_cursor_uses_deterministic_stage_order_for_fanout(self) -> None:
        start = OrchestratorStage("start", "ingress", order=0)
        b = OrchestratorStage("b_stage", "memory", order=2)
        a = OrchestratorStage("a_stage", "provider", order=1)
        graph = ExecutionGraph(
            stages=[start, b, a],  # type: ignore[arg-type]
            transitions={"start": ["b_stage", "a_stage"], "a_stage": [], "b_stage": []},
            entrypoint="start",
        )

        cursor = ExecutionGraphCursor(current_stage=start, visited=("start",))
        result = OrchestratorStageResult(stage=start, is_success=True)

        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=Mock(),
            safety_runtime=Mock(),
            governor_runtime=Mock(),
            provider_runtime=Mock(),
            memory_runtime_cls=_FakeMemoryRuntime,
        )
        nxt = runtime.next_cursor(graph, cursor, result)

        self.assertIsNotNone(nxt)
        assert nxt is not None
        self.assertEqual(nxt.current_stage.name, "a_stage")

    def test_next_cursor_invalid_current_stage_raises(self) -> None:
        graph = _graph()
        rogue_stage = OrchestratorStage("rogue", "ingress", order=0)
        cursor = ExecutionGraphCursor(current_stage=rogue_stage, visited=("rogue",))
        result = OrchestratorStageResult(stage=rogue_stage, is_success=True)

        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=Mock(),
            safety_runtime=Mock(),
            governor_runtime=Mock(),
            provider_runtime=Mock(),
            memory_runtime_cls=_FakeMemoryRuntime,
        )

        with self.assertRaises(OrchestratorTransitionError):
            runtime.next_cursor(graph, cursor, result)

    def test_run_rejects_non_graph(self) -> None:
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=Mock(),
            safety_runtime=Mock(),
            governor_runtime=Mock(),
            provider_runtime=Mock(),
            memory_runtime_cls=_FakeMemoryRuntime,
        )

        with self.assertRaises(OrchestratorGraphError):
            runtime.run(_context(), _signal(), object())  # type: ignore[arg-type]

    def test_custom_stage_handler_executes_when_registered(self) -> None:
        ingress = Mock()
        ingress.route.return_value = SimpleNamespace(is_allowed=True, policy_applied="default")

        custom_calls: list[str] = []

        def custom_handler(context, stage, signal):
            custom_calls.append(stage.name)
            context.metadata.setdefault("moderator", {})["signal"] = signal.text
            return {"is_success": True, "decision": "allow"}

        graph = ExecutionGraph(
            stages=[
                OrchestratorStage("ingress", "ingress", order=0),
                OrchestratorStage("moderator", "moderator", order=1),
                OrchestratorStage("finalize", "finalize", order=2),
            ],  # type: ignore[arg-type]
            transitions={
                "ingress": ["moderator"],
                "moderator": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=ingress,
            safety_runtime=Mock(),
            governor_runtime=Mock(),
            provider_runtime=Mock(),
            memory_runtime_cls=_FakeMemoryRuntime,
            custom_stage_handlers={"moderator": custom_handler},
        )
        ctx = _context()

        decision = runtime.run(ctx, _signal(), graph)

        self.assertTrue(decision.is_allowed)
        self.assertEqual([r.stage.name for r in decision.stage_results], ["ingress", "moderator", "finalize"])
        self.assertEqual(custom_calls, ["moderator"])
        self.assertEqual(ctx.metadata["moderator"]["signal"], "hello")

    def test_custom_stage_without_handler_halts_with_error(self) -> None:
        ingress = Mock()
        ingress.route.return_value = SimpleNamespace(is_allowed=True, policy_applied="default")
        graph = ExecutionGraph(
            stages=[
                OrchestratorStage("ingress", "ingress", order=0),
                OrchestratorStage("moderator", "moderator", order=1),
                OrchestratorStage("finalize", "finalize", order=2),
            ],  # type: ignore[arg-type]
            transitions={
                "ingress": ["moderator"],
                "moderator": ["finalize"],
                "finalize": [],
            },
            entrypoint="ingress",
        )

        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=ingress,
            safety_runtime=Mock(),
            governor_runtime=Mock(),
            provider_runtime=Mock(),
            memory_runtime_cls=_FakeMemoryRuntime,
        )

        decision = runtime.run(_context(), _signal(), graph)

        self.assertFalse(decision.is_allowed)
        self.assertEqual([r.stage.name for r in decision.stage_results], ["ingress", "moderator"])
        self.assertEqual(decision.metadata["blocked_at_stage"], "moderator")
        assert isinstance(decision.metadata.get("error_summary"), dict)
        self.assertIn("custom handler", decision.metadata["error_summary"]["message"])


if __name__ == "__main__":
    unittest.main()
