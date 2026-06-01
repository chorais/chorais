from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol

from .memory_errors import PersonaMemoryOperationError
from .memory_schema import PersonaMemoryEntry


class PersonaMemoryBackend(Protocol):
    def write(self, entry: PersonaMemoryEntry) -> None: ...
    def read(self, memory_id: str) -> PersonaMemoryEntry | None: ...
    def delete(self, memory_id: str) -> PersonaMemoryEntry | None: ...
    def iterate(self) -> list[PersonaMemoryEntry]: ...


@dataclass(slots=True)
class InMemoryPersonaMemoryBackend:
    entries: dict[str, PersonaMemoryEntry] = field(default_factory=dict)

    def write(self, entry: PersonaMemoryEntry) -> None:
        self.entries[entry.memory_id] = entry

    def read(self, memory_id: str) -> PersonaMemoryEntry | None:
        return self.entries.get(str(memory_id))

    def delete(self, memory_id: str) -> PersonaMemoryEntry | None:
        return self.entries.pop(str(memory_id), None)

    def iterate(self) -> list[PersonaMemoryEntry]:
        return [self.entries[memory_id] for memory_id in sorted(self.entries.keys())]


@dataclass(slots=True)
class PersonaMemoryStore:
    backend: PersonaMemoryBackend = field(default_factory=InMemoryPersonaMemoryBackend)

    def write(self, entry: PersonaMemoryEntry) -> PersonaMemoryEntry:
        existing = self.backend.read(entry.memory_id)
        if existing is not None and existing.persona_id != entry.persona_id:
            raise PersonaMemoryOperationError(
                code="E-SUT-PER-MEM-OP-WRITE",
                message="memory_id already exists for a different persona",
                details={"memory_id": entry.memory_id},
            )
        self.backend.write(entry)
        return entry

    def read(self, memory_id: str) -> PersonaMemoryEntry:
        entry = self.backend.read(memory_id)
        if entry is None:
            raise PersonaMemoryOperationError(
                code="E-SUT-PER-MEM-OP-READ",
                message="memory entry does not exist",
                details={"memory_id": str(memory_id)},
            )
        return entry

    def update(self, entry: PersonaMemoryEntry) -> PersonaMemoryEntry:
        if self.backend.read(entry.memory_id) is None:
            raise PersonaMemoryOperationError(
                code="E-SUT-PER-MEM-OP-UPDATE",
                message="cannot update missing memory entry",
                details={"memory_id": entry.memory_id},
            )
        self.backend.write(entry)
        return entry

    def delete(self, memory_id: str) -> PersonaMemoryEntry:
        deleted = self.backend.delete(memory_id)
        if deleted is None:
            raise PersonaMemoryOperationError(
                code="E-SUT-PER-MEM-OP-DELETE",
                message="cannot delete missing memory entry",
                details={"memory_id": str(memory_id)},
            )
        return deleted

    def iterate(self) -> list[PersonaMemoryEntry]:
        return self.backend.iterate()

    def filter_by_persona(self, persona_id: str) -> list[PersonaMemoryEntry]:
        return [entry for entry in self.iterate() if entry.persona_id == str(persona_id)]


__all__ = ["InMemoryPersonaMemoryBackend", "PersonaMemoryBackend", "PersonaMemoryStore"]
