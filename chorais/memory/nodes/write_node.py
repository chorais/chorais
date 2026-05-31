from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chorais.memory.memory_runtime import MemoryOperationResult, MemoryRuntime


@dataclass(frozen=True)
class MemoryWriteNode:
    backend_name: str
    persona_id: str
    key: str
    scope: str = "default"

    def execute(self, runtime: MemoryRuntime, value: Any, metadata: dict[str, Any] | None = None) -> MemoryOperationResult:
        return runtime.write_json(
            self.backend_name,
            persona_id=self.persona_id,
            key=self.key,
            value=value,
            scope=self.scope,
            metadata=metadata,
        )
