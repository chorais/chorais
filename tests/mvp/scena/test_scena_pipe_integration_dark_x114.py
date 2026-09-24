from __future__ import annotations

import unittest

from chorais.runtime.scena_executor import ScenaExecutor
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin


class _FakeScenaRegistry:
    def __init__(self, run_id: str = "run-x114-int-dark") -> None:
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
    def __init__(self, run_id: str = "run-x114-int-dark") -> None:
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


class TestScenaPipeIntegrationDarkX114(unittest.TestCase):
    def _executor(self) -> ScenaExecutor:
        return ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=_StubProviderEngine(),
            memory_engine=_StubMemoryEngine(),
        )

    def test_invalid_pipe_name_fails_node_without_governance_block(self) -> None:
        spec = {
            "run_id": "run-x114-int-dark",
            "steps": [
                {"id": "n1", "kind": "provider", "prompt": "x", "pre_pipes": ["unknown.pipe"], "bind": "v"}
            ],
        }

        with self.assertRaises(Exception):
            self._executor().execute_spec(spec, initial_context={"variables": {}})

    def test_pipe_argument_resolution_failure_marks_execution_failed(self) -> None:
        spec = {
            "run_id": "run-x114-int-dark",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "x",
                    "pre_pipes": [{"name": "string.concat", "args": {"suffix": "${var:missing}"}}],
                    "bind": "v",
                }
            ],
        }

        result = self._executor().execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertTrue(any(item.get("code") == "node_execution_failed" for item in result.diagnostics))
        self.assertFalse(any(item.get("code") == "governance_blocked" for item in result.diagnostics))

    def test_provider_backed_pipe_failure_is_non_governance_node_failure(self) -> None:
        spec = {
            "run_id": "run-x114-int-dark",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "x",
                    "pre_pipes": [{"name": "provider.pipe", "type": "provider", "args": {"prompt": "x"}}],
                    "bind": "v",
                }
            ],
        }

        result = self._executor().execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertFalse(any(item.get("code") == "governance_blocked" for item in result.diagnostics))

    def test_memory_backed_pipe_failure_is_non_governance_node_failure(self) -> None:
        spec = {
            "run_id": "run-x114-int-dark",
            "steps": [
                {
                    "id": "n1",
                    "kind": "memory",
                    "operation": "read",
                    "memory_backend": "default",
                    "post_memory_pipes": [{"name": "memory.lookup", "type": "memory", "args": {"query": "x"}}],
                    "bind": "v",
                }
            ],
        }

        result = self._executor().execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "failed")
        self.assertFalse(any(item.get("code") == "governance_blocked" for item in result.diagnostics))


if __name__ == "__main__":
    unittest.main()
