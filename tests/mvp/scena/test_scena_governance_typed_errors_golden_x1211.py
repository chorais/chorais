from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.errors import ProviderInvocationRuntimeError
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.scena.registry import ScenaConfig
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
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x1211"},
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
    def __init__(self, run_id: str, *, blocked: bool = False) -> None:
        self._init_snapshot_state(run_id)
        self._blocked = blocked
        self._scena_registry = _FakeScenaRegistry(run_id)

    def get_scena(self, run_id: str) -> ScenaConfig:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return ScenaConfig(run_id=run_id, assembly_id="assembly.x1211", parameters_hash="sha256:x1211")

    def get_registry(self, category: str) -> Any:
        if category == "scenas":
            return self._scena_registry
        raise KeyError(category)

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[Any, Any]:
        del kwargs
        if self._blocked:
            raise RuntimeError("envelope blocked")
        return ({"allowed": True}, {"trace": []})


class _FailingProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise ProviderInvocationRuntimeError("provider exploded")


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestScenaGovernanceTypedErrorsGoldenX1211(unittest.TestCase):
    def test_envelope_blocked_diagnostic_emits_typed_fields(self) -> None:
        hub = _FakeHub("run-x1211-blocked", blocked=True)
        executor = ScenaExecutor(hub, persona_executor=_StubPersonaExecutor(), cluster_executor=_StubClusterExecutor())

        result = executor.execute_run_id("run-x1211-blocked", initial_context={})

        self.assertEqual(result.status, "blocked")
        blocked = next(item for item in result.diagnostics if item.get("code") == "governance_blocked")
        self.assertEqual(blocked.get("error_code"), "runtime.governance.blocked")
        self.assertEqual(blocked.get("error_type"), "GovernanceBlockedError")
        self.assertEqual(blocked.get("details", {}).get("phase"), "envelope")

    def test_provider_failure_emits_typed_failure_code_and_type(self) -> None:
        hub = _FakeHub("run-x1211-provider")
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_FailingProviderEngine(),
        )

        result = executor.execute_run_id(
            "run-x1211-provider",
            {
                "steps": [
                    {
                        "id": "n1",
                        "kind": "provider",
                        "prompt": "hello",
                        "bind": "out",
                    }
                ]
            },
        )

        self.assertEqual(result.status, "failed")
        node_result = result.node_results["n1"]
        self.assertEqual(node_result.provenance["outcome"]["error_code"], "runtime.provider.failed")
        self.assertEqual(node_result.provenance["outcome"]["error_type"], "TypedProviderError")
        node_diag = next(item for item in result.diagnostics if item.get("code") == "node_execution_failed")
        self.assertEqual(node_diag.get("error_code"), "runtime.provider.failed")
        self.assertEqual(node_diag.get("error_type"), "TypedProviderError")


if __name__ == "__main__":
    unittest.main()
