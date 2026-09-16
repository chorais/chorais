"""
Unit tests for user_runtime artifacts module.
"""

import pytest
from chorais.runtime.user_runtime.artifacts import (
    DeterminismArtifact,
    ReplayArtifact,
    GovernanceArtifact,
    ProvenanceArtifact,
    RoutingArtifact,
    RegistryArtifact,
    ExecutionArtifacts,
    ArtifactCollector,
)


class TestDeterminismArtifact:
    """Tests for DeterminismArtifact."""
    
    def test_creation(self):
        """Test creating determinism artifact."""
        artifact = DeterminismArtifact(
            confidence=0.95,
            gates_passed=10,
            gates_failed=0,
            status="passed",
        )
        
        assert artifact.confidence == 0.95
        assert artifact.gates_passed == 10
        assert artifact.status == "passed"
    
    def test_to_dict(self):
        """Test converting to dict."""
        artifact = DeterminismArtifact(
            confidence=0.90,
            gates_passed=9,
            gates_failed=1,
            status="failed",
        )
        
        data = artifact.to_dict()
        
        assert data["confidence"] == 0.90
        assert data["gates_failed"] == 1


class TestReplayArtifact:
    """Tests for ReplayArtifact."""
    
    def test_creation(self):
        """Test creating replay artifact."""
        artifact = ReplayArtifact(
            confidence=0.85,
            traces_aligned=8,
            traces_mismatched=2,
            status="mismatched",
        )
        
        assert artifact.confidence == 0.85
        assert artifact.traces_aligned == 8


class TestGovernanceArtifact:
    """Tests for GovernanceArtifact."""
    
    def test_creation(self):
        """Test creating governance artifact."""
        artifact = GovernanceArtifact(
            approval=True,
            posture="strict",
            decisions_approved=5,
            decisions_rejected=0,
            status="compliant",
        )
        
        assert artifact.approval is True
        assert artifact.posture == "strict"


class TestProvenanceArtifact:
    """Tests for ProvenanceArtifact."""
    
    def test_creation(self):
        """Test creating provenance artifact."""
        artifact = ProvenanceArtifact(
            sealed=True,
            lineages_sealed=10,
            lineages_drifted=0,
            status="sealed",
        )
        
        assert artifact.sealed is True
        assert artifact.lineages_sealed == 10


class TestRoutingArtifact:
    """Tests for RoutingArtifact."""
    
    def test_creation(self):
        """Test creating routing artifact."""
        artifact = RoutingArtifact(
            route_id="route-123",
            route_score=0.95,
            envelope_hash="abc123",
        )
        
        assert artifact.route_id == "route-123"
        assert artifact.route_score == 0.95


class TestRegistryArtifact:
    """Tests for RegistryArtifact."""
    
    def test_creation(self):
        """Test creating registry artifact."""
        artifact = RegistryArtifact(
            consistent=True,
            partitions_consistent=5,
            partitions_diverged=0,
            status="consistent",
        )
        
        assert artifact.consistent is True


class TestExecutionArtifacts:
    """Tests for ExecutionArtifacts."""
    
    def test_creation(self):
        """Test creating execution artifacts."""
        det = DeterminismArtifact(1.0, 10, 0, "passed")
        rep = ReplayArtifact(1.0, 10, 0, "aligned")
        gov = GovernanceArtifact(True, "strict", 5, 0, "compliant")
        prov = ProvenanceArtifact(True, 10, 0, "sealed")
        rout = RoutingArtifact("route-1", 0.95, "hash123")
        reg = RegistryArtifact(True, 5, 0, "consistent")
        
        artifacts = ExecutionArtifacts(
            determinism=det,
            replay=rep,
            governance=gov,
            provenance=prov,
            routing=rout,
            registry=reg,
        )
        
        assert artifacts.determinism.confidence == 1.0
        assert artifacts.governance.approval is True
    
    def test_to_dict(self):
        """Test converting to dict."""
        det = DeterminismArtifact(0.9, 9, 1, "failed")
        rep = ReplayArtifact(0.8, 8, 2, "mismatched")
        gov = GovernanceArtifact(False, "permissive", 4, 1, "violated")
        prov = ProvenanceArtifact(False, 9, 1, "drifted")
        rout = RoutingArtifact("route-2", 0.85, "hash456")
        reg = RegistryArtifact(False, 4, 1, "diverged")
        
        artifacts = ExecutionArtifacts(
            determinism=det,
            replay=rep,
            governance=gov,
            provenance=prov,
            routing=rout,
            registry=reg,
        )
        
        data = artifacts.to_dict()
        
        assert data["determinism"]["confidence"] == 0.9
        assert data["governance"]["approval"] is False
        assert data["routing"]["route_id"] == "route-2"


class TestArtifactCollector:
    """Tests for ArtifactCollector."""
    
    def test_creation(self):
        """Test creating artifact collector."""
        collector = ArtifactCollector()
        assert collector is not None
    
    def test_create_artifacts(self):
        """Test creating artifacts."""
        collector = ArtifactCollector()
        
        det = DeterminismArtifact(1.0, 10, 0, "passed")
        rep = ReplayArtifact(1.0, 10, 0, "aligned")
        gov = GovernanceArtifact(True, "strict", 5, 0, "compliant")
        prov = ProvenanceArtifact(True, 10, 0, "sealed")
        rout = RoutingArtifact("route-1", 0.95, "hash123")
        reg = RegistryArtifact(True, 5, 0, "consistent")
        
        artifacts = collector.create_artifacts(
            determinism=det,
            replay=rep,
            governance=gov,
            provenance=prov,
            routing=rout,
            registry=reg,
        )
        
        assert artifacts.determinism.confidence == 1.0
        assert artifacts.routing.route_score == 0.95
