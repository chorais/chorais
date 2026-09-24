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
        self._entry = _FakeEntry(
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x112"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }
        )

    def get_entry(self, run_id: str) -> _FakeEntry:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._entry

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target: Any) -> None:
        del run_id, target


class _FakeHub(SnapshotAuthorityHubMixin):
    def __init__(self, run_id: str = "run-x112-bind") -> None:
        self._init_snapshot_state(run_id)
        self._run_id = run_id
        self._scena_registry = _FakeScenaRegistry(run_id)
        self.providers = {}

    def get_scena(self, run_id: str) -> object:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return object()

    def get_registry(self, category: str) -> Any:
        if category == "scenas":
            return self._scena_registry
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
        return type(
            "ProviderResult",
            (),
            {
                "output_text": str(prompt_payload),
                "provider_name": "provider.alpha",
                "model_name": "model.alpha",
                "diagnostics": [],
            },
        )()


class _StubMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, node_descriptor
        return type(
            "MemoryRead",
            (),
            {
                "backend_name": "default",
                "payload": [{"text": str(query_payload)}],
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor
        return type(
            "MemoryWrite",
            (),
            {
                "backend_name": "default",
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


class TestScenaVariableBindingGoldenX112(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_variable_binding_uses_upstream_then_variable_namespace_then_initial_context(self) -> None:
        spec = {
            "run_id": "run-bind-order",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "seed", "bind": "seed_var"},
                {
                    "id": "n2",
                    "kind": "provider",
                    "depends_on": ["n1"],
                    "variable_refs": ["user_prompt"],
                    "initial_refs": ["fallback_prompt"],
                    "bind": "combined",
                },
            ],
        }

        result = self.executor.execute_spec(
            spec,
            initial_context={"variables": {"user_prompt": "context"}, "fallback_prompt": "fallback"},
        )

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["n1"], "seed")
        self.assertEqual(result.outputs["n2"], "['seed', 'context', 'fallback']")
        self.assertEqual(sorted(result.outputs.keys()), ["n1", "n2"])

    def test_output_binding_updates_namespace_and_node_outputs_deterministically(self) -> None:
        spec = {
            "run_id": "run-bind-map",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "hello", "post_pipes": ["upper"], "bind": "greeting"},
                {"id": "n2", "kind": "memory", "operation": "read", "variable_refs": ["greeting"], "bind": "mem"},
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["n1"], "HELLO")
        self.assertEqual(list(result.node_results.keys()), ["n1", "n2"])

        semantic = [event.get("metadata", {}).get("trace_event") for event in result.trace_events]
        self.assertIn("scena_variable_bound", semantic)


if __name__ == "__main__":
    unittest.main()
