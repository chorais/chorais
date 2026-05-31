"""Unit tests for X.4.8.0 — Scena Orchestrator data models."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from unittest.mock import Mock

from chorais.orchestrator.models import (
    ExecutionGraph,
    ExecutionGraphCursor,
    OrchestratorDecision,
    OrchestratorError,
    OrchestratorExecutionError,
    OrchestratorGraphError,
    OrchestratorRuntimeError,
    OrchestratorSignal,
    OrchestratorStage,
    OrchestratorStageError,
    OrchestratorStageResult,
    OrchestratorTransitionError,
)


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


class TestOrchestratorSignal(unittest.TestCase):
    def test_constructs_immutable_and_serializes(self) -> None:
        sig = OrchestratorSignal(
            text="hello",
            source="user",
            metadata={"channel": "web"},
            timestamp=_utc(),
        )
        self.assertEqual(sig.source, "user")
        self.assertEqual(sig.to_dict()["metadata"]["channel"], "web")
        with self.assertRaises(FrozenInstanceError):
            sig.text = "x"  # type: ignore[misc]

    def test_invalid_source_raises(self) -> None:
        with self.assertRaises(OrchestratorExecutionError):
            OrchestratorSignal(text="x", source="unknown", timestamp=_utc())  # type: ignore[arg-type]


class TestOrchestratorStage(unittest.TestCase):
    def test_constructs_and_orders_deterministically(self) -> None:
        a = OrchestratorStage(name="safety", stage_type="safety", order=1)
        b = OrchestratorStage(name="ingress", stage_type="ingress", order=0)
        c = OrchestratorStage(name="provider", stage_type="provider", order=2)
        self.assertEqual([s.name for s in sorted([a, b, c])], ["ingress", "safety", "provider"])

    def test_invalid_values_raise(self) -> None:
        with self.assertRaises(OrchestratorStageError):
            OrchestratorStage(name="", stage_type="ingress", order=0)
        with self.assertRaises(OrchestratorStageError):
            OrchestratorStage(name="x", stage_type="", order=0)
        with self.assertRaises(OrchestratorStageError):
            OrchestratorStage(name="x", stage_type=1, order=0)  # type: ignore[arg-type]
        with self.assertRaises(OrchestratorStageError):
            OrchestratorStage(name="x", stage_type="ingress", order=-1)

    def test_custom_stage_type_is_supported(self) -> None:
        stage = OrchestratorStage(name="moderator", stage_type="moderator", order=3)
        self.assertEqual(stage.stage_type, "moderator")


class TestOrchestratorStageResult(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        stage = OrchestratorStage(name="ingress", stage_type="ingress", order=0)
        err = OrchestratorError(error_type="unknown", message="none", stage="ingress", timestamp=_utc())
        result = OrchestratorStageResult(
            stage=stage,
            is_success=True,
            output={"route": "ok"},
            errors=[err],  # type: ignore[arg-type]
            metadata={"k": 1},
            timestamp=_utc(),
        )
        payload = result.to_dict()
        self.assertTrue(payload["is_success"])
        self.assertEqual(payload["errors"][0]["stage"], "ingress")


class TestOrchestratorDecision(unittest.TestCase):
    def test_constructs_immutable_and_deterministic(self) -> None:
        s1 = OrchestratorStage(name="provider", stage_type="provider", order=2)
        s2 = OrchestratorStage(name="ingress", stage_type="ingress", order=0)
        r1 = OrchestratorStageResult(stage=s1, is_success=True, timestamp=_utc())
        r2 = OrchestratorStageResult(stage=s2, is_success=True, timestamp=_utc())
        d1 = OrchestratorDecision(
            is_allowed=True,
            final_output="ok",
            stage_results=[r1, r2],  # type: ignore[arg-type]
            metadata={"trace": "a"},
            timestamp=_utc(),
        )
        d2 = OrchestratorDecision(
            is_allowed=True,
            final_output="ok",
            stage_results=[r1, r2],  # type: ignore[arg-type]
            metadata={"trace": "a"},
            timestamp=_utc(),
        )
        self.assertEqual(d1, d2)
        self.assertEqual([r.stage.name for r in d1.stage_results], ["ingress", "provider"])
        with self.assertRaises(FrozenInstanceError):
            d1.final_output = "mutate"  # type: ignore[misc]


class TestExecutionGraph(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        ingress = OrchestratorStage("ingress", "ingress", order=0)
        safety = OrchestratorStage("safety", "safety", order=1)
        provider = OrchestratorStage("provider", "provider", order=2)
        graph = ExecutionGraph(
            stages=[provider, ingress, safety],  # type: ignore[arg-type]
            transitions={"ingress": ["safety"], "safety": ["provider"], "provider": []},
            entrypoint="ingress",
            metadata={"scena": "Main"},
        )
        payload = graph.to_dict()
        self.assertEqual(payload["entrypoint"], "ingress")
        self.assertEqual([s["name"] for s in payload["stages"]], ["ingress", "safety", "provider"])

    def test_invalid_transition_target_raises(self) -> None:
        ingress = OrchestratorStage("ingress", "ingress", order=0)
        with self.assertRaises(OrchestratorTransitionError):
            ExecutionGraph(
                stages=[ingress],  # type: ignore[arg-type]
                transitions={"ingress": ["missing"]},
                entrypoint="ingress",
            )

    def test_cycle_without_loop_capable_flag_raises(self) -> None:
        a = OrchestratorStage("a", "ingress", order=0)
        b = OrchestratorStage("b", "provider", order=1)
        with self.assertRaises(OrchestratorGraphError):
            ExecutionGraph(
                stages=[a, b],  # type: ignore[arg-type]
                transitions={"a": ["b"], "b": ["a"]},
                entrypoint="a",
            )

    def test_cycle_allowed_for_loop_capable_stages(self) -> None:
        a = OrchestratorStage("a", "ingress", metadata={"loop_capable": True}, order=0)
        b = OrchestratorStage("b", "provider", metadata={"loop_capable": True}, order=1)
        graph = ExecutionGraph(
            stages=[a, b],  # type: ignore[arg-type]
            transitions={"a": ["b"], "b": ["a"]},
            entrypoint="a",
        )
        self.assertEqual(graph.entrypoint, "a")


class TestExecutionGraphCursor(unittest.TestCase):
    def test_constructs_and_serializes(self) -> None:
        stage = OrchestratorStage("ingress", "ingress", order=0)
        cursor = ExecutionGraphCursor(
            current_stage=stage,
            visited=["ingress"],  # type: ignore[arg-type]
            metadata={"tick": 1},
        )
        self.assertEqual(cursor.to_dict()["visited"], ["ingress"])

    def test_invalid_visited_raises(self) -> None:
        stage = OrchestratorStage("ingress", "ingress", order=0)
        with self.assertRaises(OrchestratorTransitionError):
            ExecutionGraphCursor(current_stage=stage, visited=[""])  # type: ignore[arg-type]


class TestTypedErrorsAndMocks(unittest.TestCase):
    def test_error_hierarchy(self) -> None:
        self.assertTrue(issubclass(OrchestratorStageError, OrchestratorRuntimeError))
        self.assertTrue(issubclass(OrchestratorTransitionError, OrchestratorRuntimeError))
        self.assertTrue(issubclass(OrchestratorGraphError, OrchestratorRuntimeError))
        self.assertTrue(issubclass(OrchestratorExecutionError, OrchestratorRuntimeError))

    def test_context_fields(self) -> None:
        err = OrchestratorGraphError(
            "graph fail",
            scena_name="MainScena",
            stage_name="ingress",
            context_metadata={"edge": "x->y"},
        )
        self.assertEqual(err.scena_name, "MainScena")
        self.assertEqual(err.stage_name, "ingress")
        self.assertEqual(dict(err.context_metadata), {"edge": "x->y"})

    def test_mock_objects(self) -> None:
        mock_signal = Mock(spec=OrchestratorSignal)
        mock_stage = Mock(spec=OrchestratorStage)
        mock_result = Mock(spec=OrchestratorStageResult)
        mock_graph = Mock(spec=ExecutionGraph)

        mock_signal.text = "hello"
        mock_stage.name = "ingress"
        mock_result.is_success = True
        mock_graph.entrypoint = "ingress"

        self.assertEqual(mock_signal.text, "hello")
        self.assertEqual(mock_stage.name, "ingress")
        self.assertTrue(mock_result.is_success)
        self.assertEqual(mock_graph.entrypoint, "ingress")


if __name__ == "__main__":
    unittest.main()
