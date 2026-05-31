"""Execution engine factory.

Selects and constructs execution engine implementations by mode.
"""

from __future__ import annotations

from .engine import ExecutionEngine
from .mock_engine import MockExecutionEngine, MockProviderRegistry
from .registry import ProviderRegistry
from .sync_engine import SyncExecutionEngine
from chorais.runtime.surface_fence import UnsupportedRuntimeSurfaceError


class ExecutionEngineFactory:
    """Factory for creating execution engines by mode."""

    SUPPORTED_MODES: tuple[str, ...] = ("sync", "mock")

    @staticmethod
    def create(
        mode: str,
        *,
        registry: ProviderRegistry | None = None,
        fail_fast: bool = False,
    ) -> ExecutionEngine:
        """
        Create an execution engine for the given mode.

        Supported modes:
        - ``sync``: returns ``SyncExecutionEngine`` (requires registry)
        - ``mock``: returns ``MockExecutionEngine`` (registry optional)
        """
        normalized_mode = mode.strip().lower()

        if normalized_mode == "sync":
            if registry is None:
                raise ValueError("sync mode requires a ProviderRegistry via create(..., registry=...)")
            return SyncExecutionEngine(registry=registry, fail_fast=fail_fast)

        if normalized_mode == "mock":
            if registry is not None and not isinstance(registry, MockProviderRegistry):
                raise TypeError("mock mode requires MockProviderRegistry when registry is provided")
            return MockExecutionEngine(registry=registry, fail_fast=fail_fast)

        if normalized_mode == "async":
            raise UnsupportedRuntimeSurfaceError(
                surface="ExecutionEngineFactory",
                operation="create(mode='async')",
                code="runtime.execution.unsupported_mode",
                message="async execution mode is not supported for the MVP runtime surface",
                supported_surfaces=ExecutionEngineFactory.SUPPORTED_MODES,
                details={"requested_mode": normalized_mode},
            )

        if normalized_mode == "distributed":
            raise UnsupportedRuntimeSurfaceError(
                surface="ExecutionEngineFactory",
                operation="create(mode='distributed')",
                code="runtime.execution.unsupported_mode",
                message="distributed execution mode is not supported for the MVP runtime surface",
                supported_surfaces=ExecutionEngineFactory.SUPPORTED_MODES,
                details={"requested_mode": normalized_mode},
            )

        raise ValueError(
            f"Unknown execution mode '{mode}'. Supported modes: sync, mock"
        )


__all__ = ["ExecutionEngineFactory"]
