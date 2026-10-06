"""
Tests for memory read/write/update/clear semantics (Task 6.9).

Tests:
- MemoryStore primitive operations: read, write, update, clear
- apply_pre_execution: read ops surfaced before node runs
- apply_post_execution: write/update/clear ops applied after node runs
- apply_pre_execution skips non-read ops; apply_post_execution skips read ops
- Audit trail: memory_read/write/update/clear events recorded in context
- Counter tracking: reads/writes/updates/clears_performed
- MemoryOperationError raised for invalid op names and non-StringIR values
- SyncExecutionEngine integration: memory ops wired into execution lifecycle
"""

import unittest
from datetime import datetime
from typing import Any

from chorais.execution.memory_store import MemoryOperationError, MemoryStore
from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.sync_engine import SyncExecutionEngine
from chorais.execution.types import ExecutionContext
from chord.ir.types import (
    BooleanIR,
    AssemblyEffectiveIR,
    NodeIR,
    NormalizedGraph,
    NumberIR,
    StringIR,
)


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------

def _make_context(**memory_init) -> ExecutionContext:
    ctx = ExecutionContext()
    for k, v in memory_init.items():
        ctx.set_memory(k, v)
    return ctx


def _node(node_id: str, memory: dict | None = None) -> NodeIR:
    return NodeIR(
        id=node_id,
        using="persona@v1",
        args={},
        routing={},
        providers={"openai": StringIR(value="openai")},
        models={"gpt-4": StringIR(value="gpt-4")},
        execution={},
        memory=memory or {},
        generic_blocks={},
        hooks={},
        signals={},
    )


def _make_ir(
    nodes: list[str],
    node_memory: dict[str, dict] | None = None,
    name: str = "test",
) -> AssemblyEffectiveIR:
    """Build a minimal AssemblyEffectiveIR for integration tests."""
    node_memory = node_memory or {}
    node_irs = {
        nid: NodeIR(
            id=nid,
            using="persona@v1",
            args={},
            routing={},
            providers={"openai": StringIR(value="openai")},
            models={"gpt-4": StringIR(value="gpt-4")},
            execution={},
            memory=node_memory.get(nid, {}),
            generic_blocks={},
            hooks={},
            signals={},
        )
        for nid in nodes
    }
    graph = NormalizedGraph(
        nodes=nodes,
        edges=[],
        event_routes=[],
        error_routes=[],
        adjacency={n: [] for n in nodes},
        reverse_adjacency={n: [] for n in nodes},
    )
    return AssemblyEffectiveIR(
        name=name,
        version="1.0.0",
        description="Test",
        metadata={},
        inputs={},
        outputs={},
        uses={},
        nodes=node_irs,
        graph=graph,
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


# ---------------------------------------------------------------------------
# Unit tests — MemoryStore primitives
# ---------------------------------------------------------------------------

class TestMemoryStorePrimitives(unittest.TestCase):
    def setUp(self):
        self.store = MemoryStore()
        self.ctx = _make_context()

    def test_initial_counters(self):
        self.assertEqual(self.store.reads_performed, 0)
        self.assertEqual(self.store.writes_performed, 0)
        self.assertEqual(self.store.updates_performed, 0)
        self.assertEqual(self.store.clears_performed, 0)

    def test_read_returns_present_value(self):
        self.ctx.set_memory("greeting", "hello")
        self.assertEqual(self.store.read(self.ctx, "greeting"), "hello")

    def test_read_missing_key_returns_none(self):
        self.assertIsNone(self.store.read(self.ctx, "missing"))

    def test_write_sets_value(self):
        self.store.write(self.ctx, "slot", "value")
        self.assertEqual(self.ctx.get_memory("slot"), "value")

    def test_write_increments_counter(self):
        self.store.write(self.ctx, "slot", "value")
        self.assertEqual(self.store.writes_performed, 1)

    def test_write_overwrites_existing(self):
        self.ctx.set_memory("slot", "old")
        self.store.write(self.ctx, "slot", "new")
        self.assertEqual(self.ctx.get_memory("slot"), "new")

    def test_update_merges_dicts(self):
        self.ctx.set_memory("slot", {"a": 1, "b": 2})
        self.store.update(self.ctx, "slot", {"b": 99, "c": 3})
        self.assertEqual(self.ctx.get_memory("slot"), {"a": 1, "b": 99, "c": 3})

    def test_update_overwrites_scalar(self):
        self.ctx.set_memory("slot", "old")
        self.store.update(self.ctx, "slot", "new")
        self.assertEqual(self.ctx.get_memory("slot"), "new")

    def test_update_increments_counter(self):
        self.store.update(self.ctx, "slot", "value")
        self.assertEqual(self.store.updates_performed, 1)

    def test_clear_removes_key(self):
        self.ctx.set_memory("slot", "value")
        self.store.clear(self.ctx, "slot")
        self.assertIsNone(self.ctx.get_memory("slot"))

    def test_clear_missing_key_is_noop(self):
        # Should not raise
        self.store.clear(self.ctx, "nonexistent")

    def test_clear_increments_counter(self):
        self.store.clear(self.ctx, "slot")
        self.assertEqual(self.store.clears_performed, 1)


# ---------------------------------------------------------------------------
# Unit tests — apply_pre_execution
# ---------------------------------------------------------------------------

class TestApplyPreExecution(unittest.TestCase):
    def setUp(self):
        self.store = MemoryStore()
        self.ctx = _make_context(greet="hello", count=42)

    def test_returns_dict_of_read_values(self):
        node = _node("n1", memory={"greet": StringIR(value="read")})
        result = self.store.apply_pre_execution(node, self.ctx)
        self.assertEqual(result, {"greet": "hello"})

    def test_missing_slot_returns_none_in_dict(self):
        node = _node("n1", memory={"absent": StringIR(value="read")})
        result = self.store.apply_pre_execution(node, self.ctx)
        self.assertEqual(result, {"absent": None})

    def test_increments_reads_performed(self):
        node = _node("n1", memory={
            "greet": StringIR(value="read"),
            "count": StringIR(value="read"),
        })
        self.store.apply_pre_execution(node, self.ctx)
        self.assertEqual(self.store.reads_performed, 2)

    def test_skips_write_update_clear(self):
        node = _node("n1", memory={
            "a": StringIR(value="write"),
            "b": StringIR(value="update"),
            "c": StringIR(value="clear"),
        })
        result = self.store.apply_pre_execution(node, self.ctx)
        self.assertEqual(result, {})
        self.assertEqual(self.store.reads_performed, 0)

    def test_stores_reads_in_context_metadata(self):
        node = _node("n1", memory={"greet": StringIR(value="read")})
        self.store.apply_pre_execution(node, self.ctx)
        self.assertIn("memory_reads", self.ctx.metadata)
        self.assertEqual(self.ctx.metadata["memory_reads"]["n1"]["greet"], "hello")

    def test_records_memory_read_event(self):
        node = _node("n1", memory={"greet": StringIR(value="read")})
        self.store.apply_pre_execution(node, self.ctx)
        events = [e for e in self.ctx.events if e.type == "memory_read"]
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].node, "n1")
        self.assertEqual(events[0].data["slot"], "greet")
        self.assertTrue(events[0].data["found"])

    def test_no_metadata_entry_when_no_reads(self):
        node = _node("n1", memory={})
        self.store.apply_pre_execution(node, self.ctx)
        self.assertNotIn("memory_reads", self.ctx.metadata)


# ---------------------------------------------------------------------------
# Unit tests — apply_post_execution
# ---------------------------------------------------------------------------

class TestApplyPostExecution(unittest.TestCase):
    def setUp(self):
        self.store = MemoryStore()
        self.ctx = _make_context()
        self.output = {"result": "42"}

    def test_write_stores_node_output(self):
        node = _node("n1", memory={"result_slot": StringIR(value="write")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        self.assertEqual(self.ctx.get_memory("result_slot"), self.output)

    def test_write_increments_counter(self):
        node = _node("n1", memory={"slot": StringIR(value="write")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        self.assertEqual(self.store.writes_performed, 1)

    def test_update_merges_dicts(self):
        self.ctx.set_memory("slot", {"a": 1})
        node = _node("n1", memory={"slot": StringIR(value="update")})
        self.store.apply_post_execution(node, self.ctx, {"b": 2})
        self.assertEqual(self.ctx.get_memory("slot"), {"a": 1, "b": 2})

    def test_update_increments_counter(self):
        node = _node("n1", memory={"slot": StringIR(value="update")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        self.assertEqual(self.store.updates_performed, 1)

    def test_clear_removes_key(self):
        self.ctx.set_memory("slot", "old_value")
        node = _node("n1", memory={"slot": StringIR(value="clear")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        self.assertIsNone(self.ctx.get_memory("slot"))

    def test_clear_increments_counter(self):
        node = _node("n1", memory={"slot": StringIR(value="clear")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        self.assertEqual(self.store.clears_performed, 1)

    def test_skips_read_op(self):
        node = _node("n1", memory={"slot": StringIR(value="read")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        self.assertEqual(self.store.writes_performed, 0)
        self.assertEqual(self.store.updates_performed, 0)
        self.assertEqual(self.store.clears_performed, 0)

    def test_records_memory_write_event(self):
        node = _node("n1", memory={"slot": StringIR(value="write")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        events = [e for e in self.ctx.events if e.type == "memory_write"]
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].node, "n1")
        self.assertEqual(events[0].data["slot"], "slot")

    def test_records_memory_update_event(self):
        node = _node("n1", memory={"slot": StringIR(value="update")})
        self.store.apply_post_execution(node, self.ctx, self.output)
        events = [e for e in self.ctx.events if e.type == "memory_update"]
        self.assertEqual(len(events), 1)

    def test_records_memory_clear_event(self):
        self.ctx.set_memory("slot", "v")
        node = _node("n1", memory={"slot": StringIR(value="clear")})
        self.store.apply_post_execution(node, self.ctx, None)
        events = [e for e in self.ctx.events if e.type == "memory_clear"]
        self.assertEqual(len(events), 1)


# ---------------------------------------------------------------------------
# Unit tests — MemoryOperationError
# ---------------------------------------------------------------------------

class TestMemoryOperationError(unittest.TestCase):
    def setUp(self):
        self.store = MemoryStore()
        self.ctx = _make_context()

    def test_invalid_op_name_raises(self):
        node = _node("n1", memory={"slot": StringIR(value="explode")})
        with self.assertRaises(MemoryOperationError) as cm:
            self.store.apply_pre_execution(node, self.ctx)
        self.assertEqual(cm.exception.node_id, "n1")
        self.assertEqual(cm.exception.slot, "slot")

    def test_non_string_ir_raises(self):
        node = _node("n1", memory={"slot": NumberIR(value=42)})
        with self.assertRaises(MemoryOperationError) as cm:
            self.store.apply_pre_execution(node, self.ctx)
        self.assertEqual(cm.exception.node_id, "n1")
        self.assertEqual(cm.exception.slot, "slot")

    def test_error_message_contains_details(self):
        node = _node("n1", memory={"slot": StringIR(value="bad_op")})
        with self.assertRaises(MemoryOperationError) as cm:
            self.store.apply_pre_execution(node, self.ctx)
        self.assertIn("bad_op", str(cm.exception))


# ---------------------------------------------------------------------------
# Integration tests — SyncExecutionEngine
# ---------------------------------------------------------------------------

class TestMemoryStoreIntegration(unittest.TestCase):
    """End-to-end tests with a real SyncExecutionEngine."""

    def _run(
        self,
        nodes: list[str],
        node_memory: dict[str, dict] | None = None,
        backend: MockBackend | None = None,
        initial_memory: dict | None = None,
    ):
        backend = backend or MockBackend()
        registry = MockRegistry(backend)
        engine = SyncExecutionEngine(registry)
        ir = _make_ir(nodes, node_memory=node_memory)
        if initial_memory:
            # We need to pre-seed the engine's context — but the engine
            # creates its own context in run().  We test pre-seeding by
            # passing a custom assembly IR whose effective memory seeds the
            # store.  Since AssemblyEffectiveIR.memory is just metadata,
            # instead we verify via a "clear" on a slot that was pre-seeded
            # through a previous write.
            pass
        return engine, ir

    def test_write_stores_output_in_context_memory(self):
        backend = MockBackend(response={"answer": 42})
        registry = MockRegistry(backend)
        engine = SyncExecutionEngine(registry)
        ir = _make_ir(["n1"], node_memory={"n1": {"result": StringIR(value="write")}})
        result = engine.run(ir)
        self.assertEqual(result.status, "success")
        # Memory operations are logged as log entries with category="memory"
        memory_logs = [log for log in result.logs if log.category == "memory" and log.action == "write"]
        self.assertEqual(len(memory_logs), 1)
        self.assertEqual(memory_logs[0].metadata.get("slot"), "result")

    def test_read_before_execution_stored_in_metadata(self):
        """A read op emits a memory_read event even if the slot is empty."""
        backend = MockBackend()
        registry = MockRegistry(backend)
        engine = SyncExecutionEngine(registry)
        ir = _make_ir(["n1"], node_memory={"n1": {"ctx_slot": StringIR(value="read")}})
        result = engine.run(ir)
        self.assertEqual(result.status, "success")
        read_logs = [log for log in result.logs if log.category == "memory" and log.action == "read"]
        self.assertEqual(len(read_logs), 1)
        self.assertEqual(read_logs[0].metadata.get("slot"), "ctx_slot")

    def test_clear_op_emits_event(self):
        backend = MockBackend()
        registry = MockRegistry(backend)
        engine = SyncExecutionEngine(registry)
        ir = _make_ir(["n1"], node_memory={"n1": {"old_slot": StringIR(value="clear")}})
        result = engine.run(ir)
        self.assertEqual(result.status, "success")
        clear_logs = [log for log in result.logs if log.category == "memory" and log.action == "clear"]
        self.assertEqual(len(clear_logs), 1)

    def test_no_post_execution_memory_events_on_node_failure(self):
        """Write/update/clear must not fire when the node fails."""
        backend = MockBackend(should_fail=True)
        registry = MockRegistry(backend)
        engine = SyncExecutionEngine(registry)
        ir = _make_ir(["n1"], node_memory={"n1": {"slot": StringIR(value="write")}})
        result = engine.run(ir)
        self.assertEqual(result.status, "failure")
        write_logs = [log for log in result.logs if log.category == "memory" and log.action == "write"]
        self.assertEqual(len(write_logs), 0)

    def test_update_op_emits_event(self):
        backend = MockBackend(response={"x": 1})
        registry = MockRegistry(backend)
        engine = SyncExecutionEngine(registry)
        ir = _make_ir(["n1"], node_memory={"n1": {"state": StringIR(value="update")}})
        result = engine.run(ir)
        self.assertEqual(result.status, "success")
        update_logs = [log for log in result.logs if log.category == "memory" and log.action == "update"]
        self.assertEqual(len(update_logs), 1)


if __name__ == "__main__":
    unittest.main()
