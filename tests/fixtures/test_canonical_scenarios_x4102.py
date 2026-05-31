"""Unit tests for X.4.10.2 canonical scenario library."""

from __future__ import annotations

import unittest
from typing import Any

from tests.fixtures.canonical_scenarios import ALL_SCENARIOS, clone_scenario


def _scan_ascii(value: Any) -> None:
    if isinstance(value, dict):
        for key, item in value.items():
            _scan_ascii(str(key))
            _scan_ascii(item)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _scan_ascii(item)
        return
    if isinstance(value, str):
        value.encode("ascii")


def _scan_nondeterministic(value: Any) -> None:
    banned_terms = ("uuid", "random", "nonce", "seed")
    if isinstance(value, dict):
        for key, item in value.items():
            key_text = str(key).lower()
            for term in banned_terms:
                if term in key_text:
                    raise AssertionError(f"nondeterministic key term found: {key}")
            _scan_nondeterministic(item)
        return
    if isinstance(value, (list, tuple)):
        for item in value:
            _scan_nondeterministic(item)


class TestCanonicalScenariosX4102(unittest.TestCase):
    def test_all_scenarios_follow_schema(self) -> None:
        for name, scenario in ALL_SCENARIOS.items():
            self.assertIn("name", scenario, f"{name} missing name")
            self.assertIn("stages", scenario, f"{name} missing stages")
            self.assertIn("transitions", scenario, f"{name} missing transitions")
            self.assertIn("entrypoint", scenario, f"{name} missing entrypoint")
            self.assertIn("policies", scenario, f"{name} missing policies")
            self.assertIn("transition_maps", scenario, f"{name} missing transition_maps")
            self.assertIsInstance(scenario["name"], str)
            self.assertIsInstance(scenario["stages"], list)
            self.assertIsInstance(scenario["transitions"], dict)
            self.assertIsInstance(scenario["policies"], dict)
            self.assertIsInstance(scenario["transition_maps"], dict)

    def test_all_scenarios_are_deterministic(self) -> None:
        for name in ALL_SCENARIOS:
            scenario_a = clone_scenario(name)
            scenario_b = clone_scenario(name)
            self.assertEqual(scenario_a, scenario_b, f"{name} scenario clone should be deterministic")
            _scan_ascii(scenario_a)
            _scan_nondeterministic(scenario_a)

    def test_scenario_registry_contains_expected_keys(self) -> None:
        required = {
            "happy_path",
            "multi_turn",
            "safety_block",
            "governor_block",
            "provider_failure_halt",
            "provider_failure_continue",
            "memory_failure_halt",
            "memory_failure_continue",
            "persona_cluster_transition",
            "custom_stage",
            "long_pipeline",
            "metadata_volume",
            "error_storm",
        }
        self.assertTrue(required.issubset(set(ALL_SCENARIOS.keys())))

    def test_stage_ordering_is_valid(self) -> None:
        for name, scenario in ALL_SCENARIOS.items():
            stage_names = [str(stage["name"]) for stage in scenario["stages"]]
            self.assertEqual(len(stage_names), len(set(stage_names)), f"{name} has duplicate stage names")
            self.assertIn(str(scenario["entrypoint"]), stage_names, f"{name} entrypoint missing from stages")
            transition_keys = set(str(key) for key in scenario["transitions"].keys())
            self.assertEqual(set(stage_names), transition_keys, f"{name} transition keys must match stages")
            for source, targets in scenario["transitions"].items():
                self.assertIsInstance(targets, list, f"{name}.{source} transitions must be list")
                for target in targets:
                    self.assertIn(str(target), stage_names, f"{name}.{source} target {target} not in stage list")

    def test_transitions_are_valid(self) -> None:
        for name, scenario in ALL_SCENARIOS.items():
            transition_maps = scenario.get("transition_maps", {})
            self.assertIn("persona", transition_maps, f"{name} missing transition_maps.persona")
            self.assertIn("cluster", transition_maps, f"{name} missing transition_maps.cluster")
            self.assertIsInstance(transition_maps["persona"], dict)
            self.assertIsInstance(transition_maps["cluster"], dict)


if __name__ == "__main__":
    unittest.main()
