from __future__ import annotations

import unittest

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chord.ir.types import (
    AssemblyIR,
    ClusterIR,
    EdgeIR,
    AssemblyEffectiveIR,
    GraphIR,
    ListIR,
    NodeIR,
    NormalizedGraph,
    PersonaIR,
    StringIR,
)
from chorais.runtime.execution_engine import (
    ExecutionEngine,
    ExecutionEngineContextError,
    ExecutionEngineDispatchError,
    ExecutionEngineError,
)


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
        name="ReviewCluster",
        version="1.0",
        cognition={},
        config={"personas": ListIR(items=[StringIR("Analyst@1.0")])},
        profile="major",
    )


def _assembly() -> AssemblyEffectiveIR:
    node = NodeIR(
        id="n1",
        using="Analyst@1.0",
        args={},
        routing={},
        providers={"openai": StringIR("openai")},
        models={"gpt-4": StringIR("gpt-4")},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )
    return AssemblyEffectiveIR(
        name="A",
        version="1.0",
        description=None,
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes={"n1": node},
        graph=NormalizedGraph(
            nodes=["n1"],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={"n1": []},
            reverse_adjacency={"n1": []},
        ),
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


class _BrokenContextBuilder:
    def from_ir(self, ir, input_data):
        raise RuntimeError("boom")


class TestRuntimeExecutionEngine(unittest.TestCase):
    def _engine(self, response_text: str = "ok") -> tuple[ExecutionEngine, MockProviderRegistry]:
        backend = MockProviderBackend(response={"text": response_text})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        return ExecutionEngine(registry), registry

    def test_persona_execution_end_to_end(self):
        engine, _ = self._engine("persona-ok")

        result = engine.execute_persona(_persona(), {"prompt": "hello"})

        self.assertEqual(result.output, "persona-ok")
        self.assertTrue(any(log == "engine.dispatch.selected executor=persona" for log in result.logs))
        self.assertTrue(any(log == "engine.provider.selected provider=openai model=gpt-4" for log in result.logs))

    def test_cluster_execution_end_to_end(self):
        engine, registry = self._engine("cluster-ok")
        registry.register_persona_payload("Analyst", "1.0", {"provider": "openai", "model": "gpt-4"})

        result = engine.execute_cluster(_cluster(), {"prompt": "work"})

        self.assertEqual(result.output, "cluster-ok")
        self.assertEqual(result.arbitration_metadata["selected_persona"], "Analyst@1.0")
        self.assertTrue(any(log.startswith("engine.arbitration.selected") for log in result.logs))

    def test_assembly_execution_end_to_end(self):
        engine, _ = self._engine("assembly-ok")

        result = engine.execute_assembly(_assembly(), {"prompt": "assemble"})

        self.assertEqual(result.output, "assembly-ok")
        self.assertTrue(any(log == "engine.dispatch.selected executor=assembly" for log in result.logs))
        self.assertTrue(any(log.startswith("engine.graph.order") for log in result.logs))

    def test_dispatch_error_invalid_type(self):
        engine, _ = self._engine()

        with self.assertRaises(ExecutionEngineDispatchError):
            engine.execute_persona("not-an-ir", {"prompt": "x"})

    def test_context_error_wrapped(self):
        _, registry = self._engine()
        engine = ExecutionEngine(registry, context_builder=_BrokenContextBuilder())

        with self.assertRaises(ExecutionEngineContextError):
            engine.execute_persona(_persona(), {"prompt": "x"})

    def test_runtime_error_wrapped(self):
        # No provider backend registered.
        registry = MockProviderRegistry()
        engine = ExecutionEngine(registry)

        with self.assertRaises(ExecutionEngineError) as cm:
            engine.execute_persona(_persona(), {"prompt": "x"})

        self.assertEqual(cm.exception.target, "persona")
        self.assertIn("Persona provider error", str(cm.exception))

    def test_deterministic_engine_logs(self):
        engine, _ = self._engine("det")
        persona = _persona()

        r1 = engine.execute_persona(persona, {"prompt": "same"})
        r2 = engine.execute_persona(persona, {"prompt": "same"})

        engine_logs1 = [log for log in r1.logs if log.startswith("engine.")]
        engine_logs2 = [log for log in r2.logs if log.startswith("engine.")]
        self.assertEqual(engine_logs1, engine_logs2)


if __name__ == "__main__":
    unittest.main()
