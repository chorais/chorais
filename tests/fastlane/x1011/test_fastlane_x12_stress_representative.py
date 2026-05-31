from __future__ import annotations

import time
import unittest

from chorais.runtime.scena_executor import ScenaExecutor
from tests.mvp.scena._helpers_large import (
    DeterministicMemoryEngine,
    DeterministicProviderEngine,
    DeterministicStressHub,
    StubClusterExecutor,
    StubPersonaExecutor,
)


class TestFastlaneX12StressRepresentative(unittest.TestCase):
    def test_fastlane_representative_mixed_nodes_and_forced_failure_under_2s(self) -> None:
        run_id = "run-fastlane-x12-stress"
        hub = DeterministicStressHub(run_id)
        executor = ScenaExecutor(
            hub,
            persona_executor=StubPersonaExecutor(),
            cluster_executor=StubClusterExecutor(),
            provider_engine=DeterministicProviderEngine(retry_exhausted_nodes={"n5"}),
            memory_engine=DeterministicMemoryEngine(),
        )

        spec = {
            "run_id": run_id,
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "a", "output_name": "o1"},
                {"id": "n2", "kind": "memory", "depends_on": ["n1"], "operation": "write", "output_name": "o2"},
                {"id": "n3", "kind": "provider", "depends_on": ["n2"], "prompt": "b", "output_name": "o3"},
                {"id": "n4", "kind": "tool", "depends_on": ["n3"], "prompt": "c", "output_name": "o4"},
                {"id": "n5", "kind": "provider", "depends_on": ["n4"], "prompt": "d", "output_name": "o5"},
                {"id": "n6", "kind": "memory", "depends_on": ["n5"], "operation": "read", "output_name": "o6"},
                {"id": "n7", "kind": "provider", "depends_on": ["n6"], "prompt": "e", "output_name": "o7"},
                {"id": "n8", "kind": "tool", "depends_on": ["n7"], "prompt": "f", "output_name": "o8"},
                {"id": "n9", "kind": "provider", "depends_on": ["n8"], "prompt": "g", "output_name": "o9"},
                {"id": "n10", "kind": "memory", "depends_on": ["n9"], "operation": "write", "output_name": "o10"},
            ],
        }

        started = time.perf_counter()
        result = executor.execute_spec(spec, initial_context={"variables": {}})
        elapsed = time.perf_counter() - started

        self.assertEqual(result.status, "failed")
        self.assertLess(elapsed, 2.0)

        node_diag = next(item for item in result.diagnostics if item.get("code") == "node_execution_failed")
        self.assertEqual(node_diag.get("error_code"), "runtime.provider.failed")
        self.assertEqual(node_diag.get("error_type"), "TypedProviderError")


if __name__ == "__main__":
    unittest.main()
