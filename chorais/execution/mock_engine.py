"""
Mock execution runtime components for testing.

This module provides testing-friendly implementations of provider backends,
provider registries, and execution engines. These classes allow end-to-end
engine tests without real provider integrations.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Callable

from chorais.cluster.registry import ClusterRegistry
from chorais.persona.registry import PersonaRegistry

from .registry import ProviderBackend, ProviderRegistry
from .sync_engine import SyncExecutionEngine
from .types import ExecutionContext


class MockProviderBackend(ProviderBackend):
    """
    In-memory mock backend for deterministic tests.

    Features:
    - Configurable default response
    - Optional per-model responses
    - Optional failure mode
    - Call tracking for assertions
    """

    def __init__(
        self,
        default_response: Any = None,
        *,
        response: Any = None,
        return_value: Any = None,
        should_fail: bool = False,
        failure_exception: Exception | None = None,
        failure_message: str = "Mock backend failure",
        fail_message: str | None = None,
        model_responses: dict[str, Any] | None = None,
        side_effect: Callable[[str, dict[str, Any], ExecutionContext], Any] | None = None,
    ):
        if response is not None:
            resolved_default = response
        elif return_value is not None:
            resolved_default = return_value
        else:
            resolved_default = default_response
        self.default_response = (
            resolved_default if resolved_default is not None else {"status": "success"}
        )
        self.should_fail = should_fail
        self.failure_exception = failure_exception
        self.failure_message = fail_message or failure_message
        self.model_responses = model_responses or {}
        self.side_effect = side_effect

        self.call_count = 0
        self.execution_count = 0
        self.last_model: str | None = None
        self.last_args: dict[str, Any] | None = None
        self.calls: list[dict[str, Any]] = []

    def execute(self, model: str, args: dict[str, Any], context: ExecutionContext) -> Any:
        self.call_count += 1
        self.execution_count += 1
        self.last_model = model
        self.last_args = deepcopy(args)
        self.calls.append(
            {
                "model": model,
                "args": deepcopy(args),
                "execution_id": context.execution_id,
                "trace_id": context.trace_id,
            }
        )

        if self.should_fail:
            if self.failure_exception is not None:
                raise self.failure_exception
            raise RuntimeError(self.failure_message)

        if self.side_effect is not None:
            return self.side_effect(model, args, context)

        if model in self.model_responses:
            return deepcopy(self.model_responses[model])

        return deepcopy(self.default_response)

    def set_default_response(self, response: Any) -> None:
        """Update the default backend response."""
        self.default_response = response

    def set_model_response(self, model: str, response: Any) -> None:
        """Set a model-specific response override."""
        self.model_responses[model] = response

    def set_failure(self, should_fail: bool, failure_exception: Exception | None = None) -> None:
        """Enable or disable backend failure mode."""
        self.should_fail = should_fail
        self.failure_exception = failure_exception


class MockProviderRegistry(ProviderRegistry):
    """
    In-memory provider registry for tests.

    Stores backends in dictionaries and delegates persona/cluster payload
    responsibilities to dedicated category registries.
    """

    def __init__(
        self,
        backend: ProviderBackend | None = None,
        default_provider: str = "openai",
    ):
        self.backends: dict[str, ProviderBackend] = {}
        self.persona_registry = PersonaRegistry()
        self.cluster_registry = ClusterRegistry()
        if backend is not None:
            self.backends[default_provider] = backend

    def register_backend(
        self, provider: str, backend: ProviderBackend, *, identity_version: str | None = None
    ) -> None:
        del identity_version  # test mock: keyed by provider name only
        self.backends[provider] = backend

    def register(
        self, provider: str, backend: ProviderBackend, *, identity_version: str | None = None
    ) -> None:
        """Compatibility alias used by older tests."""
        self.register_backend(provider, backend, identity_version=identity_version)

    def register_persona_payload(self, name: str, version: str, payload: dict[str, Any]) -> None:
        self.persona_registry.register_persona_payload(name, version, payload)

    def register_cluster_payload(self, name: str, version: str, payload: dict[str, Any]) -> None:
        self.cluster_registry.register_cluster_payload(name, version, payload)

    def get_backend(self, provider: str) -> ProviderBackend:
        if provider not in self.backends:
            raise ValueError(f"Provider {provider} not found")
        return self.backends[provider]

    def get_persona_payload(self, name: str, version: str) -> dict[str, Any]:
        try:
            return self.persona_registry.get_persona_payload(name, version)
        except Exception as exc:
            raise ValueError(f"Persona {name}@{version} not found") from exc

    def get_cluster_payload(self, name: str, version: str) -> dict[str, Any]:
        try:
            return self.cluster_registry.get_cluster_payload(name, version)
        except Exception as exc:
            raise ValueError(f"Cluster {name}@{version} not found") from exc

    @property
    def personas(self) -> dict[str, dict[str, Any]]:
        return {name: self.persona_registry.get(name) for name in self.persona_registry.list()}

    @property
    def clusters(self) -> dict[str, dict[str, Any]]:
        return {name: self.cluster_registry.get(name) for name in self.cluster_registry.list()}


class MockExecutionEngine(SyncExecutionEngine):
    """
    Test-friendly execution engine using MockProviderRegistry by default.

    This engine executes real orchestration logic through SyncExecutionEngine,
    but avoids any external provider dependencies.
    """

    def __init__(self, registry: MockProviderRegistry | None = None, fail_fast: bool = False):
        self.mock_registry = registry or MockProviderRegistry()
        super().__init__(registry=self.mock_registry, fail_fast=fail_fast)

    def register_backend(self, provider: str, backend: ProviderBackend) -> None:
        """Register a backend into the mock registry."""
        self.mock_registry.register_backend(provider, backend)

    def register_mock_backend(self, provider: str, backend: MockProviderBackend | None = None) -> MockProviderBackend:
        """
        Register and return a MockProviderBackend for a provider.

        If no backend is provided, a default MockProviderBackend is created.
        """
        actual_backend = backend or MockProviderBackend()
        self.mock_registry.register_backend(provider, actual_backend)
        return actual_backend


__all__ = [
    "MockExecutionEngine",
    "MockProviderBackend",
    "MockProviderRegistry",
]
