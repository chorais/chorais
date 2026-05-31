from __future__ import annotations

from chorais.runtime.surface_fence import UnsupportedRuntimeSurfaceError


class ChorusExecutor:
    """Placeholder executor fenced off from the MVP runtime surface."""

    _error = UnsupportedRuntimeSurfaceError(
        surface="ChorusExecutor",
        operation="execute",
        code="runtime.surface.unsupported",
        message="ChorusExecutor is not supported for the MVP runtime surface",
        supported_surfaces=("ScenaRuntime", "ExecutionEngine", "DefaultTraceAuditor"),
    )

    def execute(self, *args, **kwargs):
        raise self._error
