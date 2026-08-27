"""Governance schema definitions and validation.

Defines Governance schema with:
- Policy schema
- Rule schema
- Posture schema
- Versioning
- Compatibility matrix
- Provenance hooks
- Routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional
from enum import Enum

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


# Governance schema version
GOVERNANCE_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


class GovernanceAction(Enum):
    """Governance actions."""
    ALLOW = "allow"
    DENY = "deny"
    REQUIRE_APPROVAL = "require_approval"
    REQUIRE_AUDIT = "require_audit"


@dataclass(frozen=True)
class GovernancePolicy:
    """Single governance policy."""
    policy_id: str
    policy_type: str
    rules: List[Dict[str, Any]]
    action: GovernanceAction
    enforcement: str


@dataclass(frozen=True)
class GovernanceSchema:
    """Complete Governance schema."""
    version: SchemaVersion
    policies: List[GovernancePolicy]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "policies": [
                {
                    "policy_id": p.policy_id,
                    "policy_type": p.policy_type,
                    "rules": p.rules,
                    "action": p.action.value,
                    "enforcement": p.enforcement,
                }
                for p in sorted(self.policies, key=lambda p: p.policy_id)
            ],
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_governance_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Governance."""
    return SchemaMetadata.create(
        schema_type="governance",
        version=GOVERNANCE_SCHEMA_VERSION,
        schema_definition={
            "type": "governance",
            "policies": "list[governance_policy]",
            "metadata": "dict[string, any]",
        },
        compatibility_matrix={
            "scena": "1.0.0",
            "persona": "1.0.0",
            "registry": "1.0.0",
            "provenance": "1.0.0",
        },
        description="Governance schema with policies and enforcement",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
