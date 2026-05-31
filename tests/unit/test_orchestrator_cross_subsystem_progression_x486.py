"""Integration tests for X.4.8.6 — cross-subsystem deterministic stage progression."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import SimpleNamespace

from tests.full_pipeline.assertions import (
    assert_decision_equal,
    assert_metadata_equal,
    assert_payload_equal,
    assert_replay_snapshot_equal,
    assert_replay_snapshot_matches_expected_output,
    assert_replay_snapshot_schema_valid,
    extract_replay_snapshot,
)

from chorais.execution.orchestrator import (
    FixedClock,
    OrchestratorFinalizationRuntime,
    OrchestratorStageCoordinator,
    ScenaOrchestratorRuntime,
)


class _DeterministicIngressRuntime:
    def __init__(self, calls: list[str], *, fail: bool = False) -> None:
        self.calls = calls
        self._fail = fail

    def route(self, context, text: str):
        self.calls.append("ingress")
        if self._fail:
            raise RuntimeError("ingress blocked")
        ingress = context.metadata.setdefault("ingress", {})
        ingress["owned_key"] = "ingress_only"
        ingress["routed_text"] = f"{text}|ingress"
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class _DeterministicSafetyRuntime:
    def __init__(self, calls: list[str], *, block: bool = False) -> None:
        self.calls = calls
        self._block = block

    def evaluate(self, context, text: str):
        self.calls.append("safety")
        safety = context.metadata.setdefault("safety", {})
        safety["owned_key"] = "safety_only"
        safety["evaluated_text"] = text
        return SimpleNamespace(
            is_safe=not self._block,
            violations=tuple(),
            reason="unsafe content policy violation" if self._block else "ok",
        )


class _DeterministicGovernorRuntime:
    def __init__(self, calls: list[str], *, block: bool = False) -> None:
        self.calls = calls
        self._block = block

    def check_and_gate(self, context, usage):
        self.calls.append("governor")
        governor = context.metadata.setdefault("governor", {})
        governor["owned_key"] = "governor_only"
        governor["provider_name"] = usage.provider_name
        return SimpleNamespace(is_allowed=not self._block, reason="blocked" if self._block else "ok")


class _DeterministicProviderRuntime:
    def __init__(self, calls: list[str], *, fail_first: bool = False, fail_all: bool = False) -> None:
        self.calls = calls
        self._fail_first = fail_first
        self._fail_all = fail_all
        self._count = 0

    def invoke(self, context, text: str):
        self._count += 1
        self.calls.append("provider")
        provider = context.metadata.setdefault("provider", {})
        provider["owned_key"] = "provider_only"
        provider["input"] = text

        if self._fail_all or (self._fail_first and self._count == 1):
            raise RuntimeError("provider failed")

        output = f"provider_output_{self._count}:{text}"
        provider["final_output"] = output
        return SimpleNamespace(provider_name="openai", output_text=output)


class _DeterministicMemoryRuntime:
    def __init__(self, calls: list[str], *, fail: bool = False) -> None:
        self.calls = calls
        self._fail = fail

    def execute(self, context, payload):
        self.calls.append("memory")
        if self._fail:
            raise RuntimeError("memory failed")
        memory = context.metadata.setdefault("memory", {})
        memory["owned_key"] = "memory_only"
        memory["payload"] = payload
        memory_query = str(payload.get("query", ""))
        memory["query"] = memory_query
        memory["output"] = f"memory:{memory_query}"
        return SimpleNamespace(text=f"memory:{memory_query}")


class _Context:
    def __init__(
        self,
        *,
        policy: dict[str, bool] | None = None,
        fail_persona: bool = False,
        fail_cluster: bool = False,
        response_mode: str = "structured",
    ) -> None:
        object.__setattr__(self, "_fail_persona", False)
        object.__setattr__(self, "_fail_cluster", False)
        self.scena_context = SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="MainScena"),
            orchestrator_error_policy=(policy or {}),
            orchestrator_response_mode=response_mode,
        )
        self.metadata = {
            "orchestrator": {},
            "governance": {"profile_id": "default"},
        }
        self.persona_id = "Persona@A"
        self.cluster_id = "Cluster@A"
        object.__setattr__(self, "_fail_persona", fail_persona)
        object.__setattr__(self, "_fail_cluster", fail_cluster)

    def __setattr__(self, name, value):
        if name == "persona_id" and getattr(self, "_fail_persona", False):
            raise RuntimeError("persona transition failed")
        if name == "cluster_id" and getattr(self, "_fail_cluster", False):
            raise RuntimeError("cluster transition failed")
        object.__setattr__(self, name, value)


def _signal():
    from datetime import datetime, timezone
    from chorais.orchestrator.models import OrchestratorSignal

    return OrchestratorSignal(
        text="hello",
        source="user",
        metadata={
            "token_usage": {
                "input_tokens": 1,
                "output_tokens": 0,
                "total_tokens": 1,
                "provider_name": "openai",
            }
        },
        timestamp=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )


def _graph_config(*, provider_fallback: bool = False, include_custom_stage: bool = False):
    stages = [
        {"name": "ingress", "stage_type": "ingress"},
        {"name": "safety", "stage_type": "safety"},
        {"name": "governor", "stage_type": "governor"},
        {"name": "provider", "stage_type": "provider"},
        {"name": "memory", "stage_type": "memory"},
        {"name": "persona", "stage_type": "persona", "metadata": {"transition_to": "Persona@B"}},
        {"name": "cluster", "stage_type": "cluster", "metadata": {"transition_to": "Cluster@B"}},
        {"name": "finalize", "stage_type": "finalize"},
    ]
    transitions = {
        "ingress": ["safety"],
        "safety": ["governor"],
        "governor": ["provider"],
        "provider": ["memory"],
        "memory": ["persona"],
        "persona": ["cluster"],
        "cluster": ["finalize"],
        "finalize": [],
    }

    if include_custom_stage:
        stages.insert(5, {"name": "moderator", "stage_type": "moderator", "rank": 4})
        transitions["provider"] = ["moderator"]
        transitions["moderator"] = ["memory"]

    if provider_fallback:
        stages.insert(4, {"name": "provider_fallback", "stage_type": "provider", "order": 1})
        transitions["provider"] = ["provider_fallback"]
        transitions["provider_fallback"] = ["memory"]

    return {
        "name": "MainScena",
        "stages": stages,
        "transitions": transitions,
        "entrypoint": "ingress",
    }


def _build_graph(*, provider_fallback: bool = False, include_custom_stage: bool = False):
    return OrchestratorStageCoordinator().build_graph(
        _graph_config(provider_fallback=provider_fallback, include_custom_stage=include_custom_stage)
    )


class TestOrchestratorCrossSubsystemProgressionX486(unittest.TestCase):
    def test_happy_path_full_progression_and_metadata(self) -> None:
        calls: list[str] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls),
            safety_runtime=_DeterministicSafetyRuntime(calls),
            governor_runtime=_DeterministicGovernorRuntime(calls),
            provider_runtime=_DeterministicProviderRuntime(calls),
            memory_runtime=_DeterministicMemoryRuntime(calls),
        )
        finalizer = OrchestratorFinalizationRuntime()
        ctx = _Context()

        decision = runtime.run(ctx, _signal(), _build_graph())
        payload = finalizer.finalize(ctx, decision)

        self.assertEqual(
            calls,
            [
                "governor",
                "ingress",
                "governor",
                "safety",
                "governor",
                "governor",
                "provider",
                "governor",
                "memory",
                "governor",
                "governor",
                "governor",
            ],
        )
        self.assertEqual(
            [r.stage.name for r in decision.stage_results],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )
        self.assertTrue(decision.is_allowed)
        self.assertEqual(decision.persona_transition, "Persona@B")
        self.assertEqual(decision.cluster_transition, "Cluster@B")
        self.assertIsInstance(payload, dict)
        self.assertEqual(ctx.metadata["orchestrator"]["final"]["allowed"], True)

        executed = [item["name"] for item in ctx.metadata["orchestrator"]["stages_executed"]]
        self.assertEqual(executed, [r.stage.name for r in decision.stage_results])

        self.assertEqual(ctx.metadata["ingress"]["owned_key"], "ingress_only")
        self.assertEqual(ctx.metadata["safety"]["owned_key"], "safety_only")
        self.assertEqual(ctx.metadata["governor"]["owned_key"], "governor_only")
        self.assertEqual(ctx.metadata["provider"]["owned_key"], "provider_only")
        self.assertEqual(ctx.metadata["memory"]["owned_key"], "memory_only")

    def test_repeated_run_determinism(self) -> None:
        fixed_time = datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc)

        def run_once():
            calls: list[str] = []
            clock = FixedClock(fixed_time)
            runtime = ScenaOrchestratorRuntime(
                ingress_runtime=_DeterministicIngressRuntime(calls),
                safety_runtime=_DeterministicSafetyRuntime(calls),
                governor_runtime=_DeterministicGovernorRuntime(calls),
                provider_runtime=_DeterministicProviderRuntime(calls),
                memory_runtime=_DeterministicMemoryRuntime(calls),
                clock=clock,
            )
            finalizer = OrchestratorFinalizationRuntime(clock=clock)
            ctx = _Context()
            decision = runtime.run(ctx, _signal(), _build_graph())
            payload = finalizer.finalize(ctx, decision)
            return calls, decision, payload, ctx

        calls_a, a, payload_a, ctx_a = run_once()
        calls_b, b, payload_b, ctx_b = run_once()

        self.assertEqual(calls_a, calls_b)
        self.assertEqual(a.to_dict(), b.to_dict())
        self.assertEqual(payload_a, payload_b)

        self.assertEqual(ctx_a.metadata["orchestrator"], ctx_b.metadata["orchestrator"])

    def test_ingress_block_halts_immediately(self) -> None:
        calls: list[str] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls, fail=True),
            safety_runtime=_DeterministicSafetyRuntime(calls),
            governor_runtime=_DeterministicGovernorRuntime(calls),
            provider_runtime=_DeterministicProviderRuntime(calls),
            memory_runtime=_DeterministicMemoryRuntime(calls),
        )

        decision = runtime.run(_Context(), _signal(), _build_graph())

        self.assertEqual(calls, ["governor", "ingress"])
        self.assertFalse(decision.is_allowed)
        self.assertEqual([r.stage.name for r in decision.stage_results], ["ingress"])

    def test_safety_block_halts(self) -> None:
        calls: list[str] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls),
            safety_runtime=_DeterministicSafetyRuntime(calls, block=True),
            governor_runtime=_DeterministicGovernorRuntime(calls),
            provider_runtime=_DeterministicProviderRuntime(calls),
            memory_runtime=_DeterministicMemoryRuntime(calls),
        )

        decision = runtime.run(_Context(), _signal(), _build_graph())

        self.assertEqual(calls, ["governor", "ingress", "governor", "safety"])
        self.assertFalse(decision.is_allowed)
        self.assertEqual([r.stage.name for r in decision.stage_results], ["ingress", "safety"])
        assert isinstance(decision.metadata.get("error_summary"), dict)
        self.assertEqual(
            decision.metadata["error_summary"]["message"],
            "unsafe content policy violation",
        )

    def test_governor_block_halts(self) -> None:
        calls: list[str] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls),
            safety_runtime=_DeterministicSafetyRuntime(calls),
            governor_runtime=_DeterministicGovernorRuntime(calls, block=True),
            provider_runtime=_DeterministicProviderRuntime(calls),
            memory_runtime=_DeterministicMemoryRuntime(calls),
        )

        decision = runtime.run(_Context(), _signal(), _build_graph())

        self.assertEqual(calls, ["governor"])
        self.assertFalse(decision.is_allowed)
        self.assertEqual([r.stage.name for r in decision.stage_results], ["ingress"])
        assert isinstance(decision.metadata.get("error_summary"), dict)
        self.assertEqual(
            decision.metadata["error_summary"]["message"],
            "Governance denied stage execution: blocked",
        )

    def test_provider_failure_with_fallback_continuation(self) -> None:
        calls: list[str] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls),
            safety_runtime=_DeterministicSafetyRuntime(calls),
            governor_runtime=_DeterministicGovernorRuntime(calls),
            provider_runtime=_DeterministicProviderRuntime(calls, fail_first=True),
            memory_runtime=_DeterministicMemoryRuntime(calls),
        )
        ctx = _Context(policy={"continue_on_provider_error": True})

        decision = runtime.run(ctx, _signal(), _build_graph(provider_fallback=True))

        self.assertTrue(decision.is_allowed)
        names = [r.stage.name for r in decision.stage_results]
        self.assertIn("provider", names)
        self.assertIn("provider_fallback", names)
        self.assertEqual(calls.count("provider"), 2)

    def test_provider_failure_halts_when_policy_disallows_continue(self) -> None:
        calls: list[str] = []
        runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls),
            safety_runtime=_DeterministicSafetyRuntime(calls),
            governor_runtime=_DeterministicGovernorRuntime(calls),
            provider_runtime=_DeterministicProviderRuntime(calls, fail_all=True),
            memory_runtime=_DeterministicMemoryRuntime(calls),
        )

        decision = runtime.run(_Context(policy={"continue_on_provider_error": False}), _signal(), _build_graph())

        self.assertEqual(
            calls,
            ["governor", "ingress", "governor", "safety", "governor", "governor", "provider"],
        )
        self.assertFalse(decision.is_allowed)
        self.assertEqual(
            [r.stage.name for r in decision.stage_results],
            ["ingress", "safety", "governor", "provider"],
        )
        self.assertEqual(decision.metadata.get("blocked_at_stage"), "provider")
        assert isinstance(decision.metadata.get("error_summary"), dict)
        self.assertEqual(decision.metadata["error_summary"]["stage"], "provider")
        self.assertEqual(decision.metadata["error_summary"]["message"], "provider failed")

    def test_memory_failure_paths(self) -> None:
        calls_halt: list[str] = []
        halt_runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls_halt),
            safety_runtime=_DeterministicSafetyRuntime(calls_halt),
            governor_runtime=_DeterministicGovernorRuntime(calls_halt),
            provider_runtime=_DeterministicProviderRuntime(calls_halt),
            memory_runtime=_DeterministicMemoryRuntime(calls_halt, fail=True),
        )
        halt_decision = halt_runtime.run(_Context(), _signal(), _build_graph())
        self.assertFalse(halt_decision.is_allowed)
        self.assertEqual(halt_decision.metadata.get("blocked_at_stage"), "memory")

        calls_continue: list[str] = []
        continue_runtime = ScenaOrchestratorRuntime(
            ingress_runtime=_DeterministicIngressRuntime(calls_continue),
            safety_runtime=_DeterministicSafetyRuntime(calls_continue),
            governor_runtime=_DeterministicGovernorRuntime(calls_continue),
            provider_runtime=_DeterministicProviderRuntime(calls_continue),
            memory_runtime=_DeterministicMemoryRuntime(calls_continue, fail=True),
        )
        continue_ctx = _Context(policy={"continue_on_memory_error": True})
        continue_decision = continue_runtime.run(continue_ctx, _signal(), _build_graph())
        self.assertTrue(continue_decision.is_allowed)
        self.assertIn("persona", [r.stage.name for r in continue_decision.stage_results])

    def test_persona_and_cluster_failure_paths(self) -> None:
        fixed_time = datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc)

        def build_runtime() -> ScenaOrchestratorRuntime:
            calls: list[str] = []
            return ScenaOrchestratorRuntime(
                ingress_runtime=_DeterministicIngressRuntime(calls),
                safety_runtime=_DeterministicSafetyRuntime(calls),
                governor_runtime=_DeterministicGovernorRuntime(calls),
                provider_runtime=_DeterministicProviderRuntime(calls),
                memory_runtime=_DeterministicMemoryRuntime(calls),
                clock=FixedClock(fixed_time),
            )

        runtime = build_runtime()
        finalizer = OrchestratorFinalizationRuntime()

        persona_ctx = _Context(fail_persona=True)
        persona_halt = runtime.run(persona_ctx, _signal(), _build_graph())
        persona_payload = finalizer.finalize(persona_ctx, persona_halt)
        self.assertFalse(persona_halt.is_allowed)
        self.assertEqual(persona_halt.metadata.get("blocked_at_stage"), "persona")
        persona_snapshot = extract_replay_snapshot(
            SimpleNamespace(decision=persona_halt, payload=persona_payload, context=persona_ctx),
            "persona_failure",
        )
        assert_replay_snapshot_schema_valid(persona_snapshot)
        assert_replay_snapshot_equal(persona_snapshot, "persona_failure")
        assert_replay_snapshot_matches_expected_output(persona_snapshot, "persona_failure")

        persona_ctx_repeat = _Context(fail_persona=True)
        persona_halt_repeat = build_runtime().run(persona_ctx_repeat, _signal(), _build_graph())
        persona_payload_repeat = finalizer.finalize(persona_ctx_repeat, persona_halt_repeat)
        assert_decision_equal(persona_halt, persona_halt_repeat)
        assert_payload_equal(persona_payload, persona_payload_repeat)
        assert_metadata_equal(persona_ctx.metadata, persona_ctx_repeat.metadata)

        persona_continue = runtime.run(
            _Context(fail_persona=True, policy={"continue_on_persona_error": True}),
            _signal(),
            _build_graph(),
        )
        self.assertTrue(persona_continue.is_allowed)
        self.assertIn("cluster", [r.stage.name for r in persona_continue.stage_results])

        cluster_ctx = _Context(fail_cluster=True)
        cluster_halt = runtime.run(cluster_ctx, _signal(), _build_graph())
        cluster_payload = finalizer.finalize(cluster_ctx, cluster_halt)
        self.assertFalse(cluster_halt.is_allowed)
        self.assertEqual(cluster_halt.metadata.get("blocked_at_stage"), "cluster")
        cluster_snapshot = extract_replay_snapshot(
            SimpleNamespace(decision=cluster_halt, payload=cluster_payload, context=cluster_ctx),
            "cluster_failure",
        )
        assert_replay_snapshot_schema_valid(cluster_snapshot)
        assert_replay_snapshot_equal(cluster_snapshot, "cluster_failure")
        assert_replay_snapshot_matches_expected_output(cluster_snapshot, "cluster_failure")

    def test_custom_stage_progression_is_deterministic_with_registered_handler(self) -> None:
        fixed_time = datetime(2026, 1, 1, 0, 0, tzinfo=timezone.utc)

        def run_once():
            calls: list[str] = []
            clock = FixedClock(fixed_time)

            def custom_handler(context, stage, signal):
                calls.append(stage.stage_type)
                context.metadata.setdefault("moderator", {})["text"] = signal.text
                return {"is_success": True, "decision": "allow"}

            runtime = ScenaOrchestratorRuntime(
                ingress_runtime=_DeterministicIngressRuntime(calls),
                safety_runtime=_DeterministicSafetyRuntime(calls),
                governor_runtime=_DeterministicGovernorRuntime(calls),
                provider_runtime=_DeterministicProviderRuntime(calls),
                memory_runtime=_DeterministicMemoryRuntime(calls),
                custom_stage_handlers={"moderator": custom_handler},
                clock=clock,
            )
            ctx = _Context()
            decision = runtime.run(ctx, _signal(), _build_graph(include_custom_stage=True))
            return calls, decision, ctx

        calls_a, decision_a, ctx_a = run_once()
        calls_b, decision_b, ctx_b = run_once()

        self.assertEqual(calls_a, calls_b)
        self.assertIn("moderator", [r.stage.name for r in decision_a.stage_results])
        self.assertEqual(decision_a.to_dict(), decision_b.to_dict())
        self.assertEqual(ctx_a.metadata["orchestrator"], ctx_b.metadata["orchestrator"])


if __name__ == "__main__":
    unittest.main()
