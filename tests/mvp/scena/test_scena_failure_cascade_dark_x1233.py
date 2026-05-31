from __future__ import annotations

import json
import unittest

from chorais.runtime.scena_executor import ScenaExecutor
from tests.mvp.scena._helpers_large import (
    DeterministicMemoryEngine,
    DeterministicProviderEngine,
    DeterministicStressHub,
    StubClusterExecutor,
    StubPersonaExecutor,
    build_failure_cascade_spec,
)


class TestScenaFailureCascadeDarkX1233(unittest.TestCase):
    def test_mixed_failure_cascade_is_deterministic_with_typed_error_propagation(self) -> None:
        run_id = "run-x1233-cascade-dark"
        spec = build_failure_cascade_spec(run_id=run_id)
        hub = DeterministicStressHub(run_id)
        executor = ScenaExecutor(
            hub,
            persona_executor=StubPersonaExecutor(),
            cluster_executor=StubClusterExecutor(),
            provider_engine=DeterministicProviderEngine(
                failure_nodes={"n6", "n7"},
                retry_exhausted_nodes={"n3"},
            ),
            memory_engine=DeterministicMemoryEngine(write_failure_nodes={"n4"}),
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        # Runtime fails deterministically at first failed node in order (n3 retry exhaustion).
        self.assertEqual(result.status, "failed")
        self.assertEqual(list(result.node_results.keys()), ["n1", "n2", "n3"])

        n3 = result.node_results["n3"]
        self.assertEqual(n3.status, "failed")
        self.assertEqual(n3.provenance["outcome"]["error_code"], "runtime.provider.failed")
        self.assertEqual(n3.provenance["outcome"]["error_type"], "TypedProviderError")

        node_diag = next(item for item in result.diagnostics if item.get("code") == "node_execution_failed")
        self.assertEqual(node_diag.get("error_code"), "runtime.provider.failed")
        self.assertEqual(node_diag.get("error_type"), "TypedProviderError")
        self.assertTrue(node_diag.get("details", {}).get("retry_exhausted", False))

        # Downstream collapse: dependent nodes were not executed.
        self.assertNotIn("n4", result.node_results)
        self.assertNotIn("n5", result.node_results)
        self.assertNotIn("n6", result.node_results)
        self.assertNotIn("n7", result.node_results)

        # Partial execution snapshot chain is still authoritative and deterministic.
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])
        for nid in ["n1", "n2", "n3"]:
            prov = result.node_results[nid].provenance
            self.assertEqual(hub.get_snapshot(prov["pre_node_snapshot_id"])["payload"]["source"], "runtime_hub_authority")
            self.assertEqual(hub.get_snapshot(prov["post_node_snapshot_id"])["payload"]["source"], "runtime_hub_authority")

        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "failed")
        self.assertEqual(result.provenance_chain["diagnostics"]["failed_nodes"], 1)
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 3)

        json.dumps(result.provenance_chain, sort_keys=True)
        json.dumps(result.diagnostics, sort_keys=True)


if __name__ == "__main__":
    unittest.main()
