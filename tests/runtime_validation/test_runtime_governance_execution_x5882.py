from __future__ import annotations

import json
from pathlib import Path
import unittest

from tests.fixtures.governance import retroactive_x58_alignment_payload
from tests.runtime.fixtures_x58 import canonical_runtime_governance_fixtures as fx
from tests.runtime_validation.fixtures.runtime_governance_x5882_helpers import (
    build_execution_driven_matrix,
    deterministic_retry_backoff_sequence,
)


class TestRuntimeGovernanceExecutionDrivenX5882(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.golden = (
            Path(__file__).resolve().parents[1]
            / "runtime"
            / "golden_x58"
            / "engine"
            / "execution_driven_matrix_v2_x5882.json"
        )

    def test_execution_driven_matrix_matches_golden(self) -> None:
        expected = json.loads(self.golden.read_text(encoding="utf-8"))
        self.assertEqual(build_execution_driven_matrix(), expected)

    def test_identity_cases_required(self) -> None:
        matrix = build_execution_driven_matrix()["identity"]
        required = {
            "identity_same_owner_and_execution",
            "identity_distinct_owner_and_execution",
            "identity_subassembly_distinct_execution",
            "ownership_transfer_valid",
            "ownership_transfer_invalid",
        }
        self.assertTrue(required.issubset(set(matrix.keys())))
        self.assertTrue(matrix["identity_same_owner_and_execution"]["allowed"])
        self.assertTrue(matrix["identity_distinct_owner_and_execution"]["allowed"])
        self.assertFalse(matrix["ownership_transfer_invalid"]["allowed"])

    def test_restart_cases_required(self) -> None:
        matrix = build_execution_driven_matrix()["restartability"]
        required = {
            "restart_resume_success",
            "restart_owner_permissions_lowered_fatal",
            "restart_execution_identity_lowered_fatal",
            "restart_workspace_governance_tightened_fatal",
            "restart_provider_ceilings_changed_fatal",
            "restart_new_owner_valid",
            "restart_new_owner_invalid",
        }
        self.assertTrue(required.issubset(set(matrix.keys())))
        self.assertTrue(matrix["restart_resume_success"]["allowed"])
        self.assertFalse(matrix["restart_owner_permissions_lowered_fatal"]["allowed"])
        self.assertFalse(matrix["restart_new_owner_invalid"]["allowed"])

    def test_operational_vs_governance_failure_classification(self) -> None:
        matrix = build_execution_driven_matrix()
        governance_rows = matrix["governance_failures"]
        self.assertGreater(len(governance_rows), 0)
        required_hard_stop = {
            "runtime_ceilings.recursion_depth_exceeded",
            "runtime_provider_capabilities.provider_not_allowed",
            "RESTART_AUTHORIZATION_LEVEL_CHANGED",
        }
        for row in governance_rows.values():
            if row["source_code"] in required_hard_stop:
                self.assertEqual(row["kind"], "RuntimeFailure")
                self.assertTrue(row["fatal"])
            else:
                self.assertNotEqual(row["kind"], "OperationalError")
                self.assertNotEqual(row["kind"], "RuntimeStasisEvent")

        operational_rows = matrix["operational_failures"]
        self.assertGreater(len(operational_rows), 0)
        kinds = {row["kind"] for row in operational_rows.values()}
        self.assertIn("OperationalError", kinds)
        self.assertIn("RuntimeStasisEvent", kinds)

    def test_retry_backoff_and_stasis_determinism(self) -> None:
        self.assertEqual(deterministic_retry_backoff_sequence(3), [2, 4, 8, 16])
        stasis_rows = build_execution_driven_matrix()["stasis"]
        self.assertEqual(stasis_rows["stasis_retry_window"]["kind"], "RuntimeStasisEvent")
        self.assertEqual(stasis_rows["stasis_backoff_window"]["kind"], "RuntimeStasisEvent")

    def test_provider_and_ceiling_cases_include_valid_and_violation(self) -> None:
        matrix = build_execution_driven_matrix()
        provider_rows = matrix["provider_capabilities"]
        self.assertTrue(provider_rows["provider_allowed"]["allowed"])
        self.assertFalse(provider_rows["provider_forbidden"]["allowed"])

        ceiling_rows = matrix["runtime_ceilings"]
        self.assertTrue(ceiling_rows["recursion_valid"]["allowed"])
        self.assertFalse(ceiling_rows["recursion_violation"]["allowed"])

    def test_runtime_admissibility_cases_exercised(self) -> None:
        rows = build_execution_driven_matrix()["runtime_admissibility"]
        self.assertTrue(rows["admissibility_baseline_success"]["allowed"])
        self.assertFalse(rows["admissibility_provider_ceiling_violation"]["allowed"])
        self.assertFalse(rows["admissibility_runtime_ceiling_violation"]["allowed"])

    def test_audit_trace_cases_exercised(self) -> None:
        rows = build_execution_driven_matrix()["audit_trace"]
        required = {
            "scena_start",
            "scena_stasis",
            "scena_restart",
            "scena_lowering",
            "scena_failure",
            "scena_success",
        }
        self.assertTrue(required.issubset(set(rows.keys())))
        self.assertIn("execution_started", rows["scena_start"]["event_types"])
        self.assertIn("runtime_stasis_event", rows["scena_stasis"]["event_types"])
        self.assertIn("restart_triggered", rows["scena_restart"]["event_types"])
        self.assertIn("scena_lowering_detected", rows["scena_lowering"]["event_types"])

    def test_retroactive_x57_updates_locked(self) -> None:
        payload = retroactive_x58_alignment_payload()
        self.assertEqual(payload["effective_ir_contract"], "X.5.7.3")
        self.assertEqual(payload["posture_validation_contract"], "X.5.7.3")
        self.assertEqual(payload["failure_semantics_contract"], "X.5.7.7a")

        retro = fx.retroactive_x57_updates()
        self.assertTrue(retro["x57_requirements_alignment"]["diagnostics_include_stage"])
        self.assertTrue(retro["x57_requirements_alignment"]["source_provenance_populated"])


if __name__ == "__main__":
    unittest.main()
