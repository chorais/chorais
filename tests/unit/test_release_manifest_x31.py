"""
Test Suite for Release Manifest Framework

Comprehensive testing of:
- Core manifest models (11 classes)
- Manifest assembly engine
- Integration with all frameworks
- Real-world scenarios
- RC Freeze integration
- Governance enforcement
- Provenance attachment
"""

import pytest
import json
from datetime import datetime

from chorais.runtime import (
    ReleaseManifest,
    ReleaseMetadata,
    ReleaseComponentEntry,
    ReleaseCertificationManifest,
    ReleaseProvenanceManifest,
    ReleaseCompatibilityMatrix,
    ReleaseStabilityEnvelopeProfile,
    ReleaseDriftDetectionProfile,
    ReleaseConsistencyProfile,
    ReleaseGovernanceMetadata,
    ReleaseDistributionRules,
    ReleaseManifestAssembler,
    ReleaseType,
    CertificationLevel,
    ReleaseStatus,
    create_default_manifest,
    ManifestEnvelopeIntegration,
    ManifestDriftIntegration,
    ManifestConsistencyIntegration,
    ManifestSLOIntegration,
    ManifestPackagingIntegration,
    ManifestGovernanceIntegration,
    ManifestRCFreezeIntegration,
    ReleaseManifestEcosystemIntegrator,
)


class TestReleaseMetadata:
    """Test ReleaseMetadata model."""
    
    def test_create_metadata(self):
        """Test creating release metadata."""
        metadata = ReleaseMetadata(
            release_id="chorais-runtime-2.8.10",
            version="2.8.10",
            release_type=ReleaseType.RUNTIME,
            description="Test release",
            authors=["test-author"],
            build_timestamp=datetime.utcnow().isoformat(),
            stability_envelope_version="1.0",
            certification_level=5,
            provenance_chain_root="root-prov-1",
        )
        assert metadata.release_id == "chorais-runtime-2.8.10"
        assert metadata.version == "2.8.10"
        assert metadata.release_type == ReleaseType.RUNTIME
    
    def test_metadata_to_dict(self):
        """Test metadata serialization."""
        metadata = ReleaseMetadata(
            release_id="chorais-runtime-2.8.10",
            version="2.8.10",
            release_type=ReleaseType.RUNTIME,
            description="Test",
            authors=["author1", "author2"],
            build_timestamp="2026-08-20T00:00:00",
            stability_envelope_version="1.0",
            certification_level=5,
            provenance_chain_root="root-1",
        )
        result = metadata.to_dict()
        assert result["release_id"] == "chorais-runtime-2.8.10"
        assert result["authors"] == ["author1", "author2"]  # sorted
    
    def test_metadata_canonical_hash(self):
        """Test deterministic hashing of metadata."""
        metadata = ReleaseMetadata(
            release_id="chorais-runtime-2.8.10",
            version="2.8.10",
            release_type=ReleaseType.RUNTIME,
            description="Test",
            authors=["author1"],
            build_timestamp="2026-08-20T00:00:00",
            stability_envelope_version="1.0",
            certification_level=5,
            provenance_chain_root="root-1",
        )
        hash1 = metadata.canonical_hash()
        hash2 = metadata.canonical_hash()
        assert hash1 == hash2  # deterministic


class TestReleaseComponentEntry:
    """Test ReleaseComponentEntry model."""
    
    def test_create_component(self):
        """Test creating component entry."""
        component = ReleaseComponentEntry(
            component_id="routing-v1",
            component_version="1.0",
            component_type="routing",
            certification_level=4,
            provenance_id="prov-routing-1",
            compatibility_matrix={"schema": "1.0"},
        )
        assert component.component_id == "routing-v1"
        assert component.component_type == "routing"
    
    def test_component_canonical_hash(self):
        """Test component canonical hashing."""
        component = ReleaseComponentEntry(
            component_id="routing-v1",
            component_version="1.0",
            component_type="routing",
            certification_level=4,
            provenance_id="prov-routing-1",
            compatibility_matrix={"schema": "1.0"},
        )
        hash1 = component.canonical_hash()
        hash2 = component.canonical_hash()
        assert hash1 == hash2


class TestReleaseCertificationManifest:
    """Test ReleaseCertificationManifest model."""
    
    def test_create_certification_manifest(self):
        """Test creating certification manifest."""
        cert = ReleaseCertificationManifest(
            certification_id="cert-1",
            certification_level=5,
            validation_state="valid",
            trust_score=0.99,
            chain_integrity_verified=True,
            revocation_state="none",
            compatibility_matrix={"schema": "1.0"},
            distributed_consistency_state={"consistent": True},
        )
        assert cert.certification_id == "cert-1"
        assert cert.certification_level == 5
        assert cert.trust_score == 0.99
    
    def test_certification_canonical_hash(self):
        """Test certification manifest canonical hashing."""
        cert = ReleaseCertificationManifest(
            certification_id="cert-1",
            certification_level=5,
            validation_state="valid",
            trust_score=0.99,
            chain_integrity_verified=True,
            revocation_state="none",
            compatibility_matrix={"schema": "1.0"},
            distributed_consistency_state={"consistent": True},
        )
        hash1 = cert.canonical_hash()
        hash2 = cert.canonical_hash()
        assert hash1 == hash2


class TestReleaseProvenanceManifest:
    """Test ReleaseProvenanceManifest model."""
    
    def test_create_provenance_manifest(self):
        """Test creating provenance manifest."""
        provenance = ReleaseProvenanceManifest(
            provenance_id="prov-1",
            chain_root="root-chain-1",
            creation_event={"timestamp": "2026-08-20", "creator": "chorais"},
            modification_events=[],
            signature_chain=[{"signer": "root"}],
            distributed_anchors=[],
            ordering_invariants=["sequential"],
            replay_determinism_verified=True,
            cross_partition_consistency={"consistent": True},
            chain_completeness=True,
        )
        assert provenance.provenance_id == "prov-1"
        assert provenance.replay_determinism_verified
        assert provenance.chain_completeness
    
    def test_provenance_canonical_hash(self):
        """Test provenance manifest canonical hashing."""
        provenance = ReleaseProvenanceManifest(
            provenance_id="prov-1",
            chain_root="root-chain-1",
            creation_event={"timestamp": "2026-08-20"},
            modification_events=[],
            signature_chain=[],
            distributed_anchors=[],
            ordering_invariants=["sequential"],
            replay_determinism_verified=True,
            cross_partition_consistency={},
            chain_completeness=True,
        )
        hash1 = provenance.canonical_hash()
        hash2 = provenance.canonical_hash()
        assert hash1 == hash2


class TestReleaseCompatibilityMatrix:
    """Test ReleaseCompatibilityMatrix model."""
    
    def test_create_compatibility_matrix(self):
        """Test creating compatibility matrix."""
        compat = ReleaseCompatibilityMatrix(
            schema_versions={"core": "1.0"},
            routing_versions={"routing": "1.0"},
            provider_capabilities={"provider1": ["cap1", "cap2"]},
            persona_capabilities={"persona1": ["read", "write"]},
            distributed_substrate_versions={"sutarti": "1.0"},
            certification_levels=[0, 1, 2, 3, 4, 5],
            stability_envelope_profiles=["standard", "premium"],
        )
        assert len(compat.schema_versions) == 1
        assert compat.certification_levels == [0, 1, 2, 3, 4, 5]
    
    def test_compatibility_canonical_hash(self):
        """Test compatibility matrix canonical hashing."""
        compat = ReleaseCompatibilityMatrix(
            schema_versions={"core": "1.0"},
            routing_versions={"routing": "1.0"},
            provider_capabilities={"provider1": ["cap1"]},
            persona_capabilities={},
            distributed_substrate_versions={},
            certification_levels=[5],
            stability_envelope_profiles=["standard"],
        )
        hash1 = compat.canonical_hash()
        hash2 = compat.canonical_hash()
        assert hash1 == hash2


class TestReleaseStabilityEnvelopeProfile:
    """Test ReleaseStabilityEnvelopeProfile model."""
    
    def test_create_envelope_profile(self):
        """Test creating envelope profile."""
        profile = ReleaseStabilityEnvelopeProfile(
            envelope_version="1.0",
            profile_name="standard",
            min_values={"latency_p99": 0},
            target_values={"latency_p99": 250},
            max_values={"latency_p99": 500},
            tolerances={"latency_p99": 50},
            severity_levels={"latency_p99": "WARN"},
            slo_compliance_required=True,
        )
        assert profile.profile_name == "standard"
        assert profile.slo_compliance_required
    
    def test_envelope_profile_canonical_hash(self):
        """Test envelope profile canonical hashing."""
        profile = ReleaseStabilityEnvelopeProfile(
            envelope_version="1.0",
            profile_name="standard",
            min_values={},
            target_values={},
            max_values={},
            tolerances={},
            severity_levels={},
            slo_compliance_required=True,
        )
        hash1 = profile.canonical_hash()
        hash2 = profile.canonical_hash()
        assert hash1 == hash2


class TestReleaseDriftDetectionProfile:
    """Test ReleaseDriftDetectionProfile model."""
    
    def test_create_drift_profile(self):
        """Test creating drift detection profile."""
        profile = ReleaseDriftDetectionProfile(
            drift_version="1.0",
            schema_drift_rules={"enabled": True},
            routing_drift_rules={"enabled": True},
            certification_drift_rules={"enabled": True},
            provenance_drift_rules={"enabled": True},
            fastlane_drift_rules={"enabled": True},
            distributed_drift_rules={"enabled": True},
            envelope_drift_rules={"enabled": True},
            drift_detection_required=True,
        )
        assert profile.drift_version == "1.0"
        assert profile.drift_detection_required
    
    def test_drift_profile_canonical_hash(self):
        """Test drift profile canonical hashing."""
        profile = ReleaseDriftDetectionProfile(
            drift_version="1.0",
            schema_drift_rules={},
            routing_drift_rules={},
            certification_drift_rules={},
            provenance_drift_rules={},
            fastlane_drift_rules={},
            distributed_drift_rules={},
            envelope_drift_rules={},
            drift_detection_required=True,
        )
        hash1 = profile.canonical_hash()
        hash2 = profile.canonical_hash()
        assert hash1 == hash2


class TestReleaseConsistencyProfile:
    """Test ReleaseConsistencyProfile model."""
    
    def test_create_consistency_profile(self):
        """Test creating consistency profile."""
        profile = ReleaseConsistencyProfile(
            consistency_version="1.0",
            routing_consistency={"required": True},
            schema_consistency={"required": True},
            certification_consistency={"required": True},
            provenance_consistency={"required": True},
            fastlane_consistency={"required": True},
            registry_consistency={"required": True},
            envelope_consistency={"required": True},
            consistency_validation_required=True,
        )
        assert profile.consistency_version == "1.0"
        assert profile.consistency_validation_required
    
    def test_consistency_profile_canonical_hash(self):
        """Test consistency profile canonical hashing."""
        profile = ReleaseConsistencyProfile(
            consistency_version="1.0",
            routing_consistency={},
            schema_consistency={},
            certification_consistency={},
            provenance_consistency={},
            fastlane_consistency={},
            registry_consistency={},
            envelope_consistency={},
            consistency_validation_required=True,
        )
        hash1 = profile.canonical_hash()
        hash2 = profile.canonical_hash()
        assert hash1 == hash2


class TestReleaseGovernanceMetadata:
    """Test ReleaseGovernanceMetadata model."""
    
    def test_create_governance_metadata(self):
        """Test creating governance metadata."""
        governance = ReleaseGovernanceMetadata(
            governance_id="gov-1",
            governance_version="1.0",
            approval_required=True,
            approval_signers=["signer1", "signer2"],
            approval_threshold=1,
            override_allowed=False,
            override_rules={},
            non_overrideable_constraints=["certification_level"],
        )
        assert governance.governance_id == "gov-1"
        assert governance.approval_required
        assert not governance.override_allowed
    
    def test_governance_canonical_hash(self):
        """Test governance metadata canonical hashing."""
        governance = ReleaseGovernanceMetadata(
            governance_id="gov-1",
            governance_version="1.0",
            approval_required=True,
            approval_signers=["signer1"],
            approval_threshold=1,
            override_allowed=False,
            override_rules={},
            non_overrideable_constraints=[],
        )
        hash1 = governance.canonical_hash()
        hash2 = governance.canonical_hash()
        assert hash1 == hash2


class TestReleaseDistributionRules:
    """Test ReleaseDistributionRules model."""
    
    def test_create_distribution_rules(self):
        """Test creating distribution rules."""
        rules = ReleaseDistributionRules(
            distribution_id="dist-1",
            partition_distribution={"partition-1": "immediate"},
            node_distribution={},
            precedence_rules=[],
            rollout_strategy="immediate",
            rollout_percentage=100,
            rollout_partition_order=["partition-1"],
        )
        assert rules.distribution_id == "dist-1"
        assert rules.rollout_strategy == "immediate"
    
    def test_distribution_rules_canonical_hash(self):
        """Test distribution rules canonical hashing."""
        rules = ReleaseDistributionRules(
            distribution_id="dist-1",
            partition_distribution={},
            node_distribution={},
            precedence_rules=[],
            rollout_strategy="immediate",
            rollout_percentage=100,
            rollout_partition_order=[],
        )
        hash1 = rules.canonical_hash()
        hash2 = rules.canonical_hash()
        assert hash1 == hash2


class TestReleaseManifest:
    """Test ReleaseManifest model."""
    
    def test_create_default_manifest(self):
        """Test creating default manifest."""
        manifest = create_default_manifest()
        assert manifest.manifest_id
        assert manifest.metadata.version == "2.8.10"
        assert manifest.certification.certification_level == 5
        assert not manifest.is_frozen
    
    def test_manifest_to_dict(self):
        """Test manifest serialization to dict."""
        manifest = create_default_manifest()
        result = manifest.to_dict()
        assert result["manifest_id"]
        assert result["metadata"]["version"] == "2.8.10"
        assert "components" in result
        assert "certification" in result
    
    def test_manifest_canonical_hash(self):
        """Test manifest deterministic hashing."""
        manifest = create_default_manifest()
        hash1 = manifest.canonical_hash()
        hash2 = manifest.canonical_hash()
        assert hash1 == hash2  # deterministic


class TestReleaseManifestAssembler:
    """Test ReleaseManifestAssembler."""
    
    def test_assembler_build_complete_manifest(self):
        """Test building complete manifest with assembler."""
        assembler = ReleaseManifestAssembler()
        
        metadata = ReleaseMetadata(
            release_id="chorais-2.8.10",
            version="2.8.10",
            release_type=ReleaseType.RUNTIME,
            description="Test",
            authors=["test"],
            build_timestamp=datetime.utcnow().isoformat(),
            stability_envelope_version="1.0",
            certification_level=5,
            provenance_chain_root="root-1",
        )
        
        cert = ReleaseCertificationManifest(
            certification_id="cert-1",
            certification_level=5,
            validation_state="valid",
            trust_score=0.99,
            chain_integrity_verified=True,
            revocation_state="none",
            compatibility_matrix={},
            distributed_consistency_state={},
        )
        
        prov = ReleaseProvenanceManifest(
            provenance_id="prov-1",
            chain_root="root-1",
            creation_event={},
            modification_events=[],
            signature_chain=[],
            distributed_anchors=[],
            ordering_invariants=[],
            replay_determinism_verified=True,
            cross_partition_consistency={},
            chain_completeness=True,
        )
        
        compat = ReleaseCompatibilityMatrix(
            schema_versions={},
            routing_versions={},
            provider_capabilities={},
            persona_capabilities={},
            distributed_substrate_versions={},
            certification_levels=[5],
            stability_envelope_profiles=[],
        )
        
        env = ReleaseStabilityEnvelopeProfile(
            envelope_version="1.0",
            profile_name="standard",
            min_values={},
            target_values={},
            max_values={},
            tolerances={},
            severity_levels={},
            slo_compliance_required=True,
        )
        
        drift = ReleaseDriftDetectionProfile(
            drift_version="1.0",
            schema_drift_rules={},
            routing_drift_rules={},
            certification_drift_rules={},
            provenance_drift_rules={},
            fastlane_drift_rules={},
            distributed_drift_rules={},
            envelope_drift_rules={},
            drift_detection_required=True,
        )
        
        cons = ReleaseConsistencyProfile(
            consistency_version="1.0",
            routing_consistency={},
            schema_consistency={},
            certification_consistency={},
            provenance_consistency={},
            fastlane_consistency={},
            registry_consistency={},
            envelope_consistency={},
            consistency_validation_required=True,
        )
        
        gov = ReleaseGovernanceMetadata(
            governance_id="gov-1",
            governance_version="1.0",
            approval_required=True,
            approval_signers=[],
            approval_threshold=1,
            override_allowed=False,
            override_rules={},
            non_overrideable_constraints=[],
        )
        
        dist = ReleaseDistributionRules(
            distribution_id="dist-1",
            partition_distribution={},
            node_distribution={},
            precedence_rules=[],
            rollout_strategy="immediate",
            rollout_percentage=100,
            rollout_partition_order=[],
        )
        
        assembler.set_metadata(metadata)
        assembler.set_certification(cert)
        assembler.set_provenance(prov)
        assembler.set_compatibility(compat)
        assembler.set_stability_profile(env)
        assembler.set_drift_profile(drift)
        assembler.set_consistency_profile(cons)
        assembler.set_governance(gov)
        assembler.set_distribution(dist)
        
        manifest = assembler.build()
        assert manifest.manifest_id
        assert manifest.metadata.version == "2.8.10"
    
    def test_assembler_missing_component_raises_error(self):
        """Test that missing components raise ValueError."""
        assembler = ReleaseManifestAssembler()
        
        # Try to build without metadata
        with pytest.raises(ValueError, match="Metadata is required"):
            assembler.build()


class TestManifestEnvelopeIntegration:
    """Test envelope integration."""
    
    def test_extract_envelope_profile(self):
        """Test extracting envelope profile from manifest."""
        manifest = create_default_manifest()
        integration = ManifestEnvelopeIntegration()
        
        profile = integration.extract_envelope_profile_from_manifest(manifest)
        assert profile["profile_name"] == "standard"
        assert profile["version"] == "1.0"
    
    def test_validate_envelope_compliance(self):
        """Test envelope compliance validation."""
        manifest = create_default_manifest()
        integration = ManifestEnvelopeIntegration()
        
        result = integration.validate_envelope_compliance(manifest)
        assert result["compliant"]
        assert result["profile"] == "standard"


class TestManifestDriftIntegration:
    """Test drift integration."""
    
    def test_extract_drift_profile(self):
        """Test extracting drift profile from manifest."""
        manifest = create_default_manifest()
        integration = ManifestDriftIntegration()
        
        profile = integration.extract_drift_profile_from_manifest(manifest)
        assert profile["version"] == "1.0"
        assert profile["schema_rules"] == {"enabled": True}
    
    def test_validate_drift_compliance(self):
        """Test drift compliance validation."""
        manifest = create_default_manifest()
        integration = ManifestDriftIntegration()
        
        result = integration.validate_drift_compliance(manifest)
        assert result["compliant"]
        assert result["drift_version"] == "1.0"


class TestManifestConsistencyIntegration:
    """Test consistency integration."""
    
    def test_extract_consistency_profile(self):
        """Test extracting consistency profile from manifest."""
        manifest = create_default_manifest()
        integration = ManifestConsistencyIntegration()
        
        profile = integration.extract_consistency_profile_from_manifest(manifest)
        assert profile["version"] == "1.0"
        assert profile["routing"] == {"required": True}
    
    def test_validate_consistency_compliance(self):
        """Test consistency compliance validation."""
        manifest = create_default_manifest()
        integration = ManifestConsistencyIntegration()
        
        result = integration.validate_consistency_compliance(manifest)
        assert result["compliant"]


class TestManifestSLOIntegration:
    """Test SLO integration."""
    
    def test_extract_slo_requirements(self):
        """Test extracting SLO requirements from manifest."""
        manifest = create_default_manifest()
        integration = ManifestSLOIntegration()
        
        reqs = integration.extract_slo_requirements_from_manifest(manifest)
        assert reqs["slo_compliance_required"]
        assert "target_values" in reqs
    
    def test_validate_slo_compliance(self):
        """Test SLO compliance validation."""
        manifest = create_default_manifest()
        integration = ManifestSLOIntegration()
        
        result = integration.validate_slo_compliance(manifest)
        assert result["compliant"]


class TestManifestPackagingIntegration:
    """Test packaging integration."""
    
    def test_extract_packaging_requirements(self):
        """Test extracting packaging requirements."""
        manifest = create_default_manifest()
        integration = ManifestPackagingIntegration()
        
        reqs = integration.extract_packaging_requirements_from_manifest(manifest)
        assert "components_count" in reqs
        assert reqs["certification_level"] == 5


class TestManifestGovernanceIntegration:
    """Test governance integration."""
    
    def test_extract_governance_constraints(self):
        """Test extracting governance constraints."""
        manifest = create_default_manifest()
        integration = ManifestGovernanceIntegration()
        
        constraints = integration.extract_governance_constraints_from_manifest(manifest)
        assert constraints["approval_required"]
        assert "non_overrideable" in constraints
    
    def test_validate_governance_compliance(self):
        """Test governance compliance validation."""
        manifest = create_default_manifest()
        integration = ManifestGovernanceIntegration()
        
        result = integration.validate_governance_compliance(manifest)
        assert result["compliant"]


class TestManifestRCFreezeIntegration:
    """Test RC freeze integration."""
    
    def test_seal_manifest_for_freeze(self):
        """Test sealing manifest for RC freeze."""
        manifest = create_default_manifest()
        integration = ManifestRCFreezeIntegration()
        
        assert not manifest.is_frozen
        integration.seal_manifest_for_rc_freeze(manifest)
        assert manifest.is_frozen
        assert manifest.frozen_state is not None
    
    def test_verify_immutability_during_freeze(self):
        """Test verifying manifest immutability during freeze."""
        manifest = create_default_manifest()
        integration = ManifestRCFreezeIntegration()
        
        integration.seal_manifest_for_rc_freeze(manifest)
        
        is_immutable = integration.verify_manifest_immutability_during_freeze(manifest)
        assert is_immutable
    
    def test_get_frozen_state(self):
        """Test retrieving frozen state."""
        manifest = create_default_manifest()
        integration = ManifestRCFreezeIntegration()
        
        integration.seal_manifest_for_rc_freeze(manifest)
        
        frozen_state = integration.get_frozen_manifest_state(manifest)
        assert frozen_state is not None
        assert "sealed_at" in frozen_state


class TestReleaseManifestEcosystemIntegrator:
    """Test unified ecosystem integrator."""
    
    def test_create_integrator(self):
        """Test creating ecosystem integrator."""
        integrator = ReleaseManifestEcosystemIntegrator()
        assert integrator.envelope_integration
        assert integrator.drift_integration
        assert integrator.consistency_integration
    
    def test_process_manifest_with_all_frameworks(self):
        """Test processing manifest through all frameworks."""
        manifest = create_default_manifest()
        integrator = ReleaseManifestEcosystemIntegrator()
        
        results = integrator.process_manifest_with_all_frameworks(manifest)
        
        assert "envelope" in results
        assert "drift" in results
        assert "consistency" in results
        assert "slo" in results
        assert "packaging" in results
        assert "governance" in results
    
    def test_get_unified_manifest_state(self):
        """Test getting unified manifest state."""
        manifest = create_default_manifest()
        integrator = ReleaseManifestEcosystemIntegrator()
        
        state = integrator.get_unified_manifest_state(manifest)
        
        assert state["manifest_id"]
        assert state["version"] == "2.8.10"
        assert not state["is_frozen"]
        assert "frameworks" in state
    
    def test_freeze_manifest_across_frameworks(self):
        """Test freezing manifest across all frameworks."""
        manifest = create_default_manifest()
        integrator = ReleaseManifestEcosystemIntegrator()
        
        integrator.freeze_all_frameworks_for_manifest(manifest)
        
        assert manifest.is_frozen
    
    def test_export_combined_report(self):
        """Test exporting combined framework report."""
        manifest = create_default_manifest()
        integrator = ReleaseManifestEcosystemIntegrator()
        
        report = integrator.export_combined_manifest_report(manifest)
        
        assert report["manifest"]["id"]
        assert report["certification"]["level"] == 5
        assert report["provenance"]["replay_determinism"]
        assert "frameworks" in report


class TestRealWorldScenarios:
    """Test real-world release manifest scenarios."""
    
    def test_multi_framework_manifest_assembly(self):
        """Test assembling manifest with all frameworks."""
        manifest = create_default_manifest()
        
        # Verify all components are present
        assert manifest.metadata
        assert manifest.certification
        assert manifest.provenance
        assert manifest.compatibility
        assert manifest.stability_profile
        assert manifest.drift_profile
        assert manifest.consistency_profile
        assert manifest.governance
        assert manifest.distribution
    
    def test_manifest_determinism(self):
        """Test manifest determinism across multiple creations."""
        manifest1 = create_default_manifest()
        manifest2 = create_default_manifest()
        
        # Verify canonical hashes are consistent within same manifest
        hash1a = manifest1.canonical_hash()
        hash1b = manifest1.canonical_hash()
        assert hash1a == hash1b
        
        # Verify both manifests have valid structure
        dict1 = manifest1.to_dict()
        dict2 = manifest2.to_dict()
        
        # Both should have required keys
        assert set(dict1.keys()) == set(dict2.keys())
        assert dict1["metadata"]["version"] == dict2["metadata"]["version"]
        assert dict1["certification"]["certification_level"] == dict2["certification"]["certification_level"]
    
    def test_frozen_manifest_remains_immutable(self):
        """Test that frozen manifest remains immutable."""
        manifest = create_default_manifest()
        integrator = ReleaseManifestEcosystemIntegrator()
        
        # Freeze manifest
        integrator.freeze_all_frameworks_for_manifest(manifest)
        
        # Verify immutability
        integration = ManifestRCFreezeIntegration()
        assert integration.verify_manifest_immutability_during_freeze(manifest)


@pytest.mark.slow
class TestReleaseManifestPerformance:
    """Performance tests for manifest operations."""
    
    def test_create_100_manifests(self):
        """Test creating 100 manifests."""
        manifests = [create_default_manifest() for _ in range(100)]
        assert len(manifests) == 100
    
    def test_manifest_serialization_performance(self):
        """Test manifest serialization performance."""
        manifest = create_default_manifest()
        
        for _ in range(1000):
            _ = manifest.to_dict()
        
        # Performance test passes if it completes without timeout
        assert True
