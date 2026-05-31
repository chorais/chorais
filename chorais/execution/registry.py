"""
Provider registry and backend interfaces.

The ProviderRegistry is the only coupling point between the ExecutionEngine
and external providers/backends (LLM, HTTP, function, tool, etc.).

The ExecutionEngine does NOT know:
- how a provider works
- how a model is invoked
- how a backend is implemented

It only knows:
```python
backend = registry.get_backend(provider_name)
result = backend.execute(model_name, args, context)
```

This design ensures the engine remains pure orchestration logic.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from chorais.execution.types import ExecutionContext


@dataclass(slots=True)
class CapabilityMetadata:
    """
    Metadata about a capability (e.g., 'streaming', 'tool_use', 'vision').

    Attributes:
        name: Capability name.
        supported: Whether the capability is supported.
        details: Additional capability details.
    """

    name: str
    supported: bool = True
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ModelMetadata:
    """
    Metadata about a model available in a provider.

    Attributes:
        provider: Provider name (e.g., 'openai', 'anthropic').
        model_name: Model identifier (e.g., 'gpt-4', 'claude-3-opus').
        version: Model version (e.g., '2024-01').
        capabilities: List of supported capabilities.
        metadata: Additional model metadata.
    """

    provider: str
    model_name: str
    version: str | None = None
    capabilities: list[CapabilityMetadata] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ProviderMetadata:
    """
    Metadata about a provider.

    Attributes:
        name: Provider name (e.g., 'openai', 'anthropic', 'function').
        provider_type: Type of provider ('llm', 'http', 'function', 'tool', etc.).
        version: Provider implementation version.
        models: Available models in this provider.
        capabilities: Provider-level capabilities.
        metadata: Additional provider metadata.
    """

    name: str
    provider_type: str
    version: str | None = None
    models: list[ModelMetadata] = field(default_factory=list)
    capabilities: list[CapabilityMetadata] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


class ProviderBackend(ABC):
    """
    Abstract base class for provider backends.

    A ProviderBackend is responsible for executing a specific provider's
    work (e.g., calling an LLM, making an HTTP request, running a function).

    The ExecutionEngine does NOT know how the backend works. It only calls:
    ```python
    result = backend.execute(model_name, args, context)
    ```

    Concrete implementations may wrap OpenAI APIs, Anthropic APIs, HTTP
    endpoints, local functions, tools, or any other execution mechanism.
    """

    @abstractmethod
    def execute(
        self, model: str, args: dict[str, Any], context: ExecutionContext
    ) -> Any:
        """
        Execute work with the given model and arguments.

        Args:
            model: Model identifier (e.g., 'gpt-4', 'claude-3-opus').
            args: Arguments to pass to the model (provider-specific format).
            context: Current execution context (for access to memory, signals, etc.).

        Returns:
            Result of the execution (provider-specific format).

        Raises:
            ExecutionError: If execution fails (subclass-specific).
        """
        ...


class ProviderRegistry(ABC):
    """
    Abstract base class for provider registries.

    The Registry is the ONLY coupling point between the ExecutionEngine
    and the outside world.

    The ExecutionEngine asks the Registry:
    - "Give me the backend for provider X"

    The Registry's responsibilities:
    - map provider names → ProviderBackend instances
    - map model names → provider/model metadata
    - expose provider capabilities
    - expose model capabilities
    - allow mocking for tests

    The Registry is the runtime's authoritative source of:
    - providers
    - models
    - tools
    - capabilities
    """

    @abstractmethod
    def get_backend(self, provider: str) -> ProviderBackend:
        """
        Get the backend for a provider.

        Args:
            provider: Provider name (e.g., 'openai', 'anthropic').

        Returns:
            ProviderBackend instance for the provider.

        Raises:
            ProviderNotFoundError: If provider is not registered.
        """
        ...

__all__ = [
    "CapabilityMetadata",
    "ModelMetadata",
    "ProviderBackend",
    "ProviderMetadata",
    "ProviderRegistry",
]
