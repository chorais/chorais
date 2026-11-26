"""X.8.3.9 — Runtime integration with orchestration engine tests."""

from __future__ import annotations

from datetime import datetime, timezone
from types import SimpleNamespace
import unittest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.orchestrator import FixedClock, ScenaOrchestratorRuntime
from chorais.orchestrator.models import ExecutionGraph, OrchestratorSignal, OrchestratorStage
from chorais.providers.models import ProviderResponse
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig


class _Ingress:
    def route(self, context, text: str):
        context.metadata.setdefault("ingress", {})["routed_text"] = text
        return SimpleNamespace(is_allowed=True, policy_applied="default")


class _Safety:
    def evaluate(self, context, text: str):
        del context
        del text
        return SimpleNamespace(is_safe=True, violations=tuple(), reason="ok")


class _Governor:
    def check_and_gate(self, context, usage):
        del context
        del usage
        return SimpleNamespace(is_allowed=True, reason="ok")


class _Provider:
    def invoke(self, context, text: str):
        context.metadata.setdefault("provider", {})["final_output"] = f"provider:{text}"
        return ProviderResponse(
            provider_name="openai",
            model_name="gpt-4.1",
            output_text=f"provider:{text}",
            raw_output={},
            latency_ms=5.0,
        )


class _StubProviderAdapter:
    def invoke(self, request, context):
        del request
        del context
        return {"output": "ok"}


class _StubPipe:
    def __call__(self, input, *, context=None):
        del context
        return input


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


def _signal(*, replay_requested: bool = False) -> OrchestratorSignal:
    return OrchestratorSignal(
        text="hello",
        source="user",
        metadata={
            "replay_requested": replay_requested,
            "token_usage": {
                "input_tokens": 1,
                "output_tokens": 0,
                "total_tokens": 1,
                "provider_name": "openai",
                "model_name": "gpt-4.1",
            },
        },
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
    )


def _context(*, hub: object | None, run_id: str = "MainScena") -> SimpleNamespace:
    return SimpleNamespace(
        scena_context=SimpleNamespace(resources_effective_ir=SimpleNamespace(name=run_id)),
        metadata={
            "runtime_registry_hub": hub,
            "scena_run_id": run_id,
            "workspace_id": "ws-x839",
            "posture": "production",
            "security_level": "trusted",
            "trust_level": "trusted",
            "governance": {"profile_id": "default"},
        },
        persona_id="Persona@A",
        cluster_id="Cluster@A",
    )


def _build_hub(*, run_id: str = "MainScena") -> object:
    return (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProviderAdapter(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            run_id,
            ScenaConfig(
                run_id=run_id,
                assembly_id="asm.x839",
                parameters_hash="sha256:x839",
                created_at=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
                owner="tester",
                version="1.0.0",
                posture="production",
            ),
            capabilities=ScenaCapabilityContract(
                required_providers=frozenset({"openai"}),
                required_personas=frozenset({"analyst@1.0"}),
                required_pipes=frozenset({"sanitize"}),
                supports_streaming=True,
            ),
            metadata_extensions={
                "governance_contract": {
                    "workspace_id": "ws-x839",
                    "execution_allowed": True,
                    "allowed_operations": ["scena_execution", "registry_resolution"],
                    "allowed_registry_categories": ["scenas"],
                    "allowed_assets": [run_id],
                    "allowed_scena_states": ["ACTIVE"],
                },
                "security_contract": {
                    "trust_level": "trusted",
                    "workspace_id": "ws-x839",
                    "allowed_postures": ["production", "restricted", "open", "audit"],
                    "allow_remote_execution": False,
                },
                "precedence_contract": {
                    "source_type_priority": {"workspace": 0},
                    "rank_bounds": {"min": 0, "max": 1024},
                    "conflict_resolution_strategy": "deterministic_tiebreak",
                },
                "federation_contract": {
                    "federation_boundary": "local",
                    "allowed_execution_locations": ["local"],
                    "federated_trust_level": "trusted",
                },
                "provenance_contract": {
                    "source_type": "workspace",
                    "source_id": "workspace:ws-x839",
                    "workspace_id": "ws-x839",
                    "trust_level": "trusted",
                },
                "scena_lifecycle_contract": {
                    "state": "ACTIVE",
                    "storage_tier": "HOT",
                },
            },
        )
        .build()
    )


class TestRuntimeOrchestratorIntegrationX839(unittest.TestCase):
    def _runtime(self) -> ScenaOrchestratorRuntime:
        return ScenaOrchestratorRuntime(
            ingress_runtime=_Ingress(),
            safety_runtime=_Safety(),
            governor_runtime=_Governor(),
            provider_runtime=_Provider(),
            clock=FixedClock(datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc)),
        )

    def test_orchestrator_runtime_integration_populates_runtime_metadata(self) -> None:
        hub = _build_hub()
        ctx = _context(hub=hub)

        decision = self._runtime().run(ctx, _signal(), _graph())

        self.assertTrue(decision.is_allowed)
        self.assertIn("runtime", ctx.metadata["orchestrator"])
        runtime_meta = ctx.metadata["orchestrator"]["runtime"]
        self.assertTrue(runtime_meta["enabled"])
        self.assertEqual(runtime_meta["run_id"], "MainScena")
        self.assertIn("envelope_hash", runtime_meta)
        self.assertIn("pre_execution", runtime_meta)
        self.assertIn("post_execution", runtime_meta)
        self.assertIsNone(runtime_meta.get("replay"))

    def test_orchestrator_runtime_integration_replay_flow_is_deterministic(self) -> None:
        hub = _build_hub()
        ctx_a = _context(hub=hub)
        ctx_b = _context(hub=hub)

        decision_a = self._runtime().run(ctx_a, _signal(replay_requested=True), _graph())
        decision_b = self._runtime().run(ctx_b, _signal(replay_requested=True), _graph())

        self.assertTrue(decision_a.is_allowed)
        self.assertTrue(decision_b.is_allowed)
        replay_a = ctx_a.metadata["orchestrator"]["runtime"]["replay"]
        replay_b = ctx_b.metadata["orchestrator"]["runtime"]["replay"]
        self.assertEqual(replay_a, replay_b)
        self.assertTrue(replay_a["succeeded"])

    def test_runtime_cache_and_replay_cache_are_orchestrator_safe(self) -> None:
        hub = _build_hub()
        runtime = self._runtime()

        runtime.run(_context(hub=hub), _signal(replay_requested=True), _graph())
        runtime.run(_context(hub=hub), _signal(replay_requested=True), _graph())

        stats = hub._runtime_cache.stats
        self.assertGreaterEqual(stats.envelope_hits, 1)
        self.assertGreaterEqual(stats.replay_hits, 1)

    def test_missing_hub_skips_runtime_integration_without_breaking_orchestrator(self) -> None:
        ctx = _context(hub=None)

        decision = self._runtime().run(ctx, _signal(), _graph())

        self.assertTrue(decision.is_allowed)
        runtime_meta = ctx.metadata["orchestrator"]["runtime"]
        self.assertFalse(runtime_meta["enabled"])
        self.assertEqual(runtime_meta["reason"], "missing_hub_or_run_id")

    def test_runtime_integration_failure_blocks_execution(self) -> None:
        # Hub does not contain the requested scena run_id; pre-execution integration must BLOCK.
        hub = _build_hub(run_id="OtherScena")
        ctx = _context(hub=hub, run_id="MainScena")

        decision = self._runtime().run(ctx, _signal(), _graph())

        self.assertFalse(decision.is_allowed)
        self.assertEqual(decision.metadata["blocked_at_stage"], "runtime_pre_execution")
        self.assertEqual([result.stage.name for result in decision.stage_results], ["runtime_pre_execution"])


if __name__ == "__main__":
    unittest.main()
