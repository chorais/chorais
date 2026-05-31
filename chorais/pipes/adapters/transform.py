from __future__ import annotations

from typing import Any

from chorais.pipes.adapter import PipeAdapter, PipeContext


class TransformPipeAdapter(PipeAdapter):
    version = "1.0"
    category = "pipe"

    def __repr__(self) -> str:
        return "TransformPipeAdapter(version=1.0)"

    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        op = "identity"
        if context is not None:
            op = str(context.metadata.get("operation") or "identity").strip().lower()

        if isinstance(input, str) and op == "upper":
            return input.upper()
        if isinstance(input, str) and op == "lower":
            return input.lower()
        if isinstance(input, str) and op == "title":
            return input.title()
        return input
