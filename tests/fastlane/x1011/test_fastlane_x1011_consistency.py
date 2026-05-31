from __future__ import annotations

import unittest

from tests.fastlane.x1011._helpers import build_executor, build_registered_hub


class TestFastlaneX1011Consistency(unittest.TestCase):
    def test_viability_matches_execution_for_allowed_and_blocked_runs(self) -> None:
        allowed_hub = build_registered_hub("run-fastlane-consistency-ok")
        allowed_executor, _ = build_executor(allowed_hub)
        allowed = allowed_executor.execute_run_id(
            "run-fastlane-consistency-ok",
            {"steps": [{"id": "n1", "kind": "provider", "prompt": "ok", "output_name": "out"}]},
        )
        blocked_hub = build_registered_hub("run-fastlane-consistency-blocked", blocked=True)
        blocked_executor, _ = build_executor(blocked_hub)
        blocked = blocked_executor.execute_run_id(
            "run-fastlane-consistency-blocked",
            {"steps": [{"id": "n1", "kind": "provider", "prompt": "no", "output_name": "out"}]},
        )
        self.assertEqual(allowed.status, "success")
        self.assertTrue(allowed.provenance_chain["node_provenance"])
        self.assertTrue(any(item.get("code") == "scena_diagnostics" for item in allowed.diagnostics))
        self.assertTrue(allowed.provenance_summary["scena_start_snapshot_id"])
        self.assertEqual(blocked.status, "blocked")
        self.assertEqual(blocked.provenance_chain["node_provenance"], {})
        self.assertEqual(blocked.provenance_chain["diagnostics"]["executed_nodes"], 0)
        self.assertTrue(any(item.get("code") == "governance_blocked" for item in blocked.diagnostics))


if __name__ == "__main__":
    unittest.main()
