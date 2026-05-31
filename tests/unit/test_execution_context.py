"""
Unit tests for Task 6.2: ExecutionContext.

Tests verify:
- Event dataclass structure and usage
- ExecutionLogEntry dataclass structure and usage
- ExecutionContext initialization and state
- ExecutionContext node output/error tracking
- ExecutionContext memory management
- ExecutionContext signal management
- ExecutionContext event and log recording
- ExecutionContext execution timing
- ExecutionContext helper methods
"""

import unittest
from datetime import datetime, timedelta

from chorais.execution.types import Event, ExecutionContext, ExecutionLogEntry


class TestEvent(unittest.TestCase):
    """Tests for Event dataclass."""

    def test_event_creation_minimal(self):
        """Can create an event with minimal fields."""
        now = datetime.now()
        event = Event(type="node_executed", timestamp=now)
        self.assertEqual(event.type, "node_executed")
        self.assertEqual(event.timestamp, now)
        self.assertIsNone(event.node)
        self.assertEqual(event.data, {})

    def test_event_creation_with_all_fields(self):
        """Can create an event with all fields."""
        now = datetime.now()
        event = Event(
            type="node_executed",
            timestamp=now,
            node="n1",
            data={"result": "success"},
        )
        self.assertEqual(event.type, "node_executed")
        self.assertEqual(event.node, "n1")
        self.assertEqual(event.data["result"], "success")


class TestExecutionLogEntry(unittest.TestCase):
    """Tests for ExecutionLogEntry dataclass."""

    def test_log_entry_creation_minimal(self):
        """Can create a log entry with minimal fields."""
        now = datetime.now()
        entry = ExecutionLogEntry(
            level="INFO",
            timestamp=now,
            message="Test message",
        )
        self.assertEqual(entry.level, "INFO")
        self.assertEqual(entry.message, "Test message")
        self.assertIsNone(entry.source)
        self.assertEqual(entry.metadata, {})

    def test_log_entry_creation_with_all_fields(self):
        """Can create a log entry with all fields."""
        now = datetime.now()
        entry = ExecutionLogEntry(
            level="ERROR",
            timestamp=now,
            message="Error occurred",
            source="node_executor",
            metadata={"node_id": "n1", "error_code": 42},
        )
        self.assertEqual(entry.level, "ERROR")
        self.assertEqual(entry.source, "node_executor")
        self.assertEqual(entry.metadata["node_id"], "n1")


class TestExecutionContext(unittest.TestCase):
    """Tests for ExecutionContext dataclass."""

    def test_execution_context_creation(self):
        """Can create an ExecutionContext with default values."""
        ctx = ExecutionContext()
        self.assertEqual(ctx.node_outputs, {})
        self.assertEqual(ctx.node_errors, {})
        self.assertEqual(ctx.memory, {})
        self.assertEqual(ctx.signals, {})
        self.assertEqual(ctx.events, [])
        self.assertEqual(ctx.logs, [])
        self.assertEqual(ctx.metadata, {})
        self.assertIsNone(ctx.start_time)
        self.assertIsNone(ctx.end_time)

    def test_node_output_recording(self):
        """Can record and retrieve node outputs."""
        ctx = ExecutionContext()
        ctx.record_node_output("n1", {"result": "success"})
        ctx.record_node_output("n2", ["a", "b", "c"])

        self.assertEqual(ctx.get_node_output("n1"), {"result": "success"})
        self.assertEqual(ctx.get_node_output("n2"), ["a", "b", "c"])
        self.assertTrue(ctx.has_node_output("n1"))
        self.assertTrue(ctx.has_node_output("n2"))
        self.assertFalse(ctx.has_node_output("n3"))

    def test_node_output_missing_raises(self):
        """Retrieving missing node output raises KeyError."""
        ctx = ExecutionContext()
        with self.assertRaises(KeyError):
            ctx.get_node_output("nonexistent")

    def test_node_error_recording(self):
        """Can record and retrieve node errors."""
        ctx = ExecutionContext()
        error1 = ValueError("Test error 1")
        error2 = RuntimeError("Test error 2")

        ctx.record_node_error("n1", error1)
        ctx.record_node_error("n2", error2)

        self.assertIs(ctx.get_node_error("n1"), error1)
        self.assertIs(ctx.get_node_error("n2"), error2)
        self.assertTrue(ctx.has_node_error("n1"))
        self.assertFalse(ctx.has_node_error("n3"))
        self.assertIsNone(ctx.get_node_error("n3"))

    def test_memory_operations(self):
        """Can set and get execution memory."""
        ctx = ExecutionContext()
        ctx.set_memory("var1", 42)
        ctx.set_memory("var2", "value")
        ctx.set_memory("var3", [1, 2, 3])

        self.assertEqual(ctx.get_memory("var1"), 42)
        self.assertEqual(ctx.get_memory("var2"), "value")
        self.assertEqual(ctx.get_memory("var3"), [1, 2, 3])
        self.assertIsNone(ctx.get_memory("nonexistent"))
        self.assertEqual(ctx.get_memory("nonexistent", "default"), "default")

    def test_signal_operations(self):
        """Can set and get signals."""
        ctx = ExecutionContext()
        ctx.set_signal("ready", True)
        ctx.set_signal("count", 5)
        ctx.set_signal("status", "pending")

        self.assertEqual(ctx.get_signal("ready"), True)
        self.assertEqual(ctx.get_signal("count"), 5)
        self.assertEqual(ctx.get_signal("status"), "pending")
        self.assertIsNone(ctx.get_signal("nonexistent"))
        self.assertEqual(ctx.get_signal("nonexistent", False), False)

    def test_event_recording(self):
        """Can record and retrieve events."""
        ctx = ExecutionContext()
        now = datetime.now()

        event1 = Event(type="node_executed", timestamp=now, node="n1")
        event2 = Event(type="route_selected", timestamp=now, node="n2", data={"route": "error"})

        ctx.record_event(event1)
        ctx.record_event(event2)

        self.assertEqual(len(ctx.events), 2)
        self.assertIs(ctx.events[0], event1)
        self.assertIs(ctx.events[1], event2)

    def test_log_recording(self):
        """Can record and retrieve logs."""
        ctx = ExecutionContext()
        now = datetime.now()

        log1 = ExecutionLogEntry(level="INFO", timestamp=now, message="Starting execution")
        log2 = ExecutionLogEntry(level="ERROR", timestamp=now, message="Node n1 failed")

        ctx.add_log(log1)
        ctx.add_log(log2)

        self.assertEqual(len(ctx.logs), 2)
        self.assertIs(ctx.logs[0], log1)
        self.assertIs(ctx.logs[1], log2)

    def test_execution_timing(self):
        """Can track execution timing."""
        ctx = ExecutionContext()
        start = datetime.now()
        ctx.start_time = start

        # Initially executing
        self.assertTrue(ctx.is_executing())

        # Complete execution
        end = start + timedelta(milliseconds=100)
        ctx.mark_complete(end)

        self.assertFalse(ctx.is_executing())
        self.assertEqual(ctx.end_time, end)
        duration = ctx.get_execution_duration()
        self.assertIsNotNone(duration)
        self.assertAlmostEqual(duration, 0.1, places=2)

    def test_execution_duration_incomplete(self):
        """Execution duration is None if not complete."""
        ctx = ExecutionContext()
        self.assertIsNone(ctx.get_execution_duration())

        ctx.start_time = datetime.now()
        self.assertIsNone(ctx.get_execution_duration())

    def test_mark_complete_without_end_time(self):
        """mark_complete() uses current time if not provided."""
        ctx = ExecutionContext()
        ctx.start_time = datetime.now()
        before_mark = datetime.now()
        ctx.mark_complete()
        after_mark = datetime.now()

        self.assertIsNotNone(ctx.end_time)
        self.assertGreaterEqual(ctx.end_time, before_mark)
        self.assertLessEqual(ctx.end_time, after_mark)

    def test_metadata_operations(self):
        """Can track execution metadata."""
        ctx = ExecutionContext()
        ctx.metadata["nodes_executed"] = 5
        ctx.metadata["duration_ms"] = 123
        ctx.metadata["engine_type"] = "sync"

        self.assertEqual(ctx.metadata["nodes_executed"], 5)
        self.assertEqual(len(ctx.metadata), 3)

    def test_complex_state_scenario(self):
        """Test realistic execution scenario."""
        ctx = ExecutionContext()
        start = datetime.now()
        ctx.start_time = start

        # Execute some nodes
        ctx.record_node_output("n1", {"value": 42})
        ctx.record_node_output("n2", {"computed": True})

        # Set up memory
        ctx.set_memory("accumulator", 0)
        ctx.set_memory("accumulator", 42)

        # Set signals
        ctx.set_signal("processing", True)
        ctx.set_signal("processing", False)

        # Record events
        ctx.record_event(
            Event(
                type="node_executed",
                timestamp=datetime.now(),
                node="n1",
                data={"status": "success"},
            )
        )

        # Record logs
        ctx.add_log(
            ExecutionLogEntry(
                level="INFO",
                timestamp=datetime.now(),
                message="Execution completed",
            )
        )

        # Complete execution
        end = start + timedelta(seconds=1)
        ctx.mark_complete(end)

        # Verify final state
        self.assertEqual(len(ctx.node_outputs), 2)
        self.assertEqual(len(ctx.events), 1)
        self.assertEqual(len(ctx.logs), 1)
        self.assertEqual(ctx.get_memory("accumulator"), 42)
        self.assertEqual(ctx.get_signal("processing"), False)
        self.assertAlmostEqual(ctx.get_execution_duration(), 1.0, places=2)

    def test_multiple_errors_same_node(self):
        """Latest error overwrites previous error for same node."""
        ctx = ExecutionContext()
        error1 = ValueError("First error")
        error2 = ValueError("Second error")

        ctx.record_node_error("n1", error1)
        ctx.record_node_error("n1", error2)

        self.assertIs(ctx.get_node_error("n1"), error2)
        self.assertEqual(len(ctx.node_errors), 1)

    def test_independent_state_instances(self):
        """Each ExecutionContext instance has independent state."""
        ctx1 = ExecutionContext()
        ctx2 = ExecutionContext()

        ctx1.record_node_output("n1", "value1")
        ctx2.record_node_output("n1", "value2")

        self.assertEqual(ctx1.get_node_output("n1"), "value1")
        self.assertEqual(ctx2.get_node_output("n1"), "value2")
        self.assertNotEqual(ctx1.node_outputs, ctx2.node_outputs)


if __name__ == "__main__":
    unittest.main()
