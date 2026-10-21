"""Unit tests for X.4.8.2 — OrchestratorStageCoordinator."""

from __future__ import annotations

import unittest

from chorais.execution.orchestrator import OrchestratorStageCoordinator
from chorais.orchestrator.models import (
    ExecutionGraph,
    OrchestratorGraphError,
    OrchestratorTransitionError,
)


class TestOrchestratorStageCoordinatorX482(unittest.TestCase):
    def setUp(self) -> None:
        self.coordinator = OrchestratorStageCoordinator()

    def test_build_graph_standard_pipeline(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "safety", "phase": "safety"},
                {"name": "governor", "phase": "governor"},
                {"name": "provider", "phase": "provider"},
                {"name": "memory", "phase": "memory"},
                {"name": "persona", "phase": "persona"},
                {"name": "cluster", "phase": "cluster"},
                {"name": "finalize", "phase": "finalize"},
            ],
        }

        graph = self.coordinator.build_graph(config)

        self.assertIsInstance(graph, ExecutionGraph)
        self.assertEqual(graph.entrypoint, "ingress")
        self.assertEqual(
            [s.phase for s in graph.stages],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

    def test_build_graph_deterministic_for_identical_config(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "provider_b", "phase": "provider", "order": 2},
                {"name": "provider_a", "phase": "provider", "order": 1},
                {"name": "ingress", "phase": "ingress"},
                {"name": "finalize", "phase": "finalize"},
            ],
        }

        first = self.coordinator.build_graph(config)
        second = self.coordinator.build_graph(config)

        self.assertEqual(first, second)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual([s.name for s in first.stages], ["ingress", "provider_a", "provider_b", "finalize"])

    def test_build_graph_rejects_bad_transition(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "finalize", "phase": "finalize"},
            ],
            "transitions": {"ingress": ["missing"], "finalize": []},
        }

        with self.assertRaises(OrchestratorTransitionError):
            self.coordinator.build_graph(config)

    def test_build_graph_detects_cycle_unless_loop_capable(self) -> None:
        non_loop = {
            "name": "MainScena",
            "allow_multiple_stage_types": ["ingress", "finalize"],
            "stages": [
                {"name": "ingress_a", "phase": "ingress"},
                {"name": "ingress_b", "phase": "ingress"},
                {"name": "finalize_a", "phase": "finalize"},
                {"name": "finalize_b", "phase": "finalize"},
            ],
            "transitions": {
                "ingress_a": ["ingress_b"],
                "ingress_b": ["ingress_a"],
                "finalize_a": ["finalize_b"],
                "finalize_b": [],
            },
            "entrypoint": "ingress_a",
        }
        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(non_loop)

        loop_ok = {
            "name": "MainScena",
            "allow_multiple_stage_types": ["ingress", "finalize"],
            "allow_unreachable_stages": True,
            "stages": [
                {
                    "name": "ingress_a",
                    "phase": "ingress",
                    "metadata": {"loop_capable": True},
                },
                {
                    "name": "ingress_b",
                    "phase": "ingress",
                    "metadata": {"loop_capable": True},
                },
                {"name": "finalize_a", "phase": "finalize"},
                {"name": "finalize_b", "phase": "finalize"},
            ],
            "transitions": {
                "ingress_a": ["ingress_b"],
                "ingress_b": ["ingress_a"],
                "finalize_a": ["finalize_b"],
                "finalize_b": [],
            },
            "entrypoint": "ingress_a",
        }
        graph = self.coordinator.build_graph(loop_ok)
        self.assertEqual(graph.entrypoint, "ingress_a")

    def test_validate_graph_detects_unreachable(self) -> None:
        config = {
            "name": "MainScena",
            "allow_multiple_stage_types": ["finalize"],
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "finalize_a", "phase": "finalize"},
                {"name": "finalize_b", "phase": "finalize"},
            ],
            "transitions": {
                "ingress": ["finalize_a"],
                "finalize_a": [],
                "finalize_b": [],
            },
            "entrypoint": "ingress",
        }

        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(config)

    def test_validate_stage_constraints_singleton(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress_a", "phase": "ingress"},
                {"name": "ingress_b", "phase": "ingress"},
                {"name": "finalize", "phase": "finalize"},
            ],
        }

        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(config)

    def test_validate_persona_cluster_positions(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "persona", "phase": "persona"},
                {"name": "finalize", "phase": "finalize"},
            ],
        }

        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(config)

    def test_build_cursor_initialization(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "provider", "phase": "provider"},
                {"name": "finalize", "phase": "finalize"},
            ],
        }
        graph = self.coordinator.build_graph(config)

        cursor = self.coordinator.build_cursor(graph)

        self.assertEqual(cursor.current_stage.name, graph.entrypoint)
        self.assertEqual(cursor.visited, ())
        self.assertEqual(cursor.metadata.get("entrypoint"), graph.entrypoint)

    def test_repeated_runs_are_stable(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "safety", "phase": "safety"},
                {"name": "governor", "phase": "governor"},
                {"name": "provider_main", "phase": "provider", "order": 0},
                {"name": "provider_fallback", "phase": "provider", "order": 1},
                {"name": "memory", "phase": "memory"},
                {"name": "finalize", "phase": "finalize"},
            ],
            "transitions": {
                "ingress": ["safety"],
                "safety": ["governor"],
                "governor": ["provider_main", "provider_fallback"],
                "provider_main": ["memory"],
                "provider_fallback": ["memory"],
                "memory": ["finalize"],
                "finalize": [],
            },
        }
        first = self.coordinator.build_graph(config)
        second = self.coordinator.build_graph(config)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_build_graph_supports_custom_phase_with_default_rank(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "provider", "phase": "provider"},
                {"name": "moderator", "phase": "moderator"},
                {"name": "finalize", "phase": "finalize"},
            ],
        }

        graph = self.coordinator.build_graph(config)
        self.assertEqual([s.name for s in graph.stages], ["ingress", "provider", "moderator", "finalize"])

    def test_custom_stage_rank_map_and_explicit_rank_are_deterministic(self) -> None:
        config = {
            "name": "MainScena",
            "custom_stage_ranks": {
                "moderator": 4,
                "audit": 5,
            },
            "stages": [
                {"name": "ingress", "phase": "ingress"},
                {"name": "provider", "phase": "provider"},
                {"name": "audit", "phase": "audit"},
                {"name": "moderator", "phase": "moderator", "rank": 3},
                {"name": "finalize", "phase": "finalize"},
            ],
        }

        graph = self.coordinator.build_graph(config)
        self.assertEqual([s.name for s in graph.stages], ["ingress", "provider", "moderator", "audit", "finalize"])

    def test_canonical_stage_rank_override_is_rejected(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "phase": "ingress", "rank": 99},
                {"name": "provider", "phase": "provider"},
                {"name": "finalize", "phase": "finalize"},
            ],
        }

        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(config)


if __name__ == "__main__":
    unittest.main()
