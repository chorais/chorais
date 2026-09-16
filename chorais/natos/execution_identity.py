"""Execution Identity — Deterministic Identification for Replay Stability.

ExecutionIdentity provides:
- Stable identity under replay
- Separate execution_id (deterministic) from run_id (instance-specific)
- Derived from scena/persona/input/registry state
- Used for Abyss paths and reproducibility guarantees

Key concepts:
- execution_id: Deterministic, stable under replay
- run_id: Unique per execution instance
- play_id: Unique per replay instance
"""

from dataclasses import dataclass
from typing import Optional, Dict, Any
import hashlib
import json
from datetime import datetime, timezone
from uuid import uuid4, UUID


@dataclass(frozen=True)
class ExecutionIdentity:
    """Deterministic execution identity.
    
    Derived from:
    - Scena input
    - Persona state
    - Registry state
    - Provider bindings
    
    Stable under replay — same input produces same execution_id.
    """
    execution_id: str  # Deterministic, hash-based
    run_id: str  # Unique per run (UUID)
    play_id: Optional[str] = None  # Unique per replay (UUID)

    @property
    def is_replay(self) -> bool:
        """Check if this is a replay execution."""
        return self.play_id is not None

    @classmethod
    def create(
        cls,
        scena_id: str,
        persona_id: str,
        registry_hash: str,
        input_hash: str,
        is_replay: bool = False,
    ) -> "ExecutionIdentity":
        """Create deterministic execution identity.
        
        Args:
            scena_id: Scena identifier
            persona_id: Persona identifier
            registry_hash: Hash of registry state
            input_hash: Hash of input payload
            is_replay: Whether this is a replay execution
        
        Returns:
            ExecutionIdentity with stable execution_id
        """
        # Compute deterministic execution_id
        components = [
            ("scena", scena_id),
            ("persona", persona_id),
            ("registry", registry_hash),
            ("input", input_hash),
        ]

        # Sort for reproducibility
        sorted_components = sorted(components)
        component_str = json.dumps(sorted_components, sort_keys=True)
        execution_id = hashlib.sha256(component_str.encode()).hexdigest()

        # Generate unique run_id
        run_id = str(uuid4())

        # Generate play_id if replay
        play_id = str(uuid4()) if is_replay else None

        return cls(
            execution_id=execution_id,
            run_id=run_id,
            play_id=play_id,
        )

    @classmethod
    def from_existing(
        cls,
        execution_id: str,
        is_replay: bool = False,
    ) -> "ExecutionIdentity":
        """Create ExecutionIdentity from existing execution_id.
        
        Used when resuming or replaying execution.
        """
        run_id = str(uuid4())
        play_id = str(uuid4()) if is_replay else None
        return cls(
            execution_id=execution_id,
            run_id=run_id,
            play_id=play_id,
        )


class ExecutionIdentityResolver:
    """Resolves execution identity from various sources."""

    def __init__(self):
        """Initialize resolver."""
        self._cache: Dict[str, ExecutionIdentity] = {}

    def resolve(
        self,
        scena_id: str,
        persona_id: str,
        registry_hash: str,
        input_hash: str,
        is_replay: bool = False,
    ) -> ExecutionIdentity:
        """Resolve or create execution identity."""
        cache_key = f"{scena_id}:{persona_id}:{registry_hash}:{input_hash}:{is_replay}"

        if cache_key not in self._cache:
            self._cache[cache_key] = ExecutionIdentity.create(
                scena_id=scena_id,
                persona_id=persona_id,
                registry_hash=registry_hash,
                input_hash=input_hash,
                is_replay=is_replay,
            )

        return self._cache[cache_key]

    def from_cached_execution_id(
        self,
        execution_id: str,
        is_replay: bool = False,
    ) -> ExecutionIdentity:
        """Create identity from cached execution_id."""
        return ExecutionIdentity.from_existing(
            execution_id=execution_id,
            is_replay=is_replay,
        )

    def clear_cache(self) -> None:
        """Clear identity cache."""
        self._cache.clear()


def compute_registry_hash(registry_data: Dict[str, Any]) -> str:
    """Compute deterministic hash of registry state.
    
    Used to ensure execution identity stability when registry changes.
    """
    json_str = json.dumps(registry_data, sort_keys=True, default=str)
    return hashlib.sha256(json_str.encode()).hexdigest()


def compute_input_hash(input_data: Dict[str, Any]) -> str:
    """Compute deterministic hash of input payload.
    
    Used to ensure execution identity stability when input changes.
    """
    json_str = json.dumps(input_data, sort_keys=True, default=str)
    return hashlib.sha256(json_str.encode()).hexdigest()
