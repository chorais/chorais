from __future__ import annotations

import unittest

from tests.fastlane.x1011._helpers import build_executor, build_registered_hub


class TestFastlaneX10Viability(unittest.TestCase):
    def test_allowed_scena_is_viable_and_envelope_metadata_is_present(self) -> None:
        run_id = "run-fastlane-x10-allow"
        hub = build_registered_hub(run_id)
        executor, provider = build_executor(hub)
        result = executor.execute_run_id(
            run_id,
            {"persona_id": "persona.a", "cluster_id": "cluster.a", "assembly_id": "asm.fastlane", "steps": [{"id": "n1", "kind": "provider", "prompt": "ok"}]},
        )
        call = hub.envelope_calls[-1]
        snapshot = hub.get_scena_snapshot(run_id)
        self.assertEqual(result.status, "success")
        self.assertEqual(provider.calls, 1)
        self.assertEqual(call["run_id"], run_id)
        self.assertEqual(call["scenario_payload"]["scena_payload"]["run_id"], run_id)
        self.assertEqual(snapshot["payload"]["scena"]["assembly_id"], "asm.fastlane")
        self.assertEqual(snapshot["payload"]["scena"]["parameters_hash"], "sha256:fastlane")
        self.assertEqual(result.node_results["n1"].provenance["resolved_target"]["persona_id"], "")
        self.assertEqual(result.node_results["n1"].provenance["resolved_target"]["cluster_id"], "")

    def test_blocked_scena_is_blocked_with_minimal_provenance_and_no_execution(self) -> None:
        run_id = "run-fastlane-x10-blocked"
        hub = build_registered_hub(run_id, blocked=True)
        executor, provider = build_executor(hub)
        result = executor.execute_run_id(run_id, {"steps": [{"id": "n1", "kind": "provider", "prompt": "no"}]})
        self.assertEqual(result.status, "blocked")
        self.assertEqual(provider.calls, 0)
        self.assertEqual(result.provenance_chain["node_provenance"], {})
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 0)
        self.assertTrue(any(item.get("code") == "governance_blocked" for item in result.diagnostics))


if __name__ == "__main__":
    unittest.main()
