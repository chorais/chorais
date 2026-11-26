from __future__ import annotations

import json
import unittest

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chord.ir.types import ClusterIR, ListIR, PersonaIR, StringIR
from chorais.runtime.diagnostics import capture_error, format_error
from chorais.runtime.errors import (
    AssemblyGraphError,
    ClusterArbitrationError,
    ExecutionEngineError,
    PersonaMemoryError,
    PersonaProviderError,
    PersonaSafetyError,
    RuntimeErrorBase,
    context_snapshot_from_context,
)
from chorais.runtime.execution_engine import ExecutionEngine
from chorais.runtime.persona_executor import PersonaExecutor


def _persona(provider: str = "openai", model: str = "gpt-4") -> PersonaIR:
    return PersonaIR(
        name="Analyst",
        version="1.0",
        cognition={},
        config={
            "provider": StringIR(provider),
            "model": StringIR(model),
        },
        profile="major",
    )


def _cluster() -> ClusterIR:
    return ClusterIR(
        name="Debate",
        version="1.0",
        cognition={},
        config={"personas": ListIR([StringIR("Analyst@1.0")])},
        profile="major",
    )


class TestRuntimeErrorTaxonomy(unittest.TestCase):
    def test_all_runtime_errors_inherit_base(self):
        self.assertTrue(issubclass(PersonaSafetyError, RuntimeErrorBase))
        self.assertTrue(issubclass(PersonaProviderError, RuntimeErrorBase))
        self.assertTrue(issubclass(PersonaMemoryError, RuntimeErrorBase))
        self.assertTrue(issubclass(ClusterArbitrationError, RuntimeErrorBase))
        self.assertTrue(issubclass(AssemblyGraphError, RuntimeErrorBase))
        self.assertTrue(issubclass(ExecutionEngineError, RuntimeErrorBase))

    def test_persona_error_fields_preserved(self):
        err = PersonaSafetyError("pre_execution", ["unsafe"], context_snapshot={"persona_id": "A@1.0"})
        self.assertEqual(err.stage, "pre_execution")
        self.assertEqual(err.violations, ["unsafe"])
        self.assertEqual(err.context_snapshot["persona_id"], "A@1.0")


class TestDiagnosticsFramework(unittest.TestCase):
    def test_capture_error_includes_required_fields(self):
        context = {
            "provider_info": {"provider": "openai", "model": "gpt-4"},
            "metadata": {"persona_id": "Analyst@1.0"},
            "logs": ["l1", "l2"],
        }
        error = PersonaProviderError("openai", "gpt-4", "boom", context_snapshot={"extra": "x"})

        diag = capture_error(error, context)

        self.assertEqual(diag["error_type"], "PersonaProviderError")
        self.assertIn("Persona provider error", diag["message"])
        self.assertEqual(diag["persona_id"], "Analyst@1.0")
        self.assertEqual(diag["provider_metadata"]["provider"], "openai")
        self.assertEqual(diag["logs"], ["l1", "l2"])
        self.assertEqual(diag["context_snapshot"]["extra"], "x")

    def test_format_error_is_deterministic(self):
        error = PersonaMemoryError("retrieve", "failed", context_snapshot={"b": 2, "a": 1})

        formatted_a = format_error(error)
        formatted_b = format_error(error)

        self.assertEqual(formatted_a, formatted_b)

        loaded = json.loads(formatted_a)
        self.assertEqual(loaded["error_type"], "PersonaMemoryError")
        self.assertIn("Persona memory retrieve failed", loaded["message"])

    def test_format_error_no_traceback_default(self):
        error = RuntimeErrorBase("x", context_snapshot={})
        formatted = format_error(error)
        loaded = json.loads(formatted)
        self.assertNotIn("traceback", loaded)

    def test_context_snapshot_correctness(self):
        class _Ctx:
            def __init__(self):
                self.persona_id = "Analyst@1.0"
                self.cluster_id = None
                self.assembly_id = None
                self.provider_info = {"provider": "openai", "model": "gpt-4"}
                self.metadata = {"k": "v"}
                self.logs = ["x", "y"]

        snap = context_snapshot_from_context(_Ctx())
        self.assertEqual(snap["persona_id"], "Analyst@1.0")
        self.assertEqual(snap["provider_info"]["model"], "gpt-4")
        self.assertEqual(snap["logs"], ["x", "y"])


class TestRuntimeErrorIntegration(unittest.TestCase):
    def test_engine_wraps_persona_error_with_diagnostics(self):
        registry = MockProviderRegistry()
        engine = ExecutionEngine(registry)

        with self.assertRaises(ExecutionEngineError) as cm:
            engine.execute_persona(_persona(), {"prompt": "x"})

        err = cm.exception
        self.assertEqual(err.target, "persona")
        self.assertIn("diagnostics", err.metadata)
        self.assertEqual(err.metadata["diagnostics"]["error_type"], "PersonaProviderError")

    def test_cluster_error_taxonomy_path(self):
        # No backend and no persona payloads -> arbitration/routing failure path
        registry = MockProviderRegistry()
        engine = ExecutionEngine(registry)

        with self.assertRaises(ExecutionEngineError) as cm:
            engine.execute_cluster(_cluster(), {"prompt": "x"})

        self.assertEqual(cm.exception.target, "cluster")

    def test_persona_error_has_context_snapshot(self):
        registry = MockProviderRegistry()
        backend = MockProviderBackend(should_fail=True, failure_message="provider down")
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)
        persona = _persona()
        context = {
            "metadata": {},
            "logs": [],
        }

        with self.assertRaises(PersonaProviderError) as cm:
            executor.execute(persona, {"prompt": "x"}, context)

        self.assertIn("metadata", cm.exception.context_snapshot)


if __name__ == "__main__":
    unittest.main()
