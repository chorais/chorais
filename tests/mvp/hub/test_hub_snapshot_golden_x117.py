from __future__ import annotations

import json
import unittest
from dataclasses import dataclass
from typing import Any

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaConfig, ScenaRegistry


@dataclass
class _SnapshotEntry:
    metadata_extensions: dict[str, Any]


class _ExecutorSnapshotHub:
    def __init__(self, run_id: str) -> None:
        self._run_id = run_id
        self._counter = 0
        self.providers = {"provider.alpha": object()}
        self._entry = _SnapshotEntry(
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x117"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }
        )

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

    def get_scena(self, run_id: str) -> ScenaConfig:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return ScenaConfig(run_id=run_id, assembly_id="assembly.x117", parameters_hash="sha256:x117", version="1.0.0")

    def get_registry(self, category: str) -> Any:
        if category != "scenas":
            raise KeyError(category)
        return self

    def get_entry(self, run_id: str) -> _SnapshotEntry:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._entry

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target: Any) -> None:
        del run_id, target

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str) -> Any:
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
                "payload": [],
                "memory_provenance": {
                    "memory_backend_id": "default",
                    "read_count": 0,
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


class TestHubSnapshotGoldenX117(unittest.TestCase):
    def _build_runtime_hub(self) -> RuntimeRegistryHub:
        providers = ProviderRegistry()
        memory = MemoryRegistry()
        safety = SafetyRegistry()
        scenas = ScenaRegistry()

        providers.register("provider.alpha", object(), metadata_extensions={}, identity_version="1.0")
        memory.register("default", object(), metadata_extensions={}, identity_version="1.0")
        safety.register("safety.default", object(), metadata_extensions={}, identity_version="1.0")
        scenas.register(
            "run-x117",
            ScenaConfig(run_id="run-x117", assembly_id="assembly.x117", parameters_hash="sha256:x117", version="1.0.0"),
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x117"},
                "provenance_contract": {"source_type": "runtime", "source_id": "scena:run-x117"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            },
            identity_version="1.0.0",
        )
        return RuntimeRegistryHub(
            providers=providers,
            memory=memory,
            safety=safety,
            scenas=scenas,
        )

    def test_snapshot_api_returns_typed_stable_json_serializable_structures(self) -> None:
        hub = self._build_runtime_hub()

        runtime_snap = hub.get_runtime_snapshot()
        provider_snap = hub.get_provider_snapshot()
        memory_snap = hub.get_memory_snapshot()
        persona_snap = hub.get_persona_snapshot()
        cluster_snap = hub.get_cluster_snapshot()
        scena_snap = hub.get_scena_snapshot("run-x117")

        for snap in [runtime_snap, provider_snap, memory_snap, persona_snap, cluster_snap, scena_snap]:
            self.assertIsInstance(snap, dict)
            self.assertTrue(snap["snapshot_id"])
            self.assertTrue(snap["snapshot_kind"])
            self.assertIn("timestamp", snap)
            self.assertIn("payload", snap)
            json.dumps(snap, sort_keys=True)

        self.assertEqual(runtime_snap["snapshot_kind"], "runtime")
        self.assertIn("providers", runtime_snap["payload"]["categories"])
        self.assertEqual(provider_snap["snapshot_kind"], "provider")
        self.assertEqual(memory_snap["snapshot_kind"], "memory")
        self.assertEqual(persona_snap["snapshot_kind"], "persona")
        self.assertEqual(cluster_snap["snapshot_kind"], "cluster")
        self.assertEqual(scena_snap["snapshot_kind"], "scena")
        self.assertEqual(scena_snap["run_id"], "run-x117")
        self.assertEqual(scena_snap["payload"]["scena"]["run_id"], "run-x117")

    def test_scena_executor_captures_snapshots_for_boundaries_provenance_and_trace(self) -> None:
        run_id = "run-x117-exec"
        hub = _ExecutorSnapshotHub(run_id)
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
                {"id": "n1", "kind": "provider", "prompt": "hello", "output_name": "out"},
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])

        node_prov = result.node_results["n1"].provenance
        self.assertTrue(node_prov["pre_node_snapshot_id"])
        self.assertTrue(node_prov["post_node_snapshot_id"])

        runtime_start = next(event for event in result.trace_events if event["event_kind"] == "runtime_start")
        runtime_end = next(event for event in reversed(result.trace_events) if event["event_kind"] == "runtime_end")
        stage_start = next(event for event in result.trace_events if event["event_kind"] == "stage_execution_start")
        stage_end = next(event for event in reversed(result.trace_events) if event["event_kind"] == "stage_execution_end")

        self.assertTrue(runtime_start["metadata"].get("scena_start_snapshot_id"))
        self.assertTrue(runtime_end["metadata"].get("scena_end_snapshot_id"))
        self.assertTrue(stage_start["metadata"].get("pre_node_snapshot_id"))
        self.assertTrue(stage_end["metadata"].get("post_node_snapshot_id"))


if __name__ == "__main__":
    unittest.main()
