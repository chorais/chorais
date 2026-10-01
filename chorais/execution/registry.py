"""
Provider registry and backend interfaces.

The ProviderRegistry is the only coupling point between the ExecutionEngine
and external providers/backends (LLM, HTTP, function, tool, etc.).

The ExecutionEngine does NOT know:
- how a provider works
- how a model is invoked
- how a backend is implemented

It only knows:
```python
backend = registry.get_backend(provider_name)
result = backend.execute(model_name, args, context)
```

This design ensures the engine remains pure orchestration logic.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from chorais.execution.types import ExecutionContext


@dataclass(slots=True)
class CapabilityMetadata:
    """
    Metadata about a capability (e.g., 'streaming', 'tool_use', 'vision').

    Attributes:
        name: Capability name.
        supported: Whether the capability is supported.
        details: Additional capability details.
    """

    name: str
    supported: bool = True
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ModelMetadata:
    """
    Metadata about a model available in a provider.

    Attributes:
        provider: Provider name (e.g., 'openai', 'anthropic').
        model_name: Model identifier (e.g., 'gpt-4', 'claude-3-opus').
        version: Model version (e.g., '2024-01').
        capabilities: List of supported capabilities.
        metadata: Additional model metadata.
    """

    provider: str
    model_name: str
    version: str | None = None
    capabilities: list[CapabilityMetadata] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ProviderMetadata:
    """
    Metadata about a provider.

    Attributes:
        name: Provider name (e.g., 'openai', 'anthropic', 'function').
        provider_type: Type of provider ('llm', 'http', 'function', 'tool', etc.).
        version: Provider implementation version.
        models: Available models in this provider.
        capabilities: Provider-level capabilities.
        metadata: Additional provider metadata.
    """

    name: str
    provider_type: str
    version: str | None = None
    models: list[ModelMetadata] = field(default_factory=list)
    capabilities: list[CapabilityMetadata] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


class ProviderBackend(ABC):
    """
    Abstract base class for provider backends.

    A ProviderBackend is responsible for executing a specific provider's
    work (e.g., calling an LLM, making an HTTP request, running a function).

    The ExecutionEngine does NOT know how the backend works. It only calls:
    ```python
    result = backend.execute(model_name, args, context)
    ```

    Concrete implementations may wrap OpenAI APIs, Anthropic APIs, HTTP
    endpoints, local functions, tools, or any other execution mechanism.
    """

    @abstractmethod
    def execute(
        self, model: str, args: dict[str, Any], context: ExecutionContext
    ) -> Any:
        """
        Execute work with the given model and arguments.

        Args:
            model: Model identifier (e.g., 'gpt-4', 'claude-3-opus').
            args: Arguments to pass to the model (provider-specific format).
            context: Current execution context (for access to memory, signals, etc.).

        Returns:
            Result of the execution (provider-specific format).

        Raises:
            ExecutionError: If execution fails (subclass-specific).
        """
        ...


class ProviderRegistry(ABC):
    """
    Abstract base class for provider registries.

    .. deprecated:: Batch M (HITL-3, R-E)
        Deprecated-by-contract: superseded by the hub-backed provider
        registry (``chorais.providers.registry.ProviderRegistry`` / runtime
        registry hub). Retained for the legacy ExecutionEngine wiring path;
        migration surface: ``chorais.execution.compat.provider_registry_shim``.
        New provider integrations must bind through the hub. Record-only
        under Batch M — no behavioural change.

    The Registry is the ONLY coupling point between the ExecutionEngine
    and the outside world.

    The ExecutionEngine asks the Registry:
    - "Give me the backend for provider X"

    The Registry's responsibilities:
    - map provider names → ProviderBackend instances
    - map model names → provider/model metadata
    - expose provider capabilities
    - expose model capabilities
    - allow mocking for tests

    The Registry is the runtime's authoritative source of:
    - providers
    - models
    - tools
    - capabilities
    """

    @abstractmethod
    def get_backend(self, provider: str) -> ProviderBackend:
        """
        Get the backend for a provider.

        Args:
            provider: Provider name (e.g., 'openai', 'anthropic').

        Returns:
            ProviderBackend instance for the provider.

        Raises:
            ProviderNotFoundError: If provider is not registered.
        """
        ...


# ========================================================================
# CEIT-2.7.0 Phase 4: Distributed Registry Consistency
# ========================================================================

import hashlib
import json
from datetime import datetime, timezone
from dataclasses import dataclass, field


def _canonical_json_str(obj: Any) -> str:
    """Serialize object to canonical JSON for hashing."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _compute_canonical_hash(obj: Any) -> str:
    """Compute SHA256 hash of canonical JSON."""
    canonical = _canonical_json_str(obj)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class RegistryEntryTamperProofing:
    """Tamper-proofing metadata for a registry entry."""
    
    entry_metadata_hash: str
    """SHA256 hash of entry metadata (name, type, version)."""
    
    entry_provenance_hash: str
    """SHA256 hash of entry provenance chain."""
    
    entry_payload_hash: str
    """SHA256 hash of entry payload."""
    
    last_modification_timestamp: str
    """UTC timestamp of last modification."""
    
    modifying_node_id: str
    """ID of node that last modified entry (must be deterministic identity)."""
    
    modification_signature: str
    """Canonical signature of modifying node."""


@dataclass(frozen=True, slots=True)
class RegistryEntrySourceProvenance:
    """Source provenance enforcement for a registry entry."""
    
    source_node_id: str
    """Originating node ID."""
    
    source_partition_id: str
    """Originating partition ID."""
    
    source_trust_rank: int
    """Trust rank of source (0=unknown to 7=high_trust)."""
    
    source_lineage: tuple[str, ...] = field(default_factory=tuple)
    """Chain of custody (sequence of node IDs handling entry)."""
    
    federation_posture: str = "restricted"
    """Federation posture of source (open, restricted, hardened, etc.)."""


@dataclass(frozen=True, slots=True)
class DistributedRegistryState:
    """State of registry across distributed partitions."""
    
    registry_entries: dict[str, dict[str, Any]]
    """Dict mapping entry_id -> entry metadata."""
    
    tamper_proofing_metadata: dict[str, RegistryEntryTamperProofing]
    """Tamper-proofing metadata per entry."""
    
    source_provenance: dict[str, RegistryEntrySourceProvenance]
    """Source provenance per entry."""
    
    version_vector: list[int]
    """Version vector tracking updates across nodes."""
    
    registry_version: int
    """Overall registry version."""
    
    registry_hash: str
    """Canonical hash of entire distributed registry state."""
    
    node_id: str
    """Local node ID."""
    
    partition_id: str
    """Local partition ID."""
    
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    """Timestamp of state capture."""


def get_distributed_registry_state(
    registry_entries: dict[str, Any],
    *,
    node_id: str,
    partition_id: str,
    trust_rank: int = 4,
) -> DistributedRegistryState:
    """
    Capture distributed registry state with tamper-proofing and provenance.
    
    Args:
        registry_entries: Current registry entries
        node_id: Local node identifier
        partition_id: Local partition identifier
        trust_rank: Trust rank of this node (0-7)
    
    Returns:
        DistributedRegistryState with security metadata
    """
    tamper_proof = {}
    source_prov = {}
    
    for entry_id, entry in registry_entries.items():
        # Extract entry components
        metadata = {
            "id": entry.get("id", entry_id),
            "type": entry.get("type", "unknown"),
            "version": entry.get("version", "1.0"),
        }
        provenance = entry.get("provenance", {})
        payload = {k: v for k, v in entry.items() if k not in ("provenance", "id", "type", "version")}
        
        # Compute hashes
        metadata_hash = _compute_canonical_hash(metadata)
        provenance_hash = _compute_canonical_hash(provenance)
        payload_hash = _compute_canonical_hash(payload)
        
        # Create tamper-proofing metadata
        timestamp = datetime.now(timezone.utc).isoformat()
        tamper_proof[entry_id] = RegistryEntryTamperProofing(
            entry_metadata_hash=metadata_hash,
            entry_provenance_hash=provenance_hash,
            entry_payload_hash=payload_hash,
            last_modification_timestamp=timestamp,
            modifying_node_id=node_id,
            modification_signature=_compute_canonical_hash({"node_id": node_id, "timestamp": timestamp}),
        )
        
        # Create source provenance
        existing_lineage = provenance.get("lineage", []) if isinstance(provenance, dict) else []
        if node_id not in existing_lineage:
            existing_lineage = list(existing_lineage) + [node_id]
        
        source_prov[entry_id] = RegistryEntrySourceProvenance(
            source_node_id=node_id,
            source_partition_id=partition_id,
            source_trust_rank=trust_rank,
            source_lineage=tuple(existing_lineage),
            federation_posture=entry.get("federation_posture", "restricted"),
        )
    
    # Compute version vector (simplified: one counter per 8 entries)
    version_vector = [0] * min(4, (len(registry_entries) // 8) + 1)
    if registry_entries:
        version_vector[0] = len(registry_entries)
    
    # Compute registry hash
    state_dict = {
        "entries": {k: _compute_canonical_hash(v) for k, v in sorted(registry_entries.items())},
        "version_vector": version_vector,
        "node_id": node_id,
        "partition_id": partition_id,
    }
    registry_hash = _compute_canonical_hash(state_dict)
    
    return DistributedRegistryState(
        registry_entries=registry_entries,
        tamper_proofing_metadata=tamper_proof,
        source_provenance=source_prov,
        version_vector=version_vector,
        registry_version=1,
        registry_hash=registry_hash,
        node_id=node_id,
        partition_id=partition_id,
    )


def apply_distributed_registry_update(
    current_state: DistributedRegistryState,
    update_entry_id: str,
    update_payload: dict[str, Any],
    *,
    source_trust_rank: int,
    validate_provenance: bool = True,
    validate_tamper_proof: bool = True,
) -> tuple[DistributedRegistryState, list[str]]:
    """
    Apply registry update with security and provenance validation.
    
    Args:
        current_state: Current distributed registry state
        update_entry_id: Entry ID being updated
        update_payload: New entry payload
        source_trust_rank: Trust rank of update source
        validate_provenance: Whether to validate source provenance
        validate_tamper_proof: Whether to validate tamper-proofing
    
    Returns:
        Tuple of (updated_state, list of validation errors)
    """
    errors = []
    
    # Validate tamper-proofing if enabled
    if validate_tamper_proof and update_entry_id in current_state.tamper_proofing_metadata:
        old_tp = current_state.tamper_proofing_metadata[update_entry_id]
        # Check timestamp progression
        new_timestamp = datetime.now(timezone.utc).isoformat()
        if new_timestamp < old_tp.last_modification_timestamp:
            errors.append(f"Timestamp regression detected for {update_entry_id}")
    
    # Validate source provenance if enabled
    if validate_provenance and update_entry_id in current_state.source_provenance:
        old_prov = current_state.source_provenance[update_entry_id]
        if source_trust_rank < old_prov.source_trust_rank:
            errors.append(f"Trust rank decrease not allowed for {update_entry_id}")
    
    if errors:
        return current_state, errors
    
    # Apply update
    updated_entries = dict(current_state.registry_entries)
    updated_entries[update_entry_id] = update_payload
    
    # Create new state with updated hashes
    new_state = get_distributed_registry_state(
        updated_entries,
        node_id=current_state.node_id,
        partition_id=current_state.partition_id,
        trust_rank=source_trust_rank,
    )
    
    return new_state, []


def validate_distributed_registry_consistency(
    states_by_node: dict[str, DistributedRegistryState],
) -> tuple[bool, list[str]]:
    """
    Validate registry consistency across distributed nodes.
    
    Args:
        states_by_node: Dict mapping node_id -> DistributedRegistryState
    
    Returns:
        Tuple of (is_consistent, list of violation descriptions)
    """
    violations = []
    
    if not states_by_node:
        return True, []
    
    if len(states_by_node) == 1:
        # Single node always consistent
        return True, []
    
    # Check version monotonicity (all should be same version across partitions)
    versions = {node_id: state.registry_version for node_id, state in states_by_node.items()}
    if len(set(versions.values())) > 1:
        violations.append(f"Version mismatch across nodes: {versions}")
    
    # Check entry consistency - all nodes should have the same entries
    first_state = next(iter(states_by_node.values()))
    expected_entry_ids = set(first_state.registry_entries.keys())
    
    for node_id, state in states_by_node.items():
        node_entry_ids = set(state.registry_entries.keys())
        if node_entry_ids != expected_entry_ids:
            missing = expected_entry_ids - node_entry_ids
            extra = node_entry_ids - expected_entry_ids
            if missing:
                violations.append(f"Node {node_id} missing entries: {missing}")
            if extra:
                violations.append(f"Node {node_id} has extra entries: {extra}")
    
    # Check entry values match across nodes (content consistency, not hash)
    for entry_id in expected_entry_ids:
        entry_values = {
            node_id: _canonical_json_str(state.registry_entries.get(entry_id, {}))
            for node_id, state in states_by_node.items()
        }
        if len(set(entry_values.values())) > 1:
            violations.append(f"Entry {entry_id} content mismatch across nodes")
    
    is_consistent = len(violations) == 0
    return is_consistent, violations


__all__ = [
    "CapabilityMetadata",
    "ModelMetadata",
    "ProviderBackend",
    "ProviderMetadata",
    "ProviderRegistry",
    "DistributedRegistryState",
    "RegistryEntryTamperProofing",
    "RegistryEntrySourceProvenance",
    "get_distributed_registry_state",
    "apply_distributed_registry_update",
    "validate_distributed_registry_consistency",
]
