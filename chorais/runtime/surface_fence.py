from __future__ import annotations

from typing import Any


class UnsupportedRuntimeSurfaceError(NotImplementedError):
    def __init__(
        self,
        *,
        surface: str,
        operation: str,
        code: str,
        message: str,
        supported_surfaces: tuple[str, ...] = (),
        details: dict[str, Any] | None = None,
    ) -> None:
        self.surface = surface
        self.operation = operation
        self.code = code
        self.message = message
        self.supported_surfaces = tuple(supported_surfaces)
        self.details = dict(details or {})
        supported = ", ".join(self.supported_surfaces)
        suffix = f" Supported surfaces: {supported}." if supported else ""
        super().__init__(f"[{self.code}] {self.message}.{suffix}")
