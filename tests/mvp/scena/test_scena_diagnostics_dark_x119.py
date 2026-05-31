from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.scena_executor import ScenaExecutor, ScenaRuntimeDiagnosticsError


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
    def __init__(self, run_id: str = "run-x119-dark", *, blocked: bool = False) -> None:
        self._run_id = run_id
        self._blocked = blocked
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
        if self._blocked:
            raise RuntimeError("governance blocked")
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str) -> Any:
        raise KeyError(name)


class _FailingProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise RuntimeError("provider exploded")


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class _BrokenProvenanceExecutor(ScenaExecutor):
    def _build_provenance_chain(self, state: dict[str, Any]) -> dict[str, Any]:
        del state
        return {"run_id": "broken"}


class _NonSerializableDiagnosticsExecutor(ScenaExecutor):
    def _build_node_diagnostics(
        self,
        *,
        node_id: str,
        node_provenance: dict[str, Any],
        snapshot_index: dict[str, Any],
        p95_duration: int,
    ) -> dict[str, Any]:
        payload = super()._build_node_diagnostics(
            node_id=node_id,
            node_provenance=node_provenance,
            snapshot_index=snapshot_index,
            p95_duration=p95_duration,
        )
        payload["live"] = lambda: None
        return payload


class TestScenaDiagnosticsDarkX119(unittest.TestCase):
    def test_malformed_provenance_chain_raises_typed_diagnostics_error(self) -> None:
        executor = _BrokenProvenanceExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_FailingProviderEngine(),
        )
        with self.assertRaises(ScenaRuntimeDiagnosticsError):
            executor.execute_spec(
                {
                    "run_id": "run-x119-dark",
                    "steps": [{"id": "n1", "kind": "provider", "prompt": "boom"}],
                },
                initial_context={"variables": {}},
            )

    def test_non_serializable_diagnostics_payload_is_rejected(self) -> None:
        executor = _NonSerializableDiagnosticsExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_FailingProviderEngine(),
        )
        with self.assertRaises(ScenaRuntimeDiagnosticsError):
            executor.execute_spec(
                {
                    "run_id": "run-x119-dark",
                    "steps": [{"id": "n1", "kind": "provider", "prompt": "boom"}],
                },
                initial_context={"variables": {}},
            )

    def test_diagnostics_do_not_override_governance_blocked_result(self) -> None:
        executor = ScenaExecutor(
            _FakeHub(blocked=True),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_FailingProviderEngine(),
        )
        result = executor.execute_run_id("run-x119-dark", initial_context={})

        self.assertEqual(result.status, "blocked")
        self.assertTrue(any(item.get("code") == "governance_blocked" for item in result.diagnostics))
        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "blocked")
        self.assertIn("diagnostics", result.provenance_chain)


if __name__ == "__main__":
    unittest.main()
