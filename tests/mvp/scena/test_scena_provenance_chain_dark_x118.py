from __future__ import annotations

import json
import unittest
from dataclasses import dataclass
from typing import Any

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.scena_executor import ScenaExecutor, ScenaRuntimeProvenanceError
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry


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


class _FakeHub:
    def __init__(self, run_id: str = "run-x118-dark") -> None:
        self._run_id = run_id
        self._registry = _FakeScenaRegistry(run_id)
        self.providers = {"provider.alpha": object()}

    def get_runtime_snapshot(self) -> dict[str, Any]:
        return {
            "snapshot_id": "snap:runtime:0001",
            "snapshot_kind": "runtime",
            "timestamp": "2026-05-30T00:00:00+00:00",
            "run_id": self._run_id,
            "payload": {},
        }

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
        raise KeyError(name)

    def record_scena_provenance_chain(self, run_id: str, chain: dict[str, Any]) -> None:
        del run_id
        json.dumps(chain, sort_keys=True)


class _FailingProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise RuntimeError("provider exploded")


class _StubMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, node_descriptor, query_payload
        return type("MemoryRead", (), {"backend_name": "default", "payload": [], "memory_provenance": {}, "provenance": {}, "diagnostics": []})()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type("MemoryWrite", (), {"backend_name": "default", "payload": {}, "memory_provenance": {}, "provenance": {}, "diagnostics": []})()


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class _BrokenChainExecutor(ScenaExecutor):
    def _build_provenance_chain(self, state: dict[str, Any]) -> dict[str, Any]:
        chain = super()._build_provenance_chain(state)
        chain["live"] = lambda: None
        return chain


class TestScenaProvenanceChainDarkX118(unittest.TestCase):
    def test_unknown_run_id_raises_typed_provenance_not_found(self) -> None:
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            scenas=ScenaRegistry(),
        )
        with self.assertRaises(RuntimeRegistryHub.ScenaProvenanceNotFoundError):
            hub.get_scena_provenance_chain("missing-run")

    def test_malformed_chain_publish_raises_typed_provenance_error(self) -> None:
        executor = _BrokenChainExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_FailingProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        with self.assertRaises(ScenaRuntimeProvenanceError):
            executor.execute_spec(
                {
                    "run_id": "run-x118-dark",
                    "steps": [{"id": "n1", "kind": "provider", "prompt": "boom"}],
                },
                initial_context={"variables": {}},
            )


if __name__ == "__main__":
    unittest.main()
