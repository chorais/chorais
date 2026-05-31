"""
ExecutionEngine interface definition.

This module defines the abstract ExecutionEngine interface that all concrete
execution engines must implement.

The ExecutionEngine is responsible for:
- Orchestrating graph execution
- Managing execution context and state
- Handling events and error routes
- Producing final assembly outputs

The ExecutionEngine does NOT:
- Perform backend operations (delegated to ProviderRegistry)
- Validate or resolve IR (completed in Tasks 1-5)
- Manage concurrency or distribution (delegated to specific implementations)
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from chord.ir.types import EffectiveAssemblyIR

from .types import ExecutionResult


class ExecutionEngine(ABC):
    """
    Abstract base class for all Chord execution engines.

    Execution engines are responsible for orchestrating the deterministic
    execution of an assembly graph. They consume EffectiveAssemblyIR and
    produce ExecutionResult.

    Subclasses may implement different execution strategies (synchronous,
    asynchronous, distributed, debug, mock, etc.) without changing the
    interface contract.

    The ExecutionEngine is pluggable and selectable at runtime via the
    ExecutionEngineFactory.
    """

    @abstractmethod
    def run(self, effective_ir: EffectiveAssemblyIR) -> ExecutionResult:
        """
        Execute an assembly and return the result.

        Args:
            effective_ir: The EffectiveAssemblyIR to execute (output of Task 4).

        Returns:
            ExecutionResult containing:
            - outputs: Final assembly outputs (resolved from nodes and direct outputs)
            - status: Execution status ('success', 'failure', 'error')
            - execution_metadata: Timing, node count, and other metadata
            - events: Events that occurred during execution
            - errors: Errors that occurred during execution
            - logs: Execution logs

        Raises:
            ExecutionError: If execution fails (subclass-specific).
        """
        ...


__all__ = ["ExecutionEngine"]
