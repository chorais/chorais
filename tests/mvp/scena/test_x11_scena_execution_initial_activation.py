from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import ScenaExecutionContractError, ScenaExecutor
from chorais.scena.registry import ScenaConfig
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin


@dataclass
class _FakeEntry:
    metadata_extensions: dict[str, Any]


class _FakeScenaRegistry:
    def __init__(self, run_id: str) -> None:
        self._run_id = run_id
        self._entry = _FakeEntry(
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x11"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }
        )
        self.transitions: list[str] = []

    def get_entry(self, run_id: str) -> _FakeEntry:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._entry

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target: Any) -> None:
        self.transitions.append(f"{run_id}:{getattr(target, 'value', str(target))}")


class _PipeUpper:
    def __call__(self, value: Any, *, context: Any = None) -> Any:
        del context
        return str(value).upper()


class _PipeTrim:
    def __call__(self, value: Any, *, context: Any = None) -> Any:
        del context
        return str(value).strip()


class _FakeHub(SnapshotAuthorityHubMixin):
    def __init__(self, run_id: str, *, blocked: bool = False) -> None:
        self._init_snapshot_state(run_id)
        self._blocked = blocked
        self._scena_registry = _FakeScenaRegistry(run_id)
        self.providers = {}
        self._pipes = {
            "trim": _PipeTrim(),
            "upper": _PipeUpper(),
        }

    def get_scena(self, run_id: str) -> ScenaConfig:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return ScenaConfig(run_id=run_id, assembly_id="assembly.x11", parameters_hash="sha256:x11")

    def get_registry(self, category: str) -> Any:
        if category == "scenas":
            return self._scena_registry
        raise KeyError(category)

    def get_pipe(self, name: str) -> Any:
        return self._pipes[name]

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[Any, Any]:
        del kwargs
        if self._blocked:
            raise RuntimeError("envelope blocked")
        return ({"allowed": True}, {"trace": []})


class _StubProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, resolved_target
        payload = str(prompt_payload)
        return type(
            "ProviderResult",
            (),
            {
                "output_text": payload,
                "provider_name": str(node_descriptor.get("provider", "provider.alpha")),
                "model_name": str(node_descriptor.get("model", "model.alpha")),
                "diagnostics": [],
            },
        )()


class _StubMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, query_payload
        return type(
            "MemoryRead",
            (),
            {
                "backend_name": str(node_descriptor.get("memory_backend", "default")),
                "payload": [{"text": "memo"}],
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context
        return type(
            "MemoryWrite",
            (),
            {
                "backend_name": str(node_descriptor.get("memory_backend", "default")),
                "payload": {"value": str(value_payload)},
                "diagnostics": [],
            },
        )()


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestX11ScenaExecutionInitialActivation(unittest.TestCase):
    def test_execute_spec_runs_in_deterministic_node_order_with_pipes_memory_and_trace(self) -> None:
        hub = _FakeHub("run-x11-spec")
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        spec = {
            "run_id": "run-x11-spec",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "  hello world  ",
                    "pre_pipes": ["trim"],
                    "post_pipes": ["upper"],
                    "bind": "msg",
                },
                {
                    "id": "n2",
                    "kind": "memory",
                    "operation": "write",
                    "depends_on": ["n1"],
                    "input_ref": "msg",
                    "memory_backend": "default",
                    "bind": "memory_write",
                },
                {
                    "id": "n3",
                    "kind": "memory",
                    "operation": "read",
                    "depends_on": ["n2"],
                    "memory_backend": "default",
                    "bind": "memory_read",
                },
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {"seed": "x"}})

        self.assertEqual(result.status, "success")
        self.assertEqual(list(result.node_results.keys()), ["n1", "n2", "n3"])
        self.assertEqual(result.outputs["n1"], "HELLO WORLD")
        self.assertEqual(result.outputs["n3"], [{"text": "memo"}])
        self.assertTrue(hasattr(result, "provenance_summary"))
        self.assertEqual(result.provenance_summary["status"], "success")
        self.assertEqual(result.provenance_summary["counts"]["executed"], 3)
        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "success")
        self.assertIn("n1", result.provenance_chain["node_provenance"])
        self.assertIn("n1", result.provenance_chain["node_diagnostics"])
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 3)
        self.assertIn("snapshot_index", result.provenance_chain)
        self.assertIn("n1", result.provenance_summary["nodes"])
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])
        self.assertEqual(result.node_results["n1"].provenance["outcome"]["status"], "success")
        self.assertTrue(any(item.get("code") == "node_diagnostics" for item in result.node_results["n1"].diagnostics))
        self.assertTrue(any(item.get("code") == "scena_diagnostics" for item in result.diagnostics))
        self.assertIn("provider_name", result.node_results["n1"].provenance["provider"])
        self.assertTrue(result.node_results["n1"].provenance["pre_node_snapshot_id"])
        self.assertTrue(result.node_results["n1"].provenance["post_node_snapshot_id"])
        self.assertEqual(result.node_results["n3"].provenance["memory"]["read_count"], 1)

        kinds = [event["event_kind"] for event in result.trace_events]
        self.assertEqual(kinds[0], "runtime_start")
        self.assertEqual(kinds[-1], "runtime_end")
        self.assertIn("stage_execution_start", kinds)
        self.assertIn("stage_execution_end", kinds)
        self.assertIn("tool_invocation_provider_call", kinds)
        self.assertIn("memory_write", kinds)
        self.assertIn("memory_read", kinds)
        runtime_start = next(item for item in result.trace_events if item["event_kind"] == "runtime_start")
        runtime_end = next(item for item in reversed(result.trace_events) if item["event_kind"] == "runtime_end")
        self.assertTrue(runtime_start["metadata"].get("scena_start_snapshot_id"))
        self.assertTrue(runtime_end["metadata"].get("scena_end_snapshot_id"))

    def test_execute_run_id_honors_envelope_block_and_emits_error_trace(self) -> None:
        hub = _FakeHub("run-x11-blocked", blocked=True)
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        result = executor.execute_run_id("run-x11-blocked", initial_context={})

        self.assertEqual(result.status, "blocked")
        self.assertEqual(result.outputs, {})
        self.assertTrue(any(item.get("code") == "governance_blocked" for item in result.diagnostics))
        self.assertEqual(result.provenance_summary["status"], "blocked")
        self.assertEqual(result.provenance_summary["counts"]["executed"], 0)
        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "blocked")
        self.assertEqual(result.provenance_chain["node_provenance"], {})
        self.assertEqual(result.provenance_chain["diagnostics"]["blocked_nodes"], 0)
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 0)
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])

        kinds = [event["event_kind"] for event in result.trace_events]
        self.assertEqual(kinds[0], "runtime_start")
        self.assertIn("error_raised", kinds)
        self.assertEqual(kinds[-1], "runtime_end")

    def test_execute_run_id_updates_lifecycle_via_registry_transitions(self) -> None:
        run_id = "run-x11-lifecycle"
        hub = _FakeHub(run_id)
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        result = executor.execute_run_id(
            run_id,
            initial_context={
                "steps": [
                    {
                        "id": "n1",
                        "kind": "provider",
                        "prompt": "ok",
                        "bind": "out",
                    }
                ]
            },
        )

        self.assertEqual(result.status, "success")
        self.assertIn(f"{run_id}:ACTIVE", hub._scena_registry.transitions)
        self.assertIn(f"{run_id}:GREEN_END", hub._scena_registry.transitions)
        self.assertEqual(result.provenance_summary["status"], "success")

    def test_execute_spec_rejects_invalid_run_id_shape(self) -> None:
        hub = _FakeHub("run-x11-shape")
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        with self.assertRaises(ScenaExecutionContractError):
            executor.execute_spec({"run_id": "  ", "steps": []}, initial_context={"variables": {}})

    def test_execute_run_id_rejects_invalid_initial_context_shape(self) -> None:
        hub = _FakeHub("run-x11-context-shape")
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        with self.assertRaises(ScenaExecutionContractError):
            executor.execute_run_id("run-x11-context-shape", initial_context={"variables": "bad"})


if __name__ == "__main__":
    unittest.main()
