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
    def __init__(self, run_id: str = "run-x112-bind-dark") -> None:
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
        return type("ProviderResult", (), {"output_text": str(prompt_payload), "provider_name": "p", "model_name": "m", "diagnostics": []})()


class _StubMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, node_descriptor, query_payload
        return type("MemoryRead", (), {"backend_name": "default", "payload": [], "diagnostics": []})()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type("MemoryWrite", (), {"backend_name": "default", "payload": {}, "diagnostics": []})()


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class TestScenaVariableBindingDarkX112(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_invalid_variable_reference_fails_execution(self) -> None:
        spec = {
            "run_id": "run-bad-var",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "variable_refs": ["missing_var"],
                    "bind": "result",
                }
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertTrue(any("unknown variable" in item.get("message", "") for item in result.diagnostics))

    def test_variable_overwrite_attempt_fails_execution(self) -> None:
        spec = {
            "run_id": "run-overwrite",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "one", "bind": "shared"},
                {"id": "n2", "kind": "provider", "prompt": "two", "bind": "shared"},
            ],
        }

        result = self.executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertTrue(any("silent overwrite" in item.get("message", "") for item in result.diagnostics))

    def test_invalid_upstream_reference_fails_execution(self) -> None:
        spec = {
            "run_id": "run-upstream-missing",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "ok", "depends_on": ["n9"], "bind": "x"},
            ],
        }

        with self.assertRaises(Exception):
            self.executor._normalize_scena(spec, initial_input={})


if __name__ == "__main__":
    unittest.main()
