"""
Release Manifest Core Models and Engine

Implements the Release Manifest Specification defining the canonical structure,
metadata, provenance, certification, compatibility, and governance requirements
for all Chorais runtime releases.

Provides:
- Core manifest models with deterministic serialization and canonical hashing
- Manifest assembly engine for gathering and aggregating release components
- Integration with Stability Envelope, Drift Detection, Consistency, and SLO frameworks
- Governance and RC Freeze integration
- Provenance attachment and signature verification
"""

import json
import hashlib
import uuid
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional, Any


class ReleaseType(Enum):
    """Types of releases."""
    RUNTIME = "runtime"
    DISTRIBUTED = "distributed"
    PROVIDER = "provider"
    PLUGIN = "plugin"
    CAPABILITY = "capability"
    CERTIFICATION = "certification"
    PROVENANCE = "provenance"


class CertificationLevel(Enum):
    """Certification levels (CEIT-2.8.10)."""
    LEVEL_0 = 0  # Uncertified
    LEVEL_1 = 1  # Basic validation
    LEVEL_2 = 2  # Schema-compatible
    LEVEL_3 = 3  # Routing-compatible
    LEVEL_4 = 4  # Distributed-compatible
    LEVEL_5 = 5  # Mission-critical certified


class ReleaseStatus(Enum):
    """Release status."""
    DRAFT = "draft"
    CANDIDATE = "candidate"
    FROZEN = "frozen"
    RELEASED = "released"
    DEPRECATED = "deprecated"


@dataclass
class ReleaseMetadata:
    """Release metadata including identity, version, and provenance root."""
    
    release_id: str
    version: str
    release_type: ReleaseType
    description: str
    authors: List[str]
    build_timestamp: str
    stability_envelope_version: str
    certification_level: int
    provenance_chain_root: str
    status: ReleaseStatus = ReleaseStatus.DRAFT
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict (sorted keys, string enums)."""
        return {
            "release_id": self.release_id,
            "version": self.version,
            "release_type": self.release_type.value,
            "description": self.description,
            "authors": sorted(self.authors),
            "build_timestamp": self.build_timestamp,
            "stability_envelope_version": self.stability_envelope_version,
            "certification_level": self.certification_level,
            "provenance_chain_root": self.provenance_chain_root,
            "status": self.status.value,
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic canonical hash (excludes timestamp for stability)."""
        hashable_dict = {
            k: v for k, v in self.to_dict().items()
            if k not in ["build_timestamp"]
        }
        canonical_json = json.dumps(hashable_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseComponentEntry:
    """Manifest entry for a single component."""
    
    component_id: str
    component_version: str
    component_type: str
    certification_level: int
    provenance_id: str
    compatibility_matrix: Dict[str, str]
    stability_envelope_profile: Optional[Dict] = None
    drift_metadata: Optional[Dict] = None
    consistency_metadata: Optional[Dict] = None
    governance_constraints: Optional[Dict] = None
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "component_id": self.component_id,
            "component_version": self.component_version,
            "component_type": self.component_type,
            "certification_level": self.certification_level,
            "provenance_id": self.provenance_id,
            "compatibility_matrix": self.compatibility_matrix,
            "stability_envelope_profile": self.stability_envelope_profile or {},
            "drift_metadata": self.drift_metadata or {},
            "consistency_metadata": self.consistency_metadata or {},
            "governance_constraints": self.governance_constraints or {},
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash (excludes timestamp and ID)."""
        hashable_dict = {
            k: v for k, v in self.to_dict().items()
            if k not in ["created_at", "provenance_id"]
        }
        canonical_json = json.dumps(hashable_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseCertificationManifest:
    """Manifest for certification state and requirements."""
    
    certification_id: str
    certification_level: int
    validation_state: str  # "valid", "invalid", "expired", "revoked"
    trust_score: float  # 0.0 to 1.0
    chain_integrity_verified: bool
    revocation_state: str  # "none", "pending", "revoked"
    compatibility_matrix: Dict[str, str]
    distributed_consistency_state: Dict[str, Any]
    validation_provenance: Optional[Dict] = None
    drift_requirements: Optional[Dict] = None
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "certification_id": self.certification_id,
            "certification_level": self.certification_level,
            "validation_state": self.validation_state,
            "trust_score": self.trust_score,
            "chain_integrity_verified": self.chain_integrity_verified,
            "revocation_state": self.revocation_state,
            "compatibility_matrix": self.compatibility_matrix,
            "distributed_consistency_state": self.distributed_consistency_state,
            "validation_provenance": self.validation_provenance or {},
            "drift_requirements": self.drift_requirements or {},
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        hashable_dict = {
            k: v for k, v in self.to_dict().items()
            if k != "created_at"
        }
        canonical_json = json.dumps(hashable_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseProvenanceManifest:
    """Manifest for provenance chain and distributed provenance anchors."""
    
    provenance_id: str
    chain_root: str
    creation_event: Dict[str, Any]
    modification_events: List[Dict[str, Any]]
    signature_chain: List[Dict[str, Any]]
    distributed_anchors: List[Dict[str, Any]]
    ordering_invariants: List[str]
    replay_determinism_verified: bool
    cross_partition_consistency: Dict[str, Any]
    chain_completeness: bool
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "provenance_id": self.provenance_id,
            "chain_root": self.chain_root,
            "creation_event": self.creation_event,
            "modification_events": sorted(self.modification_events, key=lambda x: x.get("timestamp", "")),
            "signature_chain": self.signature_chain,
            "distributed_anchors": sorted(self.distributed_anchors, key=lambda x: x.get("anchor_id", "")),
            "ordering_invariants": sorted(self.ordering_invariants),
            "replay_determinism_verified": self.replay_determinism_verified,
            "cross_partition_consistency": self.cross_partition_consistency,
            "chain_completeness": self.chain_completeness,
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        hashable_dict = {
            k: v for k, v in self.to_dict().items()
            if k != "created_at"
        }
        canonical_json = json.dumps(hashable_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseCompatibilityMatrix:
    """Compatibility matrix for versions and capabilities."""
    
    schema_versions: Dict[str, str]  # schema_name -> compatible_version
    routing_versions: Dict[str, str]  # routing_name -> compatible_version
    provider_capabilities: Dict[str, List[str]]  # provider -> [capabilities]
    persona_capabilities: Dict[str, List[str]]  # persona -> [capabilities]
    distributed_substrate_versions: Dict[str, str]  # substrate -> version
    certification_levels: List[int]  # supported certification levels
    stability_envelope_profiles: List[str]  # supported profiles
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "schema_versions": dict(sorted(self.schema_versions.items())),
            "routing_versions": dict(sorted(self.routing_versions.items())),
            "provider_capabilities": {k: sorted(v) for k, v in sorted(self.provider_capabilities.items())},
            "persona_capabilities": {k: sorted(v) for k, v in sorted(self.persona_capabilities.items())},
            "distributed_substrate_versions": dict(sorted(self.distributed_substrate_versions.items())),
            "certification_levels": sorted(self.certification_levels),
            "stability_envelope_profiles": sorted(self.stability_envelope_profiles),
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        canonical_json = json.dumps(self.to_dict(), sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseStabilityEnvelopeProfile:
    """Stability envelope profile for release."""
    
    envelope_version: str
    profile_name: str
    min_values: Dict[str, float]  # metric -> min value
    target_values: Dict[str, float]  # metric -> target value
    max_values: Dict[str, float]  # metric -> max value
    tolerances: Dict[str, float]  # metric -> tolerance
    severity_levels: Dict[str, str]  # metric -> severity
    slo_compliance_required: bool
    envelope_provenance: Optional[Dict] = None
    drift_compliance: Optional[Dict] = None
    consistency_compliance: Optional[Dict] = None
    slo_compliance: Optional[Dict] = None
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "envelope_version": self.envelope_version,
            "profile_name": self.profile_name,
            "min_values": dict(sorted(self.min_values.items())),
            "target_values": dict(sorted(self.target_values.items())),
            "max_values": dict(sorted(self.max_values.items())),
            "tolerances": dict(sorted(self.tolerances.items())),
            "severity_levels": dict(sorted(self.severity_levels.items())),
            "slo_compliance_required": self.slo_compliance_required,
            "envelope_provenance": self.envelope_provenance or {},
            "drift_compliance": self.drift_compliance or {},
            "consistency_compliance": self.consistency_compliance or {},
            "slo_compliance": self.slo_compliance or {},
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        canonical_json = json.dumps(self.to_dict(), sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseDriftDetectionProfile:
    """Drift detection requirements for release."""
    
    drift_version: str
    schema_drift_rules: Dict[str, Any]
    routing_drift_rules: Dict[str, Any]
    certification_drift_rules: Dict[str, Any]
    provenance_drift_rules: Dict[str, Any]
    fastlane_drift_rules: Dict[str, Any]
    distributed_drift_rules: Dict[str, Any]
    envelope_drift_rules: Dict[str, Any]
    drift_detection_required: bool
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "drift_version": self.drift_version,
            "schema_drift_rules": self.schema_drift_rules,
            "routing_drift_rules": self.routing_drift_rules,
            "certification_drift_rules": self.certification_drift_rules,
            "provenance_drift_rules": self.provenance_drift_rules,
            "fastlane_drift_rules": self.fastlane_drift_rules,
            "distributed_drift_rules": self.distributed_drift_rules,
            "envelope_drift_rules": self.envelope_drift_rules,
            "drift_detection_required": self.drift_detection_required,
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        canonical_json = json.dumps(self.to_dict(), sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseConsistencyProfile:
    """Distributed consistency requirements for release."""
    
    consistency_version: str
    routing_consistency: Dict[str, Any]
    schema_consistency: Dict[str, Any]
    certification_consistency: Dict[str, Any]
    provenance_consistency: Dict[str, Any]
    fastlane_consistency: Dict[str, Any]
    registry_consistency: Dict[str, Any]
    envelope_consistency: Dict[str, Any]
    consistency_validation_required: bool
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "consistency_version": self.consistency_version,
            "routing_consistency": self.routing_consistency,
            "schema_consistency": self.schema_consistency,
            "certification_consistency": self.certification_consistency,
            "provenance_consistency": self.provenance_consistency,
            "fastlane_consistency": self.fastlane_consistency,
            "registry_consistency": self.registry_consistency,
            "envelope_consistency": self.envelope_consistency,
            "consistency_validation_required": self.consistency_validation_required,
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        canonical_json = json.dumps(self.to_dict(), sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseGovernanceMetadata:
    """Governance constraints and metadata for release."""
    
    governance_id: str
    governance_version: str
    approval_required: bool
    approval_signers: List[str]
    approval_threshold: int
    override_allowed: bool
    override_rules: Dict[str, Any]
    non_overrideable_constraints: List[str]
    governance_provenance: Optional[Dict] = None
    policy_compliance_required: bool = True
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "governance_id": self.governance_id,
            "governance_version": self.governance_version,
            "approval_required": self.approval_required,
            "approval_signers": sorted(self.approval_signers),
            "approval_threshold": self.approval_threshold,
            "override_allowed": self.override_allowed,
            "override_rules": self.override_rules,
            "non_overrideable_constraints": sorted(self.non_overrideable_constraints),
            "governance_provenance": self.governance_provenance or {},
            "policy_compliance_required": self.policy_compliance_required,
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        hashable_dict = {
            k: v for k, v in self.to_dict().items()
            if k != "governance_id"
        }
        canonical_json = json.dumps(hashable_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseDistributionRules:
    """Distribution and precedence rules for release."""
    
    distribution_id: str
    partition_distribution: Dict[str, str]  # partition -> distribution strategy
    node_distribution: Dict[str, str]  # node -> distribution strategy
    precedence_rules: List[Dict[str, Any]]
    rollout_strategy: str  # "immediate", "staged", "canary"
    rollout_percentage: int  # 0-100
    rollout_partition_order: List[str]  # ordered partition list
    fallback_version: Optional[str] = None
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "distribution_id": self.distribution_id,
            "partition_distribution": dict(sorted(self.partition_distribution.items())),
            "node_distribution": dict(sorted(self.node_distribution.items())),
            "precedence_rules": sorted(self.precedence_rules, key=lambda x: x.get("rule_id", "")),
            "rollout_strategy": self.rollout_strategy,
            "rollout_percentage": self.rollout_percentage,
            "rollout_partition_order": self.rollout_partition_order,
            "fallback_version": self.fallback_version,
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic hash."""
        hashable_dict = {
            k: v for k, v in self.to_dict().items()
            if k != "distribution_id"
        }
        canonical_json = json.dumps(hashable_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


@dataclass
class ReleaseManifest:
    """
    Canonical Release Manifest.
    
    A deterministic, signed, provenance-attached document describing the complete
    state of a Chorais release including metadata, components, certification,
    provenance, compatibility, stability, drift, consistency, governance, and
    distribution requirements.
    """
    
    manifest_id: str
    metadata: ReleaseMetadata
    components: List[ReleaseComponentEntry]
    certification: ReleaseCertificationManifest
    provenance: ReleaseProvenanceManifest
    compatibility: ReleaseCompatibilityMatrix
    stability_profile: ReleaseStabilityEnvelopeProfile
    drift_profile: ReleaseDriftDetectionProfile
    consistency_profile: ReleaseConsistencyProfile
    governance: ReleaseGovernanceMetadata
    distribution: ReleaseDistributionRules
    is_frozen: bool = False
    frozen_state: Optional[Dict] = None
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    
    def to_dict(self) -> Dict:
        """Serialize to deterministic dict."""
        return {
            "manifest_id": self.manifest_id,
            "metadata": self.metadata.to_dict(),
            "components": [c.to_dict() for c in sorted(self.components, key=lambda x: x.component_id)],
            "certification": self.certification.to_dict(),
            "provenance": self.provenance.to_dict(),
            "compatibility": self.compatibility.to_dict(),
            "stability_profile": self.stability_profile.to_dict(),
            "drift_profile": self.drift_profile.to_dict(),
            "consistency_profile": self.consistency_profile.to_dict(),
            "governance": self.governance.to_dict(),
            "distribution": self.distribution.to_dict(),
            "is_frozen": self.is_frozen,
        }
    
    def canonical_hash(self) -> str:
        """Generate deterministic canonical hash (excludes IDs and timestamps)."""
        manifest_dict = self.to_dict()
        hashable_dict = {
            k: v for k, v in manifest_dict.items()
            if k not in ["manifest_id", "created_at", "frozen_state"]
        }
        canonical_json = json.dumps(hashable_dict, sort_keys=True)
        return hashlib.sha256(canonical_json.encode()).hexdigest()


class ReleaseManifestAssembler:
    """
    Assembles release manifests from components and registry entries.
    
    Responsible for:
    - Gathering metadata from various sources
    - Collecting component definitions
    - Building certification manifest
    - Building provenance manifest
    - Building compatibility matrix
    - Building stability, drift, consistency profiles
    - Building governance metadata
    - Building distribution rules
    """
    
    def __init__(self):
        """Initialize the assembler."""
        self.components: List[ReleaseComponentEntry] = []
        self.metadata: Optional[ReleaseMetadata] = None
        self.certification: Optional[ReleaseCertificationManifest] = None
        self.provenance: Optional[ReleaseProvenanceManifest] = None
        self.compatibility: Optional[ReleaseCompatibilityMatrix] = None
        self.stability_profile: Optional[ReleaseStabilityEnvelopeProfile] = None
        self.drift_profile: Optional[ReleaseDriftDetectionProfile] = None
        self.consistency_profile: Optional[ReleaseConsistencyProfile] = None
        self.governance: Optional[ReleaseGovernanceMetadata] = None
        self.distribution: Optional[ReleaseDistributionRules] = None
    
    def add_component(self, component: ReleaseComponentEntry) -> 'ReleaseManifestAssembler':
        """Add component to manifest."""
        self.components.append(component)
        return self
    
    def add_components_bulk(self, components: List[ReleaseComponentEntry]) -> 'ReleaseManifestAssembler':
        """Add multiple components."""
        self.components.extend(components)
        return self
    
    def set_metadata(self, metadata: ReleaseMetadata) -> 'ReleaseManifestAssembler':
        """Set release metadata."""
        self.metadata = metadata
        return self
    
    def set_certification(self, certification: ReleaseCertificationManifest) -> 'ReleaseManifestAssembler':
        """Set certification manifest."""
        self.certification = certification
        return self
    
    def set_provenance(self, provenance: ReleaseProvenanceManifest) -> 'ReleaseManifestAssembler':
        """Set provenance manifest."""
        self.provenance = provenance
        return self
    
    def set_compatibility(self, compatibility: ReleaseCompatibilityMatrix) -> 'ReleaseManifestAssembler':
        """Set compatibility matrix."""
        self.compatibility = compatibility
        return self
    
    def set_stability_profile(self, profile: ReleaseStabilityEnvelopeProfile) -> 'ReleaseManifestAssembler':
        """Set stability envelope profile."""
        self.stability_profile = profile
        return self
    
    def set_drift_profile(self, profile: ReleaseDriftDetectionProfile) -> 'ReleaseManifestAssembler':
        """Set drift detection profile."""
        self.drift_profile = profile
        return self
    
    def set_consistency_profile(self, profile: ReleaseConsistencyProfile) -> 'ReleaseManifestAssembler':
        """Set consistency profile."""
        self.consistency_profile = profile
        return self
    
    def set_governance(self, governance: ReleaseGovernanceMetadata) -> 'ReleaseManifestAssembler':
        """Set governance metadata."""
        self.governance = governance
        return self
    
    def set_distribution(self, distribution: ReleaseDistributionRules) -> 'ReleaseManifestAssembler':
        """Set distribution rules."""
        self.distribution = distribution
        return self
    
    def build(self) -> ReleaseManifest:
        """
        Build and return complete manifest.
        
        Raises ValueError if required components are missing.
        """
        if not self.metadata:
            raise ValueError("Metadata is required")
        if not self.certification:
            raise ValueError("Certification manifest is required")
        if not self.provenance:
            raise ValueError("Provenance manifest is required")
        if not self.compatibility:
            raise ValueError("Compatibility matrix is required")
        if not self.stability_profile:
            raise ValueError("Stability profile is required")
        if not self.drift_profile:
            raise ValueError("Drift profile is required")
        if not self.consistency_profile:
            raise ValueError("Consistency profile is required")
        if not self.governance:
            raise ValueError("Governance metadata is required")
        if not self.distribution:
            raise ValueError("Distribution rules are required")
        
        manifest = ReleaseManifest(
            manifest_id=f"manifest-{uuid.uuid4()}",
            metadata=self.metadata,
            components=self.components,
            certification=self.certification,
            provenance=self.provenance,
            compatibility=self.compatibility,
            stability_profile=self.stability_profile,
            drift_profile=self.drift_profile,
            consistency_profile=self.consistency_profile,
            governance=self.governance,
            distribution=self.distribution,
        )
        return manifest


def create_default_manifest() -> ReleaseManifest:
    """
    Create a default manifest for testing and development.
    
    Includes minimal but valid components covering all subsystems.
    """
    metadata = ReleaseMetadata(
        release_id="chorais-runtime-2.8.10",
        version="2.8.10",
        release_type=ReleaseType.RUNTIME,
        description="Chorais runtime v2.8.10",
        authors=["Chorais Team"],
        build_timestamp=datetime.utcnow().isoformat(),
        stability_envelope_version="1.0",
        certification_level=int(CertificationLevel.LEVEL_5.value),
        provenance_chain_root="root-provenance-1",
        status=ReleaseStatus.RELEASED,
    )
    
    certification = ReleaseCertificationManifest(
        certification_id=f"cert-{uuid.uuid4()}",
        certification_level=int(CertificationLevel.LEVEL_5.value),
        validation_state="valid",
        trust_score=0.99,
        chain_integrity_verified=True,
        revocation_state="none",
        compatibility_matrix={"schema": "1.0", "routing": "1.0"},
        distributed_consistency_state={"state": "consistent"},
    )
    
    provenance = ReleaseProvenanceManifest(
        provenance_id=f"prov-{uuid.uuid4()}",
        chain_root="root-chain-1",
        creation_event={"timestamp": datetime.utcnow().isoformat(), "creator": "chorais"},
        modification_events=[],
        signature_chain=[{"signer": "root", "timestamp": datetime.utcnow().isoformat()}],
        distributed_anchors=[],
        ordering_invariants=["sequential", "causally-ordered"],
        replay_determinism_verified=True,
        cross_partition_consistency={"consistent": True},
        chain_completeness=True,
    )
    
    compatibility = ReleaseCompatibilityMatrix(
        schema_versions={"core": "1.0"},
        routing_versions={"routing": "1.0"},
        provider_capabilities={"routing": ["latency", "throughput"]},
        persona_capabilities={"initiator": ["read", "write"]},
        distributed_substrate_versions={"sutarti": "1.0"},
        certification_levels=[0, 1, 2, 3, 4, 5],
        stability_envelope_profiles=["standard", "premium", "critical"],
    )
    
    stability_profile = ReleaseStabilityEnvelopeProfile(
        envelope_version="1.0",
        profile_name="standard",
        min_values={"latency_p99": 0},
        target_values={"latency_p99": 250},
        max_values={"latency_p99": 500},
        tolerances={"latency_p99": 50},
        severity_levels={"latency_p99": "WARN"},
        slo_compliance_required=True,
    )
    
    drift_profile = ReleaseDriftDetectionProfile(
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
    
    consistency_profile = ReleaseConsistencyProfile(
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
    
    governance = ReleaseGovernanceMetadata(
        governance_id=f"gov-{uuid.uuid4()}",
        governance_version="1.0",
        approval_required=True,
        approval_signers=["release-manager"],
        approval_threshold=1,
        override_allowed=False,
        override_rules={},
        non_overrideable_constraints=["certification_level", "provenance_chain"],
        policy_compliance_required=True,
    )
    
    distribution = ReleaseDistributionRules(
        distribution_id=f"dist-{uuid.uuid4()}",
        partition_distribution={"partition-1": "immediate"},
        node_distribution={},
        precedence_rules=[{"rule_id": "primary", "priority": 1}],
        rollout_strategy="immediate",
        rollout_percentage=100,
        rollout_partition_order=["partition-1"],
    )
    
    assembler = ReleaseManifestAssembler()
    assembler.set_metadata(metadata)
    assembler.set_certification(certification)
    assembler.set_provenance(provenance)
    assembler.set_compatibility(compatibility)
    assembler.set_stability_profile(stability_profile)
    assembler.set_drift_profile(drift_profile)
    assembler.set_consistency_profile(consistency_profile)
    assembler.set_governance(governance)
    assembler.set_distribution(distribution)
    
    return assembler.build()
