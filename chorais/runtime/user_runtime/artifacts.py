"""
Artifact views for all substrate layers.

Provides governance, provenance, determinism, replay, routing, and registry artifacts.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True, slots=True)
class DeterminismArtifact:
    """Determinism artifact."""
    
    confidence: float
    """Confidence score (0.0-1.0)."""
    
    gates_passed: int
    """Number of gates passed."""
    
    gates_failed: int
    """Number of gates failed."""
    
    status: str
    """Status: passed|failed|unknown."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "confidence": self.confidence,
            "gates_passed": self.gates_passed,
            "gates_failed": self.gates_failed,
            "status": self.status,
        }


@dataclass(frozen=True, slots=True)
class ReplayArtifact:
    """Replay equivalence artifact."""
    
    confidence: float
    """Confidence score (0.0-1.0)."""
    
    traces_aligned: int
    """Number of traces aligned."""
    
    traces_mismatched: int
    """Number of traces mismatched."""
    
    status: str
    """Status: aligned|mismatched|unknown."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "confidence": self.confidence,
            "traces_aligned": self.traces_aligned,
            "traces_mismatched": self.traces_mismatched,
            "status": self.status,
        }


@dataclass(frozen=True, slots=True)
class GovernanceArtifact:
    """Governance artifact."""
    
    approval: bool
    """Whether approved."""
    
    posture: str
    """Governance posture: strict|permissive|audit-only."""
    
    decisions_approved: int
    """Decisions approved."""
    
    decisions_rejected: int
    """Decisions rejected."""
    
    status: str
    """Status: compliant|violated."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "approval": self.approval,
            "posture": self.posture,
            "decisions_approved": self.decisions_approved,
            "decisions_rejected": self.decisions_rejected,
            "status": self.status,
        }


@dataclass(frozen=True, slots=True)
class ProvenanceArtifact:
    """Provenance artifact."""
    
    sealed: bool
    """Whether sealed."""
    
    lineages_sealed: int
    """Lineages sealed."""
    
    lineages_drifted: int
    """Lineages drifted."""
    
    status: str
    """Status: sealed|drifted."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "sealed": self.sealed,
            "lineages_sealed": self.lineages_sealed,
            "lineages_drifted": self.lineages_drifted,
            "status": self.status,
        }


@dataclass(frozen=True, slots=True)
class RoutingArtifact:
    """Routing artifact."""
    
    route_id: str
    """Route ID."""
    
    route_score: float
    """Route score (0.0-1.0)."""
    
    envelope_hash: str
    """Envelope hash for deterministic verification."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "route_id": self.route_id,
            "route_score": self.route_score,
            "envelope_hash": self.envelope_hash,
        }


@dataclass(frozen=True, slots=True)
class RegistryArtifact:
    """Registry artifact."""
    
    consistent: bool
    """Whether consistent."""
    
    partitions_consistent: int
    """Consistent partitions."""
    
    partitions_diverged: int
    """Diverged partitions."""
    
    status: str
    """Status: consistent|diverged."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "consistent": self.consistent,
            "partitions_consistent": self.partitions_consistent,
            "partitions_diverged": self.partitions_diverged,
            "status": self.status,
        }


@dataclass(frozen=True, slots=True)
class ExecutionArtifacts:
    """All execution artifacts."""
    
    determinism: DeterminismArtifact
    replay: ReplayArtifact
    governance: GovernanceArtifact
    provenance: ProvenanceArtifact
    routing: RoutingArtifact
    registry: RegistryArtifact
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "determinism": self.determinism.to_dict(),
            "replay": self.replay.to_dict(),
            "governance": self.governance.to_dict(),
            "provenance": self.provenance.to_dict(),
            "routing": self.routing.to_dict(),
            "registry": self.registry.to_dict(),
        }


class ArtifactCollector:
    """Collect execution artifacts."""
    
    def create_artifacts(
        self,
        determinism: DeterminismArtifact,
        replay: ReplayArtifact,
        governance: GovernanceArtifact,
        provenance: ProvenanceArtifact,
        routing: RoutingArtifact,
        registry: RegistryArtifact,
    ) -> ExecutionArtifacts:
        """Create execution artifacts."""
        return ExecutionArtifacts(
            determinism=determinism,
            replay=replay,
            governance=governance,
            provenance=provenance,
            routing=routing,
            registry=registry,
        )
