"""Schema compatibility matrix and cross-schema validation.

Provides:
- CompatibilityMatrix: Define compatibility between schema types
- CompatibilityChecker: Check if schemas are compatible
- Deterministic compatibility decisions with provenance
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple, Any
import json
import hashlib
from enum import Enum
from datetime import datetime

from chorais.distributed.schema.base import (
    SchemaVersion,
    CompatibilitySchemaError,
    DeterministicEncoder,
)


class CompatibilityLevel(Enum):
    """Compatibility level between schemas."""

    FULL = "full"  # Fully compatible, no restrictions
    PARTIAL = "partial"  # Compatible with restrictions
    NONE = "none"  # Not compatible
    UNKNOWN = "unknown"  # Compatibility not yet determined


@dataclass(frozen=True)
class CompatibilityDecision:
    """A compatibility decision between two schemas."""

    schema_type_a: str
    version_a: str
    schema_type_b: str
    version_b: str
    level: CompatibilityLevel
    restrictions: List[str]  # Restrictions if partial
    timestamp_utc: str
    reason: str
    decision_hash: str

    def to_dict(self) -> Dict[str, Any]:
        """Convert to deterministic dict."""
        return {
            "schema_type_a": self.schema_type_a,
            "version_a": self.version_a,
            "schema_type_b": self.schema_type_b,
            "version_b": self.version_b,
            "level": self.level.value,
            "restrictions": sorted(self.restrictions),
            "timestamp_utc": self.timestamp_utc,
            "reason": self.reason,
            "decision_hash": self.decision_hash,
        }


class CompatibilityMatrix:
    """Defines compatibility relationships between schema types.
    
    Stores and manages all pairwise compatibility rules.
    """

    # Default compatibility rules (can be overridden)
    DEFAULT_RULES = {
        # scena ↔ persona
        ("scena", "persona"): CompatibilityLevel.FULL,
        ("persona", "scena"): CompatibilityLevel.FULL,
        # scena ↔ registry
        ("scena", "registry"): CompatibilityLevel.FULL,
        ("registry", "scena"): CompatibilityLevel.FULL,
        # scena ↔ governance
        ("scena", "governance"): CompatibilityLevel.FULL,
        ("governance", "scena"): CompatibilityLevel.FULL,
        # scena ↔ provenance
        ("scena", "provenance"): CompatibilityLevel.FULL,
        ("provenance", "scena"): CompatibilityLevel.FULL,
        # persona ↔ registry
        ("persona", "registry"): CompatibilityLevel.FULL,
        ("registry", "persona"): CompatibilityLevel.FULL,
        # persona ↔ governance
        ("persona", "governance"): CompatibilityLevel.FULL,
        ("governance", "persona"): CompatibilityLevel.FULL,
        # persona ↔ provenance
        ("persona", "provenance"): CompatibilityLevel.FULL,
        ("provenance", "persona"): CompatibilityLevel.FULL,
        # registry ↔ governance
        ("registry", "governance"): CompatibilityLevel.FULL,
        ("governance", "registry"): CompatibilityLevel.FULL,
        # registry ↔ provenance
        ("registry", "provenance"): CompatibilityLevel.FULL,
        ("provenance", "registry"): CompatibilityLevel.FULL,
        # governance ↔ provenance
        ("governance", "provenance"): CompatibilityLevel.FULL,
        ("provenance", "governance"): CompatibilityLevel.FULL,
        # capability compatibility
        ("scena", "capability"): CompatibilityLevel.FULL,
        ("persona", "capability"): CompatibilityLevel.FULL,
        ("registry", "capability"): CompatibilityLevel.FULL,
        # posture compatibility
        ("scena", "posture"): CompatibilityLevel.PARTIAL,
        ("registry", "posture"): CompatibilityLevel.FULL,
        ("governance", "posture"): CompatibilityLevel.FULL,
        # trust compatibility
        ("scena", "trust"): CompatibilityLevel.PARTIAL,
        ("registry", "trust"): CompatibilityLevel.FULL,
        ("provenance", "trust"): CompatibilityLevel.FULL,
        # rbac compatibility
        ("registry", "rbac"): CompatibilityLevel.FULL,
        ("governance", "rbac"): CompatibilityLevel.FULL,
        ("provenance", "rbac"): CompatibilityLevel.FULL,
        # plugin compatibility
        ("registry", "plugin"): CompatibilityLevel.FULL,
        ("governance", "plugin"): CompatibilityLevel.FULL,
        # audit compatibility
        ("provenance", "audit"): CompatibilityLevel.FULL,
        ("governance", "audit"): CompatibilityLevel.FULL,
    }

    def __init__(self, rules: Optional[Dict[Tuple[str, str], CompatibilityLevel]] = None):
        """Initialize compatibility matrix with optional custom rules."""
        self.rules = rules or dict(self.DEFAULT_RULES)
        self._decisions: Dict[str, CompatibilityDecision] = {}

    def set_compatibility(
        self,
        schema_a: str,
        schema_b: str,
        level: CompatibilityLevel,
        restrictions: Optional[List[str]] = None,
    ) -> None:
        """Set compatibility level between two schema types."""
        self.rules[(schema_a, schema_b)] = level
        if restrictions:
            self.rules[(schema_a, schema_b)] = level  # Store base level

    def get_compatibility(
        self, schema_a: str, schema_b: str
    ) -> Optional[CompatibilityLevel]:
        """Get compatibility level between two schemas."""
        return self.rules.get((schema_a, schema_b), CompatibilityLevel.UNKNOWN)

    def is_compatible(self, schema_a: str, schema_b: str) -> bool:
        """Check if two schemas are compatible (FULL or PARTIAL)."""
        level = self.get_compatibility(schema_a, schema_b)
        return level in (CompatibilityLevel.FULL, CompatibilityLevel.PARTIAL)

    def get_all_rules(self) -> Dict[Tuple[str, str], CompatibilityLevel]:
        """Get all compatibility rules as sorted dict."""
        return dict(sorted(self.rules.items()))


class CompatibilityChecker:
    """Validates schema compatibility with provenance tracking.
    
    Ensures deterministic compatibility decisions with full audit trail.
    """

    def __init__(self):
        """Initialize compatibility checker."""
        self.matrix = CompatibilityMatrix()
        self._decisions: List[CompatibilityDecision] = []

    def check_compatibility(
        self,
        schema_type_a: str,
        version_a: SchemaVersion,
        schema_type_b: str,
        version_b: SchemaVersion,
        context: Optional[Dict[str, Any]] = None,
    ) -> Tuple[CompatibilityDecision, bool]:
        """Check compatibility between two schemas and return decision.
        
        Returns:
            (decision, is_compatible)
        """
        # Get base compatibility level
        level = self.matrix.get_compatibility(schema_type_a, schema_type_b)

        # Build reason
        restrictions = []
        reason = f"{schema_type_a}@{version_a} vs {schema_type_b}@{version_b}"

        if level == CompatibilityLevel.NONE:
            reason += " - INCOMPATIBLE SCHEMA TYPES"
        elif level == CompatibilityLevel.PARTIAL:
            restrictions = [
                f"Version {version_a} has limited compatibility with {schema_type_b}",
                "Subset of fields may be rejected",
            ]

        # Create deterministic decision hash
        decision_data = {
            "schema_type_a": schema_type_a,
            "version_a": str(version_a),
            "schema_type_b": schema_type_b,
            "version_b": str(version_b),
            "level": level.value,
            "restrictions": sorted(restrictions),
            "reason": reason,
        }
        decision_json = json.dumps(
            decision_data, sort_keys=True, cls=DeterministicEncoder
        )
        decision_hash = hashlib.sha256(decision_json.encode()).hexdigest()

        decision = CompatibilityDecision(
            schema_type_a=schema_type_a,
            version_a=str(version_a),
            schema_type_b=schema_type_b,
            version_b=str(version_b),
            level=level,
            restrictions=restrictions,
            timestamp_utc=datetime.utcnow().isoformat() + "Z",
            reason=reason,
            decision_hash=decision_hash,
        )

        self._decisions.append(decision)

        is_compatible = level in (
            CompatibilityLevel.FULL,
            CompatibilityLevel.PARTIAL,
        )
        return decision, is_compatible

    def check_multi_schema_compatibility(
        self, schemas: Dict[str, SchemaVersion]
    ) -> Tuple[List[CompatibilityDecision], bool]:
        """Check if multiple schemas are mutually compatible.
        
        Returns:
            (decisions, all_compatible)
        """
        decisions = []
        all_compatible = True

        schema_types = sorted(schemas.keys())  # Deterministic order
        for i, type_a in enumerate(schema_types):
            for type_b in schema_types[i + 1 :]:
                decision, compatible = self.check_compatibility(
                    type_a, schemas[type_a], type_b, schemas[type_b]
                )
                decisions.append(decision)
                if not compatible:
                    all_compatible = False

        return decisions, all_compatible

    def get_decision_history(
        self, schema_type_a: Optional[str] = None
    ) -> List[CompatibilityDecision]:
        """Get compatibility decision history."""
        if schema_type_a:
            return [
                d for d in self._decisions
                if d.schema_type_a == schema_type_a
                or d.schema_type_b == schema_type_a
            ]
        return list(self._decisions)

    def reset(self) -> None:
        """Reset compatibility checker (for testing)."""
        self.matrix = CompatibilityMatrix()
        self._decisions.clear()


# Global singleton instance
_compatibility_checker: Optional[CompatibilityChecker] = None


def get_compatibility_checker() -> CompatibilityChecker:
    """Get or create global compatibility checker singleton."""
    global _compatibility_checker
    if _compatibility_checker is None:
        _compatibility_checker = CompatibilityChecker()
    return _compatibility_checker


def reset_compatibility_checker() -> None:
    """Reset global compatibility checker (for testing)."""
    global _compatibility_checker
    if _compatibility_checker:
        _compatibility_checker.reset()
    _compatibility_checker = None
