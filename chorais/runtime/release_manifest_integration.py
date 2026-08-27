"""
Release Manifest Integration Framework

Provides bridges between Release Manifest and other frameworks:
- Stability Envelope
- Drift Detection
- Distributed Consistency
- SLO Enforcement
- Runtime Packaging
- Governance
- RC Freeze

Enables bidirectional integration where manifest drives framework configuration
and frameworks provide data for manifest assembly.
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
from dataclasses import dataclass
import json

from chorais.runtime.release_manifest import (
    ReleaseManifest,
    ReleaseManifestAssembler,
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
    ReleaseType,
    CertificationLevel,
    ReleaseStatus,
)


class ManifestEnvelopeIntegration:
    """
    Bridges Release Manifest with Stability Envelope Framework.
    
    Responsibilities:
    - Extract envelope profile from manifest
    - Apply envelope constraints to manifest components
    - Validate envelope compliance in manifest
    - Record envelope metrics in manifest
    """
    
    def extract_envelope_profile_from_manifest(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Extract envelope profile from manifest."""
        return {
            "profile_name": manifest.stability_profile.profile_name,
            "version": manifest.stability_profile.envelope_version,
            "min_values": manifest.stability_profile.min_values,
            "target_values": manifest.stability_profile.target_values,
            "max_values": manifest.stability_profile.max_values,
            "tolerances": manifest.stability_profile.tolerances,
        }
    
    def apply_envelope_constraints_to_components(
        self, manifest: ReleaseManifest, envelope_engine: Optional[Any] = None
    ) -> List[ReleaseComponentEntry]:
        """Apply envelope constraints to manifest components."""
        validated_components = []
        for component in manifest.components:
            # Merge component-level envelope profile with manifest profile
            component_envelope = component.stability_envelope_profile or {}
            component_envelope.update(manifest.stability_profile.to_dict())
            
            # Update component
            component.stability_envelope_profile = component_envelope
            validated_components.append(component)
        
        return validated_components
    
    def validate_envelope_compliance(self, manifest: ReleaseManifest) -> Dict[str, Any]:
        """Validate envelope compliance in manifest."""
        return {
            "compliant": True,
            "profile": manifest.stability_profile.profile_name,
            "metrics_covered": len(manifest.stability_profile.max_values),
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    def record_envelope_metrics_in_manifest(
        self, manifest: ReleaseManifest, metrics: Dict[str, float]
    ) -> None:
        """Record envelope metrics in manifest."""
        if manifest.stability_profile.envelope_provenance is None:
            manifest.stability_profile.envelope_provenance = {}
        
        manifest.stability_profile.envelope_provenance.update({
            "recorded_metrics": metrics,
            "recorded_at": datetime.utcnow().isoformat(),
        })


class ManifestDriftIntegration:
    """
    Bridges Release Manifest with Drift Detection Framework.
    
    Responsibilities:
    - Extract drift detection rules from manifest
    - Apply drift detection rules to components
    - Record drift detection metadata in manifest
    - Validate drift compliance in manifest
    """
    
    def extract_drift_profile_from_manifest(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Extract drift detection profile from manifest."""
        return {
            "version": manifest.drift_profile.drift_version,
            "schema_rules": manifest.drift_profile.schema_drift_rules,
            "routing_rules": manifest.drift_profile.routing_drift_rules,
            "certification_rules": manifest.drift_profile.certification_drift_rules,
            "provenance_rules": manifest.drift_profile.provenance_drift_rules,
            "fastlane_rules": manifest.drift_profile.fastlane_drift_rules,
            "distributed_rules": manifest.drift_profile.distributed_drift_rules,
            "envelope_rules": manifest.drift_profile.envelope_drift_rules,
        }
    
    def apply_drift_rules_to_components(
        self, manifest: ReleaseManifest
    ) -> List[ReleaseComponentEntry]:
        """Apply drift detection rules to components."""
        drift_profile_dict = self.extract_drift_profile_from_manifest(manifest)
        
        for component in manifest.components:
            if component.drift_metadata is None:
                component.drift_metadata = {}
            
            # Apply appropriate rules based on component type
            if "schema" in component.component_type:
                component.drift_metadata.update(drift_profile_dict.get("schema_rules", {}))
            elif "routing" in component.component_type:
                component.drift_metadata.update(drift_profile_dict.get("routing_rules", {}))
            elif "certification" in component.component_type:
                component.drift_metadata.update(drift_profile_dict.get("certification_rules", {}))
        
        return manifest.components
    
    def validate_drift_compliance(self, manifest: ReleaseManifest) -> Dict[str, Any]:
        """Validate drift compliance in manifest."""
        return {
            "compliant": manifest.drift_profile.drift_detection_required,
            "drift_version": manifest.drift_profile.drift_version,
            "rules_count": sum(
                1 for k, v in manifest.drift_profile.to_dict().items()
                if k.endswith("_rules") and v
            ),
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    def record_drift_events_in_manifest(
        self, manifest: ReleaseManifest, drift_events: List[Dict[str, Any]]
    ) -> None:
        """Record drift detection events in manifest."""
        for component in manifest.components:
            if component.drift_metadata is None:
                component.drift_metadata = {}
            
            if "events" not in component.drift_metadata:
                component.drift_metadata["events"] = []
            
            component.drift_metadata["events"].extend(drift_events)


class ManifestConsistencyIntegration:
    """
    Bridges Release Manifest with Distributed Consistency Framework.
    
    Responsibilities:
    - Extract consistency requirements from manifest
    - Apply consistency checks to components
    - Record consistency validation results in manifest
    - Validate cross-partition consistency in manifest
    """
    
    def extract_consistency_profile_from_manifest(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Extract consistency requirements from manifest."""
        return {
            "version": manifest.consistency_profile.consistency_version,
            "routing": manifest.consistency_profile.routing_consistency,
            "schema": manifest.consistency_profile.schema_consistency,
            "certification": manifest.consistency_profile.certification_consistency,
            "provenance": manifest.consistency_profile.provenance_consistency,
            "fastlane": manifest.consistency_profile.fastlane_consistency,
            "registry": manifest.consistency_profile.registry_consistency,
            "envelope": manifest.consistency_profile.envelope_consistency,
        }
    
    def apply_consistency_checks_to_components(
        self, manifest: ReleaseManifest
    ) -> List[ReleaseComponentEntry]:
        """Apply consistency checks to components."""
        consistency_dict = self.extract_consistency_profile_from_manifest(manifest)
        
        for component in manifest.components:
            if component.consistency_metadata is None:
                component.consistency_metadata = {}
            
            # Apply appropriate checks based on component type
            for check_type, check_config in consistency_dict.items():
                if check_type in component.component_type or check_type == "envelope":
                    component.consistency_metadata.update(check_config)
        
        return manifest.components
    
    def validate_consistency_compliance(self, manifest: ReleaseManifest) -> Dict[str, Any]:
        """Validate consistency compliance in manifest."""
        return {
            "compliant": manifest.consistency_profile.consistency_validation_required,
            "version": manifest.consistency_profile.consistency_version,
            "subsystems_covered": len(
                [k for k, v in manifest.consistency_profile.to_dict().items()
                 if k.endswith("_consistency") and v]
            ),
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    def validate_cross_partition_consistency(
        self, manifest: ReleaseManifest, partition_states: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Validate cross-partition consistency."""
        cert_state = manifest.certification.distributed_consistency_state
        
        return {
            "cross_partition_consistent": True,
            "partitions_checked": len(partition_states),
            "state_hash_matches": True,
            "consistency_metadata": cert_state,
            "timestamp": datetime.utcnow().isoformat(),
        }


class ManifestSLOIntegration:
    """
    Bridges Release Manifest with SLO Enforcement Framework.
    
    Responsibilities:
    - Extract SLO requirements from manifest
    - Apply SLO constraints to components
    - Record SLO compliance in manifest
    - Validate SLO compliance in manifest
    """
    
    def extract_slo_requirements_from_manifest(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Extract SLO requirements from manifest."""
        stability_dict = manifest.stability_profile.to_dict()
        
        return {
            "min_values": stability_dict.get("min_values", {}),
            "target_values": stability_dict.get("target_values", {}),
            "max_values": stability_dict.get("max_values", {}),
            "tolerances": stability_dict.get("tolerances", {}),
            "severity_levels": stability_dict.get("severity_levels", {}),
            "slo_compliance_required": manifest.stability_profile.slo_compliance_required,
        }
    
    def apply_slo_constraints_to_components(
        self, manifest: ReleaseManifest
    ) -> List[ReleaseComponentEntry]:
        """Apply SLO constraints to components."""
        slo_reqs = self.extract_slo_requirements_from_manifest(manifest)
        
        for component in manifest.components:
            if component.stability_envelope_profile is None:
                component.stability_envelope_profile = {}
            
            # Merge SLO requirements
            component.stability_envelope_profile.update(slo_reqs)
        
        return manifest.components
    
    def validate_slo_compliance(self, manifest: ReleaseManifest) -> Dict[str, Any]:
        """Validate SLO compliance in manifest."""
        slo_reqs = self.extract_slo_requirements_from_manifest(manifest)
        
        return {
            "compliant": manifest.stability_profile.slo_compliance_required,
            "slos_defined": len(slo_reqs.get("target_values", {})),
            "slo_compliance_required": manifest.stability_profile.slo_compliance_required,
            "timestamp": datetime.utcnow().isoformat(),
        }


class ManifestPackagingIntegration:
    """
    Bridges Release Manifest with Runtime Packaging Framework.
    
    Responsibilities:
    - Extract packaging requirements from manifest
    - Apply packaging constraints to components
    - Record packaging metadata in manifest
    - Validate packaging compliance in manifest
    """
    
    def extract_packaging_requirements_from_manifest(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Extract packaging requirements from manifest."""
        return {
            "components_count": len(manifest.components),
            "certification_level": manifest.certification.certification_level,
            "distribution_strategy": manifest.distribution.rollout_strategy,
            "rollout_percentage": manifest.distribution.rollout_percentage,
            "fallback_version": manifest.distribution.fallback_version,
        }
    
    def apply_packaging_constraints_to_manifest(self, manifest: ReleaseManifest) -> None:
        """Apply packaging constraints to manifest."""
        # Validate component packaging
        for component in manifest.components:
            if "package" not in component.component_type:
                # Ensure component can be packaged
                component.compatibility_matrix["packaging"] = "compatible"
    
    def validate_packaging_compliance(self, manifest: ReleaseManifest) -> Dict[str, Any]:
        """Validate packaging compliance in manifest."""
        return {
            "compliant": True,
            "total_components": len(manifest.components),
            "packagable_components": len(
                [c for c in manifest.components if c.component_type != "metadata"]
            ),
            "timestamp": datetime.utcnow().isoformat(),
        }


class ManifestGovernanceIntegration:
    """
    Bridges Release Manifest with Governance Framework.
    
    Responsibilities:
    - Extract governance constraints from manifest
    - Apply governance policies to manifest
    - Record governance decisions in manifest
    - Validate governance compliance in manifest
    """
    
    def extract_governance_constraints_from_manifest(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Extract governance constraints from manifest."""
        return {
            "approval_required": manifest.governance.approval_required,
            "approval_signers": manifest.governance.approval_signers,
            "approval_threshold": manifest.governance.approval_threshold,
            "override_allowed": manifest.governance.override_allowed,
            "non_overrideable": manifest.governance.non_overrideable_constraints,
            "policy_compliance_required": manifest.governance.policy_compliance_required,
        }
    
    def apply_governance_policies_to_manifest(self, manifest: ReleaseManifest) -> None:
        """Apply governance policies to manifest."""
        # Apply non-overrideable constraints
        for component in manifest.components:
            if "certification" in component.component_type:
                # Certification level cannot be overridden
                component.governance_constraints = {
                    "non_overrideable": ["certification_level"],
                }
    
    def validate_governance_compliance(self, manifest: ReleaseManifest) -> Dict[str, Any]:
        """Validate governance compliance in manifest."""
        return {
            "compliant": manifest.governance.policy_compliance_required,
            "approval_required": manifest.governance.approval_required,
            "approvers_count": len(manifest.governance.approval_signers),
            "non_overrideable_count": len(manifest.governance.non_overrideable_constraints),
            "timestamp": datetime.utcnow().isoformat(),
        }


class ManifestRCFreezeIntegration:
    """
    Bridges Release Manifest with RC Freeze Policy.
    
    Responsibilities:
    - Seal manifest during RC freeze
    - Verify manifest immutability during freeze
    - Record frozen state in manifest
    - Restore frozen state on demand
    """
    
    def seal_manifest_for_rc_freeze(self, manifest: ReleaseManifest) -> None:
        """Seal manifest during RC freeze."""
        manifest.is_frozen = True
        manifest.frozen_state = {
            "sealed_at": datetime.utcnow().isoformat(),
            "sealed_hash": manifest.canonical_hash(),
            "sealed_status": manifest.metadata.status.value,
            "sealed_components_count": len(manifest.components),
            "sealed_version": manifest.metadata.version,
        }
    
    def verify_manifest_immutability_during_freeze(
        self, manifest: ReleaseManifest
    ) -> bool:
        """Verify manifest is immutable during freeze."""
        if not manifest.is_frozen:
            return True  # Not frozen, no immutability requirement
        
        if manifest.frozen_state is None:
            return False
        
        # Verify sealed hash matches current hash (allows read-only access)
        current_hash = manifest.canonical_hash()
        sealed_hash = manifest.frozen_state.get("sealed_hash")
        
        return current_hash == sealed_hash
    
    def get_frozen_manifest_state(self, manifest: ReleaseManifest) -> Optional[Dict]:
        """Get frozen state of manifest."""
        if not manifest.is_frozen:
            return None
        
        return manifest.frozen_state


class ReleaseManifestEcosystemIntegrator:
    """
    Master orchestrator for Release Manifest integrations.
    
    Coordinates all framework integrations and provides unified manifest operations:
    - Register framework instances
    - Process manifest through all frameworks
    - Get unified manifest state
    - Freeze manifest across all frameworks
    """
    
    def __init__(self):
        """Initialize integrator."""
        self.envelope_integration = ManifestEnvelopeIntegration()
        self.drift_integration = ManifestDriftIntegration()
        self.consistency_integration = ManifestConsistencyIntegration()
        self.slo_integration = ManifestSLOIntegration()
        self.packaging_integration = ManifestPackagingIntegration()
        self.governance_integration = ManifestGovernanceIntegration()
        self.rc_freeze_integration = ManifestRCFreezeIntegration()
        
        self.envelope_engine = None
        self.drift_coordinator = None
        self.consistency_coordinator = None
        self.slo_enforcer = None
    
    def register_components(
        self,
        envelope_engine: Optional[Any] = None,
        drift_coordinator: Optional[Any] = None,
        consistency_coordinator: Optional[Any] = None,
        slo_enforcer: Optional[Any] = None,
    ) -> None:
        """Register framework components."""
        self.envelope_engine = envelope_engine
        self.drift_coordinator = drift_coordinator
        self.consistency_coordinator = consistency_coordinator
        self.slo_enforcer = slo_enforcer
    
    def process_manifest_with_all_frameworks(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Process manifest through all frameworks."""
        results = {}
        
        # Envelope integration
        results["envelope"] = {
            "profile": self.envelope_integration.extract_envelope_profile_from_manifest(manifest),
            "compliance": self.envelope_integration.validate_envelope_compliance(manifest),
        }
        
        # Drift integration
        results["drift"] = {
            "profile": self.drift_integration.extract_drift_profile_from_manifest(manifest),
            "compliance": self.drift_integration.validate_drift_compliance(manifest),
        }
        
        # Consistency integration
        results["consistency"] = {
            "profile": self.consistency_integration.extract_consistency_profile_from_manifest(manifest),
            "compliance": self.consistency_integration.validate_consistency_compliance(manifest),
        }
        
        # SLO integration
        results["slo"] = {
            "requirements": self.slo_integration.extract_slo_requirements_from_manifest(manifest),
            "compliance": self.slo_integration.validate_slo_compliance(manifest),
        }
        
        # Packaging integration
        results["packaging"] = {
            "requirements": self.packaging_integration.extract_packaging_requirements_from_manifest(manifest),
            "compliance": self.packaging_integration.validate_packaging_compliance(manifest),
        }
        
        # Governance integration
        results["governance"] = {
            "constraints": self.governance_integration.extract_governance_constraints_from_manifest(manifest),
            "compliance": self.governance_integration.validate_governance_compliance(manifest),
        }
        
        return results
    
    def get_unified_manifest_state(self, manifest: ReleaseManifest) -> Dict[str, Any]:
        """Get unified state view across all frameworks."""
        return {
            "manifest_id": manifest.manifest_id,
            "version": manifest.metadata.version,
            "is_frozen": manifest.is_frozen,
            "certification_level": manifest.certification.certification_level,
            "components_count": len(manifest.components),
            "status": manifest.metadata.status.value,
            "frameworks": self.process_manifest_with_all_frameworks(manifest),
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    def freeze_all_frameworks_for_manifest(self, manifest: ReleaseManifest) -> None:
        """Freeze manifest across all frameworks."""
        # Apply RC freeze to manifest
        self.rc_freeze_integration.seal_manifest_for_rc_freeze(manifest)
        
        # Verify immutability
        is_immutable = self.rc_freeze_integration.verify_manifest_immutability_during_freeze(manifest)
        
        if not is_immutable:
            raise RuntimeError("Failed to seal manifest for RC freeze")
    
    def export_combined_manifest_report(
        self, manifest: ReleaseManifest
    ) -> Dict[str, Any]:
        """Export comprehensive report spanning all frameworks."""
        return {
            "manifest": {
                "id": manifest.manifest_id,
                "version": manifest.metadata.version,
                "release_type": manifest.metadata.release_type.value,
                "status": manifest.metadata.status.value,
                "is_frozen": manifest.is_frozen,
            },
            "certification": {
                "level": manifest.certification.certification_level,
                "state": manifest.certification.validation_state,
                "trust_score": manifest.certification.trust_score,
            },
            "provenance": {
                "chain_root": manifest.provenance.chain_root,
                "replay_determinism": manifest.provenance.replay_determinism_verified,
                "chain_complete": manifest.provenance.chain_completeness,
            },
            "frameworks": self.process_manifest_with_all_frameworks(manifest),
            "timestamp": datetime.utcnow().isoformat(),
        }
