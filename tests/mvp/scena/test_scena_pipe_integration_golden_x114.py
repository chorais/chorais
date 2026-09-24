from __future__ import annotations

import unittest
from typing import Any

from chorais.runtime.scena_executor import ScenaExecutor
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin


class _FakeScenaRegistry:
    def __init__(self, run_id: str = "run-x114-int") -> None:
        self._run_id = run_id

    def get_entry(self, run_id: str):
        if run_id != self._run_id:
            raise KeyError(run_id)
        return type("Entry", (), {"metadata_extensions": {}})()

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target) -> None:
        del run_id, target


class _FakeHub(SnapshotAuthorityHubMixin):
    def __init__(self, run_id: str = "run-x114-int") -> None:
        self._init_snapshot_state(run_id)
        self.providers = {"provider.a": object()}
        self._registry = _FakeScenaRegistry(run_id)

    def get_scena(self, run_id: str):
        if run_id != self._run_id:
            raise KeyError(run_id)
        return object()

    def get_registry(self, category: str):
        if category == "scenas":
            return self._registry
        raise KeyError(category)

    def evaluate_scena_execution_envelope(self, **kwargs):
        del kwargs
        return ({"allowed": True}, {"trace": []})

    def get_pipe(self, name: str):
        if name == "adapter.decorate":
            def _decorate(value: Any, context=None, prefix: str = "", suffix: str = "") -> str:
                del context
                return f"{prefix}{value}{suffix}"

            return _decorate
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
        del context, node_descriptor
        return type(
            "MemoryWrite",
            (),
            {
                "operation": "write",
                "backend_name": "default",
                "payload": {"stored": str(value_payload)},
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


class TestScenaPipeIntegrationGoldenX114(unittest.TestCase):
    def test_scena_execution_integrates_pre_post_and_post_memory_pipes(self) -> None:
        executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )
        spec = {
            "run_id": "run-x114-int",
            "steps": [
                {
                    "id": "p1",
                    "kind": "provider",
                    "prompt": "  hello  ",
                    "pre_pipes": ["string.strip", "string.upper"],
                    "post_pipes": [{"name": "adapter.decorate", "args": {"prefix": "<", "suffix": ">"}}],
                    "bind": "pv",
                },
                {
                    "id": "m1",
                    "kind": "memory",
                    "operation": "read",
                    "depends_on": ["p1"],
                    "memory_backend": "default",
                    "post_memory_pipes": [
                        {"name": "list.first", "args": {}},
                        {"name": "adapter.decorate", "args": {"prefix": "[", "suffix": "]"}},
                    ],
                    "bind": "mv",
                },
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertEqual(result.outputs["p1"], "<provider:HELLO>")
        self.assertEqual(result.outputs["m1"], "[{'text': 'memory:<provider:HELLO>'}]")

        node_prov = result.node_results["p1"].provenance
        self.assertIn("pipe_chain", node_prov)
        self.assertIn("pipe_sequence", node_prov)

        trace_events = [event.get("metadata", {}).get("trace_event") for event in result.trace_events]
        self.assertIn("pipe_chain_start", trace_events)
        self.assertIn("pipe_step", trace_events)
        self.assertIn("pipe_chain_end", trace_events)

    def test_pipe_args_can_resolve_from_variables_and_upstream_outputs(self) -> None:
        executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )
        spec = {
            "run_id": "run-x114-int",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "foo",
                    "bind": "v1",
                },
                {
                    "id": "n2",
                    "kind": "provider",
                    "depends_on": ["n1"],
                    "pre_pipes": [
                        {
                            "name": "string.concat",
                            "args": {
                                "prefix": {"node": "n1"},
                                "suffix": "${var:sfx}",
                            },
                        }
                    ],
                    "bind": "v2",
                },
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {"sfx": "!"}})

        self.assertEqual(result.status, "success")
        self.assertIn("provider:provider:fooprovider:foo!", result.outputs["n2"])


if __name__ == "__main__":
    unittest.main()
