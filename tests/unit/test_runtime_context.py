from __future__ import annotations

import unittest
import uuid
from datetime import datetime

from chord.ir.types import (
    AssemblyIR,
    BooleanIR,
    ClusterEffectiveIR,
    ClusterIR,
    AssemblyEffectiveIR,
    GraphIR,
    MapIR,
    NodeIR,
    NormalizedGraph,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
)
from chorais.runtime.context import (
    ExecutionContext,
    ExecutionContextBuilder,
    ExecutionContextError,
    ExecutionContextMutationError,
)


# ---------------------------------------------------------------------------
# IR helpers
# ---------------------------------------------------------------------------


def _persona_ir(
    name: str = "Analyst",
    version: str = "1.0",
    provider: str = "openai",
    model: str = "gpt-4",
    extra_cognition: dict | None = None,
) -> PersonaIR:
    cognition = extra_cognition or {}
    return PersonaIR(
        name=name,
        version=version,
        cognition=cognition,
        config={
            "provider": StringIR(provider),
            "model": StringIR(model),
        },
        profile="major",
    )


def _cluster_ir(name: str = "ReviewCluster", version: str = "1.0") -> ClusterIR:
    return ClusterIR(name=name, version=version, cognition={}, config={}, profile="major")


def _assembly_ir(name: str = "Pipeline", version: str = "1.0") -> AssemblyIR:
    return AssemblyIR(
        name=name,
        version=version,
        description=None,
        inputs={},
        outputs={},
        uses=[],
        graph=GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[]),
        nodes={},
        overrides=[],
        hooks={},
        signals={},
        memory={},
        metadata={},
        profile=None,
    )


def _effective_assembly_ir(
    name: str = "Pipeline",
    version: str = "1.0",
    metadata: dict | None = None,
) -> AssemblyEffectiveIR:
    return AssemblyEffectiveIR(
        name=name,
        version=version,
        description=None,
        metadata=metadata or {},
        inputs={},
        outputs={},
        uses={},
        nodes={},
        graph=NormalizedGraph(
            nodes=[],
            edges=[],
            event_routes=[],
            error_routes=[],
            adjacency={},
            reverse_adjacency={},
        ),
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


# ---------------------------------------------------------------------------
# Builder — identity field tests
# ---------------------------------------------------------------------------


class TestBuilderPersona(unittest.TestCase):
    def setUp(self) -> None:
        self.builder = ExecutionContextBuilder()

    def test_persona_ir_sets_persona_id(self):
        ctx = self.builder.from_ir(_persona_ir("Analyst", "1.0"))
        self.assertEqual(ctx.persona_id, "Analyst@1.0")
        self.assertIsNone(ctx.cluster_id)
        self.assertIsNone(ctx.assembly_id)

    def test_persona_effective_ir_sets_persona_id(self):
        ir = PersonaEffectiveIR(
            name="Writer",
            version="2.0",
            fields={"provider": StringIR("openai"), "model": StringIR("gpt-4")},
            profile="major",
        )
        ctx = self.builder.from_ir(ir)
        self.assertEqual(ctx.persona_id, "Writer@2.0")
        self.assertIsNone(ctx.cluster_id)
        self.assertIsNone(ctx.assembly_id)

    def test_persona_provider_info_extracted(self):
        ctx = self.builder.from_ir(_persona_ir(provider="anthropic", model="claude-3"))
        self.assertEqual(ctx.provider_info["provider"], "anthropic")
        self.assertEqual(ctx.provider_info["model"], "claude-3")

    def test_persona_effective_ir_provider_info_extracted(self):
        ir = PersonaEffectiveIR(
            name="X",
            version="1.0",
            fields={"provider": StringIR("openai"), "model": StringIR("gpt-4o")},
        )
        ctx = self.builder.from_ir(ir)
        self.assertEqual(ctx.provider_info["provider"], "openai")
        self.assertEqual(ctx.provider_info["model"], "gpt-4o")


class TestBuilderCluster(unittest.TestCase):
    def setUp(self) -> None:
        self.builder = ExecutionContextBuilder()

    def test_cluster_ir_sets_cluster_id(self):
        ctx = self.builder.from_ir(_cluster_ir("ReviewCluster", "1.0"))
        self.assertIsNone(ctx.persona_id)
        self.assertEqual(ctx.cluster_id, "ReviewCluster@1.0")
        self.assertIsNone(ctx.assembly_id)

    def test_cluster_effective_ir_sets_cluster_id(self):
        ir = ClusterEffectiveIR(name="EvalCluster", version="2.0", fields={}, profile="major")
        ctx = self.builder.from_ir(ir)
        self.assertEqual(ctx.cluster_id, "EvalCluster@2.0")


class TestBuilderAssembly(unittest.TestCase):
    def setUp(self) -> None:
        self.builder = ExecutionContextBuilder()

    def test_assembly_ir_sets_assembly_id(self):
        ctx = self.builder.from_ir(_assembly_ir("Pipeline", "1.0"))
        self.assertIsNone(ctx.persona_id)
        self.assertIsNone(ctx.cluster_id)
        self.assertEqual(ctx.assembly_id, "Pipeline@1.0")

    def test_effective_assembly_ir_sets_assembly_id(self):
        ctx = self.builder.from_ir(_effective_assembly_ir("GraphPipeline", "3.0"))
        self.assertEqual(ctx.assembly_id, "GraphPipeline@3.0")


class TestBuilderRequestId(unittest.TestCase):
    def setUp(self) -> None:
        self.builder = ExecutionContextBuilder()

    def test_request_id_is_valid_uuid4(self):
        ctx = self.builder.from_ir(_persona_ir())
        parsed = uuid.UUID(ctx.request_id, version=4)
        self.assertEqual(str(parsed), ctx.request_id)

    def test_request_id_unique_per_build(self):
        ctx1 = self.builder.from_ir(_persona_ir())
        ctx2 = self.builder.from_ir(_persona_ir())
        self.assertNotEqual(ctx1.request_id, ctx2.request_id)

    def test_timestamp_is_tz_aware_datetime(self):
        ctx = self.builder.from_ir(_persona_ir())
        self.assertIsInstance(ctx.timestamp, datetime)
        self.assertIsNotNone(ctx.timestamp.tzinfo)


# ---------------------------------------------------------------------------
# Builder — expansion-derived flags
# ---------------------------------------------------------------------------


class TestBuilderExpansionFlags(unittest.TestCase):
    def setUp(self) -> None:
        self.builder = ExecutionContextBuilder()

    def test_flags_extracted_from_persona_cognition(self):
        ir = _persona_ir(
            extra_cognition={
                "execution_flags": MapIR(
                    entries={
                        "streaming": BooleanIR(True),
                        "timeout": NumberIR(30),
                        "mode": StringIR("strict"),
                    }
                )
            }
        )
        ctx = self.builder.from_ir(ir)
        self.assertEqual(ctx.execution_flags["streaming"], True)
        self.assertEqual(ctx.execution_flags["timeout"], 30)
        self.assertEqual(ctx.execution_flags["mode"], "strict")

    def test_no_execution_flags_gives_empty_dict(self):
        ctx = self.builder.from_ir(_persona_ir())
        self.assertEqual(ctx.execution_flags, {})

    def test_flags_extracted_from_cluster_ir_cognition(self):
        ir = ClusterIR(
            name="C",
            version="1.0",
            cognition={"execution_flags": MapIR(entries={"dry_run": BooleanIR(False)})},
            config={},
            profile="major",
        )
        ctx = self.builder.from_ir(ir)
        self.assertEqual(ctx.execution_flags["dry_run"], False)

    def test_flags_extracted_from_assembly_metadata(self):
        ir = _effective_assembly_ir(
            metadata={"execution_flags": MapIR(entries={"parallel": BooleanIR(True)})}
        )
        ctx = self.builder.from_ir(ir)
        self.assertEqual(ctx.execution_flags["parallel"], True)


# ---------------------------------------------------------------------------
# Builder — initial state
# ---------------------------------------------------------------------------


class TestBuilderInitialState(unittest.TestCase):
    def setUp(self) -> None:
        self.builder = ExecutionContextBuilder()

    def test_memory_state_starts_empty(self):
        self.assertEqual(self.builder.from_ir(_persona_ir()).memory_state, {})

    def test_safety_state_starts_empty(self):
        self.assertEqual(self.builder.from_ir(_persona_ir()).safety_state, {})

    def test_logs_starts_empty(self):
        self.assertEqual(self.builder.from_ir(_persona_ir()).logs, [])

    def test_metadata_starts_empty(self):
        self.assertEqual(self.builder.from_ir(_persona_ir()).metadata, {})


# ---------------------------------------------------------------------------
# Mutation rules
# ---------------------------------------------------------------------------


class TestMutationRules(unittest.TestCase):
    def _ctx(self) -> ExecutionContext:
        return ExecutionContextBuilder().from_ir(_persona_ir())

    # --- Allowed mutations ---

    def test_logs_append_allowed(self):
        ctx = self._ctx()
        ctx.logs.append("first message")
        self.assertEqual(ctx.logs[-1], "first message")

    def test_memory_state_item_assignment_allowed(self):
        ctx = self._ctx()
        ctx.memory_state["last_response"] = "some value"
        self.assertEqual(ctx.memory_state["last_response"], "some value")

    def test_safety_state_item_assignment_allowed(self):
        ctx = self._ctx()
        ctx.safety_state["flagged"] = True
        self.assertTrue(ctx.safety_state["flagged"])

    def test_provider_info_item_assignment_allowed(self):
        ctx = self._ctx()
        ctx.provider_info["latency_ms"] = 120
        self.assertEqual(ctx.provider_info["latency_ms"], 120)

    def test_metadata_item_assignment_allowed(self):
        ctx = self._ctx()
        ctx.metadata["run_id"] = "abc123"
        self.assertEqual(ctx.metadata["run_id"], "abc123")

    def test_execution_flags_item_assignment_allowed(self):
        ctx = self._ctx()
        ctx.execution_flags["streaming"] = False
        self.assertFalse(ctx.execution_flags["streaming"])

    # --- Blocked mutations ---

    def test_request_id_immutable(self):
        ctx = self._ctx()
        with self.assertRaises(ExecutionContextMutationError) as cm:
            ctx.request_id = "new-id"
        self.assertEqual(cm.exception.field_name, "request_id")

    def test_timestamp_immutable(self):
        ctx = self._ctx()
        with self.assertRaises(ExecutionContextMutationError) as cm:
            ctx.timestamp = datetime.now()
        self.assertEqual(cm.exception.field_name, "timestamp")

    def test_persona_id_immutable(self):
        ctx = self._ctx()
        with self.assertRaises(ExecutionContextMutationError) as cm:
            ctx.persona_id = "OtherPersona@2.0"
        self.assertEqual(cm.exception.field_name, "persona_id")

    def test_cluster_id_immutable(self):
        ctx = ExecutionContextBuilder().from_ir(_cluster_ir())
        with self.assertRaises(ExecutionContextMutationError) as cm:
            ctx.cluster_id = "changed"
        self.assertEqual(cm.exception.field_name, "cluster_id")

    def test_assembly_id_immutable(self):
        ctx = ExecutionContextBuilder().from_ir(_assembly_ir())
        with self.assertRaises(ExecutionContextMutationError) as cm:
            ctx.assembly_id = "changed"
        self.assertEqual(cm.exception.field_name, "assembly_id")

    def test_mutation_error_is_execution_context_error_subclass(self):
        ctx = self._ctx()
        with self.assertRaises(ExecutionContextError):
            ctx.request_id = "x"


# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------


class TestLogging(unittest.TestCase):
    def _ctx(self) -> ExecutionContext:
        return ExecutionContextBuilder().from_ir(_persona_ir())

    def test_log_method_appends_to_logs(self):
        ctx = self._ctx()
        ctx.log("hello")
        self.assertIn("hello", ctx.logs)

    def test_log_method_accepts_executor_style_kwargs(self):
        ctx = self._ctx()
        ctx.log("msg", level="INFO", source="PersonaExecutor", category="persona")
        self.assertIn("msg", ctx.logs)

    def test_log_method_appends_multiple_messages(self):
        ctx = self._ctx()
        ctx.log("first")
        ctx.log("second")
        ctx.log("third")
        self.assertEqual(ctx.logs, ["first", "second", "third"])


# ---------------------------------------------------------------------------
# Integration — context propagated by reference
# ---------------------------------------------------------------------------


class TestContextIntegration(unittest.TestCase):
    def test_persona_executor_mutates_context_via_reference(self):
        """
        PersonaExecutor calls context.log(...).  Mutations on the context during
        execution must be visible on the original context object after the call
        returns — proving by-reference propagation (not a copy).
        """
        from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
        from chorais.runtime.persona_executor import PersonaExecutor

        backend = MockProviderBackend(response={"text": "resp"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(registry)

        ir = _persona_ir()
        ctx = ExecutionContextBuilder().from_ir(ir)
        self.assertEqual(ctx.logs, [])

        executor.execute(ir, "input", ctx)

        # Executor should have appended log entries via context.log(...)
        self.assertGreater(len(ctx.logs), 0)

    def test_cluster_executor_writes_metadata_on_shared_context(self):
        """ClusterExecutor sets metadata["cluster"] on the context in-place."""
        from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
        from chorais.runtime.cluster_executor import ClusterExecutor
        from chorais.runtime.persona_executor import PersonaExecutor

        backend = MockProviderBackend(response={"text": "resp"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")
        executor = ClusterExecutor(PersonaExecutor(registry))

        cluster_ir = _cluster_ir("MyCluster", "1.0")
        ctx = ExecutionContextBuilder().from_ir(cluster_ir)
        ctx.metadata["persona_irs"] = {
            "Worker@1.0": PersonaIR(
                name="Worker",
                version="1.0",
                cognition={},
                config={
                    "provider": StringIR("openai"),
                    "model": StringIR("gpt-4"),
                },
                profile="major",
            )
        }

        executor.execute(cluster_ir, "task", ctx)

        self.assertIn("cluster", ctx.metadata)
        self.assertEqual(ctx.metadata["cluster"]["name"], "MyCluster")

    def test_assembly_executor_writes_metadata_on_shared_context(self):
        """AssemblyExecutor sets metadata["assembly"] on the context in-place."""
        from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
        from chorais.runtime.assembly_executor import AssemblyExecutor
        from chorais.runtime.cluster_executor import ClusterExecutor
        from chorais.runtime.persona_executor import PersonaExecutor

        backend = MockProviderBackend(response={"text": "asm-resp"})
        registry = MockProviderRegistry()
        registry.register_backend("openai", backend, identity_version="1.0")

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
        asm_ir = AssemblyEffectiveIR(
            name="TestAssembly",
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

        ctx = ExecutionContextBuilder().from_ir(asm_ir)
        self.assertEqual(ctx.assembly_id, "TestAssembly@1.0")
        self.assertEqual(ctx.logs, [])

        persona_executor = PersonaExecutor(registry)
        executor = AssemblyExecutor(persona_executor, ClusterExecutor(persona_executor))
        executor.execute(asm_ir, "input", ctx)

        self.assertIn("assembly", ctx.metadata)
        self.assertEqual(ctx.metadata["assembly"]["name"], "TestAssembly")
        self.assertGreater(len(ctx.logs), 0)


if __name__ == "__main__":
    unittest.main()
