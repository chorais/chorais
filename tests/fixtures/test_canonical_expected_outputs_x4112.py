"""X.4.10.12 validation tests for the canonical expected outputs library.

Tests verify that canonical_expected_outputs.py:
  1. Provides expected outputs that all follow the schema contract
  2. Is deterministic (singletons, no randomness)
  3. Contains metadata that matches the canonical metadata schemas (X.4.10.4)
  4. Contains error shapes that match canonical error fixtures (X.4.10.5)
  5. Contains persona/cluster states that match canonical transition maps (X.4.10.6)
  6. Exposes a complete registry with all required scenario keys
"""

import unittest
from typing import Any

from tests.fixtures.canonical_errors import (
    ALL_ERROR_SHAPES,
    CLUSTER_ERROR_SHAPE,
    GOVERNOR_ERROR_SHAPE,
    MEMORY_ERROR_SHAPE,
    PERSONA_ERROR_SHAPE,
    PROVIDER_ERROR_SHAPE,
    SAFETY_ERROR_SHAPE,
)
from tests.fixtures.canonical_expected_outputs import (
    EXPECTED_CLUSTER_FAILURE,
    EXPECTED_CUSTOM_STAGES,
    EXPECTED_ERROR_STORM,
    EXPECTED_GOVERNOR_BLOCK,
    EXPECTED_HAPPY_PATH,
    EXPECTED_LONG_PIPELINE_20,
    EXPECTED_LONG_PIPELINE_50,
    EXPECTED_MEMORY_CONTINUE,
    EXPECTED_MEMORY_HALT,
    EXPECTED_METADATA_VOLUME,
    EXPECTED_MULTI_TURN,
    EXPECTED_OUTPUTS,
    EXPECTED_OUTPUTS_LIBRARY_VERSION,
    EXPECTED_PERSONA_FAILURE,
    EXPECTED_PERSONA_CLUSTER,
    EXPECTED_PROVIDER_CONTINUE,
    EXPECTED_PROVIDER_HALT,
    EXPECTED_REPLAY_SNAPSHOT,
    EXPECTED_SAFETY_BLOCK,
)
from tests.fixtures.canonical_mocks import (
    CLUSTER_FAILURE,
    CLUSTER_SUCCESS,
    FINALIZE_SUCCESS,
    GOVERNOR_FAILURE,
    GOVERNOR_SUCCESS,
    INGRESS_SUCCESS,
    MEMORY_FAILURE,
    MEMORY_SUCCESS,
    PERSONA_FAILURE,
    PERSONA_SUCCESS,
    PROVIDER_FAILURE,
    PROVIDER_SUCCESS,
    SAFETY_FAILURE,
    SAFETY_SUCCESS,
)
from tests.fixtures.canonical_multi_turn import (
    CLUSTER_EVOLUTION_10,
    MULTI_TURN_10,
    PERSONA_EVOLUTION_10,
    PROVIDER_OUTPUTS_10,
)
from tests.fixtures.canonical_transitions import (
    CLUSTER_A,
    CLUSTER_DEFAULT,
    PERSONA_A,
    PERSONA_DEFAULT,
)

_REGISTRY_KEYS = [
    "happy_path",
    "safety_block",
    "governor_block",
    "provider_halt",
    "provider_continue",
    "memory_halt",
    "memory_continue",
    "persona_failure",
    "cluster_failure",
    "persona_cluster",
    "custom_stages",
    "replay_snapshot",
    "long_pipeline_20",
    "long_pipeline_50",
    "multi_turn",
    "error_storm",
    "metadata_volume",
]

# Scenarios that are a single expected-output dict (not a list or nested dict)
_SCALAR_KEYS = [
    "happy_path", "safety_block", "governor_block",
    "provider_halt", "provider_continue",
    "memory_halt", "memory_continue",
    "persona_failure", "cluster_failure",
    "persona_cluster", "custom_stages", "replay_snapshot",
    "long_pipeline_20", "long_pipeline_50",
    "metadata_volume",
]


def _assert_expected_schema(tc: unittest.TestCase, eo: dict[str, Any], label: str) -> None:
    """Assert that *eo* satisfies the canonical expected-output schema."""
    tc.assertIn("decision", eo, msg=f"{label}: missing 'decision'")
    tc.assertIn("output", eo, msg=f"{label}: missing 'output'")
    tc.assertIn("metadata", eo, msg=f"{label}: missing 'metadata'")
    meta = eo["metadata"]
    tc.assertIn("persona", meta, msg=f"{label}: metadata missing 'persona'")
    tc.assertIn("cluster", meta, msg=f"{label}: metadata missing 'cluster'")
    tc.assertIn("stages", meta, msg=f"{label}: metadata missing 'stages'")
    tc.assertIsInstance(meta["stages"], dict,
                        msg=f"{label}: metadata.stages must be a dict")
    tc.assertIn(eo["decision"], ("success", "halt", "continue"),
                msg=f"{label}: invalid decision value {eo['decision']!r}")


class TestExpectedOutputsSchema(unittest.TestCase):
    """X.4.10.12 — All expected outputs follow the canonical schema."""

    def test_scalar_scenarios_follow_schema(self):
        for key in _SCALAR_KEYS:
            with self.subTest(key=key):
                _assert_expected_schema(self, EXPECTED_OUTPUTS[key], key)

    def test_multi_turn_follows_schema(self):
        mt = EXPECTED_OUTPUTS["multi_turn"]
        self.assertIsInstance(mt, list)
        self.assertEqual(len(mt), len(MULTI_TURN_10))
        for i, turn in enumerate(mt):
            with self.subTest(turn=i):
                _assert_expected_schema(self, turn, f"multi_turn[{i}]")

    def test_error_storm_follows_schema(self):
        es = EXPECTED_OUTPUTS["error_storm"]
        self.assertIsInstance(es, dict)
        for variant, eo in es.items():
            with self.subTest(variant=variant):
                _assert_expected_schema(self, eo, f"error_storm[{variant!r}]")
                self.assertEqual(eo["decision"], "halt",
                                 msg=f"error_storm[{variant!r}] must always halt")


class TestExpectedOutputsDeterminism(unittest.TestCase):
    """X.4.10.12 — Expected outputs are deterministic, singleton constants."""

    def test_library_version_is_constant(self):
        self.assertEqual(EXPECTED_OUTPUTS_LIBRARY_VERSION, "x4.10.12")

    def test_registry_entries_are_singletons(self):
        self.assertIs(EXPECTED_OUTPUTS["happy_path"],        EXPECTED_HAPPY_PATH)
        self.assertIs(EXPECTED_OUTPUTS["safety_block"],      EXPECTED_SAFETY_BLOCK)
        self.assertIs(EXPECTED_OUTPUTS["governor_block"],    EXPECTED_GOVERNOR_BLOCK)
        self.assertIs(EXPECTED_OUTPUTS["provider_halt"],     EXPECTED_PROVIDER_HALT)
        self.assertIs(EXPECTED_OUTPUTS["provider_continue"], EXPECTED_PROVIDER_CONTINUE)
        self.assertIs(EXPECTED_OUTPUTS["memory_halt"],       EXPECTED_MEMORY_HALT)
        self.assertIs(EXPECTED_OUTPUTS["memory_continue"],   EXPECTED_MEMORY_CONTINUE)
        self.assertIs(EXPECTED_OUTPUTS["persona_failure"],   EXPECTED_PERSONA_FAILURE)
        self.assertIs(EXPECTED_OUTPUTS["cluster_failure"],   EXPECTED_CLUSTER_FAILURE)
        self.assertIs(EXPECTED_OUTPUTS["persona_cluster"],   EXPECTED_PERSONA_CLUSTER)
        self.assertIs(EXPECTED_OUTPUTS["custom_stages"],     EXPECTED_CUSTOM_STAGES)
        self.assertIs(EXPECTED_OUTPUTS["replay_snapshot"],   EXPECTED_REPLAY_SNAPSHOT)
        self.assertIs(EXPECTED_OUTPUTS["long_pipeline_20"],  EXPECTED_LONG_PIPELINE_20)
        self.assertIs(EXPECTED_OUTPUTS["long_pipeline_50"],  EXPECTED_LONG_PIPELINE_50)
        self.assertIs(EXPECTED_OUTPUTS["multi_turn"],        EXPECTED_MULTI_TURN)
        self.assertIs(EXPECTED_OUTPUTS["error_storm"],       EXPECTED_ERROR_STORM)
        self.assertIs(EXPECTED_OUTPUTS["metadata_volume"],   EXPECTED_METADATA_VOLUME)

    def test_stage_fixtures_are_canonical_singletons(self):
        stages = EXPECTED_HAPPY_PATH["metadata"]["stages"]
        self.assertIs(stages["ingress"],  INGRESS_SUCCESS)
        self.assertIs(stages["safety"],   SAFETY_SUCCESS)
        self.assertIs(stages["governor"], GOVERNOR_SUCCESS)
        self.assertIs(stages["provider"], PROVIDER_SUCCESS)
        self.assertIs(stages["memory"],   MEMORY_SUCCESS)
        self.assertIs(stages["persona"],  PERSONA_SUCCESS)
        self.assertIs(stages["cluster"],  CLUSTER_SUCCESS)
        self.assertIs(stages["finalize"], FINALIZE_SUCCESS)


class TestExpectedOutputsMatchCanonicalMetadata(unittest.TestCase):
    """X.4.10.12 — Stage fixtures in expected outputs match X.4.10.3/X.4.10.4 singletons."""

    def test_happy_path_stage_count(self):
        self.assertEqual(len(EXPECTED_HAPPY_PATH["metadata"]["stages"]), 8)

    def test_safety_block_stages_are_canonical(self):
        stages = EXPECTED_SAFETY_BLOCK["metadata"]["stages"]
        self.assertIs(stages["ingress"], INGRESS_SUCCESS)
        self.assertIs(stages["safety"],  SAFETY_FAILURE)
        self.assertEqual(set(stages.keys()), {"ingress", "safety"})

    def test_governor_block_stages_are_canonical(self):
        stages = EXPECTED_GOVERNOR_BLOCK["metadata"]["stages"]
        self.assertIs(stages["ingress"],  INGRESS_SUCCESS)
        self.assertIs(stages["safety"],   SAFETY_SUCCESS)
        self.assertIs(stages["governor"], GOVERNOR_FAILURE)

    def test_provider_halt_stages_are_canonical(self):
        stages = EXPECTED_PROVIDER_HALT["metadata"]["stages"]
        self.assertIs(stages["provider"], PROVIDER_FAILURE)
        self.assertNotIn("memory",   stages)
        self.assertNotIn("finalize", stages)

    def test_memory_halt_stages_are_canonical(self):
        stages = EXPECTED_MEMORY_HALT["metadata"]["stages"]
        self.assertIs(stages["memory"], MEMORY_FAILURE)
        self.assertNotIn("persona",  stages)
        self.assertNotIn("finalize", stages)

    def test_persona_halt_stages_are_canonical(self):
        stages = EXPECTED_PERSONA_FAILURE["metadata"]["stages"]
        self.assertIs(stages["persona"], PERSONA_FAILURE)
        self.assertNotIn("cluster", stages)
        self.assertNotIn("finalize", stages)

    def test_cluster_halt_stages_are_canonical(self):
        stages = EXPECTED_CLUSTER_FAILURE["metadata"]["stages"]
        self.assertIs(stages["persona"], PERSONA_SUCCESS)
        self.assertIs(stages["cluster"], CLUSTER_FAILURE)
        self.assertNotIn("finalize", stages)

    def test_provider_continue_has_all_stages(self):
        stages = EXPECTED_PROVIDER_CONTINUE["metadata"]["stages"]
        self.assertEqual(len(stages), 8)
        self.assertIs(stages["provider"], PROVIDER_FAILURE)
        self.assertIs(stages["finalize"], FINALIZE_SUCCESS)

    def test_memory_continue_has_all_stages(self):
        stages = EXPECTED_MEMORY_CONTINUE["metadata"]["stages"]
        self.assertEqual(len(stages), 8)
        self.assertIs(stages["memory"],   MEMORY_FAILURE)
        self.assertIs(stages["finalize"], FINALIZE_SUCCESS)

    def test_error_storm_stages_use_canonical_failure_fixtures(self):
        failure_map = {
            "safety":   SAFETY_FAILURE,
            "governor": GOVERNOR_FAILURE,
            "provider": PROVIDER_FAILURE,
            "memory":   MEMORY_FAILURE,
            "persona":  PERSONA_FAILURE,
            "cluster":  CLUSTER_FAILURE,
        }
        for variant, eo in EXPECTED_ERROR_STORM.items():
            stages = eo["metadata"]["stages"]
            halt = list(stages.keys())[-1]  # halt stage is the last added
            with self.subTest(variant=variant):
                self.assertIs(stages[halt], failure_map[halt],
                              msg=f"{variant!r}: halting stage fixture mismatch")


class TestExpectedOutputsMatchErrorFixtures(unittest.TestCase):
    """X.4.10.12 — Error shapes in halt outputs match X.4.10.5 canonical shapes."""

    def test_safety_block_output_is_safety_error_shape(self):
        self.assertEqual(EXPECTED_SAFETY_BLOCK["output"], SAFETY_ERROR_SHAPE)

    def test_governor_block_output_is_governor_error_shape(self):
        self.assertEqual(EXPECTED_GOVERNOR_BLOCK["output"], GOVERNOR_ERROR_SHAPE)

    def test_provider_halt_output_is_provider_error_shape(self):
        self.assertEqual(EXPECTED_PROVIDER_HALT["output"], PROVIDER_ERROR_SHAPE)

    def test_memory_halt_output_is_memory_error_shape(self):
        self.assertEqual(EXPECTED_MEMORY_HALT["output"], MEMORY_ERROR_SHAPE)

    def test_persona_halt_output_is_persona_error_shape(self):
        self.assertEqual(EXPECTED_PERSONA_FAILURE["output"], PERSONA_ERROR_SHAPE)

    def test_cluster_halt_output_is_cluster_error_shape(self):
        self.assertEqual(EXPECTED_CLUSTER_FAILURE["output"], CLUSTER_ERROR_SHAPE)

    def test_error_storm_outputs_match_all_error_shapes(self):
        halt_stage_for_variant = {
            "safety_first":   "safety",
            "governor_first": "governor",
            "provider_first": "provider",
            "memory_first":   "memory",
            "persona_first":  "persona",
            "cluster_first":  "cluster",
        }
        for variant, eo in EXPECTED_ERROR_STORM.items():
            with self.subTest(variant=variant):
                expected_shape = ALL_ERROR_SHAPES[halt_stage_for_variant[variant]]
                self.assertEqual(eo["output"], expected_shape,
                                 msg=f"{variant!r}: output must equal ALL_ERROR_SHAPES[...]")

    def test_continue_and_success_outputs_are_final_output_string(self):
        final_str = FINALIZE_SUCCESS["output"]
        for key in ("happy_path", "provider_continue", "memory_continue",
                    "persona_cluster", "custom_stages", "replay_snapshot",
                    "long_pipeline_20", "long_pipeline_50", "metadata_volume"):
            with self.subTest(key=key):
                self.assertEqual(EXPECTED_OUTPUTS[key]["output"], final_str)


class TestExpectedOutputsMatchTransitionMaps(unittest.TestCase):
    """X.4.10.12 — Persona/cluster states in expected outputs match X.4.10.6 maps."""

    def test_success_scenarios_end_with_persona_a_cluster_a(self):
        for key in ("happy_path", "persona_cluster", "custom_stages",
                    "replay_snapshot", "long_pipeline_20", "long_pipeline_50",
                    "metadata_volume", "provider_continue", "memory_continue"):
            with self.subTest(key=key):
                meta = EXPECTED_OUTPUTS[key]["metadata"]
                self.assertEqual(meta["persona"], PERSONA_A,
                                 msg=f"{key!r}: wrong persona")
                self.assertEqual(meta["cluster"], CLUSTER_A,
                                 msg=f"{key!r}: wrong cluster")

    def test_halt_scenarios_use_persona_default_cluster_default(self):
        for key in (
            "safety_block",
            "governor_block",
            "provider_halt",
            "memory_halt",
            "persona_failure",
        ):
            with self.subTest(key=key):
                meta = EXPECTED_OUTPUTS[key]["metadata"]
                self.assertEqual(meta["persona"], PERSONA_DEFAULT,
                                 msg=f"{key!r}: halt must retain default persona")
                self.assertEqual(meta["cluster"], CLUSTER_DEFAULT,
                                 msg=f"{key!r}: halt must retain default cluster")

    def test_cluster_failure_keeps_persona_transition_but_not_cluster_transition(self):
        meta = EXPECTED_OUTPUTS["cluster_failure"]["metadata"]
        self.assertEqual(meta["persona"], PERSONA_A)
        self.assertEqual(meta["cluster"], CLUSTER_DEFAULT)

    def test_multi_turn_persona_cluster_evolution(self):
        for i, turn in enumerate(EXPECTED_MULTI_TURN):
            with self.subTest(turn=i):
                meta = turn["metadata"]
                self.assertEqual(meta["persona"], PERSONA_EVOLUTION_10[i],
                                 msg=f"turn {i}: persona mismatch")
                self.assertEqual(meta["cluster"], CLUSTER_EVOLUTION_10[i],
                                 msg=f"turn {i}: cluster mismatch")

    def test_multi_turn_outputs_match_provider_outputs_10(self):
        for i, turn in enumerate(EXPECTED_MULTI_TURN):
            with self.subTest(turn=i):
                self.assertEqual(turn["output"], PROVIDER_OUTPUTS_10[i],
                                 msg=f"turn {i}: output mismatch")

    def test_error_storm_variants_use_persona_default_cluster_default(self):
        for variant, eo in EXPECTED_ERROR_STORM.items():
            with self.subTest(variant=variant):
                meta = eo["metadata"]
                self.assertEqual(meta["persona"], PERSONA_DEFAULT)
                self.assertEqual(meta["cluster"], CLUSTER_DEFAULT)


class TestExpectedOutputsRegistryCompleteness(unittest.TestCase):
    """X.4.10.12 — Registry contains all required scenario keys."""

    def test_registry_has_all_required_keys(self):
        self.assertEqual(set(EXPECTED_OUTPUTS.keys()), set(_REGISTRY_KEYS))

    def test_registry_key_count(self):
        self.assertEqual(len(EXPECTED_OUTPUTS), len(_REGISTRY_KEYS))

    def test_no_unexpected_keys(self):
        extra = set(EXPECTED_OUTPUTS.keys()) - set(_REGISTRY_KEYS)
        self.assertSetEqual(extra, set(),
                            msg=f"Unexpected registry keys: {extra}")

    def test_multi_turn_has_correct_turn_count(self):
        self.assertEqual(len(EXPECTED_MULTI_TURN), len(MULTI_TURN_10))

    def test_error_storm_has_all_six_variants(self):
        expected_variants = {
            "safety_first", "governor_first", "provider_first",
            "memory_first", "persona_first", "cluster_first",
        }
        self.assertEqual(set(EXPECTED_ERROR_STORM.keys()), expected_variants)


if __name__ == "__main__":
    unittest.main()
