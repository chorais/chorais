from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..engine.telemetry import TelemetryRuntime
from .memory_errors import PersonaMemoryOperationError
from .memory_schema import PersonaMemoryEntry
from .memory_safety import PersonaMemorySafetyPolicy
from .memory_store import PersonaMemoryStore
from .memory_verification import PersonaMemoryVerifier


@dataclass(slots=True)
class PersonaMemoryAdapter:
    store: PersonaMemoryStore = field(default_factory=PersonaMemoryStore)
    safety: PersonaMemorySafetyPolicy = field(default_factory=PersonaMemorySafetyPolicy)
    verifier: PersonaMemoryVerifier = field(default_factory=PersonaMemoryVerifier)
    telemetry: TelemetryRuntime | None = None

    def write(self, definition: dict[str, Any]) -> PersonaMemoryEntry:
        self.verifier.verify_operation("write", payload=definition)
        entry = PersonaMemoryEntry.from_definition(definition)
        self.safety.enforce_operation("write", entry=entry)
        self.verifier.verify_entry(entry)
        stored = self.store.write(entry)
        self._emit(operation="persona_memory_write", entry=stored)
        return stored

    def read(self, memory_id: str) -> PersonaMemoryEntry:
        self.verifier.verify_operation("read", memory_id=memory_id)
        self.safety.enforce_operation("read", memory_id=memory_id)
        entry = self.store.read(memory_id)
        self.verifier.verify_entry(entry)
        self._emit(operation="persona_memory_read", entry=entry)
        return entry

    def update(self, definition: dict[str, Any]) -> PersonaMemoryEntry:
        self.verifier.verify_operation("update", payload=definition)
        entry = PersonaMemoryEntry.from_definition(definition)
        self.safety.enforce_operation("update", entry=entry)
        self.verifier.verify_entry(entry)
        updated = self.store.update(entry)
        self._emit(operation="persona_memory_update", entry=updated)
        return updated

    def delete(self, memory_id: str) -> PersonaMemoryEntry:
        self.verifier.verify_operation("delete", memory_id=memory_id)
        self.safety.enforce_operation("delete", memory_id=memory_id)
        deleted = self.store.delete(memory_id)
        self._emit(operation="persona_memory_delete", entry=deleted)
        return deleted

    def list_for_persona(self, persona_id: str) -> list[PersonaMemoryEntry]:
        return self.store.filter_by_persona(persona_id)

    def apply_operations(self, operations: list[dict[str, Any]]) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        for operation in operations:
            op = str(operation.get("operation", ""))
            phase = str(operation.get("phase", "before") or "before")
            if op == "write":
                entry = self.write(dict(operation.get("entry", {})))
                results.append({"operation": op, "phase": phase, "entry": entry.canonical_projection()})
            elif op == "update":
                entry = self.update(dict(operation.get("entry", {})))
                results.append({"operation": op, "phase": phase, "entry": entry.canonical_projection()})
            elif op == "delete":
                entry = self.delete(str(operation.get("memory_id", "")))
                results.append({"operation": op, "phase": phase, "entry": entry.canonical_projection()})
            elif op == "read":
                entry = self.read(str(operation.get("memory_id", "")))
                results.append({"operation": op, "phase": phase, "entry": entry.canonical_projection()})
            else:
                raise PersonaMemoryOperationError(
                    code="E-SUT-PER-MEM-OP",
                    message="unsupported persona memory operation",
                    details={"operation": op},
                )
        return results

    def memory_state(self, persona_id: str) -> list[dict[str, Any]]:
        return [entry.canonical_projection() for entry in self.list_for_persona(persona_id)]

    def _emit(self, *, operation: str, entry: PersonaMemoryEntry) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_log(
            level="INFO",
            message=f"{operation} executed",
            subsystem="execution",
            operation=operation,
            logical_time=entry.logical_time,
            metadata={
                "memory_id": entry.memory_id,
                "persona_id": entry.persona_id,
                "memory_type": entry.memory_type,
                "visibility": {"mode": "public", "exported": True},
            },
            safety_metadata={"privacy_mode": "public"},
            execution_id=entry.persona_id,
        )


__all__ = ["PersonaMemoryAdapter"]