from __future__ import annotations

import json
import unittest
from dataclasses import dataclass
from typing import Any

from chorais.cli.exec_scena import format_scena_execution_payload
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


class _ChainHub:
    def __init__(self, run_id: str = "run-x118-golden", *, blocked: bool = False) -> None:
        self._run_id = run_id
        self._blocked = blocked
        self._counter = 0
        self._registry = _FakeScenaRegistry(run_id)
        self._chains: dict[str, dict[str, Any]] = {}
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

    def get_provider_snapshot(self) -> dict[str, Any]:
        return self._snapshot("provider")

    def get_memory_snapshot(self) -> dict[str, Any]:
        return self._snapshot("memory")

    def get_persona_snapshot(self) -> dict[str, Any]:
        return self._snapshot("persona")

    def get_cluster_snapshot(self) -> dict[str, Any]:
        return self._snapshot("cluster")

    def get_scena_snapshot(self, run_id: str) -> dict[str, Any]:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._snapshot("scena")

    def record_scena_provenance_chain(self, run_id: str, chain: dict[str, Any]) -> None:
        self._chains[run_id] = json.loads(json.dumps(chain, sort_keys=True))

    def get_scena_provenance_chain(self, run_id: str) -> dict[str, Any]:
        if run_id not in self._chains:
            raise KeyError(run_id)
        return json.loads(json.dumps(self._chains[run_id], sort_keys=True))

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
        if self._blocked:
            raise RuntimeError("governance blocked")
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str) -> Any:
        raise KeyError(name)


class _StubProviderEngine:
    def __init__(self, *, fail: bool = False) -> None:
        self._fail = fail

    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, resolved_target
        if self._fail:
            raise RuntimeError("provider fail")
        return type(
            "ProviderResult",
            (),
            {
                "output_text": str(prompt_payload),
                "provider_name": "provider.alpha",
                "model_name": "model.alpha",
                "retry_attempts": 0,
                "fallbacks_used": [],
                "fallback_chain": [],
                "retry_metadata": {},
                "provider_provenance": {
                    "provider_name": "provider.alpha",
                    "model_name": "model.alpha",
                    "retry_attempts": 0,
                    "fallbacks_used": [],
                    "retry_metadata": {},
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
                "backend_name": "default",
                "payload": [{"text": "memo"}],
                "memory_provenance": {
                    "memory_backend_id": "default",
                    "operation": "read",
                    "read_count": 1,
                    "write_count": 0,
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
                "backend_name": "default",
                "payload": {},
                "memory_provenance": {
                    "memory_backend_id": "default",
                    "operation": "write",
                    "read_count": 0,
                    "write_count": 1,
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


class TestScenaProvenanceChainGoldenX118(unittest.TestCase):
    def test_success_chain_includes_snapshots_nodes_and_hub_lookup(self) -> None:
        run_id = "run-x118-golden"
        hub = _ChainHub(run_id)
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        spec = {
            "run_id": run_id,
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "hello", "output_name": "out1"},
                {"id": "n2", "kind": "memory", "operation": "read", "depends_on": ["n1"], "output_name": "out2"},
            ],
        }
        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.provenance_chain["run_id"], run_id)
        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "success")
        self.assertIn("n1", result.provenance_chain["node_provenance"])
        self.assertIn("n2", result.provenance_chain["node_provenance"])
        self.assertIn("diagnostics", result.provenance_chain)
        self.assertIn("node_diagnostics", result.provenance_chain)
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 2)

        scena_start = result.provenance_summary["scena_start_snapshot_id"]
        scena_end = result.provenance_summary["scena_end_snapshot_id"]
        self.assertIn(scena_start, result.provenance_chain["snapshot_index"])
        self.assertIn(scena_end, result.provenance_chain["snapshot_index"])

        loaded = hub.get_scena_provenance_chain(run_id)
        self.assertEqual(loaded, result.provenance_chain)
        json.dumps(result.provenance_chain, sort_keys=True)

        direct_payload = format_scena_execution_payload(result)
        self.assertIn("provenance_chain", direct_payload)
        self.assertIn("diagnostics", direct_payload)
        self.assertIn("snapshot_ids", direct_payload)

    def test_failed_and_blocked_runs_still_emit_chain(self) -> None:
        failed_hub = _ChainHub("run-x118-failed")
        failed_executor = ScenaExecutor(
            failed_hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(fail=True),
            memory_engine=_StubMemoryEngine(),
        )
        failed_result = failed_executor.execute_spec(
            {
                "run_id": "run-x118-failed",
                "steps": [{"id": "n1", "kind": "provider", "prompt": "boom"}],
            },
            initial_context={"variables": {}},
        )
        self.assertEqual(failed_result.status, "failed")
        self.assertEqual(failed_result.provenance_chain["scena_provenance"]["status"], "failed")
        self.assertIn("n1", failed_result.provenance_chain["node_provenance"])
        self.assertEqual(failed_result.provenance_chain["diagnostics"]["failed_nodes"], 1)

        blocked_hub = _ChainHub("run-x118-blocked", blocked=True)
        blocked_executor = ScenaExecutor(
            blocked_hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )
        blocked_result = blocked_executor.execute_run_id("run-x118-blocked", initial_context={})
        self.assertEqual(blocked_result.status, "blocked")
        self.assertEqual(blocked_result.provenance_chain["scena_provenance"]["status"], "blocked")
        self.assertEqual(blocked_result.provenance_chain["node_provenance"], {})
        self.assertEqual(blocked_result.provenance_chain["diagnostics"]["executed_nodes"], 0)


if __name__ == "__main__":
    unittest.main()
