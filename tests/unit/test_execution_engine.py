"""
Unit tests for Task 6.1: ExecutionEngine Interface.

Tests verify:
- ExecutionEngine is an abstract base class
- ExecutionEngine.run() is abstract
- ExecutionEngine cannot be instantiated directly
- Concrete implementations can inherit from ExecutionEngine
"""

import unittest
import json
from abc import ABC
from inspect import signature
from pathlib import Path

from chorais.execution.engine import ExecutionEngine
from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.execution.types import ExecutionResult
from chord.ir.types import (
    ClusterIR,
    EdgeIR,
    AssemblyEffectiveIR,
    ListIR,
    NodeIR,
    NormalizedGraph,
    PersonaIR,
    StringIR,
)
from chorais.runtime.diagnostics import format_error
from chorais.runtime.execution_engine import ExecutionEngine as RuntimeExecutionEngine
from chorais.runtime.errors import ExecutionEngineError


class TestExecutionEngineInterface(unittest.TestCase):
    """Tests for ExecutionEngine abstract interface."""

    def test_execution_engine_is_abstract(self):
        """ExecutionEngine should be an abstract base class."""
        self.assertTrue(issubclass(ExecutionEngine, ABC))

    def test_run_is_abstract_method(self):
        """ExecutionEngine.run() should be an abstract method."""
        self.assertTrue(hasattr(ExecutionEngine, "run"))
        self.assertTrue(hasattr(ExecutionEngine.run, "__isabstractmethod__"))
        self.assertTrue(ExecutionEngine.run.__isabstractmethod__)

    def test_cannot_instantiate_execution_engine(self):
        """Cannot instantiate ExecutionEngine directly."""
        with self.assertRaises(TypeError):
            ExecutionEngine()

    def test_concrete_implementation_requires_run(self):
        """Concrete implementation must override run()."""

        class IncompleteEngine(ExecutionEngine):
            pass

        with self.assertRaises(TypeError):
            IncompleteEngine()

    def test_concrete_implementation_can_be_instantiated(self):
        """Concrete implementation with run() can be instantiated."""

        class ConcreteEngine(ExecutionEngine):
            def run(self, effective_ir: AssemblyEffectiveIR) -> ExecutionResult:
                return ExecutionResult(
                    outputs={},
                    status="success",
                )

        engine = ConcreteEngine()
        self.assertIsInstance(engine, ExecutionEngine)

    def test_run_signature_matches_contract(self):
        """run() should accept AssemblyEffectiveIR and return ExecutionResult."""
        sig = signature(ExecutionEngine.run)
        # Check parameters (skip 'self')
        params = list(sig.parameters.items())
        # Should have 'self' and 'effective_ir'
        self.assertEqual(len(params), 2)
        self.assertEqual(params[0][0], "self")
        self.assertEqual(params[1][0], "effective_ir")

    def test_execution_result_success_status(self):
        """ExecutionResult with success status."""
        result = ExecutionResult(
            outputs={"output1": "test"},
            metadata={"status": "success"},
        )
        self.assertTrue(result.is_success())
        self.assertFalse(result.is_failure())
        self.assertFalse(result.is_error())

    def test_execution_result_failure_status(self):
        """ExecutionResult with failure status."""
        result = ExecutionResult(
            outputs={},
            metadata={"status": "failure"},
        )
        self.assertFalse(result.is_success())
        self.assertTrue(result.is_failure())
        self.assertFalse(result.is_error())

    def test_execution_result_error_status(self):
        """ExecutionResult with error status."""
        result = ExecutionResult(
            outputs={},
            metadata={"status": "error"},
        )
        self.assertFalse(result.is_success())
        self.assertFalse(result.is_failure())
        self.assertTrue(result.is_error())

    def test_execution_result_with_metadata(self):
        """ExecutionResult can include execution metadata."""
        result = ExecutionResult(
            outputs={},
            metadata={
                "status": "success",
                "nodes_executed": 5,
                "duration_ms": 123,
                "engine_type": "sync",
            },
        )
        self.assertEqual(result.metadata["nodes_executed"], 5)
        self.assertEqual(result.metadata["duration_ms"], 123)

    def test_execution_result_with_events_and_errors(self):
        """ExecutionResult can track logs, memory, and signals."""
        from chorais.execution.types import ExecutionLogEntry
        from datetime import datetime
        
        result = ExecutionResult(
            outputs={},
            metadata={"status": "success"},
            memory={"state": "value"},
            logs=[
                ExecutionLogEntry(level="INFO", timestamp=datetime.now(), message="Starting", source="test"),
                ExecutionLogEntry(level="ERROR", timestamp=datetime.now(), message="Error", source="test"),
            ],
            signals={"ready": True},
        )
        self.assertEqual(len(result.logs), 2)
        self.assertEqual(result.memory["state"], "value")
        self.assertEqual(result.signals["ready"], True)


_FIXTURE_DIR = Path(__file__).resolve().parent.parent / "fixtures" / "execution"


def _load_json(name: str) -> dict:
    return json.loads((_FIXTURE_DIR / name).read_text(encoding="utf-8"))


class TestRuntimeExecutionEngineRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.persona_fixture = _load_json("minimal_persona.json")
        cls.cluster_fixture = _load_json("minimal_cluster.json")
        cls.assembly_fixture = _load_json("minimal_assembly.json")
        cls.expected_errors = _load_json("expected_errors.json")

    def _engine(self, *, should_fail: bool = False) -> RuntimeExecutionEngine:
        backend = MockProviderBackend(
            model_responses={
                "gpt-4": {"text": "analyst-response"},
                "gpt-4o": {"text": "reviewer-response"},
            },
            should_fail=should_fail,
            failure_message="provider failure",
        )
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        for persona in self.cluster_fixture["personas"]:
            registry.register_persona_payload(
                persona["name"],
                persona["version"],
                {"provider": persona["provider"], "model": persona["model"]},
            )
        return RuntimeExecutionEngine(registry)

    def _persona_ir(self):
        return PersonaIR(
            name=self.persona_fixture["name"],
            version=self.persona_fixture["version"],
            cognition={},
            config={
                "provider": StringIR(self.persona_fixture["provider"]),
                "model": StringIR(self.persona_fixture["model"]),
            },
            profile="major",
        )

    def _cluster_ir(self):
        refs = [StringIR(f"{p['name']}@{p['version']}") for p in self.cluster_fixture["personas"]]
        return ClusterIR(
            name=self.cluster_fixture["name"],
            version=self.cluster_fixture["version"],
            cognition={},
            config={"personas": ListIR(refs)},
            profile="major",
        )

    def _assembly_ir(self):
        nodes = {}
        for node in self.assembly_fixture["nodes"][:2]:
            nodes[node["id"]] = NodeIR(
                id=node["id"],
                using=node["using"],
                args={},
                routing={},
                providers={node["provider"]: StringIR(node["provider"])},
                models={node["model"]: StringIR(node["model"])},
                execution={},
                memory={},
                generic_blocks={},
                hooks={},
                signals={},
            )
        edges = [EdgeIR(source=e["source"], target=e["target"]) for e in self.assembly_fixture["linear_edges"]]
        adjacency = {k: [] for k in nodes.keys()}
        reverse = {k: [] for k in nodes.keys()}
        for e in edges:
            adjacency[e.source].append(e.target)
            reverse[e.target].append(e.source)
        return AssemblyEffectiveIR(
            name=self.assembly_fixture["name"],
            version=self.assembly_fixture["version"],
            description=None,
            metadata={},
            inputs={},
            outputs={},
            uses={},
            nodes=nodes,
            graph=NormalizedGraph(
                nodes=list(nodes.keys()),
                edges=edges,
                event_routes=[],
                error_routes=[],
                adjacency=adjacency,
                reverse_adjacency=reverse,
            ),
            memory={},
            hooks={},
            signals={},
            overrides_applied=True,
        )

    def test_runtime_engine_persona_execution(self):
        engine = self._engine()
        result = engine.execute_persona(self._persona_ir(), {"prompt": "hello"})
        self.assertEqual(result.output, "analyst-response")

    def test_runtime_engine_cluster_execution(self):
        engine = self._engine()
        result = engine.execute_cluster(self._cluster_ir(), {"prompt": "hello"})
        self.assertEqual(result.output, "analyst-response")

    def test_runtime_engine_assembly_execution(self):
        engine = self._engine()
        result = engine.execute_assembly(self._assembly_ir(), {"prompt": "hello"})
        self.assertEqual(result.output, "reviewer-response")

    def test_runtime_engine_error_wrapping(self):
        engine = self._engine(should_fail=True)
        with self.assertRaises(ExecutionEngineError) as cm:
            engine.execute_persona(self._persona_ir(), {"prompt": "hello"})
        self.assertIn(self.expected_errors["engine_wrapped_error"], str(cm.exception))

    def test_runtime_engine_diagnostics_formatting(self):
        engine = self._engine(should_fail=True)
        with self.assertRaises(ExecutionEngineError) as cm:
            engine.execute_persona(self._persona_ir(), {"prompt": "hello"})
        formatted = format_error(cm.exception)
        self.assertIn("ExecutionEngineError", formatted)


if __name__ == "__main__":
    unittest.main()
