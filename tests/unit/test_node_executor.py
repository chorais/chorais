"""
Unit tests for Task 6.5: NodeExecutor.

Tests verify:
- NodeExecutor can execute a node
- NodeExecutor prepares inputs correctly
- NodeExecutor retrieves backend from registry
- NodeExecutor calls backend.execute()
- NodeExecutor captures output in context
- NodeExecutor records events and logs
- NodeExecutor handles errors gracefully
- NodeExecutor extracts provider and model names
"""

import unittest
from typing import Any
from datetime import datetime

from chorais.execution.mock_engine import (
    MockProviderBackend as MockBackend,
    MockProviderRegistry as MockRegistry,
)
from chorais.execution.node_executor import NodeExecutor
from chorais.execution.registry import ProviderBackend
from chorais.execution.types import ExecutionContext, Event, ExecutionLogEntry
from chord.ir.types import NodeIR, StringIR, NumberIR


def _create_test_node(
    node_id: str = "test_node",
    provider: str = "openai",
    model: str = "gpt-4",
) -> NodeIR:
    """Helper to create a test NodeIR."""
    return NodeIR(
        id=node_id,
        using="persona@v1",
        args={"input": StringIR(value="test input")},
        routing={},
        providers={provider: StringIR(value=provider)},
        models={model: StringIR(value=model)},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


class TestNodeExecutor(unittest.TestCase):
    """Tests for NodeExecutor."""

    def setUp(self):
        """Set up test fixtures."""
        self.executor = NodeExecutor()
        self.context = ExecutionContext()
        self.registry = MockRegistry()

    def test_execute_node_success(self):
        """NodeExecutor successfully executes a node."""
        node = _create_test_node()
        backend = MockBackend({"result": "success"})
        self.registry.register_backend("openai", backend, identity_version="1.0")

        result = self.executor.execute_node(node, self.context, self.registry)

        self.assertEqual(result["result"], "success")
        self.assertEqual(backend.execution_count, 1)
        self.assertEqual(backend.last_model, "gpt-4")

    def test_node_output_recorded_in_context(self):
        """Node output is recorded in execution context."""
        node = _create_test_node(node_id="n1")
        backend = MockBackend({"output": "test_result"})
        self.registry.register_backend("openai", backend, identity_version="1.0")

        self.executor.execute_node(node, self.context, self.registry)

        self.assertTrue(self.context.has_node_output("n1"))
        output = self.context.get_node_output("n1")
        self.assertEqual(output["output"], "test_result")

    def test_execution_events_recorded(self):
        """Execution events are recorded in context."""
        node = _create_test_node()
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        self.executor.execute_node(node, self.context, self.registry)

        self.assertGreaterEqual(len(self.context.events), 2)
        event_types = [e.type for e in self.context.events]
        self.assertIn("node_started", event_types)
        self.assertIn("node_completed", event_types)

    def test_execution_logs_recorded(self):
        """Execution logs are recorded in context."""
        node = _create_test_node(node_id="n1")
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        self.executor.execute_node(node, self.context, self.registry)

        self.assertGreaterEqual(len(self.context.logs), 2)
        log_messages = [log.message for log in self.context.logs]
        self.assertTrue(any("Executing node" in msg for msg in log_messages))
        self.assertTrue(any("executed successfully" in msg for msg in log_messages))

    def test_node_execution_error_captured(self):
        """Node execution errors are captured in context."""
        node = _create_test_node()

        class FailingBackend(ProviderBackend):
            def execute(self, model: str, args: dict, context: ExecutionContext) -> Any:
                raise RuntimeError("Backend execution failed")

        backend = FailingBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        with self.assertRaises(RuntimeError):
            self.executor.execute_node(node, self.context, self.registry)

        # Error should be recorded in context
        self.assertTrue(self.context.has_node_error("test_node"))
        error = self.context.get_node_error("test_node")
        self.assertIsInstance(error, RuntimeError)
        self.assertIn("Backend execution failed", str(error))

    def test_node_failure_event_recorded(self):
        """Node failure events are recorded when execution fails."""
        node = _create_test_node()

        class FailingBackend(ProviderBackend):
            def execute(self, model: str, args: dict, context: ExecutionContext) -> Any:
                raise RuntimeError("Test error")

        self.registry.register_backend("openai", FailingBackend(), identity_version="1.0")

        with self.assertRaises(RuntimeError):
            self.executor.execute_node(node, self.context, self.registry)

        # Check for failure event
        event_types = [e.type for e in self.context.events]
        self.assertIn("node_failed", event_types)

    def test_node_failure_log_recorded(self):
        """Node failure logs are recorded when execution fails."""
        node = _create_test_node(node_id="n_fail")

        class FailingBackend(ProviderBackend):
            def execute(self, model: str, args: dict, context: ExecutionContext) -> Any:
                raise RuntimeError("Test error")

        self.registry.register_backend("openai", FailingBackend(), identity_version="1.0")

        with self.assertRaises(RuntimeError):
            self.executor.execute_node(node, self.context, self.registry)

        # Check for error log
        error_logs = [log for log in self.context.logs if log.level == "ERROR"]
        self.assertGreater(len(error_logs), 0)
        self.assertTrue(any("execution failed" in log.message for log in error_logs))

    def test_backend_context_access(self):
        """Backend has access to execution context."""
        node = _create_test_node()

        class ContextAccessBackend(ProviderBackend):
            def execute(self, model: str, args: dict, context: ExecutionContext) -> Any:
                context.set_memory("backend_accessed", True)
                return {"success": True}

        self.registry.register_backend("openai", ContextAccessBackend(), identity_version="1.0")
        self.executor.execute_node(node, self.context, self.registry)

        self.assertTrue(self.context.get_memory("backend_accessed"))

    def test_provider_not_found(self):
        """Execution fails if provider not registered."""
        node = _create_test_node(provider="unknown_provider")

        with self.assertRaises(ValueError):
            self.executor.execute_node(node, self.context, self.registry)

    def test_node_without_provider(self):
        """Execution fails if node has no provider specified."""
        node = NodeIR(
            id="no_provider_node",
            using="persona@v1",
            args={},
            routing={},
            providers={},  # No provider specified
            models={"gpt-4": StringIR(value="gpt-4")},
            execution={},
            memory={},
            generic_blocks={},
            hooks={},
            signals={},
        )

        with self.assertRaises(ValueError):
            self.executor.execute_node(node, self.context, self.registry)

    def test_node_without_model(self):
        """Execution fails if node has no model specified."""
        node = NodeIR(
            id="no_model_node",
            using="persona@v1",
            args={},
            routing={},
            providers={"openai": StringIR(value="openai")},
            models={},  # No model specified
            execution={},
            memory={},
            generic_blocks={},
            hooks={},
            signals={},
        )
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        with self.assertRaises(ValueError):
            self.executor.execute_node(node, self.context, self.registry)

    def test_multiple_nodes_executed_sequentially(self):
        """Multiple nodes can be executed sequentially."""
        node1 = _create_test_node(node_id="n1")
        node2 = _create_test_node(node_id="n2")

        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        result1 = self.executor.execute_node(node1, self.context, self.registry)
        result2 = self.executor.execute_node(node2, self.context, self.registry)

        self.assertTrue(self.context.has_node_output("n1"))
        self.assertTrue(self.context.has_node_output("n2"))
        self.assertEqual(backend.execution_count, 2)

    def test_different_providers_and_models(self):
        """NodeExecutor handles different providers and models."""
        node_openai = _create_test_node(node_id="n_openai", provider="openai", model="gpt-4")
        node_anthropic = _create_test_node(
            node_id="n_anthropic", provider="anthropic", model="claude-3"
        )

        backend_openai = MockBackend({"provider": "openai"})
        backend_anthropic = MockBackend({"provider": "anthropic"})

        self.registry.register_backend("openai", backend_openai, identity_version="1.0")
        self.registry.register_backend("anthropic", backend_anthropic, identity_version="1.0")

        result1 = self.executor.execute_node(node_openai, self.context, self.registry)
        result2 = self.executor.execute_node(node_anthropic, self.context, self.registry)

        self.assertEqual(result1["provider"], "openai")
        self.assertEqual(result2["provider"], "anthropic")
        self.assertEqual(backend_openai.last_model, "gpt-4")
        self.assertEqual(backend_anthropic.last_model, "claude-3")

    def test_node_inputs_prepared(self):
        """Node inputs are prepared and passed to backend."""
        node = _create_test_node(
            node_id="n_inputs",
            provider="openai",
        )
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        self.executor.execute_node(node, self.context, self.registry)

        # Check that args were passed to backend
        self.assertIsNotNone(backend.last_args)
        self.assertIn("arg_input", backend.last_args)

    def test_execution_start_timestamp(self):
        """Execution events have timestamps."""
        node = _create_test_node()
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        before = datetime.now()
        self.executor.execute_node(node, self.context, self.registry)
        after = datetime.now()

        # Check that events have timestamps
        for event in self.context.events:
            self.assertIsNotNone(event.timestamp)
            self.assertGreaterEqual(event.timestamp, before)
            self.assertLessEqual(event.timestamp, after)

    def test_logs_have_metadata(self):
        """Execution logs include metadata."""
        node = _create_test_node(node_id="n_meta")
        backend = MockBackend()
        self.registry.register_backend("openai", backend, identity_version="1.0")

        self.executor.execute_node(node, self.context, self.registry)

        # Check that logs have metadata
        for log in self.context.logs:
            self.assertIsNotNone(log.metadata)
            self.assertIn("node_id", log.metadata)


if __name__ == "__main__":
    unittest.main()
