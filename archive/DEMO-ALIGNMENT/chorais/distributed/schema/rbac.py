"""RBAC schema definitions.

Defines RBAC schema with:
- Role hierarchy schema
- Node-level RBAC schema
- Plan-level RBAC schema
- Provenance-level RBAC schema
- Routing-level RBAC schema
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional
from enum import Enum

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


RBAC_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


class RoleLevel(Enum):
    """RBAC role levels."""
    VIEWER = "viewer"
    OPERATOR = "operator"
    ADMIN = "admin"


@dataclass(frozen=True)
class RBACSchema:
    """Complete RBAC schema."""
    version: SchemaVersion
    roles: List[RoleLevel]
    permissions: Dict[str, List[str]]  # role -> [permissions]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "roles": sorted([r.value for r in self.roles]),
            "permissions": {
                k: sorted(v) for k, v in sorted(self.permissions.items())
            },
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_rbac_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for RBAC."""
    return SchemaMetadata.create(
        schema_type="rbac",
        version=RBAC_SCHEMA_VERSION,
        schema_definition={
            "type": "rbac",
            "roles": "list[role_level]",
            "permissions": "dict[string, list[string]]",
        },
        compatibility_matrix={
            "registry": "1.0.0",
            "governance": "1.0.0",
            "provenance": "1.0.0",
        },
        description="RBAC schema with role hierarchy and permissions",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
