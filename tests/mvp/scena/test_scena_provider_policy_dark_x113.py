from __future__ import annotations

import unittest
from datetime import datetime, timezone
from unittest.mock import patch

from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.errors import ProviderInvocationRuntimeError
from chorais.runtime.scena_invocation import ProviderInvocationEngine, ProviderPolicyError


class TestScenaProviderPolicyDarkX113(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        return ExecutionContext(
            request_id="req-x113-dark",
            timestamp=datetime.now(timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            metadata={"runtime": {"provider": "provider.context", "model": "model.context"}},
            provider_context=ProviderContext(provider_registry={"provider.context": object(), "provider.fallback": object()}, provider_config={}),
            memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
            provider_info={},
        )

    def test_invalid_retry_policy_raises_provider_policy_error(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        with self.assertRaises(ProviderPolicyError):
            engine.invoke(
                self._context(),
                node_descriptor={"id": "n1", "retry_policy": {"max_attempts": 0}},
                prompt_payload="hello",
            )

    def test_governance_blocked_errors_are_not_retried(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.context"):
            with patch(
                "chorais.runtime.scena_invocation.invoke_provider",
                side_effect=ProviderInvocationRuntimeError("X.9 enforcement blocked provider 'provider.context'"),
            ) as mock_invoke:
                with self.assertRaises(ProviderInvocationRuntimeError):
                    engine.invoke(
                        self._context(),
                        node_descriptor={
                            "id": "n2",
                            "retry_policy": {
                                "max_attempts": 4,
                                "backoff_strategy": "exponential",
                                "retry_on": ["provider_timeout"],
                            },
                        },
                        prompt_payload="hello",
                    )

        self.assertEqual(mock_invoke.call_count, 1)

    def test_invalid_fallback_policy_raises_provider_policy_error(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        with self.assertRaises(ProviderPolicyError):
            engine.invoke(
                self._context(),
                node_descriptor={"id": "n3", "fallback_policy": {"fallback_providers": "provider.fallback"}},
                prompt_payload="hello",
            )

    def test_fallback_to_disallowed_provider_is_rejected_by_policy_validation(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.context"):
            with patch(
                "chorais.runtime.scena_invocation.invoke_provider",
                side_effect=ProviderInvocationRuntimeError("provider_primary_down"),
            ):
                with patch(
                    "chorais.runtime.scena_invocation.fallback_to_next_provider",
                    side_effect=ProviderInvocationRuntimeError("X.9 enforcement blocked provider 'provider.fallback'"),
                ):
                    with self.assertRaises(ProviderPolicyError):
                        engine.invoke(
                            self._context(),
                            node_descriptor={
                                "id": "n4",
                                "fallback_policy": {
                                    "fallback_providers": ["provider.fallback"],
                                    "provider_allowlist": ["provider.context"],
                                },
                            },
                            prompt_payload="hello",
                        )

    def test_retry_policy_rejects_invalid_retry_on_entry_types(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        with self.assertRaises(ProviderPolicyError):
            engine.invoke(
                self._context(),
                node_descriptor={
                    "id": "n5",
                    "retry_policy": {
                        "max_attempts": 2,
                        "retry_on": ["provider_timeout", 42],
                    },
                },
                prompt_payload="hello",
            )


if __name__ == "__main__":
    unittest.main()
