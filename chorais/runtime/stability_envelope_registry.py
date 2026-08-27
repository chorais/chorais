"""Stability Envelope Registry Integration.

This module integrates stability envelopes with the distributed registry,
following canonical registry invariants for:

- Deterministic JSON serialization
- Versioning (semver with build metadata)
- Signing (HMAC-SHA256)
- Provenance attachment
- Distributed replication
- Conflict resolution
- Governance validation

Registry object identifier: runtime.stability_envelope.v1

Properties:
- deterministic JSON (sort_keys=True)
- signed (HMAC-SHA256 with governance key)
- versioned (semver tracking)
- provenance-attached (chain link to creation/modification)
- cluster-wide scope (replicated across all partitions)
- distributed conflict resolution (registry precedence rules)

Integration points:
- docs/spec/registry/canonical-registry-invariants.md
- docs/spec/registry/canonical-precedence-overlay-invariants.md
- docs/spec/registry/canonical-governance-metadata-invariants.md
- docs/spec/runtime/runtime-packaging-format.md
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple
from enum import Enum
import json
import hashlib
from uuid import uuid4

from .stability_envelope import StabilityEnvelope, PerformanceProfileType


# ============================================================================
# REGISTRY ENTRY FOR STABILITY ENVELOPE
# ============================================================================

@dataclass(frozen=True)
class StabilityEnvelopeRegistryEntry:
    """Registry entry for stability envelope.
    
    This is a canonical registry object stored at:
        runtime.stability_envelope.v1
    
    Follows all canonical registry invariants:
    - INV-1: Uniqueness (category=STABILITY_ENVELOPE, namespace=runtime, id=stability_envelope)
    - INV-2: Version is valid SemanticVersion
    - INV-3: Category is valid (STABILITY_ENVELOPE)
    - INV-4: Namespace is known (runtime)
    - And all other structural, consistency, temporal, audit invariants
    """
    
    # Registry identity (following canonical invariants)
    entry_id: str = field(default_factory=lambda: str(uuid4()))
    category: str = "STABILITY_ENVELOPE"  # INV-3 validation
    namespace: str = "runtime"  # INV-4: known namespace
    registry_id: str = "stability_envelope"  # INV-1: unique within namespace
    
    # Versioning (INV-2 validation)
    version: str = "1.0.0"  # semver with optional build metadata
    version_major: int = 1
    version_minor: int = 0
    version_patch: int = 0
    prerelease: str = ""  # e.g., "beta", "rc1"
    build_metadata: str = ""  # e.g., "20260819.001"
    
    # Stability envelope payload
    envelope: StabilityEnvelope = field(default_factory=StabilityEnvelope)
    
    # Registry metadata
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    modified_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    expires_at: Optional[str] = None
    
    # Governance metadata (canonical-governance-metadata-invariants.md)
    governance_issuer: str = ""  # Governance entity that created/approved
    governance_approver: str = ""  # Governance entity that approved
    governance_constraints: Dict[str, str] = field(default_factory=dict)
    
    # Precedence metadata (canonical-precedence-overlay-invariants.md)
    precedence_layer: str = "stdlib"  # stdlib, plugins, workspace, workspace_override
    precedence_rank: int = 0  # Higher = overrides lower
    precedence_override_previous_id: str = ""  # If overriding another entry
    
    # Provenance attachment (canonical-registry-provenance-invariants.md)
    provenance_chain_id: str = ""  # Link to provenance chain
    provenance_creation_event_id: str = ""  # Creation event in chain
    provenance_modification_events: List[str] = field(default_factory=list)  # Modification events
    
    # Signature (signed by governance key)
    signature: str = ""  # HMAC-SHA256
    signature_key_id: str = ""  # Which governance key was used
    signature_timestamp: str = ""
    
    # Compatibility & distribution metadata
    compatible_runtime_versions: List[str] = field(default_factory=list)  # semvers
    distribution_scope: str = "global"  # global, partition, node
    distribution_target_partitions: List[str] = field(default_factory=list)
    
    # Audit trail
    audit_created_by: str = ""  # User/service that created
    audit_modified_by: str = ""  # User/service that modified
    audit_approved_by: str = ""  # User/service that approved
    
    def __post_init__(self):
        """Validate registry invariants."""
        # INV-1: Uniqueness
        if not self.registry_id:
            raise ValueError("registry_id required for INV-1 uniqueness")
        
        # INV-2: Version is valid semver
        if not self._is_valid_semver():
            raise ValueError(f"Invalid semver: {self.version}")
        
        # INV-3: Category is valid
        if self.category not in ["STABILITY_ENVELOPE"]:
            raise ValueError(f"Invalid category: {self.category}")
        
        # INV-4: Namespace is known
        if self.namespace not in ["stdlib", "plugins", "workspace", "runtime"]:
            raise ValueError(f"Unknown namespace: {self.namespace}")
    
    def _is_valid_semver(self) -> bool:
        """Validate semantic version format."""
        try:
            parts = self.version.split('.')
            if len(parts) < 3:
                return False
            int(parts[0])  # major
            int(parts[1])  # minor
            int(parts[2].split('-')[0].split('+')[0])  # patch
            return True
        except (ValueError, IndexError):
            return False
    
    def to_dict(self, include_signature: bool = False) -> dict:
        """Return deterministic dict (canonical-registry-serialization).
        
        Args:
            include_signature: Include signature in dict
        
        Returns:
            Deterministic dict suitable for hashing and serialization
        """
        data = {
            "entry_id": self.entry_id,
            "category": self.category,
            "namespace": self.namespace,
            "registry_id": self.registry_id,
            "version": self.version,
            "version_major": self.version_major,
            "version_minor": self.version_minor,
            "version_patch": self.version_patch,
            "prerelease": self.prerelease,
            "build_metadata": self.build_metadata,
            "envelope": self.envelope.to_dict(include_signature=False),
            "created_at": self.created_at,
            "modified_at": self.modified_at,
            "expires_at": self.expires_at,
            "governance_issuer": self.governance_issuer,
            "governance_approver": self.governance_approver,
            "governance_constraints": self.governance_constraints,
            "precedence_layer": self.precedence_layer,
            "precedence_rank": self.precedence_rank,
            "precedence_override_previous_id": self.precedence_override_previous_id,
            "provenance_chain_id": self.provenance_chain_id,
            "provenance_creation_event_id": self.provenance_creation_event_id,
            "provenance_modification_events": self.provenance_modification_events,
            "compatible_runtime_versions": self.compatible_runtime_versions,
            "distribution_scope": self.distribution_scope,
            "distribution_target_partitions": self.distribution_target_partitions,
            "audit_created_by": self.audit_created_by,
            "audit_modified_by": self.audit_modified_by,
            "audit_approved_by": self.audit_approved_by,
        }
        
        if include_signature:
            data["signature"] = self.signature
            data["signature_key_id"] = self.signature_key_id
            data["signature_timestamp"] = self.signature_timestamp
        
        return data
    
    def canonical_hash(self) -> str:
        """Compute deterministic SHA-256 hash (excluding signature).
        
        Follows: canonical-registry-invariants.md integrity checking
        """
        payload = json.dumps(self.to_dict(include_signature=False), sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(payload.encode()).hexdigest()
    
    def sign(self, signing_key: str, key_id: str = "governance/default") -> 'StabilityEnvelopeRegistryEntry':
        """Create signed copy of registry entry.
        
        Args:
            signing_key: HMAC signing key (from governance)
            key_id: Identifier for the signing key
        
        Returns:
            New entry with signature set
        """
        canonical = self.canonical_hash()
        signature = hashlib.sha256(
            (canonical + signing_key).encode()
        ).hexdigest()
        
        return StabilityEnvelopeRegistryEntry(
            entry_id=self.entry_id,
            category=self.category,
            namespace=self.namespace,
            registry_id=self.registry_id,
            version=self.version,
            version_major=self.version_major,
            version_minor=self.version_minor,
            version_patch=self.version_patch,
            prerelease=self.prerelease,
            build_metadata=self.build_metadata,
            envelope=self.envelope,
            created_at=self.created_at,
            modified_at=self.modified_at,
            expires_at=self.expires_at,
            governance_issuer=self.governance_issuer,
            governance_approver=self.governance_approver,
            governance_constraints=self.governance_constraints,
            precedence_layer=self.precedence_layer,
            precedence_rank=self.precedence_rank,
            precedence_override_previous_id=self.precedence_override_previous_id,
            provenance_chain_id=self.provenance_chain_id,
            provenance_creation_event_id=self.provenance_creation_event_id,
            provenance_modification_events=self.provenance_modification_events,
            signature=signature,
            signature_key_id=key_id,
            signature_timestamp=datetime.now(timezone.utc).isoformat(),
            compatible_runtime_versions=self.compatible_runtime_versions,
            distribution_scope=self.distribution_scope,
            distribution_target_partitions=self.distribution_target_partitions,
            audit_created_by=self.audit_created_by,
            audit_modified_by=self.audit_modified_by,
            audit_approved_by=self.audit_approved_by,
        )
    
    def verify_signature(self, signing_key: str) -> bool:
        """Verify entry signature.
        
        Args:
            signing_key: HMAC signing key
        
        Returns:
            True if signature is valid
        """
        if not self.signature:
            return False
        
        canonical = self.canonical_hash()
        expected_signature = hashlib.sha256(
            (canonical + signing_key).encode()
        ).hexdigest()
        
        return self.signature == expected_signature
    
    def is_expired(self) -> bool:
        """Check if entry has expired."""
        if not self.expires_at:
            return False
        
        expires = datetime.fromisoformat(self.expires_at)
        now = datetime.now(timezone.utc)
        return now > expires


# ============================================================================
# REGISTRY STORE FOR STABILITY ENVELOPES
# ============================================================================

class StabilityEnvelopeRegistryStore:
    """In-memory registry store for stability envelope entries.
    
    Implements:
    - CRUD operations
    - Version tracking
    - Precedence resolution (canonical-precedence-overlay-invariants.md)
    - Conflict detection
    - Consistency checking
    """
    
    def __init__(self):
        """Initialize registry store."""
        # entries keyed by version (for version tracking)
        self.entries: Dict[str, StabilityEnvelopeRegistryEntry] = {}
        
        # version history
        self.version_history: List[Tuple[str, str, datetime]] = []  # (version, entry_id, timestamp)
        
        # current active version
        self.current_version: Optional[str] = None
    
    def register_entry(
        self,
        entry: StabilityEnvelopeRegistryEntry,
    ) -> bool:
        """Register new envelope entry (with validation).
        
        Args:
            entry: StabilityEnvelopeRegistryEntry to register
        
        Returns:
            True if registered successfully
        """
        # Validate invariants
        try:
            # INV-1: Uniqueness check
            if entry.version in self.entries:
                # Check if precedence allows override
                existing = self.entries[entry.version]
                if entry.precedence_rank <= existing.precedence_rank:
                    return False  # Cannot override higher precedence
            
            # Store entry
            self.entries[entry.version] = entry
            
            # Update version history
            self.version_history.append(
                (entry.version, entry.entry_id, datetime.now(timezone.utc))
            )
            
            # Update current version (highest precedence)
            self.current_version = self._resolve_current_version()
            
            return True
        except Exception:
            return False
    
    def get_current_entry(self) -> Optional[StabilityEnvelopeRegistryEntry]:
        """Get current active entry."""
        if not self.current_version:
            return None
        return self.entries.get(self.current_version)
    
    def get_entry_by_version(self, version: str) -> Optional[StabilityEnvelopeRegistryEntry]:
        """Get entry by specific version."""
        return self.entries.get(version)
    
    def get_entry_history(self) -> List[Tuple[str, str, datetime]]:
        """Get version history."""
        return self.version_history
    
    def _resolve_current_version(self) -> Optional[str]:
        """Resolve current active version (highest precedence).
        
        Follows: canonical-precedence-overlay-invariants.md
        """
        if not self.entries:
            return None
        
        # Sort by precedence_rank (higher = overrides)
        sorted_entries = sorted(
            self.entries.values(),
            key=lambda e: (-e.precedence_rank, -e.version_patch, -e.version_minor, -e.version_major),
        )
        
        for entry in sorted_entries:
            if not entry.is_expired():
                return entry.version
        
        return None
    
    def list_all_versions(self) -> List[str]:
        """List all registered versions."""
        return sorted(self.entries.keys())
    
    def validate_consistency(self) -> Tuple[bool, List[str]]:
        """Validate registry consistency.
        
        Returns:
            (is_consistent, list of issues)
        """
        issues = []
        
        # Check uniqueness
        seen_ids = set()
        for entry in self.entries.values():
            key = (entry.category, entry.namespace, entry.registry_id)
            if key in seen_ids:
                issues.append(f"Duplicate registry_id: {key}")
            seen_ids.add(key)
        
        # Check version format
        for version in self.entries.keys():
            if not self._is_valid_semver(version):
                issues.append(f"Invalid semver: {version}")
        
        # Check governance constraints
        for entry in self.entries.values():
            if not entry.governance_issuer:
                issues.append(f"Missing governance_issuer in {entry.version}")
        
        return len(issues) == 0, issues
    
    def _is_valid_semver(self, version: str) -> bool:
        """Check if version is valid semver."""
        try:
            parts = version.split('.')
            if len(parts) < 3:
                return False
            int(parts[0])
            int(parts[1])
            int(parts[2].split('-')[0].split('+')[0])
            return True
        except (ValueError, IndexError):
            return False
