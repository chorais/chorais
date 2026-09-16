"""
Governance metadata for distributed registry propagation.

This module defines governance constraints that control how objects propagate
between local registries and the distributed registry in Sutarti mesh.
"""

from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any, Literal
from enum import Enum
import json


class Visibility(str, Enum):
    """Visibility scope for registry objects."""
    LOCAL = "local"           # Not exported
    CLUSTER = "cluster"       # Shared within cluster
    GLOBAL = "global"         # Shared globally


class Mutability(str, Enum):
    """Mutability rules for registry objects."""
    IMMUTABLE = "immutable"           # Cannot be changed after creation
    APPEND_ONLY = "append-only"       # Can only append, not modify existing
    MUTABLE = "mutable"               # Can be freely modified


class ConflictPolicy(str, Enum):
    """How to resolve conflicts in distributed registry."""
    LAST_WRITE_WINS = "last-write-wins"  # Accept latest timestamp
    MERGE = "merge"                      # Merge changes (for objects with merge semantics)
    REJECT = "reject"                    # Reject conflicting updates


@dataclass(frozen=True)
class GovernanceMetadata:
    """
    Governance constraints for registry object propagation.
    
    Controls whether an object is exported from local to distributed registry,
    what fields are allowed, and how conflicts are resolved.
    """
    
    # Export control
    export_allowed: bool = True
    """Whether this object can be exported to distributed registry."""
    
    # Visibility scope
    visibility: Visibility = Visibility.LOCAL
    """Visibility scope: local (not exported), cluster (within mesh), or global."""
    
    # Mutability rules
    mutability: Mutability = Mutability.IMMUTABLE
    """Whether object can be modified after creation."""
    
    # Conflict resolution
    conflict_policy: ConflictPolicy = ConflictPolicy.LAST_WRITE_WINS
    """How to resolve conflicts when merging from distributed registry."""
    
    # Field-level constraints
    exported_fields: list[str] = field(default_factory=list)
    """Fields allowed to be exported (empty = all fields except private)."""
    
    private_fields: list[str] = field(default_factory=list)
    """Fields never exported (prefixed with _ or explicitly private)."""
    
    # Metadata
    hash_verified: bool = False
    """Whether object hash has been verified (for stdlib/critical objects)."""
    
    expected_hash: str | None = None
    """Expected SHA256 hash for stdlib objects."""
    
    source_node_id: str | None = None
    """Node that originally created this object."""
    
    created_at: str | None = None
    """ISO8601 timestamp of object creation."""
    
    last_updated_at: str | None = None
    """ISO8601 timestamp of last update."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary with deterministic ordering."""
        d = asdict(self)
        # Convert Enums to strings
        d['visibility'] = self.visibility.value
        d['mutability'] = self.mutability.value
        d['conflict_policy'] = self.conflict_policy.value
        # Sort for determinism
        return {k: d[k] for k in sorted(d.keys())}
    
    def to_json(self) -> str:
        """Convert to deterministic JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(',', ':'))
    
    @classmethod
    def stdlib_immutable(cls, hash_value: str | None = None) -> GovernanceMetadata:
        """Create governance for standard library objects (immutable, global)."""
        return cls(
            export_allowed=False,  # Stdlib objects don't export (pre-loaded everywhere)
            visibility=Visibility.GLOBAL,
            mutability=Mutability.IMMUTABLE,
            hash_verified=hash_value is not None,
            expected_hash=hash_value,
        )
    
    @classmethod
    def local_private(cls) -> GovernanceMetadata:
        """Create governance for local-only private objects."""
        return cls(
            export_allowed=False,
            visibility=Visibility.LOCAL,
            mutability=Mutability.MUTABLE,
        )
    
    @classmethod
    def cluster_shared(cls) -> GovernanceMetadata:
        """Create governance for cluster-shared objects."""
        return cls(
            export_allowed=True,
            visibility=Visibility.CLUSTER,
            mutability=Mutability.MUTABLE,
            conflict_policy=ConflictPolicy.MERGE,
        )


def validate_governance(obj: dict[str, Any], governance: GovernanceMetadata) -> list[str]:
    """
    Validate that object complies with its governance constraints.
    
    Returns list of violations (empty if valid).
    """
    violations = []
    
    # Check hash for stdlib objects
    if governance.expected_hash is not None:
        import hashlib
        obj_json = json.dumps(obj, sort_keys=True, separators=(',', ':'))
        computed_hash = hashlib.sha256(obj_json.encode()).hexdigest()
        if computed_hash != governance.expected_hash:
            violations.append(f"Hash mismatch: expected {governance.expected_hash}, got {computed_hash}")
    
    # Check immutability constraints
    if governance.mutability == Mutability.IMMUTABLE:
        # Cannot be modified (this is checked at write time)
        pass
    elif governance.mutability == Mutability.APPEND_ONLY:
        # Can only add fields, not modify existing (checked at write time)
        pass
    
    # Check field exports
    if governance.exported_fields:
        # Only these fields can be exported
        for field_name in governance.exported_fields:
            if field_name not in obj:
                violations.append(f"Exported field {field_name} not in object")
    
    return violations


def filter_object_for_export(
    obj: dict[str, Any],
    governance: GovernanceMetadata,
) -> dict[str, Any] | None:
    """
    Filter object according to governance constraints for export.
    
    Returns filtered object, or None if should not be exported.
    """
    if not governance.export_allowed:
        return None
    
    result = {}
    
    # Add all non-private fields, or only exported fields
    for key, value in obj.items():
        # Skip private fields
        if key in governance.private_fields or key.startswith('_'):
            continue
        
        # If exported_fields is specified, only include those
        if governance.exported_fields and key not in governance.exported_fields:
            continue
        
        result[key] = value
    
    return result


def should_export_object(governance: GovernanceMetadata) -> bool:
    """Check if object should be exported to distributed registry."""
    if not governance.export_allowed:
        return False
    if governance.visibility == Visibility.LOCAL:
        return False
    return True
