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
    def __init__(self, run_id: str = "run-x115-int") -> None:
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
        if name == "first":
            return lambda value, context=None: value[0] if isinstance(value, list) and value else None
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
                "retry_attempts": 1,
                "retry_metadata": {"max_attempts": 2},
                "fallback_chain": ["provider.beta"],
                "fallbacks_used": ["provider.beta"],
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
                "diagnostics": [{"code": "memory_read_policy_applied", "message": "Read policy applied"}],
                "provenance": {"memory_read_policy": {"limit": 1}},
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type(
            "MemoryWrite",
            (),
            {
                "backend_name": "default",
                "payload": {"ok": True},
                "diagnostics": [{"code": "memory_write_policy_applied", "message": "Write policy applied"}],
                "provenance": {"memory_write_policy": {"merge_strategy": "merge"}},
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


class TestScenaOutputBindingIntegrationGoldenX115(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_binding_occurs_after_provider_and_pipe_transforms(self) -> None:
        spec = {
            "run_id": "run-x115-int",
            "steps": [
                {
                    "id": "p1",
                    "kind": "provider",
                    "prompt": "hello",
                    "post_pipes": ["upper"],
                    "output_name": "provider_final",
                },
                {
                    "id": "p2",
                    "kind": "provider",
                    "variable_refs": ["provider_final"],
                },
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["p1"], "HELLO")
        self.assertEqual(result.outputs["p2"], "HELLO")

    def test_binding_occurs_after_memory_and_post_memory_pipes(self) -> None:
        spec = {
            "run_id": "run-x115-int",
            "steps": [
                {
                    "id": "m1",
                    "kind": "memory",
                    "operation": "read",
                    "input": "seed",
                    "post_memory_pipes": ["first"],
                    "output_name": "memory_final",
                },
                {
                    "id": "p1",
                    "kind": "provider",
                    "variable_refs": ["memory_final"],
                },
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["m1"], {"text": "seed"})
        self.assertEqual(result.outputs["p1"], "{'text': 'seed'}")

    def test_binding_attaches_policy_context_diagnostics_without_policy_mutation(self) -> None:
        spec = {
            "run_id": "run-x115-int",
            "steps": [
                {
                    "id": "p1",
                    "kind": "provider",
                    "prompt": "hello",
                    "retry_policy": {"max_attempts": 2, "backoff_strategy": "linear", "retry_on": []},
                    "output_name": "out",
                },
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        codes = [item.get("code") for item in result.node_results["p1"].diagnostics]
        self.assertIn("provider_policy_applied", codes)
        self.assertIn("output_binding_policy_context", codes)


if __name__ == "__main__":
    unittest.main()
