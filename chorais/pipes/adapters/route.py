from __future__ import annotations

from typing import Any

from chorais.pipes.adapter import PipeAdapter, PipeContext


class RoutePipeAdapter(PipeAdapter):
    version = "1.0"
    category = "pipe"

    def __repr__(self) -> str:
        return "RoutePipeAdapter(version=1.0)"

    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        route = "default"
        if context is not None:
            route = str(context.metadata.get("route") or "default").strip() or "default"
        return {"route": route, "payload": input}
