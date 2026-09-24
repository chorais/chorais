from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import ScenaExecutor, ScenaRuntimeProvenanceError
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
    def __init__(self, run_id: str = "run-x116-dark", *, blocked: bool = False) -> None:
        self._init_snapshot_state(run_id)
        self._registry = _FakeScenaRegistry(run_id)
        self._blocked = blocked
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
        if self._blocked:
            raise RuntimeError("governance blocked")
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str) -> Any:
        raise KeyError(name)


class _FailingProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise RuntimeError("provider exploded")


class _OkProviderEngine:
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
        return type("MemoryRead", (), {"backend_name": "default", "payload": [], "memory_provenance": {"memory_backend_id": "default", "read_count": 0, "write_count": 0, "policy": {}}, "provenance": {}, "diagnostics": []})()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        return type("MemoryWrite", (), {"backend_name": "default", "payload": {}, "memory_provenance": {"memory_backend_id": "default", "read_count": 0, "write_count": 1, "policy": {}}, "provenance": {}, "diagnostics": []})()


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class _BrokenProvenanceExecutor(ScenaExecutor):
    @staticmethod
    def _new_provenance_summary(run_id: str, started_at: str) -> dict[str, Any]:
        del run_id, started_at
        return {"nodes": []}


class TestScenaProvenanceDarkX116(unittest.TestCase):
    def test_failed_node_still_has_failed_provenance_record(self) -> None:
        executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_FailingProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        spec = {
            "run_id": "run-x116-dark",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "boom"},
                {"id": "n2", "kind": "provider", "prompt": "skip", "depends_on": ["n1"]},
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "failed")
        self.assertEqual(result.provenance_chain["diagnostics"]["failed_nodes"], 1)
        self.assertIn("n1", result.node_results)
        self.assertNotIn("n2", result.node_results)
        failed_prov = result.node_results["n1"].provenance
        self.assertEqual(failed_prov["outcome"]["status"], "failed")
        # Executor wraps raw provider failures as TypedProviderError
        # (scena_executor.py provider-kind branch) — equivalent-or-stronger
        # than the pre-typed "RuntimeError" expectation.
        self.assertEqual(failed_prov["outcome"]["error_type"], "TypedProviderError")
        self.assertEqual(failed_prov["outcome"]["error_code"], "runtime.provider.failed")
        self.assertTrue(failed_prov["pre_node_snapshot_id"])
        self.assertTrue(failed_prov["post_node_snapshot_id"])
        self.assertTrue(any(item.get("provenance_ref", {}).get("node_id") == "n1" for item in result.diagnostics))

    def test_governance_blocked_scena_has_minimal_provenance_summary_and_no_nodes(self) -> None:
        executor = ScenaExecutor(
            _FakeHub(blocked=True),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_OkProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        result = executor.execute_run_id("run-x116-dark", initial_context={})

        self.assertEqual(result.status, "blocked")
        self.assertEqual(result.node_results, {})
        self.assertEqual(result.provenance_summary["status"], "blocked")
        self.assertEqual(result.provenance_chain["node_provenance"], {})
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 0)
        self.assertEqual(result.provenance_summary["counts"]["executed"], 0)
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])

    def test_malformed_internal_provenance_state_raises_typed_runtime_error(self) -> None:
        executor = _BrokenProvenanceExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_OkProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

        spec = {
            "run_id": "run-x116-dark",
            "steps": [{"id": "n1", "kind": "provider", "prompt": "ok"}],
        }

        with self.assertRaises(ScenaRuntimeProvenanceError):
            executor.execute_spec(spec, initial_context={"variables": {}})


if __name__ == "__main__":
    unittest.main()
