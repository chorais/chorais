from __future__ import annotations

import json
import unittest

from tests.fastlane.x1011._helpers import build_executor, build_registered_hub


class TestFastlaneX11Execution(unittest.TestCase):
    def test_execution_has_provenance_snapshots_and_diagnostics(self) -> None:
        hub = build_registered_hub("run-fastlane-x11")
        executor, _ = build_executor(hub)
        spec = {
            "run_id": "run-fastlane-x11",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "hello", "pre_pipes": ["string.upper"], "output_name": "out"},
                {"id": "n2", "kind": "memory", "operation": "write", "depends_on": ["n1"], "input_ref": "out", "output_name": "mem"},
            ],
        }
        result = executor.execute_spec(spec, initial_context={"variables": {}})
        self.assertEqual(result.status, "success")
        self.assertTrue(hasattr(result, "provenance_chain"))
        self.assertIn("node_provenance", result.provenance_chain)
        self.assertIn("n1", result.provenance_chain["node_provenance"])
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])
        self.assertTrue(result.node_results["n1"].provenance["pre_node_snapshot_id"])
        self.assertTrue(result.node_results["n1"].provenance["post_node_snapshot_id"])
        self.assertTrue(any(item.get("code") == "scena_diagnostics" for item in result.diagnostics))
        json.dumps(result.provenance_chain, sort_keys=True)
        json.dumps(result.diagnostics, sort_keys=True)

    def test_memory_read_and_pipe_chain_is_serializable(self) -> None:
        hub = build_registered_hub("run-fastlane-x11-read")
        executor, _ = build_executor(hub)
        spec = {
            "run_id": "run-fastlane-x11-read",
            "steps": [
                {"id": "n1", "kind": "memory", "operation": "read", "query": "q", "post_memory_pipes": ["list.length"], "output_name": "count"}
            ],
        }
        result = executor.execute_spec(spec, initial_context={"variables": {}})
        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["n1"], 1)
        self.assertIn("n1", result.provenance_chain["node_diagnostics"])
        json.dumps(result.outputs, sort_keys=True)


if __name__ == "__main__":
    unittest.main()
