"""X.4.11.2 identity state isolation guard for persona/cluster failures."""

from __future__ import annotations

import unittest

from tests.full_pipeline.assertions import extract_replay_snapshot
from tests.unit.test_canonical_persona_cluster_failure_x4112 import _run_case


class TestIdentityStateIsolationX4112(unittest.TestCase):
    def test_identity_state_isolated_across_run_order(self) -> None:
        persona_first = _run_case(fail_persona=True)
        cluster_second = _run_case(fail_cluster=True)

        cluster_first = _run_case(fail_cluster=True)
        persona_second = _run_case(fail_persona=True)

        self.assertEqual(
            extract_replay_snapshot(persona_first, "persona_failure"),
            extract_replay_snapshot(persona_second, "persona_failure"),
        )
        self.assertEqual(
            extract_replay_snapshot(cluster_second, "cluster_failure"),
            extract_replay_snapshot(cluster_first, "cluster_failure"),
        )

        self.assertEqual(persona_first.context.persona_id, "Persona@A")
        self.assertEqual(persona_second.context.persona_id, "Persona@A")
        self.assertEqual(cluster_first.context.cluster_id, "Cluster@A")
        self.assertEqual(cluster_second.context.cluster_id, "Cluster@A")


if __name__ == "__main__":
    unittest.main()
