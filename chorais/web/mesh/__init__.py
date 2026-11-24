"""Mesh infrastructure for distributed system visualization (CEIT-2.8.5.1)."""

# P7 Stage 4A (AD-P7-PHASE4-COMPOSITE-01): the mesh endpoint router skin
# (`endpoints.py`) and its sibling endpoint modules retired as unmounted
# orphan surfaces. Models/adapter machinery retained as deferred DEMO-AL:4
# recovery assets (R-4).
from .adapter import MeshAdapter, get_mesh_adapter
from .models import (
    CertificationMetadata,
    CertificationStatus,
    FastlaneMetadata,
    FastlaneStatus,
    MeshNode,
    MeshTopology,
    NodeCapability,
    NodeHealth,
    NodePosture,
    NodeTrustRank,
    ProvenanceSummary,
    RoutingEdge,
    RoutingPlan,
    SchemaMetadata,
    clear_current_mesh_topology,
    create_mesh_node,
    create_mesh_topology,
    get_current_mesh_topology,
    set_current_mesh_topology,
)

__all__ = [
    "MeshAdapter",
    "get_mesh_adapter",
    "CertificationMetadata",
    "CertificationStatus",
    "FastlaneMetadata",
    "FastlaneStatus",
    "MeshNode",
    "MeshTopology",
    "NodeCapability",
    "NodeHealth",
    "NodePosture",
    "NodeTrustRank",
    "ProvenanceSummary",
    "RoutingEdge",
    "RoutingPlan",
    "SchemaMetadata",
    "clear_current_mesh_topology",
    "create_mesh_node",
    "create_mesh_topology",
    "get_current_mesh_topology",
    "set_current_mesh_topology",
]
