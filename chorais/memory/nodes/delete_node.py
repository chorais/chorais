from __future__ import annotations

from dataclasses import dataclass

from chorais.memory.memory_runtime import MemoryOperationResult, MemoryRuntime


@dataclass(frozen=True)
class MemoryDeleteNode:
    backend_name: str
    persona_id: str
    key: str
    scope: str = "default"
    required: bool = False

    def execute(self, runtime: MemoryRuntime) -> MemoryOperationResult:
        return runtime.delete_json(
            self.backend_name,
            persona_id=self.persona_id,
            key=self.key,
            scope=self.scope,
            required=self.required,
        )
