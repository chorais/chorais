from __future__ import annotations

import unittest
from datetime import datetime, timezone
from typing import Any

from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.scena_executor import ScenaExecutor


class _FakeHub:
    def __init__(self) -> None:
        self.providers = {"provider.a": object()}

    def get_pipe(self, name: str):
        if name == "adapter.wrap":
            def _wrap(value: Any, context=None, prefix: str = "", suffix: str = "") -> str:
                del context
                return f"{prefix}{value}{suffix}"

            return _wrap
        raise KeyError(name)


class _StubProviderEngine:
    def invoke(self, context, node_descriptor, prompt_payload, resolved_target=None):
        del context, node_descriptor, resolved_target
        return type(
            "ProviderResult",
            (),
            {
                "output_text": f"provider:{prompt_payload}",
                "provider_name": "provider.a",
                "model_name": "model.a",
                "diagnostics": [],
                "retry_attempts": 0,
                "retry_metadata": {},
                "fallback_chain": [],
                "fallbacks_used": [],
            },
        )()


class _StubMemoryEngine:
    def read_for_node(self, context, node_descriptor, query_payload):
        del context, node_descriptor
        return type(
            "MemoryRead",
            (),
            {
                "operation": "read",
                "backend_name": "default",
                "payload": [{"text": f"memory:{query_payload}"}],
                "provenance": {},
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context, node_descriptor, value_payload):
        del context, node_descriptor, value_payload
        return type(
            "MemoryWrite",
            (),
            {
                "operation": "write",
                "backend_name": "default",
                "payload": {"ok": True},
                "provenance": {},
                "diagnostics": [],
            },
        )()


class _StubPersonaExecutor:
    def execute(self, persona_ir, input_data, context):
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir, input_data, context):
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class TestScenaPipeEngineGoldenX114(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )
        self.context = ExecutionContext(
            request_id="req-x114-engine",
            timestamp=datetime.now(timezone.utc),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            metadata={},
            provider_context=ProviderContext(provider_registry={"provider.a": object()}, provider_config={}),
            memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
            provider_info={},
        )

    def test_deterministic_builtin_pipe_chain_and_argument_resolution(self) -> None:
        state = {
            "run_id": "run-x114-a",
            "logical_time": 0,
            "trace": [],
            "variables": {"suffix": "!"},
            "node_outputs": {"n0": "hello"},
        }
        node = {"id": "n1"}
        chain = [
            {"name": "string.strip", "pipe_type": "builtin", "args": {}},
            {"name": "string.upper", "pipe_type": "builtin", "args": {}},
            {
                "name": "string.concat",
                "pipe_type": "builtin",
                "args": {"suffix": {"var": "suffix"}, "prefix": {"node": "n0"}},
            },
            {
                "name": "adapter.wrap",
                "pipe_type": "adapter",
                "adapter": _FakeHub().get_pipe("adapter.wrap"),
                "args": {"prefix": "[", "suffix": "]"},
            },
        ]

        output, record = self.executor._execute_pipe_chain(chain, "  world ", self.context, node, state, chain_name="pre_provider")

        self.assertEqual(output, "[helloWORLD!]")
        self.assertEqual(record["outcome"], "success")
        self.assertEqual([step["pipe_name"] for step in record["steps"]], ["string.strip", "string.upper", "string.concat", "adapter.wrap"])

    def test_provider_backed_pipe_and_memory_backed_pipe(self) -> None:
        state = {
            "run_id": "run-x114-b",
            "logical_time": 0,
            "trace": [],
            "variables": {},
            "node_outputs": {},
        }
        node = {"id": "n1", "provider": "provider.a", "model": "model.a", "memory_backend": "default"}

        provider_chain = [
            {
                "name": "provider.pipe",
                "pipe_type": "provider",
                "args": {"prompt": "ping", "provider": "provider.a", "model": "model.a"},
            }
        ]
        provider_output, _ = self.executor._execute_pipe_chain(provider_chain, "ignored", self.context, node, state, chain_name="post_provider")

        memory_chain = [
            {
                "name": "memory.lookup",
                "pipe_type": "memory",
                "args": {"operation": "read", "query": "topic"},
            }
        ]
        memory_output, _ = self.executor._execute_pipe_chain(memory_chain, "ignored", self.context, node, state, chain_name="post_memory")

        self.assertEqual(provider_output, "provider:ping")
        self.assertEqual(memory_output, [{"text": "memory:topic"}])

    def test_pipe_trace_events_are_emitted_with_required_metadata(self) -> None:
        state = {
            "run_id": "run-x114-c",
            "logical_time": 0,
            "trace": [],
            "variables": {},
            "node_outputs": {},
        }
        node = {"id": "n1"}
        chain = [{"name": "string.upper", "pipe_type": "builtin", "args": {}}]

        _, _ = self.executor._execute_pipe_chain(chain, "abc", self.context, node, state, chain_name="pre_provider")

        trace_events = [item.get("metadata", {}).get("trace_event") for item in state["trace"]]
        self.assertIn("pipe_chain_start", trace_events)
        self.assertIn("pipe_step", trace_events)
        self.assertIn("pipe_chain_end", trace_events)


if __name__ == "__main__":
    unittest.main()
