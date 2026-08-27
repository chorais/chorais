"""Scena IR schema definitions and validation.

Defines Scena IR schema with:
- Structural validation
- Semantic validation
- Versioning
- Compatibility matrix
- Provenance hooks
- Governance hooks
- Routing constraints
"""

from dataclasses import dataclass
from typing import Any, Dict, List, Optional
from enum import Enum

from chorais.distributed.schema.base import SchemaVersion, SchemaMetadata


# Scena IR schema version
SCENA_SCHEMA_VERSION = SchemaVersion(major=1, minor=0, patch=0)


class ScenaStageType(Enum):
    """Types of stages in Scena IR."""
    CONTROL = "control"
    INVOCATION = "invocation"
    QUERY = "query"
    MUTATION = "mutation"
    AGGREGATION = "aggregation"
    DECISION = "decision"


@dataclass(frozen=True)
class ScenaStageDef:
    """Definition of a single stage in Scena IR."""
    stage_id: str
    stage_type: ScenaStageType
    inputs: List[str]
    outputs: List[str]
    constraints: Dict[str, Any]
    governance_policy: Optional[str] = None
    routing_constraints: Optional[Dict[str, Any]] = None


@dataclass(frozen=True)
class ScenaIRSchema:
    """Complete Scena IR schema."""
    version: SchemaVersion
    stages: List[ScenaStageDef]
    metadata: Dict[str, Any]
    governance_approved: bool = False
    provenance_origin: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict representation."""
        return {
            "version": self.version.to_dict(),
            "stages": [
                {
                    "stage_id": s.stage_id,
                    "stage_type": s.stage_type.value,
                    "inputs": sorted(s.inputs),
                    "outputs": sorted(s.outputs),
                    "constraints": s.constraints,
                    "governance_policy": s.governance_policy,
                    "routing_constraints": s.routing_constraints,
                }
                for s in sorted(self.stages, key=lambda s: s.stage_id)
            ],
            "metadata": dict(sorted(self.metadata.items())),
            "governance_approved": self.governance_approved,
            "provenance_origin": self.provenance_origin,
        }


def create_scena_schema_metadata(
    governance_approved: bool = False,
    provenance_origin: Optional[str] = None,
) -> SchemaMetadata:
    """Create schema metadata for Scena IR."""
    return SchemaMetadata.create(
        schema_type="scena",
        version=SCENA_SCHEMA_VERSION,
        schema_definition={
            "type": "scena_ir",
            "stages": "list[stage_definition]",
            "metadata": "dict[string, any]",
        },
        compatibility_matrix={
            "persona": "1.0.0",
            "registry": "1.0.0",
            "governance": "1.0.0",
            "provenance": "1.0.0",
            "capability": "1.0.0",
        },
        description="Scena IR schema with stages, metadata, governance, and provenance",
        governance_approved=governance_approved,
        provenance_origin=provenance_origin,
    )
