from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import ScenaExecutor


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


class _DiagHub:
    def __init__(self, run_id: str = "run-x119-golden") -> None:
        self._run_id = run_id
        self._counter = 0
        self._registry = _FakeScenaRegistry(run_id)
        self.providers = {"provider.alpha": object()}

    def _snapshot(self, kind: str) -> dict[str, Any]:
        self._counter += 1
        return {
            "snapshot_id": f"snap:{kind}:{self._counter:04d}",
            "snapshot_kind": kind,
            "timestamp": "2026-05-30T00:00:00+00:00",
            "run_id": self._run_id,
            "payload": {"kind": kind},
        }

    def get_runtime_snapshot(self) -> dict[str, Any]:
        return self._snapshot("runtime")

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


class _StubProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        return type(
            "ProviderResult",
            (),
            {
                "output_text": "provider-ok",
                "provider_name": "provider.alpha",
                "model_name": "model.alpha",
                "retry_attempts": 2,
                "fallbacks_used": ["provider.fallback"],
                "fallback_chain": ["provider.fallback"],
                "retry_metadata": {"max_attempts": 3},
                "provider_provenance": {
                    "provider_name": "provider.alpha",
                    "model_name": "model.alpha",
                    "retry_attempts": 2,
                    "fallbacks_used": ["provider.fallback"],
                    "latency_ms": 120,
                    "retry_metadata": {"max_attempts": 3},
                },
                "diagnostics": [],
            },
        )()


class _StubMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, node_descriptor, query_payload
        return type(
            "MemoryRead",
            (),
            {
                "operation": "read",
                "backend_name": "default",
                "payload": [{"text": "memo"}],
                "memory_provenance": {
                    "memory_backend_id": "default",
                    "operation": "read",
                    "read_count": 1,
                    "write_count": 0,
                    "latency_ms": 35,
                    "policy": {},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type(
            "MemoryWrite",
            (),
            {
                "operation": "write",
                "backend_name": "default",
                "payload": {"ok": True},
                "memory_provenance": {
                    "memory_backend_id": "default",
                    "operation": "write",
                    "read_count": 0,
                    "write_count": 1,
                    "latency_ms": 20,
                    "policy": {},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class _DeterministicTimingExecutor(ScenaExecutor):
    def _build_provenance_chain(self, state: dict[str, Any]) -> dict[str, Any]:
        chain = super()._build_provenance_chain(state)
        node_prov = chain.get("node_provenance", {})
        if "provider-1" in node_prov:
            node_prov["provider-1"]["timing"]["duration_ms"] = 900
        if "memory-1" in node_prov:
            node_prov["memory-1"]["timing"]["duration_ms"] = 100
        return chain


class TestScenaDiagnosticsGoldenX119(unittest.TestCase):
    def test_diagnostics_are_derived_and_attached_across_result_and_chain(self) -> None:
        run_id = "run-x119-golden"
        executor = _DeterministicTimingExecutor(
            _DiagHub(run_id),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        result = executor.execute_spec(
            {
                "run_id": run_id,
                "steps": [
                    {
                        "id": "provider-1",
                        "kind": "provider",
                        "prompt": "hello",
                        "output_name": "provider_out",
                        "pre_pipes": ["string.upper", "string.lower"],
                        "post_pipes": ["string.strip", "string.concat"],
                    },
                    {
                        "id": "memory-1",
                        "kind": "memory",
                        "operation": "read",
                        "depends_on": ["provider-1"],
                        "memory_backend": "default",
                        "output_name": "memory_out",
                    },
                ],
            },
            initial_context={"variables": {}},
        )

        self.assertEqual(result.status, "success")
        self.assertIn("diagnostics", result.provenance_chain)
        self.assertIn("node_diagnostics", result.provenance_chain)

        provider_diag = result.provenance_chain["node_diagnostics"]["provider-1"]
        memory_diag = result.provenance_chain["node_diagnostics"]["memory-1"]
        scena_diag = result.provenance_chain["diagnostics"]

        self.assertTrue(provider_diag["timing"]["slow_node_flag"])
        self.assertEqual(provider_diag["provider"]["retry_attempts"], 2)
        self.assertEqual(provider_diag["provider"]["fallbacks_used"], ["provider.fallback"])
        self.assertEqual(provider_diag["provider"]["provider_latency_ms"], 120)
        self.assertGreaterEqual(provider_diag["pipes"]["pipe_chain_length"], 4)

        self.assertEqual(memory_diag["memory"]["read_count"], 1)
        self.assertEqual(memory_diag["memory"]["memory_latency_ms"], 35)

        self.assertEqual(scena_diag["total_nodes"], 2)
        self.assertEqual(scena_diag["executed_nodes"], 2)
        self.assertEqual(scena_diag["failed_nodes"], 0)
        self.assertEqual(scena_diag["blocked_nodes"], 0)
        self.assertEqual(scena_diag["slowest_node_id"], "provider-1")
        self.assertIn("provider-1", scena_diag["pipe_hotspots"])

        self.assertTrue(any(item.get("code") == "node_diagnostics" for item in result.node_results["provider-1"].diagnostics))
        self.assertTrue(any(item.get("code") == "scena_diagnostics" for item in result.diagnostics))


if __name__ == "__main__":
    unittest.main()
