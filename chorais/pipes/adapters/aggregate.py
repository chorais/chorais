from __future__ import annotations

from typing import Any

from chorais.pipes.adapter import PipeAdapter, PipeContext


class AggregatePipeAdapter(PipeAdapter):
    version = "1.0"
    category = "pipe"

    def __repr__(self) -> str:
        return "AggregatePipeAdapter(version=1.0)"

    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        del context
        if isinstance(input, list) and input and all(isinstance(item, (int, float)) for item in input):
            return sum(input)
        if isinstance(input, list) and input and all(isinstance(item, str) for item in input):
            return "".join(input)
        return input
