from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import (
    ScenaExecutor,
    ScenaExecutionContractError,
    ScenaGraphCycleError,
    ScenaGraphNormalizationError,
    ScenaNodeKindError,
    ScenaPipeResolutionError,
)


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


class _FakeHub:
    def __init__(self, run_id: str = "run-x112-dark") -> None:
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
        raise KeyError(name)


class _StubProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        return type("ProviderResult", (), {"output_text": "ok", "provider_name": "p", "model_name": "m", "diagnostics": []})()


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


class TestScenaGraphNormalizationDarkX112(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_invalid_node_type_is_rejected_with_typed_node_kind_error(self) -> None:
        spec = {"run_id": "run-invalid-type", "steps": [{"id": "n1", "kind": "unknown-type"}]}
        with self.assertRaises(ScenaNodeKindError):
            self.executor._normalize_scena(spec, initial_input={})

    def test_missing_node_id_is_rejected_with_execution_contract_error(self) -> None:
        spec = {
            "run_id": "run-missing-node-id",
            "steps": [{"kind": "provider", "prompt": "ok"}],
        }
        with self.assertRaises(ScenaExecutionContractError):
            self.executor._normalize_scena(spec, initial_input={})

    def test_missing_upstream_dependency_is_rejected(self) -> None:
        spec = {
            "run_id": "run-invalid-edge",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "ok"},
                {"id": "n2", "kind": "memory", "operation": "read", "depends_on": ["missing"]},
            ],
        }
        with self.assertRaises(ScenaGraphNormalizationError):
            self.executor._normalize_scena(spec, initial_input={})

    def test_cycle_graph_is_rejected(self) -> None:
        spec = {
            "run_id": "run-cycle",
            "steps": [
                {"id": "n1", "kind": "provider", "depends_on": ["n2"], "prompt": "a"},
                {"id": "n2", "kind": "provider", "depends_on": ["n1"], "prompt": "b"},
            ],
        }
        with self.assertRaises(ScenaGraphCycleError):
            self.executor._normalize_scena(spec, initial_input={})

    def test_invalid_pipe_chain_is_rejected_with_pipe_resolution_error(self) -> None:
        spec = {
            "run_id": "run-bad-pipe",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "ok",
                    "pre_pipes": [{"name": "missing-pipe", "args": {}}],
                }
            ],
        }
        with self.assertRaises(ScenaPipeResolutionError):
            self.executor._normalize_scena(spec, initial_input={})


if __name__ == "__main__":
    unittest.main()
