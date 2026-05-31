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
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "safety", "stage_type": "safety"},
                {"name": "governor", "stage_type": "governor"},
                {"name": "provider", "stage_type": "provider"},
                {"name": "memory", "stage_type": "memory"},
                {"name": "persona", "stage_type": "persona"},
                {"name": "cluster", "stage_type": "cluster"},
                {"name": "finalize", "stage_type": "finalize"},
            ],
        }

        graph = self.coordinator.build_graph(config)

        self.assertIsInstance(graph, ExecutionGraph)
        self.assertEqual(graph.entrypoint, "ingress")
        self.assertEqual(
            [s.stage_type for s in graph.stages],
            ["ingress", "safety", "governor", "provider", "memory", "persona", "cluster", "finalize"],
        )

    def test_build_graph_deterministic_for_identical_config(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "provider_b", "stage_type": "provider", "order": 2},
                {"name": "provider_a", "stage_type": "provider", "order": 1},
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "finalize", "stage_type": "finalize"},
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
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "finalize", "stage_type": "finalize"},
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
                {"name": "ingress_a", "stage_type": "ingress"},
                {"name": "ingress_b", "stage_type": "ingress"},
                {"name": "finalize_a", "stage_type": "finalize"},
                {"name": "finalize_b", "stage_type": "finalize"},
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
                    "stage_type": "ingress",
                    "metadata": {"loop_capable": True},
                },
                {
                    "name": "ingress_b",
                    "stage_type": "ingress",
                    "metadata": {"loop_capable": True},
                },
                {"name": "finalize_a", "stage_type": "finalize"},
                {"name": "finalize_b", "stage_type": "finalize"},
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
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "finalize_a", "stage_type": "finalize"},
                {"name": "finalize_b", "stage_type": "finalize"},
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
                {"name": "ingress_a", "stage_type": "ingress"},
                {"name": "ingress_b", "stage_type": "ingress"},
                {"name": "finalize", "stage_type": "finalize"},
            ],
        }

        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(config)

    def test_validate_persona_cluster_positions(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "persona", "stage_type": "persona"},
                {"name": "finalize", "stage_type": "finalize"},
            ],
        }

        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(config)

    def test_build_cursor_initialization(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "provider", "stage_type": "provider"},
                {"name": "finalize", "stage_type": "finalize"},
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
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "safety", "stage_type": "safety"},
                {"name": "governor", "stage_type": "governor"},
                {"name": "provider_main", "stage_type": "provider", "order": 0},
                {"name": "provider_fallback", "stage_type": "provider", "order": 1},
                {"name": "memory", "stage_type": "memory"},
                {"name": "finalize", "stage_type": "finalize"},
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

    def test_build_graph_supports_custom_stage_type_with_default_rank(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "provider", "stage_type": "provider"},
                {"name": "moderator", "stage_type": "moderator"},
                {"name": "finalize", "stage_type": "finalize"},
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
                {"name": "ingress", "stage_type": "ingress"},
                {"name": "provider", "stage_type": "provider"},
                {"name": "audit", "stage_type": "audit"},
                {"name": "moderator", "stage_type": "moderator", "rank": 3},
                {"name": "finalize", "stage_type": "finalize"},
            ],
        }

        graph = self.coordinator.build_graph(config)
        self.assertEqual([s.name for s in graph.stages], ["ingress", "provider", "moderator", "audit", "finalize"])

    def test_canonical_stage_rank_override_is_rejected(self) -> None:
        config = {
            "name": "MainScena",
            "stages": [
                {"name": "ingress", "stage_type": "ingress", "rank": 99},
                {"name": "provider", "stage_type": "provider"},
                {"name": "finalize", "stage_type": "finalize"},
            ],
        }

        with self.assertRaises(OrchestratorGraphError):
            self.coordinator.build_graph(config)


if __name__ == "__main__":
    unittest.main()
