from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import NormalizedGraph, ScenaExecutor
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


class _PipeTrim:
    def __call__(self, value: Any, *, context: Any = None) -> Any:
        del context
        return str(value).strip()


class _PipeUpper:
    def __call__(self, value: Any, *, context: Any = None) -> Any:
        del context
        return str(value).upper()


class _FakeHub(SnapshotAuthorityHubMixin):
    def __init__(self, run_id: str = "run-x112") -> None:
        self._init_snapshot_state(run_id)
        self._run_id = run_id
        self._scena_registry = _FakeScenaRegistry(run_id)
        self.providers = {}
        self._pipes = {"trim": _PipeTrim(), "upper": _PipeUpper()}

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
        return self._pipes[name]


class _StubProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, resolved_target
        return type(
            "ProviderResult",
            (),
            {
                "output_text": str(prompt_payload),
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


class TestScenaGraphNormalizationGoldenX112(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_normalization_is_deterministic_for_multi_node_scena(self) -> None:
        spec = {
            "run_id": "run-x112-a",
            "steps": [
                {"id": "n2", "kind": "memory", "operation": "read", "depends_on": ["n1"]},
                {"id": "n1", "kind": "provider", "prompt": "hello", "post_pipes": ["upper"]},
                {"id": "n3", "kind": "memory", "operation": "write", "depends_on": ["n2"]},
            ],
        }

        first = self.executor._normalize_scena(spec, initial_input={})
        second = self.executor._normalize_scena(spec, initial_input={})

        self.assertIsInstance(first, NormalizedGraph)
        self.assertEqual(first.order, second.order)
        self.assertEqual(first.edges, second.edges)
        self.assertEqual([n["id"] for n in first.nodes], ["n1", "n2", "n3"])

    def test_pipe_chain_is_resolved_during_normalization(self) -> None:
        spec = {
            "run_id": "run-x112-b",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": " hello ",
                    "pre_pipes": ["trim"],
                    "post_pipes": ["upper"],
                }
            ],
        }

        normalized = self.executor._normalize_scena(spec, initial_input={})
        node = normalized.nodes[0]

        self.assertEqual(node["kind"], "provider")
        self.assertEqual([pipe["name"] for pipe in node["resolved_pipes"]["pre_provider"]], ["trim"])
        self.assertEqual([pipe["name"] for pipe in node["resolved_pipes"]["post_provider"]], ["upper"])
        self.assertTrue(callable(node["resolved_pipes"]["pre_provider"][0]["adapter"]))

    def test_execution_emits_normalization_and_variable_binding_semantic_events(self) -> None:
        spec = {
            "run_id": "run-x112-c",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": " hello ",
                    "pre_pipes": ["trim"],
                    "post_pipes": ["upper"],
                    "bind": "msg",
                }
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {"seed": "x"}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["n1"], "HELLO")
        semantic = [event.get("metadata", {}).get("trace_event") for event in result.trace_events]
        self.assertIn("scena_graph_normalized", semantic)
        self.assertIn("scena_variable_bound", semantic)


if __name__ == "__main__":
    unittest.main()
