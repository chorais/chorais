from __future__ import annotations

from typing import Any, Mapping

from chorais.pipes.adapter import PipeAdapter, PipeContext


class ExtractPipeAdapter(PipeAdapter):
    version = "1.0"
    category = "pipe"

    def __repr__(self) -> str:
        return "ExtractPipeAdapter(version=1.0)"

    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        field = ""
        if context is not None:
            field = str(context.metadata.get("field") or "").strip()
        if field and isinstance(input, Mapping):
            return input.get(field)
        return input
