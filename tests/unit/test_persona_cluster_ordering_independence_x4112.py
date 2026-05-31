"""X.4.11.2 ordering-independence stress tests for persona/cluster failures."""

from __future__ import annotations

import random
import unittest

from tests.full_pipeline.assertions import assert_replay_snapshot_equal, extract_replay_snapshot
from tests.unit.test_canonical_persona_cluster_failure_x4112 import _run_case


class TestPersonaClusterOrderingIndependenceX4112(unittest.TestCase):
    def test_ordering_independence_across_shuffled_runs(self) -> None:
        randomizer = random.Random(4112)
        scenarios = [
            ("persona_failure", {"fail_persona": True}),
            ("cluster_failure", {"fail_cluster": True}),
        ]

        baseline: dict[str, dict] = {}
        for key, kwargs in scenarios:
            snapshot = extract_replay_snapshot(_run_case(**kwargs), key)
            assert_replay_snapshot_equal(snapshot, key)
            baseline[key] = snapshot

        for _ in range(10):
            ordered = list(scenarios)
            randomizer.shuffle(ordered)
            for key, kwargs in ordered:
                snapshot = extract_replay_snapshot(_run_case(**kwargs), key)
                assert_replay_snapshot_equal(snapshot, key)
                self.assertEqual(snapshot, baseline[key])


if __name__ == "__main__":
    unittest.main()
