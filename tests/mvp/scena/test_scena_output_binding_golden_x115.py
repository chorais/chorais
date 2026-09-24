from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import ScenaExecutor
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin


@dataclass
class _FakeEntry:
    metadata_extensions: dict[str, Any]


class _FakeScenaRegistry:
    def __init__(self, run_id: str) -> None:
        self._run_id = run_id
        self._entry = _FakeEntry(metadata_extensions={})

    def get_entry(self, run_id: str) -> _FakeEntry:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._entry

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target: Any) -> None:
        del run_id, target


class _FakeHub(SnapshotAuthorityHubMixin):
    def __init__(self, run_id: str = "run-x115") -> None:
        self._init_snapshot_state(run_id)
        self._registry = _FakeScenaRegistry(run_id)
        self.providers = {"provider.alpha": object()}

    def get_scena(self, run_id: str) -> object:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return object()

    def get_registry(self, category: str) -> Any:
        if category == "scenas":
            return self._registry
        raise KeyError(category)

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str) -> Any:
        if name == "upper":
            return lambda value, context=None: str(value).upper()
        raise KeyError(name)


class _StubProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, resolved_target
        if prompt_payload == "object-output":
            output = {"left": 1, "right": "x"}
        else:
            output = prompt_payload
        return type(
            "ProviderResult",
            (),
            {
                "output_text": output,
                "provider_name": "provider.alpha",
                "model_name": "model.alpha",
                "diagnostics": [],
            },
        )()


class _StubMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, node_descriptor, query_payload
        return type("MemoryRead", (), {"backend_name": "default", "payload": [{"text": "memo"}], "diagnostics": [], "provenance": {}})()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type("MemoryWrite", (), {"backend_name": "default", "payload": {"ok": True}, "diagnostics": [], "provenance": {}})()


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestScenaOutputBindingGoldenX115(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_deterministic_naming_rules_output_name_and_default_node_id(self) -> None:
        spec = {
            "run_id": "run-x115",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "one", "output_name": "named"},
                {"id": "n2", "kind": "provider", "prompt": "two"},
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["n1"], "one")
        self.assertEqual(result.outputs["n2"], "two")
        self.assertEqual(result.provenance_summary["counts"]["executed"], 2)
        self.assertIn("named", result.node_results["n1"].provenance["output_names"])
        self.assertIn("n2", result.node_results["n2"].provenance["output_names"])

    def test_multi_output_binding_uses_output_name_key_form(self) -> None:
        spec = {
            "run_id": "run-x115",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "object-output",
                    "output_name": "bundle",
                    "output_keys": ["left", "right"],
                },
                {
                    "id": "n2",
                    "kind": "provider",
                    "variable_refs": ["bundle.left", "bundle.right"],
                },
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["n2"], [1, "x"])

    def test_binding_emits_minimal_trace_and_provenance(self) -> None:
        spec = {
            "run_id": "run-x115",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "hello",
                    "post_pipes": ["upper"],
                    "output_name": "final_msg",
                    "output_schema": {"type": "string"},
                }
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["n1"], "HELLO")
        trace_events = [event.get("metadata", {}).get("trace_event") for event in result.trace_events]
        self.assertIn("output_binding_start", trace_events)
        self.assertIn("output_binding_end", trace_events)

        provenance = result.node_results["n1"].provenance
        self.assertEqual(provenance["output_name"], "final_msg")
        self.assertEqual(provenance["final_value_type"], "str")
        self.assertTrue(provenance["output_binding_started_at"])
        self.assertTrue(provenance["output_binding_finished_at"])
        self.assertEqual(result.provenance_summary["status"], "success")


if __name__ == "__main__":
    unittest.main()
