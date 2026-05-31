"""
Safety adapter interface for the Chorus runtime.

Defines the abstract contract that all safety pipeline adapters must implement,
along with the error hierarchy used by the safety registry and runtime.

The SafetyRegistry does NOT know:
- how a safety pipeline evaluates content
- what models or rule engines power the check
- how violations are scored or weighted

It only knows:
```python
pipeline = registry.get(pipeline_name)
pipeline.check_input(input_data, context)
pipeline.check_output(output_data, context)
```
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from chorais.execution.registry_errors import SafetyRegistryError


class SafetyAdapterError(RuntimeError):
    """Base error for safety adapter failures."""


class SafetyPipelineNotFoundError(SafetyAdapterError, SafetyRegistryError, KeyError):
    """Raised when a safety pipeline adapter cannot be found in the registry."""

    def __init__(self, pipeline: str) -> None:
        self.pipeline = pipeline
        super().__init__(f"Safety pipeline '{pipeline}' is not registered")


class SafetyAdapterInvocationError(SafetyAdapterError):
    """Raised when a safety adapter check fails at the infrastructure level."""

    def __init__(self, pipeline: str, stage: str, reason: str) -> None:
        self.pipeline = pipeline
        self.stage = stage
        super().__init__(
            f"Safety pipeline '{pipeline}' failed during '{stage}': {reason}"
        )


class SafetyAdapter(ABC):
    """
    Abstract base class for safety pipeline adapters.

    A SafetyAdapter is responsible for input and output content checks against
    a specific safety enforcement mechanism (e.g., term filtering, model-based
    classification, external moderation API).

    The SafetyRegistry does NOT know how the adapter works. It only calls:
    ```python
    pipeline.check_input(input_data, context)
    pipeline.check_output(output_data, context)
    ```

    Concrete implementations may raise SafetyViolationError (from
    chorais.safety.runtime) when a policy violation is detected.
    """

    @abstractmethod
    def check_input(self, input_data: Any, context: Any) -> None:
        """
        Check input data against safety policy before provider invocation.

        Args:
            input_data: Input content to check.
            context: Current execution context.

        Raises:
            SafetyViolationError: If input fails safety policy.
            SafetyAdapterInvocationError: If the check itself fails.
        """
        ...

    @abstractmethod
    def check_output(self, output_data: Any, context: Any) -> None:
        """
        Check output data against safety policy after provider invocation.

        Args:
            output_data: Output content to check.
            context: Current execution context.

        Raises:
            SafetyViolationError: If output fails safety policy.
            SafetyAdapterInvocationError: If the check itself fails.
        """
        ...


__all__ = [
    "SafetyAdapter",
    "SafetyAdapterError",
    "SafetyAdapterInvocationError",
    "SafetyPipelineNotFoundError",
]
