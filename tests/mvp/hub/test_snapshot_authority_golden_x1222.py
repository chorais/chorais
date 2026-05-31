from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import ScenaExecutor
from chorais.scena.registry import ScenaConfig


@dataclass
class _Entry:
    metadata_extensions: dict[str, Any]


class _AuthorityHub:
    def __init__(self, run_id: str) -> None:
        self._run_id = run_id
        self._counter = 0
        self._snapshots: dict[str, dict[str, Any]] = {}
        self.providers = {"provider.alpha": object()}
        self._entry = _Entry(
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x1222"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }
        )

    def _build(self, kind: str) -> dict[str, Any]:
        self._counter += 1
        snapshot = {
            "snapshot_id": f"snapshot:{kind}:{self._counter:08d}",
            "snapshot_kind": kind,
            "timestamp": "2026-05-30T00:00:00+00:00",
            "run_id": self._run_id,
            "payload": {"source": "runtime_hub_authority", "kind": kind},
        }
        self._snapshots[snapshot["snapshot_id"]] = dict(snapshot)
        return dict(snapshot)

    def get_runtime_snapshot(self) -> dict[str, Any]:
        return self._build("runtime")

    def get_provider_snapshot(self) -> dict[str, Any]:
        return self._build("provider")

    def get_memory_snapshot(self) -> dict[str, Any]:
        return self._build("memory")

    def get_persona_snapshot(self) -> dict[str, Any]:
        return self._build("persona")

    def get_cluster_snapshot(self) -> dict[str, Any]:
        return self._build("cluster")

    def get_scena_snapshot(self, run_id: str) -> dict[str, Any]:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._build("scena")

    def get_snapshot(self, snapshot_id: str) -> dict[str, Any]:
        return dict(self._snapshots[snapshot_id])

    def get_scena(self, run_id: str) -> ScenaConfig:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return ScenaConfig(run_id=run_id, assembly_id="assembly.x1222", parameters_hash="sha256:x1222")

    def get_registry(self, category: str) -> Any:
        if category != "scenas":
            raise KeyError(category)
        return self

    def get_entry(self, run_id: str) -> _Entry:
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


class _ProviderEngine:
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
                },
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


class TestSnapshotAuthorityGoldenX1222(unittest.TestCase):
    def test_scena_execution_uses_only_hub_authoritative_snapshots(self) -> None:
        run_id = "run-x1222-golden"
        hub = _AuthorityHub(run_id)
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_ProviderEngine(),
        )

        result = executor.execute_spec(
            {
                "run_id": run_id,
                "steps": [
                    {"id": "n1", "kind": "provider", "prompt": "hello", "output_name": "out"}
                ],
            },
            initial_context={"variables": {}},
        )

        self.assertEqual(result.status, "success")
        start_id = result.provenance_summary["scena_start_snapshot_id"]
        end_id = result.provenance_summary["scena_end_snapshot_id"]
        self.assertEqual(hub.get_snapshot(start_id)["snapshot_id"], start_id)
        self.assertEqual(hub.get_snapshot(end_id)["snapshot_id"], end_id)

        node_prov = result.node_results["n1"].provenance
        pre_id = node_prov["pre_node_snapshot_id"]
        post_id = node_prov["post_node_snapshot_id"]
        self.assertEqual(hub.get_snapshot(pre_id)["snapshot_id"], pre_id)
        self.assertEqual(hub.get_snapshot(post_id)["snapshot_id"], post_id)

        for snapshot_id in [start_id, end_id, pre_id, post_id]:
            snap = hub.get_snapshot(snapshot_id)
            self.assertEqual(snap["payload"].get("source"), "runtime_hub_authority")

        serialized = str(result.provenance_chain).lower()
        self.assertNotIn("executor_fallback", serialized)
        self.assertNotIn("runtime_hub_fallback", serialized)


if __name__ == "__main__":
    unittest.main()
