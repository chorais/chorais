from __future__ import annotations

from typing import Any

from chorais.pipes.adapter import PipeAdapter, PipeContext


class EmitPipeAdapter(PipeAdapter):
    version = "1.0"
    category = "pipe"

    def __repr__(self) -> str:
        return "EmitPipeAdapter(version=1.0)"

    def __call__(self, input: Any, *, context: PipeContext | None = None) -> Any:
        trace_id = ""
        if context is not None:
            trace_id = str(context.trace_id or "")
        return {
            "emitted": True,
            "trace_id": trace_id,
            "payload": input,
        }
