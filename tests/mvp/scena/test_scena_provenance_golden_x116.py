from __future__ import annotations

import unittest
from dataclasses import dataclass
from datetime import datetime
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
    def __init__(self, run_id: str = "run-x116-golden") -> None:
        self._init_snapshot_state(run_id)
        self._registry = _FakeScenaRegistry(run_id)
        self.providers = {"provider.alpha": object(), "provider.fallback": object()}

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
        if name == "adapter.decorate":
            def _decorate(value: Any, context: Any = None, prefix: str = "", suffix: str = "") -> str:
                del context
                return f"{prefix}{value}{suffix}"

            return _decorate
        raise KeyError(name)


class _StubProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, resolved_target
        provider = str(node_descriptor.get("provider") or "provider.alpha")
        model = str(node_descriptor.get("model") or "model.alpha")
        output = f"provider:{prompt_payload}"
        return type(
            "ProviderResult",
            (),
            {
                "output_text": output,
                "provider_name": provider,
                "model_name": model,
                "retry_attempts": 2,
                "fallbacks_used": ["provider.fallback"],
                "fallback_chain": ["provider.fallback"],
                "retry_metadata": {"max_attempts": 3},
                "provider_provenance": {
                    "provider_name": provider,
                    "model_name": model,
                    "retry_attempts": 2,
                    "fallbacks_used": ["provider.fallback"],
                    "retry_metadata": {"max_attempts": 3},
                },
                "diagnostics": [],
            },
        )()


class _StubMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context
        backend = str(node_descriptor.get("memory_backend") or "default")
        payload = [{"text": f"mem:{query_payload}"}, {"text": "extra"}]
        return type(
            "MemoryRead",
            (),
            {
                "operation": "read",
                "backend_name": backend,
                "payload": payload,
                "memory_provenance": {
                    "memory_backend_id": backend,
                    "operation": "read",
                    "read_count": 2,
                    "write_count": 0,
                    "policy": {},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context
        backend = str(node_descriptor.get("memory_backend") or "default")
        return type(
            "MemoryWrite",
            (),
            {
                "operation": "write",
                "backend_name": backend,
                "payload": {"stored": str(value_payload)},
                "memory_provenance": {
                    "memory_backend_id": backend,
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
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestScenaProvenanceGoldenX116(unittest.TestCase):
    def test_node_level_provenance_is_present_and_consistent_for_all_node_kinds(self) -> None:
        executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        spec = {
            "run_id": "run-x116-golden",
            "steps": [
                {"id": "persona1", "kind": "persona", "persona": "Analyst", "prompt": "seed", "output_name": "persona_out"},
                {"id": "cluster1", "kind": "cluster", "cluster": "Router", "depends_on": ["persona1"], "output_name": "cluster_out"},
                {
                    "id": "provider1",
                    "kind": "provider",
                    "depends_on": ["cluster1"],
                    "provider": "provider.alpha",
                    "model": "model.alpha",
                    "pre_pipes": ["string.upper"],
                    "post_pipes": [{"name": "adapter.decorate", "args": {"prefix": "<", "suffix": ">"}}],
                    "output_name": "provider_out",
                },
                {
                    "id": "memory_write1",
                    "kind": "memory",
                    "operation": "write",
                    "depends_on": ["provider1"],
                    "memory_backend": "default",
                    "output_name": "write_out",
                },
                {
                    "id": "memory_read1",
                    "kind": "memory",
                    "operation": "read",
                    "depends_on": ["memory_write1"],
                    "memory_backend": "default",
                    "post_memory_pipes": ["list.length"],
                    "output_name": "read_out",
                },
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.provenance_summary["status"], "success")
        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "success")
        self.assertEqual(result.provenance_chain["run_id"], "run-x116-golden")
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 5)
        self.assertEqual(result.provenance_summary["counts"]["executed"], 5)
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])

        for node_id in ["persona1", "cluster1", "provider1", "memory_write1", "memory_read1"]:
            self.assertIn(node_id, result.node_results)
            provenance = result.node_results[node_id].provenance
            self.assertEqual(provenance["run_id"], "run-x116-golden")
            self.assertEqual(provenance["node_id"], node_id)
            self.assertIn("timing", provenance)
            self.assertIn(node_id, result.provenance_chain["node_provenance"])
            self.assertIn(node_id, result.provenance_chain["node_diagnostics"])
            started = datetime.fromisoformat(provenance["timing"]["started_at"])
            finished = datetime.fromisoformat(provenance["timing"]["finished_at"])
            self.assertLessEqual(started, finished)
            self.assertEqual(provenance["outcome"]["status"], "success")
            self.assertTrue(provenance["pre_node_snapshot_id"])
            self.assertTrue(provenance["post_node_snapshot_id"])

        provider_prov = result.node_results["provider1"].provenance
        self.assertEqual(provider_prov["provider"]["provider_name"], "provider.alpha")
        self.assertEqual(provider_prov["provider"]["model_name"], "model.alpha")
        self.assertEqual(provider_prov["provider"]["retry_attempts"], 2)
        self.assertEqual(provider_prov["provider"]["fallbacks_used"], ["provider.fallback"])
        self.assertTrue(provider_prov["pipes"]["pipe_chain"])
        self.assertTrue(provider_prov["pipes"]["step_outcomes"])

        memory_write_prov = result.node_results["memory_write1"].provenance
        self.assertEqual(memory_write_prov["memory"]["memory_backend_id"], "default")
        self.assertEqual(memory_write_prov["memory"]["write_count"], 1)

        memory_read_prov = result.node_results["memory_read1"].provenance
        self.assertEqual(memory_read_prov["memory"]["memory_backend_id"], "default")
        self.assertEqual(memory_read_prov["memory"]["read_count"], 2)
        self.assertEqual(memory_read_prov["binding"]["output_names"], ["read_out"])
        self.assertEqual(memory_read_prov["binding"]["final_value_type"], "int")


if __name__ == "__main__":
    unittest.main()
