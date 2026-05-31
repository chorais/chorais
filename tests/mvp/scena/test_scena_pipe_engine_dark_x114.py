from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.scena_executor import (
    PipeArgumentResolutionError,
    PipeExecutionError,
    PipePolicyError,
    PipeTypeError,
    ScenaExecutor,
)


class _FakeHub:
    def __init__(self) -> None:
        self.providers = {"provider.a": object()}

    def get_pipe(self, name: str):
        if name == "adapter.fail":
            def _fail(value, context=None):
                del value, context
                raise RuntimeError("adapter boom")

            return _fail
        raise KeyError(name)


class _StubProviderEngine:
    def invoke(self, context, node_descriptor, prompt_payload, resolved_target=None):
        del context, node_descriptor, prompt_payload, resolved_target
        raise RuntimeError("provider pipe failed")


class _StubMemoryEngine:
    def read_for_node(self, context, node_descriptor, query_payload):
        del context, node_descriptor, query_payload
        raise RuntimeError("memory pipe failed")

    def write_from_node(self, context, node_descriptor, value_payload):
        del context, node_descriptor, value_payload
        raise RuntimeError("memory pipe failed")


class _StubPersonaExecutor:
    def execute(self, persona_ir, input_data, context):
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir, input_data, context):
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class TestScenaPipeEngineDarkX114(unittest.TestCase):
    def setUp(self) -> None:
        self.executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )
        self.context = ExecutionContext(
            request_id="req-x114-dark",
            timestamp=datetime.now(timezone.utc),
            persona_id=None,
            cluster_id=None,
            assembly_id=None,
            metadata={},
            provider_context=ProviderContext(provider_registry={"provider.a": object()}, provider_config={}),
            memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
            provider_info={},
        )
        self.state = {
            "run_id": "run-x114-dark",
            "logical_time": 0,
            "trace": [],
            "variables": {},
            "node_outputs": {},
        }
        self.node = {"id": "n1", "provider": "provider.a", "model": "model.a", "memory_backend": "default"}

    def test_invalid_pipe_name_raises_typed_pipe_execution_error(self) -> None:
        with self.assertRaises(PipeExecutionError):
            self.executor._execute_pipe_chain(
                [{"name": "string.nope", "pipe_type": "builtin", "args": {}}],
                "abc",
                self.context,
                self.node,
                dict(self.state),
                chain_name="pre_provider",
            )

    def test_invalid_pipe_argument_reference_raises_typed_resolution_error(self) -> None:
        with self.assertRaises(PipeArgumentResolutionError):
            self.executor._execute_pipe_chain(
                [{"name": "string.concat", "pipe_type": "builtin", "args": {"suffix": {"var": "missing"}}}],
                "abc",
                self.context,
                self.node,
                dict(self.state),
                chain_name="pre_provider",
            )

    def test_pipe_type_mismatch_raises_typed_pipe_type_error(self) -> None:
        with self.assertRaises(PipeTypeError):
            self.executor._execute_pipe_chain(
                [{"name": "list.length", "pipe_type": "builtin", "args": {}}],
                "not-a-list",
                self.context,
                self.node,
                dict(self.state),
                chain_name="pre_provider",
            )

    def test_pipe_recursive_reference_is_rejected(self) -> None:
        with self.assertRaises(PipeArgumentResolutionError):
            self.executor._execute_pipe_chain(
                [{"name": "string.concat", "pipe_type": "builtin", "args": {"suffix": "${pipe:0}"}}],
                "abc",
                self.context,
                self.node,
                dict(self.state),
                chain_name="pre_provider",
            )

    def test_provider_pipe_rejects_non_json_compatible_prompt_payload(self) -> None:
        with self.assertRaises(PipePolicyError):
            self.executor._execute_pipe_chain(
                [{"name": "provider.invoke", "pipe_type": "provider", "args": {"prompt": {"bad"}}}],
                "abc",
                self.context,
                self.node,
                dict(self.state),
                chain_name="pre_provider",
            )

    def test_memory_pipe_rejects_non_json_compatible_query_payload(self) -> None:
        with self.assertRaises(PipePolicyError):
            self.executor._execute_pipe_chain(
                [{"name": "memory.lookup", "pipe_type": "memory", "args": {"query": {"bad"}}}],
                "abc",
                self.context,
                self.node,
                dict(self.state),
                chain_name="post_provider",
            )


if __name__ == "__main__":
    unittest.main()
