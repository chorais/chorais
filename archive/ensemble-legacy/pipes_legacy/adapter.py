"""
Pipe adapter interface for the Chorus runtime.

Defines the protocol contract that all pipe adapters must satisfy,
along with the context type and error hierarchy used by PipeRegistry.

The PipeRegistry does NOT know:
- how a pipe transforms or routes data
- what the underlying IO mechanism is
- how errors are recovered

It only knows:
```python
pipe = registry.get(pipe_name)
result = pipe(input_data, context=ctx)
```
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from chorais.registry_errors import RegistryError


class PipeRegistryError(RegistryError):
    """Pipe registry category failure."""


class PipeNotFoundError(PipeRegistryError, KeyError):
    """Raised when a pipe adapter cannot be found in the registry."""

    def __init__(self, pipe: str) -> None:
        self.pipe = pipe
        super().__init__(f"Pipe '{pipe}' is not registered")


class PipeGovernanceError(PipeRegistryError, ValueError):
    """Raised when a pipe violates governance policy constraints."""


class PipeSecurityError(PipeRegistryError, PermissionError):
    """Raised when a pipe violates security policy constraints."""


class PipeCompatibilityError(PipeRegistryError, ValueError):
    """Raised when a pipe violates IO/streaming compatibility constraints."""


@dataclass(slots=True)
class PipeContext:
    """Execution context passed to a pipe invocation."""

    session_id: str | None = None
    trace_id: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


class PipeAdapter:
    """
    Abstract base callable for pipe adapters.

    Subclass and implement ``__call__`` to define pipe behaviour.
    The PipeRegistry does NOT know how the adapter processes data.
    """

    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        raise NotImplementedError


__all__ = [
    "PipeAdapter",
    "PipeCompatibilityError",
    "PipeContext",
    "PipeGovernanceError",
    "PipeNotFoundError",
    "PipeRegistryError",
    "PipeSecurityError",
]
