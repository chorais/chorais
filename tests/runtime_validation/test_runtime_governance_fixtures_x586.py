import json
import unittest

from tests.runtime.fixtures_x58 import canonical_runtime_governance_fixtures as fx


class TestRuntimeGovernanceFixturesX586(unittest.TestCase):
    def test_bundle_is_deterministic(self) -> None:
        first = fx.bundle_json()
        second = fx.bundle_json()
        self.assertEqual(first, second)
        self.assertEqual(fx.bundle_sha256(), fx.bundle_sha256())

    def test_bundle_is_json_serializable(self) -> None:
        payload = fx.build_fixture_bundle()
        encoded = json.dumps(payload, sort_keys=True)
        decoded = json.loads(encoded)
        self.assertIn("meta", decoded)

    def test_required_fixture_categories_present(self) -> None:
        payload = fx.build_fixture_bundle()
        required = {
            "identity_fixtures",
            "restartability_fixtures",
            "stasis_fixtures",
            "operational_failure_fixtures",
            "governance_failure_fixtures",
            "provider_capability_fixtures",
            "recursion_concurrency_ceiling_fixtures",
            "runtime_admissibility_fixtures",
            "runtime_audit_fixtures",
            "retroactive_x57_updates",
        }
        self.assertTrue(required.issubset(set(payload.keys())))

    def test_required_restart_cases_present(self) -> None:
        ids = {row["id"] for row in fx.restartability_fixtures()}
        self.assertTrue(
            {
                "restart_resume_success",
                "restart_owner_permissions_lowered_fatal",
                "restart_execution_identity_lowered_fatal",
                "restart_workspace_governance_tightened_fatal",
                "restart_provider_ceilings_changed_fatal",
                "restart_new_owner_valid",
                "restart_new_owner_invalid",
            }.issubset(ids)
        )

    def test_required_identity_cases_present(self) -> None:
        ids = {row["id"] for row in fx.identity_fixtures()}
        self.assertTrue(
            {
                "identity_same_owner_and_execution",
                "identity_distinct_owner_and_execution",
                "identity_subassembly_distinct_execution",
                "ownership_transfer_valid",
                "ownership_transfer_invalid",
            }.issubset(ids)
        )


if __name__ == "__main__":
    unittest.main()
