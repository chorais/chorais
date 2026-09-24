from __future__ import annotations

import unittest
from datetime import datetime, timezone
from unittest.mock import patch

from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.errors import ProviderInvocationRuntimeError
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.runtime.scena_invocation import ProviderInvocationEngine, ProviderInvocationResult
from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin


class _CodedProviderInvocationError(ProviderInvocationRuntimeError):
    """Test-side provider error carrying the retryable kind as error_code.

    ``_retry_allowed_for_error`` matches retry_on codes against error_code /
    error_type / class name; the runtime contract is coded-error based, so the
    test encodes the kind via the code rather than the message.
    """

    def __init__(self, error_code: str) -> None:
        super().__init__(error_code)
        self.error_code = error_code
        self.error_type = error_code


class _FakeScenaRegistry:
    def __init__(self, run_id: str = "run-x113") -> None:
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
    def __init__(self, run_id: str = "run-x113") -> None:
        self._init_snapshot_state(run_id)
        self.providers = {"provider.context": object(), "provider.fallback": object()}
        self._registry = _FakeScenaRegistry(run_id)

    def get_scena(self, run_id: str):
        if run_id != "run-x113":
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


class _StubPersonaExecutor:
    def execute(self, persona_ir, input_data, context):
        del persona_ir, context
        return type("PersonaResult", (), {"output": str(input_data), "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir, input_data, context):
        del cluster_ir, context
        return type("ClusterResult", (), {"output": str(input_data), "logs": []})()


class _StubMemoryEngine:
    def read_for_node(self, context, node_descriptor, query_payload):
        del context, node_descriptor, query_payload
        return type("MemoryRead", (), {"backend_name": "default", "payload": [], "diagnostics": [], "provenance": {}})()

    def write_from_node(self, context, node_descriptor, value_payload):
        del context, node_descriptor, value_payload
        return type("MemoryWrite", (), {"backend_name": "default", "payload": {}, "diagnostics": [], "provenance": {}})()


class _CapturingProviderEngine:
    def __init__(self) -> None:
        self.last_descriptor = {}

    def invoke(self, context, node_descriptor, prompt_payload, resolved_target=None):
        del context, prompt_payload, resolved_target
        self.last_descriptor = dict(node_descriptor)
        return ProviderInvocationResult(
            output_text="ok",
            provider_name="provider.context",
            model_name="model.context",
            retry_attempts=1,
            retry_metadata={"max_attempts": 2, "events": [{"attempt": 1}]},
            fallbacks_used=["provider.fallback"],
            fallback_chain=["provider.fallback"],
            diagnostics=[],
        )


class TestScenaProviderPolicyGoldenX113(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        return ExecutionContext(
            request_id="req-x113",
            timestamp=datetime.now(timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            metadata={"runtime": {"provider": "provider.context", "model": "model.context"}},
            provider_context=ProviderContext(provider_registry={"provider.context": object(), "provider.fallback": object()}, provider_config={}),
            memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
            provider_info={},
        )

    def test_retry_backoff_policy_records_retry_metadata(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        context = self._context()

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.context"):
            with patch(
                "chorais.runtime.scena_invocation.invoke_provider",
                side_effect=[
                    _CodedProviderInvocationError("provider_econnreset"),
                    _CodedProviderInvocationError("provider_econnreset"),
                    type("ProviderResponse", (), {"output_text": "ok", "provider_name": "provider.context", "model_name": "model.context", "metadata": {}})(),
                ],
            ) as mock_invoke:
                result = engine.invoke(
                    context,
                    node_descriptor={
                        "id": "n1",
                        "retry_policy": {
                            "max_attempts": 3,
                            "backoff_strategy": "linear",
                            "retry_on": ["provider_econnreset"],
                        },
                    },
                    prompt_payload="hello",
                )

        self.assertEqual(result.output_text, "ok")
        self.assertEqual(result.retry_attempts, 2)
        self.assertEqual(result.retry_metadata["max_attempts"], 3)
        self.assertEqual(len(result.retry_metadata["events"]), 2)
        self.assertEqual(mock_invoke.call_count, 3)

    def test_retry_backoff_policy_happy_path(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        context = self._context()

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.context"):
            with patch(
                "chorais.runtime.scena_invocation.invoke_provider",
                side_effect=[
                    _CodedProviderInvocationError("provider_timeout"),
                    type("ProviderResponse", (), {"output_text": "ok", "provider_name": "provider.context", "model_name": "model.context", "metadata": {}})(),
                ],
            ):
                result = engine.invoke(
                    context,
                    node_descriptor={
                        "id": "n1",
                        "retry_policy": {
                            "max_attempts": 2,
                            "backoff_strategy": "linear",
                            "retry_on": ["provider_timeout"],
                        },
                    },
                    prompt_payload="hello",
                )

        self.assertEqual(result.output_text, "ok")
        self.assertEqual(result.retry_attempts, 1)

    def test_fallback_policy_behavior_and_selection_hints(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        context = self._context()

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.context") as mock_select:
            with patch(
                "chorais.runtime.scena_invocation.invoke_provider",
                side_effect=ProviderInvocationRuntimeError("provider_primary_down"),
            ):
                with patch("chorais.runtime.scena_invocation.fallback_to_next_provider") as mock_fallback:
                    mock_fallback.return_value = type(
                        "ProviderResponse",
                        (),
                        {
                            "output_text": "fallback-ok",
                            "provider_name": "provider.fallback",
                            "model_name": "model.fallback",
                            "metadata": {},
                        },
                    )()
                    result = engine.invoke(
                        context,
                        node_descriptor={
                            "id": "n2",
                            "provider_selection_policy": {
                                "preferred_provider": "provider.context",
                                "preferred_model": "model.context",
                            },
                            "fallback_policy": {"fallback_providers": ["provider.fallback"]},
                        },
                        prompt_payload="hello",
                    )

        request = mock_select.call_args[0][1]
        self.assertEqual(request["provider"], "provider.context")
        self.assertEqual(request["model"], "model.context")
        self.assertEqual(result.provider_name, "provider.fallback")
        self.assertEqual(result.fallback_chain, ["provider.fallback"])

    def test_scena_executor_records_provider_policy_diagnostics(self) -> None:
        provider_engine = _CapturingProviderEngine()
        executor = ScenaExecutor(
            _FakeHub(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
            provider_engine=provider_engine,
            memory_engine=_StubMemoryEngine(),
        )
        spec = {
            "run_id": "run-x113",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "prompt": "hello",
                    "retry_policy": {"max_attempts": 2, "backoff_strategy": "constant", "retry_on": []},
                    "fallback_policy": {"fallback_providers": ["provider.fallback"]},
                }
            ],
        }

        result = executor.execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "success")
        self.assertIn("retry_policy", provider_engine.last_descriptor)
        node_diag_codes = [item.get("code") for item in result.node_results["n1"].diagnostics]
        self.assertIn("provider_policy_applied", node_diag_codes)


if __name__ == "__main__":
    unittest.main()
