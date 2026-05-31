from __future__ import annotations

import unittest
from typing import Any

from chorais.runtime.errors import GovernanceBlockedError, ProviderInvocationRuntimeError
from tests.fastlane.x1011._helpers import build_executor, build_registered_hub


class _ProviderFailureEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise ProviderInvocationRuntimeError("provider failed")


class _GovernanceProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise GovernanceBlockedError("typed governance blocked")


class TestFastlaneX12TypedErrors(unittest.TestCase):
    def test_envelope_blocked_surfaces_canonical_typed_error_fields(self) -> None:
        blocked_hub = build_registered_hub("run-fastlane-x12-blocked", blocked=True)
        blocked_executor, _ = build_executor(blocked_hub)

        result = blocked_executor.execute_run_id(
            "run-fastlane-x12-blocked",
            {"steps": [{"id": "n1", "kind": "provider", "prompt": "no", "output_name": "out"}]},
        )

        self.assertEqual(result.status, "blocked")
        diag = next(item for item in result.diagnostics if item.get("code") == "governance_blocked")
        self.assertEqual(diag.get("error_code"), "runtime.governance.blocked")
        self.assertEqual(diag.get("error_type"), "GovernanceBlockedError")

    def test_node_failures_surface_typed_error_codes_without_substring_classification(self) -> None:
        fail_hub = build_registered_hub("run-fastlane-x12-fail")
        fail_executor, _ = build_executor(fail_hub, provider=_ProviderFailureEngine())
        fail_result = fail_executor.execute_run_id(
            "run-fastlane-x12-fail",
            {"steps": [{"id": "n1", "kind": "provider", "prompt": "boom", "output_name": "out"}]},
        )

        self.assertEqual(fail_result.status, "failed")
        node_diag = next(item for item in fail_result.diagnostics if item.get("code") == "node_execution_failed")
        self.assertEqual(node_diag.get("error_code"), "runtime.provider.failed")
        self.assertEqual(node_diag.get("error_type"), "TypedProviderError")

        gov_hub = build_registered_hub("run-fastlane-x12-governance")
        gov_executor, _ = build_executor(gov_hub, provider=_GovernanceProviderEngine())
        gov_result = gov_executor.execute_run_id(
            "run-fastlane-x12-governance",
            {"steps": [{"id": "n1", "kind": "provider", "prompt": "boom", "output_name": "out"}]},
        )

        self.assertEqual(gov_result.status, "failed")
        self.assertEqual(gov_result.node_results["n1"].status, "blocked")
        self.assertEqual(gov_result.node_results["n1"].provenance["outcome"]["error_code"], "runtime.governance.blocked")


if __name__ == "__main__":
    unittest.main()
