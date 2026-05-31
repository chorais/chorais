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
    build_large_success_spec,
)


class TestScenaLargeGraphGoldenX1233(unittest.TestCase):
    def test_large_deterministic_mixed_graph_executes_with_full_provenance_and_snapshots(self) -> None:
        run_id = "run-x1233-large-golden"
        node_count = 60
        spec = build_large_success_spec(run_id=run_id, node_count=node_count)
        hub = DeterministicStressHub(run_id)
        executor = ScenaExecutor(
            hub,
            persona_executor=StubPersonaExecutor(),
            cluster_executor=StubClusterExecutor(),
            provider_engine=DeterministicProviderEngine(),
            memory_engine=DeterministicMemoryEngine(),
        )

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.provenance_summary["counts"]["executed"], node_count)
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], node_count)
        self.assertEqual(result.provenance_chain["diagnostics"]["failed_nodes"], 0)

        # Deterministic topo ordering for linear chain.
        self.assertEqual(list(result.node_results.keys()), [f"n{i:03d}" for i in range(node_count)])

        start_id = result.provenance_summary["scena_start_snapshot_id"]
        end_id = result.provenance_summary["scena_end_snapshot_id"]
        self.assertTrue(start_id)
        self.assertTrue(end_id)
        self.assertEqual(hub.get_snapshot(start_id)["snapshot_id"], start_id)
        self.assertEqual(hub.get_snapshot(end_id)["snapshot_id"], end_id)

        # Spot-check snapshots and provenance per node.
        for nid in ["n000", "n010", "n020", "n030", "n040", "n050", "n059"]:
            prov = result.node_results[nid].provenance
            pre_id = prov["pre_node_snapshot_id"]
            post_id = prov["post_node_snapshot_id"]
            self.assertEqual(hub.get_snapshot(pre_id)["snapshot_id"], pre_id)
            self.assertEqual(hub.get_snapshot(post_id)["snapshot_id"], post_id)
            self.assertEqual(hub.get_snapshot(pre_id)["payload"]["source"], "runtime_hub_authority")
            self.assertEqual(hub.get_snapshot(post_id)["payload"]["source"], "runtime_hub_authority")

        serialized_chain = json.dumps(result.provenance_chain, sort_keys=True)
        self.assertNotIn("executor_fallback", serialized_chain)
        self.assertNotIn("runtime_hub_fallback", serialized_chain)


if __name__ == "__main__":
    unittest.main()
