from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.errors import GovernanceBlockedError, ProviderInvocationRuntimeError, TypedScenaNormalizationError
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
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x1211-dark"},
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
    def __init__(self, run_id: str) -> None:
        self._init_snapshot_state(run_id)
        self._scena_registry = _FakeScenaRegistry(run_id)

    def get_scena(self, run_id: str) -> ScenaConfig:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return ScenaConfig(run_id=run_id, assembly_id="assembly.x1211.dark", parameters_hash="sha256:x1211-dark")

    def get_registry(self, category: str) -> Any:
        if category == "scenas":
            return self._scena_registry
        raise KeyError(category)

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[Any, Any]:
        del kwargs
        return ({"allowed": True}, {"trace": []})


class _KeywordOnlyGovernanceMessageProvider:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise ProviderInvocationRuntimeError("governance blocked by text only")


class _TypedGovernanceProvider:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise GovernanceBlockedError("typed governance blocked")


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestScenaGovernanceTypedErrorsDarkX1211(unittest.TestCase):
    def test_substring_governance_message_no_longer_marks_node_blocked(self) -> None:
        hub = _FakeHub("run-x1211-substring")
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_KeywordOnlyGovernanceMessageProvider(),
        )

        result = executor.execute_run_id(
            "run-x1211-substring",
            {
                "steps": [
                    {
                        "id": "n1",
                        "kind": "provider",
                        "prompt": "x",
                        "bind": "out",
                    }
                ]
            },
        )

        self.assertEqual(result.status, "failed")
        self.assertEqual(result.node_results["n1"].status, "failed")
        self.assertEqual(result.node_results["n1"].provenance["outcome"]["error_code"], "runtime.provider.failed")

    def test_typed_governance_error_marks_node_blocked_with_canonical_code(self) -> None:
        hub = _FakeHub("run-x1211-typed-governance")
        executor = ScenaExecutor(
            hub,
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_TypedGovernanceProvider(),
        )

        result = executor.execute_run_id(
            "run-x1211-typed-governance",
            {
                "steps": [
                    {
                        "id": "n1",
                        "kind": "provider",
                        "prompt": "x",
                        "bind": "out",
                    }
                ]
            },
        )

        self.assertEqual(result.status, "failed")
        self.assertEqual(result.node_results["n1"].status, "blocked")
        self.assertEqual(result.node_results["n1"].provenance["outcome"]["error_code"], "runtime.governance.blocked")

    def test_normalization_failures_are_raised_as_typed_scena_normalization_error(self) -> None:
        hub = _FakeHub("run-x1211-normalize")
        executor = ScenaExecutor(hub, persona_executor=_StubPersonaExecutor(), cluster_executor=_StubClusterExecutor())

        with self.assertRaises(TypedScenaNormalizationError):
            executor.execute_run_id(
                "run-x1211-normalize",
                {
                    "steps": [
                        {
                            "id": "n1",
                            "kind": "unknown-kind",
                            "prompt": "x",
                        }
                    ]
                },
            )


if __name__ == "__main__":
    unittest.main()
