from __future__ import annotations

from .contracts import PersonaContract
from .errors import (
    PersonaContractError,
    PersonaExecutionError,
    PersonaRegistryError,
    PersonaSafetyError,
    PersonaVerificationError,
)
from .memory_adapter import PersonaMemoryAdapter
from .memory_errors import (
    PersonaMemoryOperationError,
    PersonaMemorySafetyError,
    PersonaMemorySchemaError,
    PersonaMemoryVerificationError,
)
from .memory_safety import PersonaMemorySafetyPolicy
from .memory_schema import PersonaMemoryEntry
from .memory_store import InMemoryPersonaMemoryBackend, PersonaMemoryStore
from .memory_verification import PersonaMemoryVerifier
from .registry import PersonaRegistry
from .safety import PersonaSafetyEnforcer, PersonaSafetyPolicy
from .verification import PersonaVerifier


def __getattr__(name: str):
    if name == "PersonaExecutionAdapter":
        from .execution_adapter import PersonaExecutionAdapter

        return PersonaExecutionAdapter
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = [
    "PersonaContract",
    "PersonaContractError",
    "PersonaExecutionAdapter",
    "PersonaExecutionError",
    "PersonaMemoryAdapter",
    "PersonaMemoryEntry",
    "PersonaMemoryOperationError",
    "PersonaMemorySafetyError",
    "PersonaMemorySafetyPolicy",
    "PersonaMemorySchemaError",
    "PersonaMemoryStore",
    "PersonaMemoryVerificationError",
    "PersonaMemoryVerifier",
    "PersonaRegistry",
    "PersonaRegistryError",
    "PersonaSafetyEnforcer",
    "PersonaSafetyPolicy",
    "PersonaSafetyError",
    "PersonaVerifier",
    "PersonaVerificationError",
    "InMemoryPersonaMemoryBackend",
]
