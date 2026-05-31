from __future__ import annotations

from dataclasses import dataclass

from chorais.memory.memory_runtime import MemoryOperationResult, MemoryRuntime


@dataclass(frozen=True)
class MemorySearchNode:
    backend_name: str
    persona_id: str
    query: str
    scope: str = "default"
    top_k: int = 3

    def execute(self, runtime: MemoryRuntime) -> MemoryOperationResult:
        return runtime.search_json(
            self.backend_name,
            persona_id=self.persona_id,
            query=self.query,
            scope=self.scope,
            top_k=self.top_k,
        )
