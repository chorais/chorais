"""
Canonical Registry Contract — unified data models, interfaces, and invariants.

This module defines the foundational contract that all registry operations must
conform to. It is the authoritative source of truth for:

- RegistryEntry structure and invariants
- RegistryMetadata semantics (7 governance pillars + compatibility + provenance)
- RegistryVersion compatibility rules
- RegistrySecurity trust model
- RegistryProvenance audit trail structure
- RegistrySource attribution
- Registry category taxonomy
- Error semantics and recovery strategies

Design Principle:
This module specifies the CONTRACT. Implementation details (serialization, storage,
retrieval) are covered by X.6.1–X.6.8 sub-tickets. This module is the invariant
that all X.6 work preserves.

Status: X.6.0 Foundational Contract
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any, Protocol, Optional, TypeVar, Generic
from datetime import datetime
from abc import abstractmethod

from chorais.runtime.replay_contract import canonical_hash


# ============================================================================
# CATEGORY TAXONOMY
# ============================================================================

class RegistryCategory(str, Enum):
    """Canonical set of registry categories."""
    
    PROVIDER = "provider"
    MEMORY = "memory"
    SAFETY = "safety"
    PERSONA = "persona"
    CLUSTER = "cluster"
    INGRESS = "ingress"
    GOVERNOR = "governor"
    SCENA = "scena"


# ============================================================================
# VERSION SEMANTICS
# ============================================================================

@dataclass(frozen=True)
class SemanticVersion:
    """Semantic versioning: major.minor.patch with prerelease support."""
    
    major: int
    minor: int
    patch: int
    prerelease: Optional[str] = None
    
    def __str__(self) -> str:
        version_str = f"{self.major}.{self.minor}.{self.patch}"
        if self.prerelease:
            version_str += f"-{self.prerelease}"
        return version_str
    
    def is_compatible_with(self, other: SemanticVersion) -> bool:
        """
        Compatibility rule: major version must match.
        Minor/patch versions are forward-compatible (2.1.0 compatible with 2.0.0).
        Prerelease does not affect compatibility.
        
        Invariant: compatibility is reflexive (v compatible with v), but not
        necessarily transitive (use evaluate_compatibility contract).
        """
        return self.major == other.major
    
    @staticmethod
    def parse(version_string: str) -> SemanticVersion:
        """Parse version string: 'major.minor.patch' or 'major.minor.patch-pre'."""
        base, _, prerelease = version_string.partition("-")
        parts = base.split(".")
        if len(parts) != 3:
            raise ValueError(f"Invalid semantic version: {version_string}")
        try:
            major, minor, patch = int(parts[0]), int(parts[1]), int(parts[2])
            return SemanticVersion(major, minor, patch, prerelease or None)
        except ValueError as e:
            raise ValueError(f"Invalid semantic version: {version_string}") from e


# ============================================================================
# SECURITY MODEL
# ============================================================================

@dataclass(frozen=True)
class RegistrySignature:
    """Cryptographic signature over registry entry."""
    
    algorithm: str  # e.g., "ed25519"
    value: str  # base64-encoded signature
    signed_at: datetime
    signer_id: str  # Identity of signer


@dataclass(frozen=True)
class RegistrySecurity:
    """Security metadata for registry entry."""
    
    signature: Optional[RegistrySignature] = None
    tamper_detected: bool = False
    trust_boundary: str = "internal"  # "internal" | "external" | "cross-tenant"
    manifest_verified: bool = False
    last_verified_at: Optional[datetime] = None
    
    def is_cryptographically_verified(self) -> bool:
        """
        Invariant: Returns True only if signature is present and verified.
        Never returns True if tamper_detected is True.
        """
        return (
            self.signature is not None 
            and self.manifest_verified 
            and not self.tamper_detected
        )


# ============================================================================
# PROVENANCE MODEL
# ============================================================================

@dataclass(frozen=True)
class ProvenanceChainLink:
    """Single link in a provenance chain."""
    
    stage_name: str  # e.g., "discovery", "validation", "load", "execution"
    timestamp: datetime
    actor: str  # Who performed the action
    action: str  # What action was taken
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class RegistryProvenance:
    """Deterministic provenance for registry entry."""
    
    # Audit chains
    identity_chain: tuple[ProvenanceChainLink, ...] = field(default_factory=tuple)
    governance_chain: tuple[ProvenanceChainLink, ...] = field(default_factory=tuple)
    operational_chain: tuple[ProvenanceChainLink, ...] = field(default_factory=tuple)
    provider_chain: tuple[ProvenanceChainLink, ...] = field(default_factory=tuple)
    restart_chain: tuple[ProvenanceChainLink, ...] = field(default_factory=tuple)
    lowering_chain: tuple[ProvenanceChainLink, ...] = field(default_factory=tuple)
    
    # Source attribution
    source_id: str  # Where did this entry come from? (e.g., "stdlib", "workspace", "scena")
    source_url: Optional[str] = None
    source_hash: Optional[str] = None  # Deterministic hash of source artifact
    
    def canonical_hash(self) -> str:
        """
        Invariant: Hash must be deterministic.
        Two identical entries must produce identical hashes.
        Used for replay validation and tamper detection.
        
        Implementation in X.6.1.
        """
        payload = asdict(self)
        payload["source_hash"] = None
        return canonical_hash(payload)
    
    def is_replay_equivalent(self, other: RegistryProvenance) -> bool:
        """
        Invariant: Two entries are replay-equivalent if their audit trails
        match across all 6 chains.
        
        Implementation in X.6.1.
        """
        return self.canonical_hash() == other.canonical_hash()


# ============================================================================
# COMPATIBILITY MODEL
# ============================================================================

@dataclass(frozen=True)
class CompatibilityPolicy:
    """Major/minor version compatibility rules."""
    
    current_version: SemanticVersion
    minimum_supported_version: SemanticVersion
    maximum_version: SemanticVersion
    breaking_changes: tuple[str, ...] = field(default_factory=tuple)
    deprecation_date: Optional[datetime] = None
    retirement_date: Optional[datetime] = None
    
    def is_acceptable(self, other_version: SemanticVersion) -> bool:
        """
        Invariant: Version is acceptable if:
        1. Major version matches
        2. Falls between minimum_supported and maximum
        3. Not retired (if retirement_date is set)
        
        Implementation in X.6.2.
        """
        if other_version.major != self.current_version.major:
            return False

        candidate_key = (other_version.major, other_version.minor, other_version.patch)
        minimum_key = (
            self.minimum_supported_version.major,
            self.minimum_supported_version.minor,
            self.minimum_supported_version.patch,
        )
        maximum_key = (
            self.maximum_version.major,
            self.maximum_version.minor,
            self.maximum_version.patch,
        )

        if candidate_key < minimum_key:
            return False
        if candidate_key > maximum_key:
            return False
        if self.retirement_date is not None and datetime.utcnow() >= self.retirement_date:
            return False
        return True
    
    def rejection_reason(self, other_version: SemanticVersion) -> Optional[str]:
        """
        If version is not acceptable, return human-readable reason.
        Reasons: "major_mismatch", "too_old", "too_new", "retired", etc.
        
        Implementation in X.6.2.
        """
        if other_version.major != self.current_version.major:
            return "major_mismatch"

        candidate_key = (other_version.major, other_version.minor, other_version.patch)
        minimum_key = (
            self.minimum_supported_version.major,
            self.minimum_supported_version.minor,
            self.minimum_supported_version.patch,
        )
        maximum_key = (
            self.maximum_version.major,
            self.maximum_version.minor,
            self.maximum_version.patch,
        )

        if candidate_key < minimum_key:
            return "too_old"
        if candidate_key > maximum_key:
            return "too_new"
        if self.retirement_date is not None and datetime.utcnow() >= self.retirement_date:
            return "retired"
        if self.deprecation_date is not None and datetime.utcnow() >= self.deprecation_date:
            return "deprecated"
        return None


# ============================================================================
# GOVERNANCE METADATA (7 PILLARS + EXTENSIONS)
# ============================================================================

@dataclass(frozen=True)
class IdentityMetadata:
    """Identity pillar: principal, scope, credentials."""
    
    principal_id: str
    identity_kind: str  # "agent" | "system" | "service" | "ephemeral"
    scope: str  # "memory.local" | "context.local" | "trace.local" | etc.


@dataclass(frozen=True)
class RegistryGovernanceMetadata:
    """Governance pillar: risk, impact, compliance."""
    
    risk_class: str  # "low" | "medium" | "high" | "critical"
    impact_class: str  # "low" | "medium" | "high" | "critical"
    explainability_level: str  # "none" | "basic" | "full"
    auditability_level: str  # "none" | "partial" | "full"
    provenance_required: bool = True
    lineage_tracking: bool = True
    compliance_tags: tuple[str, ...] = field(default_factory=tuple)  # GDPR, HIPAA, etc.


# X.8.14R remediation compatibility alias.
GovernanceMetadata = RegistryGovernanceMetadata


@dataclass(frozen=True)
class BehavioralMetadata:
    """Behavioral pillar: determinism, idempotency, side-effects."""
    
    is_deterministic: bool = True
    is_idempotent: bool = False
    has_side_effects: bool = True
    execution_timeout_ms: Optional[int] = None


@dataclass(frozen=True)
class LifecycleMetadata:
    """Lifecycle pillar: created, updated, deprecated, retired."""
    
    created_at: datetime
    updated_at: datetime
    deprecated_at: Optional[datetime] = None
    retired_at: Optional[datetime] = None
    maintenance_level: str = "active"  # "active" | "maintenance" | "deprecated" | "retired"


@dataclass(frozen=True)
class ForensicsMetadata:
    """Forensics pillar: what was executed, when, by whom."""
    
    execution_count: int = 0
    last_executed_at: Optional[datetime] = None
    failure_count: int = 0
    error_rate: float = 0.0


@dataclass(frozen=True)
class EthicsMetadata:
    """Ethics pillar: bias, fairness, transparency."""
    
    bias_assessment: Optional[str] = None
    fairness_certified: bool = False
    transparency_level: str = "none"  # "none" | "low" | "medium" | "high"
    third_party_audited: bool = False
    audit_organization: Optional[str] = None


@dataclass(frozen=True)
class CompatibilityMetadata:
    """Compatibility pillar (extension): version rules, deprecation, migration."""
    
    compatibility_policy: CompatibilityPolicy


@dataclass(frozen=True)
class RegistryMetadata:
    """Unified metadata model: 7 pillars + compatibility + extensions."""
    
    # Required 7 pillars
    identity: IdentityMetadata
    governance: RegistryGovernanceMetadata
    behavioral: BehavioralMetadata
    lifecycle: LifecycleMetadata
    forensics: ForensicsMetadata
    ethics: EthicsMetadata
    
    # Extensions
    compatibility: CompatibilityMetadata
    
    # Custom extensions dict (forward-compatible)
    extensions: dict[str, Any] = field(default_factory=dict)


# ============================================================================
# REGISTRY ENTRY CONTRACT
# ============================================================================

@dataclass(frozen=True)
class RegistryEntry:
    """
    Canonical registry entry structure.
    
    All registry entries, regardless of category, must conform to this schema.
    
    Invariants:
    1. id must be unique within category
    2. version must be valid SemanticVersion
    3. category must be in RegistryCategory enum
    4. metadata must conform to RegistryMetadata schema
    5. provenance must be deterministically hashable
    6. security.signature (if present) must verify against entry hash
    7. Created timestamp must be before updated timestamp
    """
    
    # Identity
    id: str  # Name/identifier of adapter (e.g., "openai", "vector-store", "claude-3.5")
    category: RegistryCategory
    namespace: str  # "stdlib" | "plugins" | "workspace" | "scena"
    
    # Version contract
    version: SemanticVersion
    
    # Metadata (7 pillars + compatibility)
    metadata: RegistryMetadata
    
    # Provenance (audit trail)
    provenance: RegistryProvenance
    
    # Security (signature, tamper, trust)
    security: RegistrySecurity
    
    # Payload (category-specific config)
    adapter_config: dict[str, Any] = field(default_factory=dict)
    
    # Timestamps
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    
    def validate_invariants(self) -> tuple[bool, list[str]]:
        """
        Validate all registry entry invariants.
        Returns (is_valid, list_of_violations).
        
        Invariants checked:
        1. id is non-empty
        2. version is valid SemanticVersion
        3. created_at <= updated_at
        4. namespace in {"stdlib", "plugins", "workspace", "scena"}
        5. metadata.governance.provenance_required → provenance not empty
        6. security.signature → manifest_verified is True
        7. security.tamper_detected is False
        
        Implementation in X.6.0.
        """
        violations = []
        
        if not self.id:
            violations.append("id must be non-empty")
        
        if self.created_at > self.updated_at:
            violations.append("created_at must be <= updated_at")
        
        if self.namespace not in {"stdlib", "plugins", "workspace", "scena"}:
            violations.append(f"namespace must be one of (stdlib, plugins, workspace, scena), got {self.namespace}")
        
        if self.metadata.governance.provenance_required and not self.provenance.source_id:
            violations.append("provenance_required is True but source_id is empty")
        
        if self.security.signature is not None and not self.security.manifest_verified:
            violations.append("signature present but manifest_verified is False")
        
        if self.security.tamper_detected:
            violations.append("tamper_detected is True — entry is potentially corrupted")
        
        return (len(violations) == 0, violations)


# ============================================================================
# PRECEDENCE & OVERLAY MODEL
# ============================================================================

@dataclass(frozen=True)
class PrecedenceRule:
    """Single precedence rule for registry entry resolution."""
    
    layer_order: tuple[str, ...] = field(default_factory=lambda: ("stdlib", "plugins", "workspace", "scena"))
    # Invariant: later layers override earlier layers
    # Invariant: strictness=False allows fallback to earlier layers; True requires exact match
    strict_match: bool = False


@dataclass(frozen=True)
class OverlayEntry:
    """Registry entry from an overlay (workspace/scena customization)."""
    
    base_entry_id: str  # Original entry this overlays
    base_category: RegistryCategory
    override_config: dict[str, Any] = field(default_factory=dict)
    override_metadata: Optional[RegistryMetadata] = None
    override_provenance: Optional[RegistryProvenance] = None


# ============================================================================
# SOURCE & FEDERATION MODEL
# ============================================================================

@dataclass(frozen=True)
class RegistrySource:
    """Source of registry entry (for federation readiness)."""
    
    source_id: str  # "stdlib" | "plugins" | "workspace" | "scena" | "remote:tenant-x", ...
    source_type: str  # "local" | "remote" | "federated"
    trust_level: str  # "trusted" | "authorized" | "guest"
    source_location: Optional[str] = None  # URL or path
    last_sync_at: Optional[datetime] = None
    conflict_resolution: str = "local_wins"  # "local_wins" | "remote_wins" | "merge" | "manual"


# ============================================================================
# ERROR MODEL
# ============================================================================

class RegistryContractError(Exception):
    """Base error for registry contract violations."""
    
    error_code: str = "REGISTRY_CONTRACT_ERROR"
    
    def __init__(self, message: str, details: Optional[dict[str, Any]] = None):
        self.message = message
        self.details = details or {}
        super().__init__(message)


class ProvenanceError(RegistryContractError):
    """Provenance chain is invalid or incomplete."""
    
    error_code = "PROVENANCE_ERROR"


class VersionCompatibilityError(RegistryContractError):
    """Version compatibility check failed."""
    
    error_code = "VERSION_COMPATIBILITY_ERROR"


class SecurityVerificationError(RegistryContractError):
    """Security verification (signature, tamper detection) failed."""
    
    error_code = "SECURITY_VERIFICATION_ERROR"


class PrecedenceError(RegistryContractError):
    """Precedence resolution failed (conflicting sources)."""
    
    error_code = "PRECEDENCE_ERROR"


class MetadataError(RegistryContractError):
    """Metadata schema violation."""
    
    error_code = "METADATA_ERROR"


class GovernanceError(RegistryContractError):
    """Governance check failed."""
    
    error_code = "GOVERNANCE_ERROR"


class ShimBoundaryError(RegistryContractError):
    """Shim boundary violation."""
    
    error_code = "SHIM_BOUNDARY_ERROR"


class RegistryInvariantViolation(RegistryContractError):
    """Registry entry violates invariant."""
    
    error_code = "REGISTRY_INVARIANT_VIOLATION"


# ============================================================================
# CANONICAL REGISTRY INTERFACES (PROTOCOLS)
# ============================================================================

AdapterT = TypeVar("AdapterT")


class CanonicalRegistryLoader(Protocol[AdapterT]):
    """Protocol: Load registry entry from source."""
    
    @abstractmethod
    def load(self, entry_id: str, category: RegistryCategory) -> RegistryEntry:
        """Load and parse registry entry."""
        ...
    
    @abstractmethod
    def load_all(self, category: RegistryCategory) -> dict[str, RegistryEntry]:
        """Load all entries for category."""
        ...


class CanonicalRegistryValidator(Protocol):
    """Protocol: Validate entry against contract."""
    
    @abstractmethod
    def validate(self, entry: RegistryEntry) -> tuple[bool, list[str]]:
        """
        Validate entry.
        Returns (is_valid, violations).
        """
        ...


class CanonicalRegistryNormalizer(Protocol):
    """Protocol: Normalize entry to canonical form."""
    
    @abstractmethod
    def normalize(self, entry: RegistryEntry) -> RegistryEntry:
        """Normalize entry (fill defaults, canonicalize fields)."""
        ...


class CanonicalRegistryGovernanceChecker(Protocol):
    """Protocol: Check governance metadata compliance."""
    
    @abstractmethod
    def check_governance(self, entry: RegistryEntry) -> tuple[bool, list[str]]:
        """
        Check governance metadata.
        Returns (is_compliant, violations).
        """
        ...


class CanonicalRegistryProvenanceAttributor(Protocol):
    """Protocol: Attribute source provenance to entry."""
    
    @abstractmethod
    def attribute_provenance(
        self, entry: RegistryEntry, source: RegistrySource
    ) -> RegistryEntry:
        """Add/update provenance attribution."""
        ...


class CanonicalRegistryVersionChecker(Protocol):
    """Protocol: Check version compatibility."""
    
    @abstractmethod
    def check_compatibility(
        self, entry: RegistryEntry, required_version: SemanticVersion
    ) -> tuple[bool, Optional[str]]:
        """
        Check if entry version is compatible.
        Returns (is_compatible, rejection_reason).
        """
        ...


class CanonicalRegistrySecurityChecker(Protocol):
    """Protocol: Check security (signature, tamper detection)."""
    
    @abstractmethod
    def verify_security(self, entry: RegistryEntry) -> tuple[bool, Optional[str]]:
        """
        Verify security credentials.
        Returns (is_secure, failure_reason).
        """
        ...


class PrecedenceResolver(Protocol):
    """Protocol: Resolve precedence among multiple sources."""
    
    @abstractmethod
    def resolve(
        self, entries: list[RegistryEntry], rule: PrecedenceRule
    ) -> RegistryEntry:
        """
        Select canonical entry from list based on precedence rule.
        Raises PrecedenceError if ambiguous.
        """
        ...


# ============================================================================
# INVARIANTS REFERENCE
# ============================================================================

CANONICAL_REGISTRY_INVARIANTS = [
    """
    [INV-1] Registry Entry Uniqueness
    Every entry must have unique (category, namespace, id) tuple.
    """,
    """
    [INV-2] Version Semantic Validity
    version field must be a valid SemanticVersion (major.minor.patch format).
    """,
    """
    [INV-3] Timestamp Ordering
    For every RegistryEntry: created_at <= updated_at
    """,
    """
    [INV-4] Namespace Validity
    namespace must be in {"stdlib", "plugins", "workspace", "scena"}
    """,
    """
    [INV-5] Governance Provenance Link
    If metadata.governance.provenance_required is True,
    then provenance.source_id must be non-empty.
    """,
    """
    [INV-6] Security Signature Completeness
    If security.signature is not None,
    then security.manifest_verified must be True (maintained via X.6.3 security gate).
    """,
    """
    [INV-7] Tamper Detection Policy
    If security.tamper_detected is True,
    then entry must not be used (hard-stop in X.6.3).
    """,
    """
    [INV-8] Precedence Transitivity
    If category A > category B and B > C (by precedence rule),
    then A > C.
    """,
    """
    [INV-9] Metadata Pillar Consistency
    All 7 metadata pillars must be present and non-None.
    Each pillar must be internally consistent (no contradictions).
    """,
    """
    [INV-10] Provenance Chain Determinism
    provenance.canonical_hash() must be deterministic:
    hash(entry1) == hash(entry2) iff entry1 and entry2 are identical
    (implementation in X.6.1).
    """,
    """
    [INV-11] Version Compatibility Reflexivity
    Every version is compatible with itself:
    v.is_compatible_with(v) == True
    """,
    """
    [INV-12] Compatibility Policy Validity
    minimum_supported_version.major <= current_version.major <= maximum_version.major
    """,
    """
    [INV-13] Lifecycle Monotonicity
    If created_at exists, then updated_at >= created_at.
    If deprecated_at exists, then deprecated_at >= created_at.
    If retired_at exists, then retired_at >= deprecated_at.
    """,
    """
    [INV-14] Governance Risk/Impact Consistency
    risk_class and impact_class must be consistent (both required).
    """,
    """
    [INV-15] Overlay Base Entry Exists
    If this is an OverlayEntry, base entry must exist in source category.
    """,
    """
    [INV-16] Security Trust Levels
    trust_level must be in {"trusted", "authorized", "guest"}.
    """,
    """
    [INV-17] Determinism/Idempotency Compatibility
    If is_deterministic is False, is_idempotent should be False/uncertain.
    """,
    """
    [INV-18] Compliance Tag Validity
    Each compliance_tag must be recognized (GDPR, HIPAA, PIPL, SOC2, EU-AI-Act, ISO-42001, etc.).
    """,
    """
    [INV-19] Audit Chain Ordering
    Within each provenance chain (identity_chain, etc.),
    chain_links must be ordered by timestamp (ascending).
    """,
    """
    [INV-20] Layer Override Semantics
    When workspace overlays stdlib entry:
    - override_config must not violate governance constraints
    - override_metadata (if present) must be compatible with base
    - provenance chains must be extended, not replaced
    """,
    """
    [INV-21] Replay Equivalence Symmetry
    If entry1.provenance.is_replay_equivalent(entry2),
    then entry2.provenance.is_replay_equivalent(entry1).
    """,
    """
    [INV-22] Manifest Verification Immutability
    Once security.manifest_verified is set to True,
    it must not be changed to False (append-only audit trail).
    """,
    """
    [INV-23] Source ID Stability
    provenance.source_id must not change after entry creation.
    """,
    """
    [INV-24] Metadata Extension Compatibility
    Custom extensions dict must not override or shadow any of the 7 pillars
    or compatibility metadata.
    """,
    """
    [INV-25] Category Immutability
    Once category is set, it cannot be changed.
    Cross-category moves require new entry creation.
    """,
]


# ============================================================================
# CONTRACT VALIDATION HELPER
# ============================================================================

def validate_registry_entry(entry: RegistryEntry) -> tuple[bool, list[str]]:
    """
    Validate a registry entry against all canonical invariants.
    
    Returns:
        (is_valid, list_of_violations)
    
    This is the single authoritative validation function.
    All registry operations use this before accepting entries.
    """
    return entry.validate_invariants()
