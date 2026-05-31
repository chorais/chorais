from __future__ import annotations

from typing import Any

from chorais.pipes.adapter import PipeAdapter, PipeContext


class SanitizePipeAdapter(PipeAdapter):
    version = "1.0"
    category = "pipe"

    def __repr__(self) -> str:
        return "SanitizePipeAdapter(version=1.0)"

    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        del context
        if isinstance(input, str):
            compact = " ".join(input.replace("\n", " ").replace("\t", " ").split())
            return compact
        return input
