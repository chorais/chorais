"""Unit tests for X.4.8.3 — orchestrator integration with subsystem runtimes."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from chorais.execution.orchestrator import ScenaOrchestratorRuntime
from chorais.orchestrator.models import (
    ExecutionGraph,
    OrchestratorSignal,
    OrchestratorStage,
)
from chorais.providers.models import ProviderResponse


class _IngressRuntime:
    def __init__(self, calls: list[tuple[str, object]]) -> None:
        self.calls = calls

    def route(self, context, text: str):
        self.calls.append(("ingress", text))
        context.metadata.setdefault("ingress", {})["routed_text"] = f"{text}::ingress"
        context.metadata["ingress"]["owned_key"] = "ingress_only"
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class _SafetyRuntime:
    def __init__(self, calls: list[tuple[str, object]]) -> None:
        self.calls = calls

    def evaluate(self, context, text: str):
        self.calls.append(("safety", text))
        context.metadata.setdefault("safety", {})["owned_key"] = "safety_only"
        return SimpleNamespace(is_safe=True, violations=tuple())


class _GovernorRuntime:
    def __init__(self, calls: list[tuple[str, object]]) -> None:
        self.calls = calls

    def check_and_gate(self, context, usage):
        self.calls.append(("governor", usage.provider_name))
        context.metadata.setdefault("governor", {})["owned_key"] = "governor_only"
        return SimpleNamespace(is_allowed=True, reason="ok")


class _ProviderRuntime:
    def __init__(self, calls: list[tuple[str, object]]) -> None:
        self.calls = calls

    def invoke(self, context, text: str):
        self.calls.append(("provider", text))
        context.metadata.setdefault("provider", {})["owned_key"] = "provider_only"
        context.metadata["provider"]["final_output"] = "provider output"
        return ProviderResponse(
            provider_name="openai",
            model_name="gpt-4.1",
            output_text="provider output",
            raw_output={},
            latency_ms=4.0,
        )


class _MemoryRuntime:
    def __init__(self, calls: list[tuple[str, object]]) -> None:
        self.calls = calls

    def execute(self, context, payload):
        self.calls.append(("memory", payload))
        context.metadata.setdefault("memory", {})["owned_key"] = "memory_only"
        return SimpleNamespace(kind="memory_result", payload=payload)


def _context() -> SimpleNamespace:
    return SimpleNamespace(
        scena_context=SimpleNamespace(resources_effective_ir=SimpleNamespace(name="MainScena")),
        metadata={},
        persona_id="Persona@A",
        cluster_id="Cluster@A",
    )


def _signal() -> OrchestratorSignal:
    return OrchestratorSignal(
        text="hello world",
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 2,
                "output_tokens": 0,
                "total_tokens": 2,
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
    memory = OrchestratorStage("memory", "memory", order=4)
    persona = OrchestratorStage("persona", "persona", metadata={"transition_to": "Persona@B"}, order=5)
    cluster = OrchestratorStage("cluster", "cluster", metadata={"transition_to": "Cluster@B"}, order=6)
    finalize = OrchestratorStage("finalize", "finalize", order=7)

    return ExecutionGraph(
        stages=[ingress, safety, governor, provider, memory, persona, cluster, finalize],  # type: ignore[arg-type]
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


class TestOrchestratorSubsystemIntegrationX483(unittest.TestCase):
    def test_dispatch_order_inputs_and_shared_context(self) -> None:
        calls: list[tuple[str, object]] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_IngressRuntime(calls),
            safety_runtime=_SafetyRuntime(calls),
            governor_runtime=_GovernorRuntime(calls),
            provider_runtime=_ProviderRuntime(calls),
            memory_runtime=_MemoryRuntime(calls),
        )
        ctx = _context()

        decision = runtime.run(ctx, _signal(), _graph())

        self.assertTrue(decision.is_allowed)
        self.assertEqual(decision.final_output, "provider output")
        self.assertEqual(decision.persona_transition, "Persona@B")
        self.assertEqual(decision.cluster_transition, "Cluster@B")

        self.assertEqual(
            [name for name, _ in calls],
            ["ingress", "safety", "governor", "provider", "memory"],
        )
        self.assertEqual(calls[0][1], "hello world")
        self.assertEqual(calls[1][1], "hello world::ingress")
        self.assertEqual(calls[3][1], "hello world::ingress")
        self.assertEqual(calls[4][1], {"action": "retrieve", "query": "provider output"})

        # Shared context namespaces remain isolated by subsystem ownership.
        self.assertEqual(ctx.metadata["ingress"]["owned_key"], "ingress_only")
        self.assertEqual(ctx.metadata["safety"]["owned_key"], "safety_only")
        self.assertEqual(ctx.metadata["governor"]["owned_key"], "governor_only")
        self.assertEqual(ctx.metadata["provider"]["owned_key"], "provider_only")
        self.assertEqual(ctx.metadata["memory"]["owned_key"], "memory_only")

    def test_stage_result_summary_contains_subsystem_details(self) -> None:
        calls: list[tuple[str, object]] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_IngressRuntime(calls),
            safety_runtime=_SafetyRuntime(calls),
            governor_runtime=_GovernorRuntime(calls),
            provider_runtime=_ProviderRuntime(calls),
            memory_runtime=_MemoryRuntime(calls),
        )

        decision = runtime.run(_context(), _signal(), _graph())
        summaries = {result.stage.stage_type: result.metadata.get("summary") for result in decision.stage_results}

        self.assertIn("is_allowed", summaries["ingress"])
        self.assertIn("is_safe", summaries["safety"])
        self.assertIn("reason", summaries["governor"])
        self.assertEqual(summaries["provider"]["provider_name"], "openai")
        self.assertEqual(summaries["persona"]["transition_to"], "Persona@B")
        self.assertEqual(summaries["cluster"]["transition_to"], "Cluster@B")


if __name__ == "__main__":
    unittest.main()
