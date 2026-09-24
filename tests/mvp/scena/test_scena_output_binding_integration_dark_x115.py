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
    def __init__(self, run_id: str = "run-x115-int-dark") -> None:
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
        if prompt_payload == "none":
            output = None
        elif prompt_payload == "set":
            output = {"a", "b"}
        else:
            output = str(prompt_payload)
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
        return type("MemoryRead", (), {"backend_name": "default", "payload": [], "diagnostics": [], "provenance": {}})()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type("MemoryWrite", (), {"backend_name": "default", "payload": {}, "diagnostics": [], "provenance": {}})()


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class TestScenaOutputBindingIntegrationDarkX115(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_binding_error_is_non_governance_failure(self) -> None:
        spec = {
            "run_id": "run-x115-int-dark",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "one", "output_name": "dup"},
                {"id": "n2", "kind": "provider", "prompt": "two", "output_name": "dup"},
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertFalse(any(item.get("code") == "governance_blocked" for item in result.diagnostics))

    def test_null_output_when_not_allowed_is_non_governance_failure(self) -> None:
        spec = {
            "run_id": "run-x115-int-dark",
            "steps": [{"id": "n1", "kind": "provider", "prompt": "none"}],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertFalse(any(item.get("code") == "governance_blocked" for item in result.diagnostics))

    def test_non_serializable_output_is_non_governance_failure(self) -> None:
        spec = {
            "run_id": "run-x115-int-dark",
            "steps": [{"id": "n1", "kind": "provider", "prompt": "set"}],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertFalse(any(item.get("code") == "governance_blocked" for item in result.diagnostics))


if __name__ == "__main__":
    unittest.main()
