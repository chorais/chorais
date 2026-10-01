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

from collections.abc import Mapping
from dataclasses import dataclass, is_dataclass, replace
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


# -------------------------------------------------------------------------
# Delegation identity (D-8; readiness §9, RATIFIED 2026-09-29 as DR-1)
# -------------------------------------------------------------------------

# x8133 precedent (Q-M2.1-4 Option 1): wall-clock lifecycle stamps are
# audit/observability data but must not participate in deterministic identity,
# so they are normalised to this sentinel in the hash representation only.
# The sentinel renders as 1970-01-01T00:00:00Z in canonical JSON.
_LIFECYCLE_HASH_SENTINEL = datetime(1970, 1, 1, tzinfo=timezone.utc)


# §9.1 register: the exact stable-field inputs of a delegation identity.
# runtime_metadata is deliberately NOT an input — the Chorais seam places the
# computed identity and the counter INTO runtime_metadata (no circularity).
DELEGATION_IDENTITY_INPUTS = (
    "actor_reference",
    "actor_type",
    "context_values",
    "delegation_counter",
    "execution_id",
    "execution_parameters",
    "stage_id",
)


def _normalise_lifecycle_stamps(value: Any) -> Any:
    """Mirror of ``execution_envelope._normalise_lifecycle_stamps`` (x8133).

    Lifecycle-stamped dataclasses reaching delegation identity inputs (e.g. a
    governance lifecycle carrier inside context values) have their lifecycle
    stamps replaced with the sentinel via ``replace`` — the caller's original
    object is never altered (M-S9).
    """
    try:
        if not is_dataclass(value) or isinstance(value, type):
            return value
        lifecycle = getattr(value, "lifecycle", None)
        if (
            lifecycle is None
            or not is_dataclass(lifecycle)
            or isinstance(lifecycle, type)
        ):
            return value
        if isinstance(
            getattr(lifecycle, "creation_timestamp", None), datetime
        ) and isinstance(getattr(lifecycle, "update_timestamp", None), datetime):
            return replace(
                value,
                lifecycle=replace(
                    lifecycle,
                    creation_timestamp=_LIFECYCLE_HASH_SENTINEL,
                    update_timestamp=_LIFECYCLE_HASH_SENTINEL,
                ),
            )
        return value
    except (TypeError, ValueError):
        return value


def _stable_value(value: Any) -> Any:
    """Recursively normalise delegation-identity hash values (readiness §9.2).

    x8133 ``_stable_meta`` precedent: wall-clock influence is removed from the
    hash representation only — operational payloads are untouched (M-S9).
    Unlike the scena hash (where an authored ``created_at`` remains in identity
    by design), delegation identity inputs are runtime-carried values, so any
    datetime found inside them is a lifecycle stamp and is normalised.
    """
    if isinstance(value, Mapping):
        return {key: _stable_value(value[key]) for key in sorted(value)}
    if isinstance(value, (list, tuple)):
        return [_stable_value(item) for item in value]
    if isinstance(value, datetime):
        return _LIFECYCLE_HASH_SENTINEL.isoformat()
    return _normalise_lifecycle_stamps(value)


def compute_stable_values_hash(values: Mapping[str, Any]) -> str:
    """Deterministic hash over request-carried value mappings (readiness §9.1).

    Values are normalised through ``_stable_value`` then canonicalised exactly
    like ``compute_input_hash``/``compute_registry_hash`` in this module.
    """
    if not isinstance(values, Mapping):
        raise TypeError("values must be a mapping")
    stable = _stable_value(dict(values))
    return hashlib.sha256(json.dumps(stable, sort_keys=True, default=str).encode()).hexdigest()


def compute_delegation_identity(
    *,
    execution_id: str,
    stage_id: str,
    actor_reference: str,
    actor_type: str,
    context_values: Mapping[str, Any],
    execution_parameters: Mapping[str, Any],
    delegation_counter: int,
) -> str:
    """Compute the D-8 delegation identity (readiness §9, ratified as DR-1).

    Inputs are exactly the §9.1 stable-field list (``DELEGATION_IDENTITY_INPUTS``).
    Identical logical inputs (including the counter) yield an identical identity
    across fresh hubs; the counter discriminates repeat delegations within one
    execution. Component layout mirrors ``ExecutionIdentity.create``.

    Failure semantics (§9.6): invalid inputs fail loudly — TypeError for type
    violations, ValueError for structurally-valid-but-semantically-invalid
    values. No silent fallback, no default identity (M-S9).
    """
    for name, raw in (
        ("execution_id", execution_id),
        ("stage_id", stage_id),
        ("actor_reference", actor_reference),
        ("actor_type", actor_type),
    ):
        if not isinstance(raw, str):
            raise TypeError(
                f"delegation identity input {name!r} must be a str, got {type(raw).__name__}"
            )
        if not raw.strip():
            raise ValueError(f"delegation identity input {name!r} must be non-empty")
    if isinstance(delegation_counter, bool) or not isinstance(delegation_counter, int):
        raise TypeError(
            "delegation_counter must be an int, "
            f"got {type(delegation_counter).__name__}"
        )
    if delegation_counter < 1:
        raise ValueError(
            "delegation_counter must be >= 1 (a counter of 0 means no delegation), "
            f"got {delegation_counter}"
        )
    if not isinstance(context_values, Mapping):
        raise TypeError("context_values must be a mapping")
    if not isinstance(execution_parameters, Mapping):
        raise TypeError("execution_parameters must be a mapping")

    components = [
        ("actor_reference", actor_reference),
        ("actor_type", actor_type),
        ("context_values", compute_stable_values_hash(context_values)),
        ("delegation_counter", delegation_counter),
        ("execution_id", execution_id),
        ("execution_parameters", compute_stable_values_hash(execution_parameters)),
        ("stage_id", stage_id),
    ]
    sorted_components = sorted(components)
    component_json = json.dumps(sorted_components, sort_keys=True, default=str)
    return hashlib.sha256(component_json.encode()).hexdigest()
