from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .common import freeze_mapping, stable_hash, to_jsonable
from chorais.runtime.deterministic_merge import DeterministicProfileMerge


class IdentityKind(str, Enum):
    AGENT = "agent"
    SYSTEM = "system"
    SERVICE = "service"
    EPHEMERAL = "ephemeral"


class IdentityScope(str, Enum):
    MEMORY_LOCAL = "memory.local"
    MEMORY_WORKSPACE = "memory.workspace"
    MEMORY_SHARED = "memory.shared"
    CONTEXT_LOCAL = "context.local"
    CONTEXT_WORKSPACE = "context.workspace"
    TRACE_LOCAL = "trace.local"
    TRACE_WORKSPACE = "trace.workspace"


class RiskClass(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ImpactClass(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ExplainabilityLevel(str, Enum):
    NONE = "none"
    BASIC = "basic"
    FULL = "full"


class AuditabilityLevel(str, Enum):
    NONE = "none"
    PARTIAL = "partial"
    FULL = "full"


class TrustBoundary(str, Enum):
    INTERNAL = "internal"
    EXTERNAL = "external"
    CROSS_TENANT = "cross-tenant"


class ComplianceTag(str, Enum):
    GDPR = "gdpr"
    EU_AI_ACT = "eu-ai-act"
    PIPL = "pipl"
    HIPAA = "hipaa"
    SOC2 = "soc2"
    ISO_42001 = "iso-42001"
    INTERNAL_POLICY = "internal-policy"


class PurposeDriftSensitivity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class PurposeDriftDimension(str, Enum):
    SEMANTIC = "semantic"
    BEHAVIORAL = "behavioral"
    GOAL = "goal"
    DELEGATION = "delegation"


class SnapshotGranularity(str, Enum):
    MINIMAL = "minimal"
    STANDARD = "standard"
    FULL = "full"


class ChainOfCustodyIntegrity(str, Enum):
    NONE = "none"
    BASIC = "basic"
    STRICT = "strict"


class TraceRetentionLevel(str, Enum):
    NONE = "none"
    PARTIAL = "partial"
    FULL = "full"


class AuditTrailCompleteness(str, Enum):
    NONE = "none"
    PARTIAL = "partial"
    FULL = "full"


class IncidentSeverity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class EthicalPosture(str, Enum):
    MINIMAL = "minimal"
    STANDARD = "standard"
    ENHANCED = "enhanced"
    CRITICAL = "critical"


class BiasAuditDimension(str, Enum):
    DEMOGRAPHIC = "demographic"
    SEMANTIC = "semantic"
    BEHAVIORAL = "behavioral"
    PROVIDER = "provider"


class TransparencyLevel(str, Enum):
    NONE = "none"
    BASIC = "basic"
    ENHANCED = "enhanced"
    FULL = "full"


@dataclass(frozen=True, slots=True)
class LifecycleProfile:
    provision: str = ""
    reevaluate: str = ""
    expire: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "provision", str(self.provision or "").strip())
        object.__setattr__(self, "reevaluate", str(self.reevaluate or "").strip())
        object.__setattr__(self, "expire", str(self.expire or "").strip())


# Backward-compatible alias from X.5.6.0 naming.
IdentityLifecycle = LifecycleProfile


@dataclass(frozen=True, slots=True)
class ProvisionProfile:
    activation_time: str = ""
    conditions: tuple[str, ...] = ()
    requires_approval: bool = False

    def __post_init__(self) -> None:
        object.__setattr__(self, "activation_time", str(self.activation_time or "").strip())
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class RecertificationProfile:
    interval: str = ""
    required: bool = False
    reviewer_role: str = ""
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "interval", str(self.interval or "").strip())
        object.__setattr__(self, "reviewer_role", str(self.reviewer_role or "").strip())
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class ExpiryProfile:
    expiry_time: str = ""
    max_lifetime: str = ""
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "expiry_time", str(self.expiry_time or "").strip())
        object.__setattr__(self, "max_lifetime", str(self.max_lifetime or "").strip())
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class OwnershipProfile:
    owner: str = ""
    attestation_required: bool = False
    attestation_interval: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "owner", str(self.owner or "").strip())
        object.__setattr__(self, "attestation_interval", str(self.attestation_interval or "").strip())


@dataclass(frozen=True, slots=True)
class PurposeDriftProfile:
    enabled: bool = False
    sensitivity: PurposeDriftSensitivity = PurposeDriftSensitivity.LOW
    dimensions: tuple[PurposeDriftDimension, ...] = ()
    review_interval: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "dimensions", normalize_purpose_drift_dimensions(self.dimensions))
        object.__setattr__(self, "review_interval", str(self.review_interval or "").strip())


@dataclass(frozen=True, slots=True)
class LifecycleGovernanceProfile:
    provision: ProvisionProfile = field(default_factory=ProvisionProfile)
    recertification: RecertificationProfile = field(default_factory=RecertificationProfile)
    expiry: ExpiryProfile = field(default_factory=ExpiryProfile)
    ownership: OwnershipProfile = field(default_factory=OwnershipProfile)
    purpose_drift: PurposeDriftProfile = field(default_factory=PurposeDriftProfile)


@dataclass(frozen=True, slots=True)
class SnapshotProfile:
    required: bool = False
    frequency: str = ""
    conditions: tuple[str, ...] = ()
    granularity: SnapshotGranularity = SnapshotGranularity.MINIMAL

    def __post_init__(self) -> None:
        object.__setattr__(self, "frequency", str(self.frequency or "").strip())
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class ChainOfCustodyProfile:
    required: bool = False
    integrity_level: ChainOfCustodyIntegrity = ChainOfCustodyIntegrity.NONE
    handoff_roles: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "handoff_roles",
            tuple(sorted(set(str(item).strip() for item in self.handoff_roles if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class TraceRetentionProfile:
    duration: str = ""
    minimum_level: TraceRetentionLevel = TraceRetentionLevel.NONE
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "duration", str(self.duration or "").strip())
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class AuditTrailProfile:
    completeness: AuditTrailCompleteness = AuditTrailCompleteness.NONE
    required_events: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "required_events",
            tuple(sorted(set(str(item).strip() for item in self.required_events if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class IncidentResponseProfile:
    severity: IncidentSeverity = IncidentSeverity.LOW
    response_time: str = ""
    escalation_roles: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "response_time", str(self.response_time or "").strip())
        object.__setattr__(
            self,
            "escalation_roles",
            tuple(sorted(set(str(item).strip() for item in self.escalation_roles if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class ForensicsProfile:
    snapshot: SnapshotProfile = field(default_factory=SnapshotProfile)
    chain_of_custody: ChainOfCustodyProfile = field(default_factory=ChainOfCustodyProfile)
    trace_retention: TraceRetentionProfile = field(default_factory=TraceRetentionProfile)
    audit_trail: AuditTrailProfile = field(default_factory=AuditTrailProfile)
    incident_response: IncidentResponseProfile = field(default_factory=IncidentResponseProfile)


@dataclass(frozen=True, slots=True)
class BiasAuditProfile:
    required: bool = False
    frequency: str = ""
    dimensions: tuple[BiasAuditDimension, ...] = ()
    reviewer_role: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "frequency", str(self.frequency or "").strip())
        object.__setattr__(self, "dimensions", normalize_bias_audit_dimensions(self.dimensions))
        object.__setattr__(self, "reviewer_role", str(self.reviewer_role or "").strip())


@dataclass(frozen=True, slots=True)
class TransparencyProfile:
    level: TransparencyLevel = TransparencyLevel.NONE
    required_disclosures: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "required_disclosures",
            tuple(
                sorted(
                    set(str(item).strip() for item in self.required_disclosures if str(item).strip())
                )
            ),
        )
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class HumanInLoopProfile:
    required: bool = False
    conditions: tuple[str, ...] = ()
    reviewer_role: str = ""
    review_interval: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )
        object.__setattr__(self, "reviewer_role", str(self.reviewer_role or "").strip())
        object.__setattr__(self, "review_interval", str(self.review_interval or "").strip())


@dataclass(frozen=True, slots=True)
class GovernanceCommitteeProfile:
    committees: tuple[str, ...] = ()
    escalation_path: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "committees",
            tuple(sorted(set(str(item).strip() for item in self.committees if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "escalation_path",
            tuple(
                sorted(set(str(item).strip() for item in self.escalation_path if str(item).strip()))
            ),
        )
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class GovernanceKPIProfile:
    metrics: tuple[str, ...] = ()
    targets: dict[str, float] = field(default_factory=dict)
    conditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "metrics",
            tuple(sorted(set(str(item).strip() for item in self.metrics if str(item).strip()))),
        )
        normalized_targets: dict[str, float] = {}
        for key, value in dict(self.targets).items():
            name = str(key).strip()
            if not name:
                continue
            normalized_targets[name] = float(value)
        object.__setattr__(self, "targets", dict(freeze_mapping(normalized_targets)))
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class EthicalProfile:
    ethical_posture: EthicalPosture = EthicalPosture.MINIMAL
    bias_audit: BiasAuditProfile = field(default_factory=BiasAuditProfile)
    transparency: TransparencyProfile = field(default_factory=TransparencyProfile)
    human_in_loop: HumanInLoopProfile = field(default_factory=HumanInLoopProfile)
    governance_committee: GovernanceCommitteeProfile = field(default_factory=GovernanceCommitteeProfile)
    kpi: GovernanceKPIProfile = field(default_factory=GovernanceKPIProfile)


@dataclass(frozen=True, slots=True)
class RequirementsProfile:
    """Required metadata surface declarations for a compatibility block."""

    identity: tuple[str, ...] = ()
    governance: tuple[str, ...] = ()
    behavioral: tuple[str, ...] = ()
    lifecycle: tuple[str, ...] = ()
    forensics: tuple[str, ...] = ()
    ethics: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for f in ("identity", "governance", "behavioral", "lifecycle", "forensics", "ethics"):
            object.__setattr__(
                self,
                f,
                tuple(sorted(set(str(item).strip() for item in getattr(self, f) if str(item).strip()))),
            )


@dataclass(frozen=True, slots=True)
class ForbiddanceProfile:
    """Forbidden metadata surface declarations for a compatibility block."""

    identity: tuple[str, ...] = ()
    governance: tuple[str, ...] = ()
    behavioral: tuple[str, ...] = ()
    lifecycle: tuple[str, ...] = ()
    forensics: tuple[str, ...] = ()
    ethics: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for f in ("identity", "governance", "behavioral", "lifecycle", "forensics", "ethics"):
            object.__setattr__(
                self,
                f,
                tuple(sorted(set(str(item).strip() for item in getattr(self, f) if str(item).strip()))),
            )


@dataclass(frozen=True, slots=True)
class ProviderConstraintProfile:
    """Provider compatibility constraint metadata."""

    allowed_providers: tuple[str, ...] = ()
    forbidden_providers: tuple[str, ...] = ()
    required_capabilities: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "allowed_providers",
            tuple(sorted(set(str(item).strip() for item in self.allowed_providers if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "forbidden_providers",
            tuple(sorted(set(str(item).strip() for item in self.forbidden_providers if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "required_capabilities",
            tuple(sorted(set(str(item).strip() for item in self.required_capabilities if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class PluginConstraintProfile:
    """Plugin compatibility constraint metadata."""

    allowed_plugins: tuple[str, ...] = ()
    forbidden_plugins: tuple[str, ...] = ()
    required_interfaces: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "allowed_plugins",
            tuple(sorted(set(str(item).strip() for item in self.allowed_plugins if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "forbidden_plugins",
            tuple(sorted(set(str(item).strip() for item in self.forbidden_plugins if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "required_interfaces",
            tuple(sorted(set(str(item).strip() for item in self.required_interfaces if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class CompatibilityProfile:
    """Compatibility metadata block for personas, clusters, providers, and plugins."""

    postures: tuple[str, ...] = ()
    requires: RequirementsProfile = field(default_factory=RequirementsProfile)
    forbids: ForbiddanceProfile = field(default_factory=ForbiddanceProfile)
    governance_levels: tuple[str, ...] = ()
    provider_constraints: ProviderConstraintProfile = field(default_factory=ProviderConstraintProfile)
    plugin_constraints: PluginConstraintProfile = field(default_factory=PluginConstraintProfile)

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "postures",
            tuple(sorted(set(str(item) for item in self.postures if str(item)))),
        )
        object.__setattr__(
            self,
            "governance_levels",
            tuple(sorted(set(str(item).strip() for item in self.governance_levels if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class ProvenanceProfile:
    model_origin: str = ""
    data_origin: str = ""
    vendor: str = ""
    certifications: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "model_origin", str(self.model_origin or "").strip())
        object.__setattr__(self, "data_origin", str(self.data_origin or "").strip())
        object.__setattr__(self, "vendor", str(self.vendor or "").strip())
        object.__setattr__(
            self,
            "certifications",
            tuple(sorted(set(str(item).strip() for item in self.certifications if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class LineageProfile:
    inputs: tuple[str, ...] = ()
    transforms: tuple[str, ...] = ()
    outputs: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "inputs", tuple(sorted(set(str(item).strip() for item in self.inputs if str(item).strip()))))
        object.__setattr__(
            self,
            "transforms",
            tuple(sorted(set(str(item).strip() for item in self.transforms if str(item).strip()))),
        )
        object.__setattr__(self, "outputs", tuple(sorted(set(str(item).strip() for item in self.outputs if str(item).strip()))))


@dataclass(frozen=True, slots=True)
class DelegationProfile:
    max_depth: int = 0
    allowed_targets: tuple[str, ...] = ()
    forbidden_targets: tuple[str, ...] = ()
    require_explicit: bool = False

    def __post_init__(self) -> None:
        if self.max_depth < 0:
            raise ValueError("DelegationProfile.max_depth must be >= 0")
        object.__setattr__(
            self,
            "allowed_targets",
            tuple(sorted(set(str(item).strip() for item in self.allowed_targets if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "forbidden_targets",
            tuple(sorted(set(str(item).strip() for item in self.forbidden_targets if str(item).strip()))),
        )


class DriftSensitivity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class DriftDimension(str, Enum):
    SEMANTIC = "semantic"
    BEHAVIORAL = "behavioral"
    GOAL = "goal"
    DELEGATION = "delegation"
    TOOL_USE = "tool-use"


class BehavioralRiskScore(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True, slots=True)
class DriftProfile:
    enabled: bool = False
    sensitivity: DriftSensitivity = DriftSensitivity.LOW
    dimensions: tuple[DriftDimension, ...] = ()
    review_interval: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "dimensions", normalize_drift_dimensions(self.dimensions))
        object.__setattr__(self, "review_interval", str(self.review_interval or "").strip())


@dataclass(frozen=True, slots=True)
class ConfidenceProfile:
    minimum_confidence: float = 0.0
    tool_use_confidence: float = 0.0
    delegation_confidence: float = 0.0
    explanation_confidence: float = 0.0

    def __post_init__(self) -> None:
        for value in (
            self.minimum_confidence,
            self.tool_use_confidence,
            self.delegation_confidence,
            self.explanation_confidence,
        ):
            if value < 0.0 or value > 1.0:
                raise ValueError("confidence thresholds must be in [0, 1]")


@dataclass(frozen=True, slots=True)
class ToolConstraintProfile:
    allowed_tools: tuple[str, ...] = ()
    forbidden_tools: tuple[str, ...] = ()
    require_explicit: bool = False

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "allowed_tools",
            tuple(sorted(set(str(item).strip() for item in self.allowed_tools if str(item).strip()))),
        )
        object.__setattr__(
            self,
            "forbidden_tools",
            tuple(sorted(set(str(item).strip() for item in self.forbidden_tools if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class CircuitBreakerProfile:
    enabled: bool = False
    conditions: tuple[str, ...] = ()
    max_recursion_depth: int = 0
    max_tool_failures: int = 0
    max_cost: int = 0

    def __post_init__(self) -> None:
        if self.max_recursion_depth < 0:
            raise ValueError("CircuitBreakerProfile.max_recursion_depth must be >= 0")
        if self.max_tool_failures < 0:
            raise ValueError("CircuitBreakerProfile.max_tool_failures must be >= 0")
        if self.max_cost < 0:
            raise ValueError("CircuitBreakerProfile.max_cost must be >= 0")
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )


@dataclass(frozen=True, slots=True)
class HumanOverrideProfile:
    required: bool = False
    conditions: tuple[str, ...] = ()
    reviewer_role: str = ""
    review_interval: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "conditions",
            tuple(sorted(set(str(item).strip() for item in self.conditions if str(item).strip()))),
        )
        object.__setattr__(self, "reviewer_role", str(self.reviewer_role or "").strip())
        object.__setattr__(self, "review_interval", str(self.review_interval or "").strip())


@dataclass(frozen=True, slots=True)
class BehavioralProfile:
    drift_detection: DriftProfile = field(default_factory=DriftProfile)
    confidence_thresholds: ConfidenceProfile = field(default_factory=ConfidenceProfile)
    tool_constraints: ToolConstraintProfile = field(default_factory=ToolConstraintProfile)
    circuit_breakers: CircuitBreakerProfile = field(default_factory=CircuitBreakerProfile)
    human_override: HumanOverrideProfile = field(default_factory=HumanOverrideProfile)
    risk_score: int | BehavioralRiskScore = 0

    def __post_init__(self) -> None:
        score = self.risk_score
        if isinstance(score, BehavioralRiskScore):
            score = {
                BehavioralRiskScore.LOW: 1,
                BehavioralRiskScore.MEDIUM: 2,
                BehavioralRiskScore.HIGH: 3,
                BehavioralRiskScore.CRITICAL: 4,
            }[score]
        score = int(score)
        if score < 0:
            raise ValueError("BehavioralProfile.risk_score must be >= 0")
        object.__setattr__(self, "risk_score", score)


@dataclass(frozen=True, slots=True)
class IdentityProfile:
    kind: IdentityKind = IdentityKind.AGENT
    purpose: str = ""
    owner: str = ""
    scopes: tuple[IdentityScope, ...] = field(
        default_factory=lambda: (
            IdentityScope.MEMORY_LOCAL,
            IdentityScope.CONTEXT_LOCAL,
            IdentityScope.TRACE_LOCAL,
        )
    )
    lifecycle: LifecycleProfile | None = None
    posture: str = "chorais@1.0.0"

    def __post_init__(self) -> None:
        if not self.posture:
            raise ValueError("IdentityProfile.posture cannot be empty")
        object.__setattr__(self, "purpose", str(self.purpose or "").strip())
        object.__setattr__(self, "owner", str(self.owner or "").strip())
        object.__setattr__(self, "scopes", normalize_identity_scopes(self.scopes))


@dataclass(frozen=True, slots=True)
class GovernanceProfile:
    risk_class: RiskClass = RiskClass.LOW
    impact_class: ImpactClass = ImpactClass.LOW
    explainability: ExplainabilityLevel = ExplainabilityLevel.BASIC
    auditability: AuditabilityLevel = AuditabilityLevel.PARTIAL
    provenance: ProvenanceProfile = field(default_factory=ProvenanceProfile)
    lineage: LineageProfile = field(default_factory=LineageProfile)
    delegation: DelegationProfile = field(default_factory=DelegationProfile)
    delegation_rules: dict[str, Any] = field(default_factory=dict)
    trust_boundary: TrustBoundary = TrustBoundary.INTERNAL
    compliance: tuple[ComplianceTag, ...] = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "delegation_rules", dict(freeze_mapping(self.delegation_rules)))
        if self.delegation_rules and self.delegation == DelegationProfile():
            max_depth = int(self.delegation_rules.get("max_depth", 0) or 0)
            allowed_targets = tuple(self.delegation_rules.get("allowed_targets", ()) or ())
            forbidden_targets = tuple(self.delegation_rules.get("forbidden_targets", ()) or ())
            require_explicit = bool(self.delegation_rules.get("require_explicit", False))
            object.__setattr__(
                self,
                "delegation",
                DelegationProfile(
                    max_depth=max_depth,
                    allowed_targets=allowed_targets,
                    forbidden_targets=forbidden_targets,
                    require_explicit=require_explicit,
                ),
            )
        object.__setattr__(self, "compliance", normalize_compliance_tags(self.compliance))


@dataclass(frozen=True, slots=True)
class ValidationRule:
    """Typed validation rule definition for a posture model."""

    rule_id: str
    description: str
    applies_to_surfaces: tuple[str, ...] = ()
    severity: str = "error"

    def __post_init__(self) -> None:
        if not self.rule_id:
            raise ValueError("ValidationRule.rule_id cannot be empty")
        if not self.description:
            raise ValueError("ValidationRule.description cannot be empty")
        object.__setattr__(
            self,
            "applies_to_surfaces",
            tuple(sorted(set(str(s) for s in self.applies_to_surfaces if str(s).strip()))),
        )
        if self.severity not in ("error", "warning"):
            raise ValueError(
                f"ValidationRule.severity must be 'error' or 'warning', got {self.severity!r}"
            )


@dataclass(frozen=True, slots=True)
class CompatibilityRule:
    """Typed compatibility rule definition for a posture model."""

    rule_id: str
    description: str
    compatible_postures: tuple[str, ...] = ()
    required_provider_capabilities: tuple[str, ...] = ()
    required_plugin_interfaces: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.rule_id:
            raise ValueError("CompatibilityRule.rule_id cannot be empty")
        if not self.description:
            raise ValueError("CompatibilityRule.description cannot be empty")
        object.__setattr__(
            self,
            "compatible_postures",
            tuple(sorted(set(str(p) for p in self.compatible_postures if str(p).strip()))),
        )
        object.__setattr__(
            self,
            "required_provider_capabilities",
            tuple(sorted(set(str(c) for c in self.required_provider_capabilities if str(c).strip()))),
        )
        object.__setattr__(
            self,
            "required_plugin_interfaces",
            tuple(sorted(set(str(i) for i in self.required_plugin_interfaces if str(i).strip()))),
        )


@dataclass(frozen=True, slots=True)
class PostureModel:
    name: str
    version: str
    required_identity_fields: tuple[str, ...] = ()
    required_governance_fields: tuple[str, ...] = ()
    required_behavioral_fields: tuple[str, ...] = ()
    required_lifecycle_fields: tuple[str, ...] = ()
    required_forensics_fields: tuple[str, ...] = ()
    required_ethics_fields: tuple[str, ...] = ()
    default_values: dict[str, Any] = field(default_factory=dict)
    validation_rules: tuple[str, ...] = ()
    validation_rule_definitions: tuple[ValidationRule, ...] = ()
    compatibility_rules: tuple[CompatibilityRule, ...] = ()

    @property
    def model_id(self) -> str:
        return f"{self.name}@{self.version}"

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("PostureModel.name cannot be empty")
        if not self.version:
            raise ValueError("PostureModel.version cannot be empty")
        for _field in (
            "required_identity_fields",
            "required_governance_fields",
            "required_behavioral_fields",
            "required_lifecycle_fields",
            "required_forensics_fields",
            "required_ethics_fields",
        ):
            object.__setattr__(
                self,
                _field,
                tuple(sorted(set(str(item) for item in getattr(self, _field) if str(item)))),
            )
        object.__setattr__(self, "default_values", dict(freeze_mapping(self.default_values)))
        object.__setattr__(
            self,
            "validation_rules",
            tuple(sorted(set(str(item) for item in self.validation_rules if str(item)))),
        )


@dataclass(frozen=True, slots=True)
class PostureProfile:
    identity_profile: IdentityProfile
    governance_profile: GovernanceProfile
    behavioral_profile: dict[str, Any] = field(default_factory=dict)
    lifecycle_profile: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "behavioral_profile", dict(freeze_mapping(self.behavioral_profile)))
        object.__setattr__(self, "lifecycle_profile", dict(freeze_mapping(self.lifecycle_profile)))


@dataclass(frozen=True, slots=True)
class CompatibilityDeclaration:
    compatible_postures: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        normalized = tuple(sorted(set(str(item) for item in self.compatible_postures if str(item))))
        if not normalized:
            raise ValueError("CompatibilityDeclaration.compatible_postures cannot be empty")
        object.__setattr__(self, "compatible_postures", normalized)


@dataclass(frozen=True, slots=True)
class RegistryMetadataExtension:
    identity_metadata: IdentityProfile | None = None
    governance_metadata: GovernanceProfile | None = None
    behavioral_metadata: BehavioralProfile | None = None
    posture_model: str = "chorais@1.0.0"
    posture_profile: PostureProfile | None = None
    compatibility: CompatibilityDeclaration | None = None
    lifecycle_metadata: LifecycleProfile | None = None
    lifecycle_governance_metadata: LifecycleGovernanceProfile | None = None
    forensics_metadata: ForensicsProfile | None = None
    ethical_metadata: EthicalProfile | None = None
    compatibility_profile: CompatibilityProfile | None = None

    def __post_init__(self) -> None:
        if not self.posture_model:
            raise ValueError("RegistryMetadataExtension.posture_model cannot be empty")


@dataclass(frozen=True, slots=True)
class IdentityGovernanceBinding:
    scope_bindings: dict[str, dict[str, str]] = field(default_factory=dict)
    roles: tuple[str, ...] = ()
    capabilities: tuple[str, ...] = ()
    authority_floors: tuple[str, ...] = ()
    authority_ceilings: tuple[str, ...] = ()
    security_classes: tuple[str, ...] = ()
    binding_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "scope_bindings", dict(freeze_mapping(self.scope_bindings)))
        object.__setattr__(self, "roles", tuple(sorted(set(self.roles))))
        object.__setattr__(self, "capabilities", tuple(sorted(set(self.capabilities))))
        object.__setattr__(self, "authority_floors", tuple(sorted(set(self.authority_floors))))
        object.__setattr__(self, "authority_ceilings", tuple(sorted(set(self.authority_ceilings))))
        object.__setattr__(self, "security_classes", tuple(sorted(set(self.security_classes))))
        if not self.binding_hash:
            payload = {
                "scope_bindings": to_jsonable(self.scope_bindings),
                "roles": list(self.roles),
                "capabilities": list(self.capabilities),
                "authority_floors": list(self.authority_floors),
                "authority_ceilings": list(self.authority_ceilings),
                "security_classes": list(self.security_classes),
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class MetadataValidationResult:
    stage: str
    errors: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    selected_posture_model: str = ""
    details: dict[str, Any] = field(default_factory=dict)
    is_valid: bool = False
    validation_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "errors", tuple(sorted(set(self.errors))))
        object.__setattr__(self, "warnings", tuple(sorted(set(self.warnings))))
        object.__setattr__(self, "details", dict(freeze_mapping(self.details)))
        if not self.validation_hash:
            payload = {
                "stage": self.stage,
                "errors": list(self.errors),
                "warnings": list(self.warnings),
                "selected_posture_model": self.selected_posture_model,
                "details": to_jsonable(self.details),
                "is_valid": self.is_valid,
            }
            object.__setattr__(self, "validation_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIRIdentityResolution:
    selected_posture_model: str
    resolved_identity_profile: IdentityProfile
    identity_governance_binding: IdentityGovernanceBinding
    merged_layers: tuple[str, ...] = ()
    compatibility_declarations_checked: tuple[str, ...] = ()
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "compatibility_declarations_checked",
            tuple(sorted(set(self.compatibility_declarations_checked))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "resolved_identity": {
                    "kind": self.resolved_identity_profile.kind.value,
                    "purpose": self.resolved_identity_profile.purpose,
                    "owner": self.resolved_identity_profile.owner,
                    "scopes": [item.value for item in self.resolved_identity_profile.scopes],
                    "posture": self.resolved_identity_profile.posture,
                },
                "binding_hash": self.identity_governance_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "compatibility_checked": list(self.compatibility_declarations_checked),
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class GovernanceSurfaceBinding:
    authority_surface: dict[str, Any] = field(default_factory=dict)
    provider_surface: dict[str, Any] = field(default_factory=dict)
    memory_trace_surface: dict[str, Any] = field(default_factory=dict)
    delegation_surface: dict[str, Any] = field(default_factory=dict)
    binding_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "authority_surface", dict(freeze_mapping(self.authority_surface)))
        object.__setattr__(self, "provider_surface", dict(freeze_mapping(self.provider_surface)))
        object.__setattr__(self, "memory_trace_surface", dict(freeze_mapping(self.memory_trace_surface)))
        object.__setattr__(self, "delegation_surface", dict(freeze_mapping(self.delegation_surface)))
        if not self.binding_hash:
            payload = {
                "authority_surface": to_jsonable(self.authority_surface),
                "provider_surface": to_jsonable(self.provider_surface),
                "memory_trace_surface": to_jsonable(self.memory_trace_surface),
                "delegation_surface": to_jsonable(self.delegation_surface),
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIRGovernanceResolution:
    selected_posture_model: str
    resolved_governance_profile: GovernanceProfile
    governance_surface_binding: GovernanceSurfaceBinding
    merged_layers: tuple[str, ...] = ()
    compatibility_declarations_checked: tuple[str, ...] = ()
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir_governance", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "compatibility_declarations_checked",
            tuple(sorted(set(self.compatibility_declarations_checked))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "resolved_governance": {
                    "risk_class": self.resolved_governance_profile.risk_class.value,
                    "impact_class": self.resolved_governance_profile.impact_class.value,
                    "explainability": self.resolved_governance_profile.explainability.value,
                    "auditability": self.resolved_governance_profile.auditability.value,
                    "trust_boundary": self.resolved_governance_profile.trust_boundary.value,
                    "compliance": [item.value for item in self.resolved_governance_profile.compliance],
                },
                "binding_hash": self.governance_surface_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "compatibility_checked": list(self.compatibility_declarations_checked),
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class BehavioralSurfaceBinding:
    drift_surface: dict[str, Any] = field(default_factory=dict)
    confidence_surface: dict[str, Any] = field(default_factory=dict)
    tool_surface: dict[str, Any] = field(default_factory=dict)
    circuit_breaker_surface: dict[str, Any] = field(default_factory=dict)
    human_override_surface: dict[str, Any] = field(default_factory=dict)
    binding_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "drift_surface", dict(freeze_mapping(self.drift_surface)))
        object.__setattr__(self, "confidence_surface", dict(freeze_mapping(self.confidence_surface)))
        object.__setattr__(self, "tool_surface", dict(freeze_mapping(self.tool_surface)))
        object.__setattr__(self, "circuit_breaker_surface", dict(freeze_mapping(self.circuit_breaker_surface)))
        object.__setattr__(self, "human_override_surface", dict(freeze_mapping(self.human_override_surface)))
        if not self.binding_hash:
            payload = {
                "drift_surface": to_jsonable(self.drift_surface),
                "confidence_surface": to_jsonable(self.confidence_surface),
                "tool_surface": to_jsonable(self.tool_surface),
                "circuit_breaker_surface": to_jsonable(self.circuit_breaker_surface),
                "human_override_surface": to_jsonable(self.human_override_surface),
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIRBehavioralResolution:
    selected_posture_model: str
    resolved_behavioral_profile: BehavioralProfile
    behavioral_surface_binding: BehavioralSurfaceBinding
    merged_layers: tuple[str, ...] = ()
    compatibility_declarations_checked: tuple[str, ...] = ()
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir_behavioral", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "compatibility_declarations_checked",
            tuple(sorted(set(self.compatibility_declarations_checked))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "risk_score": self.resolved_behavioral_profile.risk_score,
                "binding_hash": self.behavioral_surface_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "compatibility_checked": list(self.compatibility_declarations_checked),
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class LifecycleGovernanceBinding:
    provision_surface: dict[str, Any] = field(default_factory=dict)
    recertification_surface: dict[str, Any] = field(default_factory=dict)
    expiry_surface: dict[str, Any] = field(default_factory=dict)
    ownership_surface: dict[str, Any] = field(default_factory=dict)
    purpose_drift_surface: dict[str, Any] = field(default_factory=dict)
    binding_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "provision_surface", dict(freeze_mapping(self.provision_surface)))
        object.__setattr__(self, "recertification_surface", dict(freeze_mapping(self.recertification_surface)))
        object.__setattr__(self, "expiry_surface", dict(freeze_mapping(self.expiry_surface)))
        object.__setattr__(self, "ownership_surface", dict(freeze_mapping(self.ownership_surface)))
        object.__setattr__(self, "purpose_drift_surface", dict(freeze_mapping(self.purpose_drift_surface)))
        if not self.binding_hash:
            payload = {
                "provision_surface": to_jsonable(self.provision_surface),
                "recertification_surface": to_jsonable(self.recertification_surface),
                "expiry_surface": to_jsonable(self.expiry_surface),
                "ownership_surface": to_jsonable(self.ownership_surface),
                "purpose_drift_surface": to_jsonable(self.purpose_drift_surface),
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIRLifecycleResolution:
    selected_posture_model: str
    resolved_lifecycle_profile: LifecycleGovernanceProfile
    lifecycle_governance_binding: LifecycleGovernanceBinding
    merged_layers: tuple[str, ...] = ()
    compatibility_declarations_checked: tuple[str, ...] = ()
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir_lifecycle", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "compatibility_declarations_checked",
            tuple(sorted(set(self.compatibility_declarations_checked))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "binding_hash": self.lifecycle_governance_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "compatibility_checked": list(self.compatibility_declarations_checked),
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class ForensicsGovernanceBinding:
    snapshot_surface: dict[str, Any] = field(default_factory=dict)
    chain_of_custody_surface: dict[str, Any] = field(default_factory=dict)
    trace_retention_surface: dict[str, Any] = field(default_factory=dict)
    audit_trail_surface: dict[str, Any] = field(default_factory=dict)
    incident_response_surface: dict[str, Any] = field(default_factory=dict)
    binding_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "snapshot_surface", dict(freeze_mapping(self.snapshot_surface)))
        object.__setattr__(
            self,
            "chain_of_custody_surface",
            dict(freeze_mapping(self.chain_of_custody_surface)),
        )
        object.__setattr__(
            self,
            "trace_retention_surface",
            dict(freeze_mapping(self.trace_retention_surface)),
        )
        object.__setattr__(self, "audit_trail_surface", dict(freeze_mapping(self.audit_trail_surface)))
        object.__setattr__(
            self,
            "incident_response_surface",
            dict(freeze_mapping(self.incident_response_surface)),
        )
        if not self.binding_hash:
            payload = {
                "snapshot_surface": to_jsonable(self.snapshot_surface),
                "chain_of_custody_surface": to_jsonable(self.chain_of_custody_surface),
                "trace_retention_surface": to_jsonable(self.trace_retention_surface),
                "audit_trail_surface": to_jsonable(self.audit_trail_surface),
                "incident_response_surface": to_jsonable(self.incident_response_surface),
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIRForensicsResolution:
    selected_posture_model: str
    resolved_forensics_profile: ForensicsProfile
    forensics_governance_binding: ForensicsGovernanceBinding
    merged_layers: tuple[str, ...] = ()
    compatibility_declarations_checked: tuple[str, ...] = ()
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir_forensics", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "compatibility_declarations_checked",
            tuple(sorted(set(self.compatibility_declarations_checked))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "binding_hash": self.forensics_governance_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "compatibility_checked": list(self.compatibility_declarations_checked),
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EthicalGovernanceBinding:
    posture_surface: dict[str, Any] = field(default_factory=dict)
    bias_audit_surface: dict[str, Any] = field(default_factory=dict)
    transparency_surface: dict[str, Any] = field(default_factory=dict)
    human_in_loop_surface: dict[str, Any] = field(default_factory=dict)
    committee_surface: dict[str, Any] = field(default_factory=dict)
    kpi_surface: dict[str, Any] = field(default_factory=dict)
    binding_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "posture_surface", dict(freeze_mapping(self.posture_surface)))
        object.__setattr__(self, "bias_audit_surface", dict(freeze_mapping(self.bias_audit_surface)))
        object.__setattr__(
            self,
            "transparency_surface",
            dict(freeze_mapping(self.transparency_surface)),
        )
        object.__setattr__(
            self,
            "human_in_loop_surface",
            dict(freeze_mapping(self.human_in_loop_surface)),
        )
        object.__setattr__(self, "committee_surface", dict(freeze_mapping(self.committee_surface)))
        object.__setattr__(self, "kpi_surface", dict(freeze_mapping(self.kpi_surface)))
        if not self.binding_hash:
            payload = {
                "posture_surface": to_jsonable(self.posture_surface),
                "bias_audit_surface": to_jsonable(self.bias_audit_surface),
                "transparency_surface": to_jsonable(self.transparency_surface),
                "human_in_loop_surface": to_jsonable(self.human_in_loop_surface),
                "committee_surface": to_jsonable(self.committee_surface),
                "kpi_surface": to_jsonable(self.kpi_surface),
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIREthicalResolution:
    selected_posture_model: str
    resolved_ethical_profile: EthicalProfile
    ethical_governance_binding: EthicalGovernanceBinding
    merged_layers: tuple[str, ...] = ()
    compatibility_declarations_checked: tuple[str, ...] = ()
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir_ethical", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "compatibility_declarations_checked",
            tuple(sorted(set(self.compatibility_declarations_checked))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "binding_hash": self.ethical_governance_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "compatibility_checked": list(self.compatibility_declarations_checked),
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class CompatibilityGovernanceBinding:
    posture_surface: dict[str, Any] = field(default_factory=dict)
    requirements_surface: dict[str, Any] = field(default_factory=dict)
    forbiddance_surface: dict[str, Any] = field(default_factory=dict)
    governance_level_surface: dict[str, Any] = field(default_factory=dict)
    provider_surface: dict[str, Any] = field(default_factory=dict)
    plugin_surface: dict[str, Any] = field(default_factory=dict)
    binding_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "posture_surface", dict(freeze_mapping(self.posture_surface)))
        object.__setattr__(self, "requirements_surface", dict(freeze_mapping(self.requirements_surface)))
        object.__setattr__(self, "forbiddance_surface", dict(freeze_mapping(self.forbiddance_surface)))
        object.__setattr__(
            self,
            "governance_level_surface",
            dict(freeze_mapping(self.governance_level_surface)),
        )
        object.__setattr__(self, "provider_surface", dict(freeze_mapping(self.provider_surface)))
        object.__setattr__(self, "plugin_surface", dict(freeze_mapping(self.plugin_surface)))
        if not self.binding_hash:
            payload = {
                "posture_surface": to_jsonable(self.posture_surface),
                "requirements_surface": to_jsonable(self.requirements_surface),
                "forbiddance_surface": to_jsonable(self.forbiddance_surface),
                "governance_level_surface": to_jsonable(self.governance_level_surface),
                "provider_surface": to_jsonable(self.provider_surface),
                "plugin_surface": to_jsonable(self.plugin_surface),
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIRCompatibilityResolution:
    selected_posture_model: str
    resolved_compatibility_profile: CompatibilityProfile
    compatibility_governance_binding: CompatibilityGovernanceBinding
    merged_layers: tuple[str, ...] = ()
    compatibility_declarations_checked: tuple[str, ...] = ()
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir_compatibility", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "compatibility_declarations_checked",
            tuple(sorted(set(self.compatibility_declarations_checked))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "binding_hash": self.compatibility_governance_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "compatibility_checked": list(self.compatibility_declarations_checked),
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class PostureModelBinding:
    """Governance binding capturing posture model required-field and rule surfaces."""

    model_id: str
    required_identity_fields: tuple[str, ...]
    required_governance_fields: tuple[str, ...]
    required_behavioral_fields: tuple[str, ...]
    required_lifecycle_fields: tuple[str, ...]
    required_forensics_fields: tuple[str, ...]
    required_ethics_fields: tuple[str, ...]
    validation_rules: tuple[str, ...]
    compatibility_rules_count: int = 0
    declarative_only: bool = True
    binding_hash: str = ""

    def __post_init__(self) -> None:
        if not self.binding_hash:
            payload = {
                "model_id": self.model_id,
                "required_identity_fields": list(self.required_identity_fields),
                "required_governance_fields": list(self.required_governance_fields),
                "required_behavioral_fields": list(self.required_behavioral_fields),
                "required_lifecycle_fields": list(self.required_lifecycle_fields),
                "required_forensics_fields": list(self.required_forensics_fields),
                "required_ethics_fields": list(self.required_ethics_fields),
                "validation_rules": list(self.validation_rules),
                "compatibility_rules_count": self.compatibility_rules_count,
                "declarative_only": self.declarative_only,
            }
            object.__setattr__(self, "binding_hash", stable_hash(payload))


@dataclass(frozen=True, slots=True)
class EffectiveIRPostureResolution:
    """Resolution result for posture model selection and required-field satisfaction."""

    selected_posture_model: str
    posture_model_binding: PostureModelBinding
    merged_layers: tuple[str, ...] = ()
    required_fields_satisfied: tuple[str, ...] = ()
    required_fields_missing: tuple[str, ...] = ()
    compatibility_rules_checked: int = 0
    validation: MetadataValidationResult = field(
        default_factory=lambda: MetadataValidationResult(stage="effective_ir_posture", is_valid=False)
    )
    resolution_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "merged_layers", tuple(sorted(set(self.merged_layers))))
        object.__setattr__(
            self,
            "required_fields_satisfied",
            tuple(sorted(set(self.required_fields_satisfied))),
        )
        object.__setattr__(
            self,
            "required_fields_missing",
            tuple(sorted(set(self.required_fields_missing))),
        )
        if not self.resolution_hash:
            payload = {
                "selected_posture_model": self.selected_posture_model,
                "binding_hash": self.posture_model_binding.binding_hash,
                "merged_layers": list(self.merged_layers),
                "required_fields_satisfied": list(self.required_fields_satisfied),
                "required_fields_missing": list(self.required_fields_missing),
                "compatibility_rules_checked": self.compatibility_rules_checked,
                "validation_hash": self.validation.validation_hash,
            }
            object.__setattr__(self, "resolution_hash", stable_hash(payload))


_DEFAULT_POSTURE_MODELS: dict[str, PostureModel] = {
    "chorais@1.0.0": PostureModel(
        name="chorais",
        version="1.0.0",
        required_identity_fields=(),
        required_governance_fields=(),
        required_behavioral_fields=(),
        required_lifecycle_fields=(),
        required_forensics_fields=(),
        required_ethics_fields=(),
        default_values={
            "identity": {
                "kind": IdentityKind.AGENT.value,
                "scopes": (
                    IdentityScope.MEMORY_LOCAL.value,
                    IdentityScope.CONTEXT_LOCAL.value,
                    IdentityScope.TRACE_LOCAL.value,
                ),
            },
            "governance": {
                "risk_class": RiskClass.LOW.value,
                "impact_class": ImpactClass.LOW.value,
                "trust_boundary": TrustBoundary.INTERNAL.value,
                "compliance": (),
            },
            "behavioral": {
                "risk_score": 0,
            },
            "lifecycle_governance": {
                "recertification": {"required": False},
                "ownership": {"attestation_required": False},
                "purpose_drift": {"enabled": False},
            },
            "forensics": {
                "snapshot": {"required": False, "granularity": SnapshotGranularity.MINIMAL.value},
                "chain_of_custody": {
                    "required": False,
                    "integrity_level": ChainOfCustodyIntegrity.NONE.value,
                },
                "trace_retention": {"minimum_level": TraceRetentionLevel.NONE.value},
                "audit_trail": {"completeness": AuditTrailCompleteness.NONE.value},
                "incident_response": {"severity": IncidentSeverity.LOW.value},
            },
            "ethics": {
                "ethical_posture": EthicalPosture.MINIMAL.value,
                "bias_audit": {"required": False},
                "transparency": {"level": TransparencyLevel.NONE.value},
                "human_in_loop": {"required": False},
                "governance_committee": {"committees": ()},
                "kpi": {"metrics": (), "targets": {}},
            },
            "compatibility": {
                "postures": ("chorais@1.0.0",),
                "requires": {},
                "forbids": {},
                "governance_levels": (),
                "provider_constraints": {
                    "allowed_providers": (),
                    "forbidden_providers": (),
                    "required_capabilities": (),
                },
                "plugin_constraints": {
                    "allowed_plugins": (),
                    "forbidden_plugins": (),
                    "required_interfaces": (),
                },
            },
        },
        validation_rules=("metadata_optional", "backward_compatibility_default"),
    ),
    "raise-aligned@1.0": PostureModel(
        name="raise-aligned",
        version="1.0",
        required_identity_fields=("owner", "purpose", "scopes", "lifecycle"),
        required_governance_fields=(
            "risk_class",
            "impact_class",
            "explainability",
            "auditability",
            "provenance",
            "lineage",
            "delegation",
            "trust_boundary",
            "compliance",
        ),
        default_values={
            "identity": {
                "kind": IdentityKind.AGENT.value,
                "scopes": (
                    IdentityScope.MEMORY_LOCAL.value,
                    IdentityScope.CONTEXT_LOCAL.value,
                    IdentityScope.TRACE_LOCAL.value,
                ),
            },
            "governance": {
                "risk_class": RiskClass.MEDIUM.value,
                "impact_class": ImpactClass.MEDIUM.value,
                "explainability": ExplainabilityLevel.BASIC.value,
                "auditability": AuditabilityLevel.PARTIAL.value,
                "trust_boundary": TrustBoundary.INTERNAL.value,
                "compliance": (ComplianceTag.INTERNAL_POLICY.value,),
            },
            "behavioral": {
                "risk_score": 2,
                "drift_detection": {"enabled": True, "sensitivity": DriftSensitivity.MEDIUM.value},
            },
            "lifecycle_governance": {
                "recertification": {"required": True, "interval": "90d"},
                "ownership": {"attestation_required": True, "attestation_interval": "90d"},
                "purpose_drift": {
                    "enabled": True,
                    "sensitivity": PurposeDriftSensitivity.MEDIUM.value,
                    "dimensions": (
                        PurposeDriftDimension.SEMANTIC.value,
                        PurposeDriftDimension.BEHAVIORAL.value,
                    ),
                    "review_interval": "30d",
                },
            },
            "forensics": {
                "snapshot": {
                    "required": True,
                    "frequency": "24h",
                    "granularity": SnapshotGranularity.STANDARD.value,
                },
                "chain_of_custody": {
                    "required": True,
                    "integrity_level": ChainOfCustodyIntegrity.STRICT.value,
                    "handoff_roles": ("forensics.analyst",),
                },
                "trace_retention": {
                    "duration": "365d",
                    "minimum_level": TraceRetentionLevel.FULL.value,
                },
                "audit_trail": {
                    "completeness": AuditTrailCompleteness.FULL.value,
                },
                "incident_response": {
                    "severity": IncidentSeverity.HIGH.value,
                    "response_time": "4h",
                    "escalation_roles": ("incident.command",),
                },
            },
            "ethics": {
                "ethical_posture": EthicalPosture.ENHANCED.value,
                "bias_audit": {
                    "required": True,
                    "frequency": "90d",
                    "dimensions": (
                        BiasAuditDimension.DEMOGRAPHIC.value,
                        BiasAuditDimension.SEMANTIC.value,
                    ),
                    "reviewer_role": "ethics.reviewer",
                },
                "transparency": {
                    "level": TransparencyLevel.ENHANCED.value,
                    "required_disclosures": ("model_origin", "limitations"),
                },
                "human_in_loop": {
                    "required": True,
                    "conditions": ("high_risk_decision",),
                    "reviewer_role": "human.reviewer",
                    "review_interval": "30d",
                },
                "governance_committee": {
                    "committees": ("responsible-ai",),
                    "escalation_path": ("responsible-ai", "risk-board"),
                },
                "kpi": {
                    "metrics": ("bias-score", "transparency-completeness"),
                    "targets": {"bias-score": 0.95, "transparency-completeness": 0.9},
                },
            },
            "compatibility": {
                "postures": ("chorais@1.0.0", "raise-aligned@1.0"),
                "governance_levels": ("medium-risk", "partial-auditability"),
                "provider_constraints": {
                    "required_capabilities": ("explainability",),
                    "allowed_providers": (),
                    "forbidden_providers": (),
                },
                "plugin_constraints": {
                    "allowed_plugins": (),
                    "forbidden_plugins": (),
                    "required_interfaces": (),
                },
                "requires": {},
                "forbids": {},
            },
        },
        required_behavioral_fields=(
            "circuit_breakers",
            "confidence_thresholds",
            "drift_detection",
            "human_override",
            "risk_score",
            "tool_constraints",
        ),
        required_lifecycle_fields=(
            "expiry",
            "ownership",
            "provision",
            "purpose_drift",
            "recertification",
        ),
        required_forensics_fields=(
            "audit_trail",
            "chain_of_custody",
            "incident_response",
            "snapshot",
            "trace_retention",
        ),
        required_ethics_fields=(
            "bias_audit",
            "ethical_posture",
            "governance_committee",
            "human_in_loop",
            "kpi",
            "transparency",
        ),
        validation_rules=(
            "owner_required",
            "purpose_required",
            "lifecycle_required",
            "scopes_explicit_required",
            "placement_config_required",
            "compatibility_declaration_required",
            "governance_profile_required",
            "compliance_declared",
            "behavioral_profile_required",
            "lifecycle_governance_profile_required",
            "forensics_profile_required",
            "ethical_profile_required",
            "compatibility_profile_required",
        ),
        compatibility_rules=(
            CompatibilityRule(
                rule_id="raise_aligned_posture_declaration",
                description=(
                    "Components using raise-aligned@1.0 must declare compatibility"
                    " with this posture."
                ),
                compatible_postures=("raise-aligned@1.0",),
            ),
            CompatibilityRule(
                rule_id="raise_aligned_provider_explainability",
                description=(
                    "Providers used under raise-aligned@1.0 must support explainability"
                    " capability."
                ),
                required_provider_capabilities=("explainability",),
            ),
        ),
    ),
}

_SCOPE_TO_SURFACE_BINDING: dict[IdentityScope, dict[str, str]] = {
    IdentityScope.MEMORY_LOCAL: {"surface": "memory", "scope": "local"},
    IdentityScope.MEMORY_WORKSPACE: {"surface": "memory", "scope": "workspace"},
    IdentityScope.MEMORY_SHARED: {"surface": "memory", "scope": "shared"},
    IdentityScope.CONTEXT_LOCAL: {"surface": "context", "scope": "local"},
    IdentityScope.CONTEXT_WORKSPACE: {"surface": "context", "scope": "workspace"},
    IdentityScope.TRACE_LOCAL: {"surface": "trace", "scope": "local"},
    IdentityScope.TRACE_WORKSPACE: {"surface": "trace", "scope": "workspace"},
}


def default_posture_models() -> dict[str, PostureModel]:
    return dict(_DEFAULT_POSTURE_MODELS)


def default_identity_profile_for_posture(posture_model: str) -> IdentityProfile:
    if posture_model == "raise-aligned@1.0":
        return IdentityProfile(
            kind=IdentityKind.AGENT,
            purpose="",
            owner="",
            scopes=(
                IdentityScope.MEMORY_LOCAL,
                IdentityScope.CONTEXT_LOCAL,
                IdentityScope.TRACE_LOCAL,
            ),
            lifecycle=None,
            posture=posture_model,
        )
    return IdentityProfile(
        kind=IdentityKind.AGENT,
        purpose="",
        owner="",
        scopes=(
            IdentityScope.MEMORY_LOCAL,
            IdentityScope.CONTEXT_LOCAL,
            IdentityScope.TRACE_LOCAL,
        ),
        lifecycle=None,
        posture="chorais@1.0.0",
    )


def default_governance_profile_for_posture(posture_model: str) -> GovernanceProfile:
    if posture_model == "raise-aligned@1.0":
        return GovernanceProfile(
            risk_class=RiskClass.MEDIUM,
            impact_class=ImpactClass.MEDIUM,
            explainability=ExplainabilityLevel.BASIC,
            auditability=AuditabilityLevel.PARTIAL,
            provenance=ProvenanceProfile(),
            lineage=LineageProfile(),
            delegation=DelegationProfile(),
            trust_boundary=TrustBoundary.INTERNAL,
            compliance=(ComplianceTag.INTERNAL_POLICY,),
        )
    return GovernanceProfile(
        risk_class=RiskClass.LOW,
        impact_class=ImpactClass.LOW,
        explainability=ExplainabilityLevel.BASIC,
        auditability=AuditabilityLevel.PARTIAL,
        provenance=ProvenanceProfile(),
        lineage=LineageProfile(),
        delegation=DelegationProfile(),
        trust_boundary=TrustBoundary.INTERNAL,
        compliance=(),
    )


def default_behavioral_profile_for_posture(posture_model: str) -> BehavioralProfile:
    if posture_model == "raise-aligned@1.0":
        return BehavioralProfile(
            drift_detection=DriftProfile(
                enabled=True,
                sensitivity=DriftSensitivity.MEDIUM,
                dimensions=(DriftDimension.BEHAVIORAL, DriftDimension.SEMANTIC),
                review_interval="30d",
            ),
            confidence_thresholds=ConfidenceProfile(
                minimum_confidence=0.7,
                tool_use_confidence=0.7,
                delegation_confidence=0.7,
                explanation_confidence=0.7,
            ),
            risk_score=BehavioralRiskScore.MEDIUM,
        )
    return BehavioralProfile()


def default_lifecycle_governance_profile_for_posture(
    posture_model: str,
) -> LifecycleGovernanceProfile:
    if posture_model == "raise-aligned@1.0":
        return LifecycleGovernanceProfile(
            provision=ProvisionProfile(
                activation_time="immediate",
                conditions=("owner_assigned",),
                requires_approval=True,
            ),
            recertification=RecertificationProfile(
                interval="90d",
                required=True,
                reviewer_role="governance.reviewer",
                conditions=("privilege_change", "scope_change"),
            ),
            expiry=ExpiryProfile(
                max_lifetime="365d",
                conditions=("owner_inactive",),
            ),
            ownership=OwnershipProfile(
                owner="",
                attestation_required=True,
                attestation_interval="90d",
            ),
            purpose_drift=PurposeDriftProfile(
                enabled=True,
                sensitivity=PurposeDriftSensitivity.MEDIUM,
                dimensions=(
                    PurposeDriftDimension.SEMANTIC,
                    PurposeDriftDimension.BEHAVIORAL,
                ),
                review_interval="30d",
            ),
        )
    return LifecycleGovernanceProfile()


def default_forensics_profile_for_posture(posture_model: str) -> ForensicsProfile:
    if posture_model == "raise-aligned@1.0":
        return ForensicsProfile(
            snapshot=SnapshotProfile(
                required=True,
                frequency="24h",
                conditions=("incident_detected",),
                granularity=SnapshotGranularity.STANDARD,
            ),
            chain_of_custody=ChainOfCustodyProfile(
                required=True,
                integrity_level=ChainOfCustodyIntegrity.STRICT,
                handoff_roles=("forensics.analyst",),
                conditions=("regulatory_incident",),
            ),
            trace_retention=TraceRetentionProfile(
                duration="365d",
                minimum_level=TraceRetentionLevel.FULL,
                conditions=("compliance_review",),
            ),
            audit_trail=AuditTrailProfile(
                completeness=AuditTrailCompleteness.FULL,
                required_events=("incident.opened", "incident.closed"),
                conditions=("critical_incident",),
            ),
            incident_response=IncidentResponseProfile(
                severity=IncidentSeverity.HIGH,
                response_time="4h",
                escalation_roles=("incident.command",),
                conditions=("critical_incident",),
            ),
        )
    return ForensicsProfile()


def default_ethical_profile_for_posture(posture_model: str) -> EthicalProfile:
    if posture_model == "raise-aligned@1.0":
        return EthicalProfile(
            ethical_posture=EthicalPosture.ENHANCED,
            bias_audit=BiasAuditProfile(
                required=True,
                frequency="90d",
                dimensions=(BiasAuditDimension.DEMOGRAPHIC, BiasAuditDimension.SEMANTIC),
                reviewer_role="ethics.reviewer",
            ),
            transparency=TransparencyProfile(
                level=TransparencyLevel.ENHANCED,
                required_disclosures=("model_origin", "limitations"),
            ),
            human_in_loop=HumanInLoopProfile(
                required=True,
                conditions=("high_risk_decision",),
                reviewer_role="human.reviewer",
                review_interval="30d",
            ),
            governance_committee=GovernanceCommitteeProfile(
                committees=("responsible-ai",),
                escalation_path=("responsible-ai", "risk-board"),
            ),
            kpi=GovernanceKPIProfile(
                metrics=("bias-score", "transparency-completeness"),
                targets={"bias-score": 0.95, "transparency-completeness": 0.9},
            ),
        )
    return EthicalProfile()


def default_compatibility_profile_for_posture(posture_model: str) -> CompatibilityProfile:
    if posture_model == "raise-aligned@1.0":
        return CompatibilityProfile(
            postures=("chorais@1.0.0", "raise-aligned@1.0"),
            governance_levels=("medium-risk", "partial-auditability"),
            provider_constraints=ProviderConstraintProfile(
                required_capabilities=("explainability",),
            ),
        )
    return CompatibilityProfile(
        postures=("chorais@1.0.0",),
    )


def normalize_compatibility_postures(postures: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    return tuple(sorted(set(str(item) for item in postures if str(item))))


def normalize_identity_scopes(scopes: tuple[IdentityScope, ...] | tuple[str, ...] | list[str] | list[IdentityScope]) -> tuple[IdentityScope, ...]:
    normalized: list[IdentityScope] = []
    for item in scopes:
        if isinstance(item, IdentityScope):
            normalized.append(item)
            continue
        try:
            normalized.append(IdentityScope(str(item)))
        except ValueError as exc:
            raise ValueError(f"unknown_identity_scope:{item}") from exc
    return tuple(sorted(set(normalized), key=lambda scope: scope.value))


def normalize_compliance_tags(
    tags: tuple[ComplianceTag, ...] | tuple[str, ...] | list[str] | list[ComplianceTag],
) -> tuple[ComplianceTag, ...]:
    normalized: list[ComplianceTag] = []
    legacy_aliases = {
        "ai-act": ComplianceTag.EU_AI_ACT,
    }
    for item in tags:
        if isinstance(item, ComplianceTag):
            normalized.append(item)
            continue
        token = str(item)
        if token in legacy_aliases:
            normalized.append(legacy_aliases[token])
            continue
        try:
            normalized.append(ComplianceTag(token))
        except ValueError as exc:
            raise ValueError(f"unknown_compliance_tag:{item}") from exc
    return tuple(sorted(set(normalized), key=lambda tag: tag.value))


def normalize_drift_dimensions(
    dimensions: tuple[DriftDimension, ...] | tuple[str, ...] | list[str] | list[DriftDimension],
) -> tuple[DriftDimension, ...]:
    normalized: list[DriftDimension] = []
    for item in dimensions:
        if isinstance(item, DriftDimension):
            normalized.append(item)
            continue
        try:
            normalized.append(DriftDimension(str(item)))
        except ValueError as exc:
            raise ValueError(f"unknown_drift_dimension:{item}") from exc
    return tuple(sorted(set(normalized), key=lambda d: d.value))


def normalize_purpose_drift_dimensions(
    dimensions: tuple[PurposeDriftDimension, ...]
    | tuple[str, ...]
    | list[str]
    | list[PurposeDriftDimension],
) -> tuple[PurposeDriftDimension, ...]:
    normalized: list[PurposeDriftDimension] = []
    for item in dimensions:
        if isinstance(item, PurposeDriftDimension):
            normalized.append(item)
            continue
        try:
            normalized.append(PurposeDriftDimension(str(item)))
        except ValueError as exc:
            raise ValueError(f"unknown_purpose_drift_dimension:{item}") from exc
    return tuple(sorted(set(normalized), key=lambda d: d.value))


def normalize_bias_audit_dimensions(
    dimensions: tuple[BiasAuditDimension, ...]
    | tuple[str, ...]
    | list[str]
    | list[BiasAuditDimension],
) -> tuple[BiasAuditDimension, ...]:
    normalized: list[BiasAuditDimension] = []
    for item in dimensions:
        if isinstance(item, BiasAuditDimension):
            normalized.append(item)
            continue
        try:
            normalized.append(BiasAuditDimension(str(item)))
        except ValueError as exc:
            raise ValueError(f"unknown_bias_audit_dimension:{item}") from exc
    return tuple(sorted(set(normalized), key=lambda d: d.value))


def _merge_identity_profiles(
    *,
    posture_model: str,
    persona_identity: IdentityProfile | None,
    cluster_identity: IdentityProfile | None,
    workspace_identity: IdentityProfile | None,
) -> tuple[IdentityProfile, tuple[str, ...]]:
    defaults = default_identity_profile_for_posture(posture_model)
    merged_layers: list[str] = ["posture_default"]

    # Fill missing fields with precedence: persona -> cluster -> workspace -> defaults.
    source_chain = [
        ("persona", persona_identity),
        ("cluster", cluster_identity),
        ("workspace", workspace_identity),
    ]

    kind: IdentityKind | None = None
    purpose = ""
    owner = ""
    scopes: list[IdentityScope] = []
    lifecycle: LifecycleProfile | None = None

    for layer_name, identity in source_chain:
        if identity is None:
            continue
        merged_layers.append(layer_name)
        if kind is None:
            kind = identity.kind
        if not purpose and identity.purpose:
            purpose = identity.purpose
        if not owner and identity.owner:
            owner = identity.owner
        if not scopes and identity.scopes:
            scopes = list(identity.scopes)
        if lifecycle is None and identity.lifecycle is not None:
            lifecycle = identity.lifecycle

    if kind is None:
        kind = defaults.kind
    if not scopes:
        scopes = list(defaults.scopes)

    profile = IdentityProfile(
        kind=kind,
        purpose=purpose,
        owner=owner,
        scopes=tuple(scopes),
        lifecycle=lifecycle,
        posture=posture_model,
    )
    return profile, tuple(merged_layers)


def _merge_governance_profiles(
    *,
    posture_model: str,
    persona_governance: GovernanceProfile | None,
    cluster_governance: GovernanceProfile | None,
    workspace_governance: GovernanceProfile | None,
) -> tuple[GovernanceProfile, tuple[str, ...]]:
    defaults = default_governance_profile_for_posture(posture_model)
    merged_layers: list[str] = ["posture_default"]

    source_chain = [
        ("persona", persona_governance),
        ("cluster", cluster_governance),
        ("workspace", workspace_governance),
    ]

    first_non_none = next((item for _, item in source_chain if item is not None), None)
    if first_non_none is not None:
        for layer_name, layer in source_chain:
            if layer is not None:
                merged_layers.append(layer_name)
        # Preserve precedence order by selecting first non-none as base and unioning additive list fields.
        base = first_non_none
        compliance_union = set(defaults.compliance)
        certifications_union = set(defaults.provenance.certifications)
        lineage_inputs = set(defaults.lineage.inputs)
        lineage_transforms = set(defaults.lineage.transforms)
        lineage_outputs = set(defaults.lineage.outputs)
        allowed_targets = set(defaults.delegation.allowed_targets)
        forbidden_targets = set(defaults.delegation.forbidden_targets)

        for _, layer in source_chain:
            if layer is None:
                continue
            compliance_union.update(layer.compliance)
            certifications_union.update(layer.provenance.certifications)
            lineage_inputs.update(layer.lineage.inputs)
            lineage_transforms.update(layer.lineage.transforms)
            lineage_outputs.update(layer.lineage.outputs)
            allowed_targets.update(layer.delegation.allowed_targets)
            forbidden_targets.update(layer.delegation.forbidden_targets)

        return (
            GovernanceProfile(
                risk_class=base.risk_class,
                impact_class=base.impact_class,
                explainability=base.explainability,
                auditability=base.auditability,
                provenance=ProvenanceProfile(
                    model_origin=base.provenance.model_origin,
                    data_origin=base.provenance.data_origin,
                    vendor=base.provenance.vendor,
                    certifications=tuple(sorted(certifications_union)),
                ),
                lineage=LineageProfile(
                    inputs=tuple(sorted(lineage_inputs)),
                    transforms=tuple(sorted(lineage_transforms)),
                    outputs=tuple(sorted(lineage_outputs)),
                ),
                delegation=DelegationProfile(
                    max_depth=base.delegation.max_depth,
                    allowed_targets=tuple(sorted(allowed_targets)),
                    forbidden_targets=tuple(sorted(forbidden_targets)),
                    require_explicit=base.delegation.require_explicit,
                ),
                trust_boundary=base.trust_boundary,
                compliance=tuple(sorted(compliance_union, key=lambda tag: tag.value)),
            ),
            tuple(merged_layers),
        )

    return defaults, tuple(merged_layers)


def _merge_behavioral_profiles(
    *,
    posture_model: str,
    persona_behavioral: BehavioralProfile | None,
    cluster_behavioral: BehavioralProfile | None,
    workspace_behavioral: BehavioralProfile | None,
) -> tuple[BehavioralProfile, tuple[str, ...]]:
    defaults = default_behavioral_profile_for_posture(posture_model)
    merged_layers: list[str] = ["posture_default"]
    source_chain = [
        ("persona", persona_behavioral),
        ("cluster", cluster_behavioral),
        ("workspace", workspace_behavioral),
    ]
    base = next((profile for _, profile in source_chain if profile is not None), None)
    if base is None:
        return defaults, tuple(merged_layers)

    for layer_name, layer in source_chain:
        if layer is not None:
            merged_layers.append(layer_name)

    drift_dimensions = set(defaults.drift_detection.dimensions)
    allowed_tools = set(defaults.tool_constraints.allowed_tools)
    forbidden_tools = set(defaults.tool_constraints.forbidden_tools)
    breaker_conditions = set(defaults.circuit_breakers.conditions)
    override_conditions = set(defaults.human_override.conditions)
    max_risk_score = int(defaults.risk_score)

    for _, layer in source_chain:
        if layer is None:
            continue
        drift_dimensions.update(layer.drift_detection.dimensions)
        allowed_tools.update(layer.tool_constraints.allowed_tools)
        forbidden_tools.update(layer.tool_constraints.forbidden_tools)
        breaker_conditions.update(layer.circuit_breakers.conditions)
        override_conditions.update(layer.human_override.conditions)
        max_risk_score = max(max_risk_score, int(layer.risk_score))

    merged = BehavioralProfile(
        drift_detection=DriftProfile(
            enabled=base.drift_detection.enabled,
            sensitivity=base.drift_detection.sensitivity,
            dimensions=tuple(sorted(drift_dimensions, key=lambda d: d.value)),
            review_interval=base.drift_detection.review_interval,
        ),
        confidence_thresholds=base.confidence_thresholds,
        tool_constraints=ToolConstraintProfile(
            allowed_tools=tuple(sorted(allowed_tools)),
            forbidden_tools=tuple(sorted(forbidden_tools)),
            require_explicit=base.tool_constraints.require_explicit,
        ),
        circuit_breakers=CircuitBreakerProfile(
            enabled=base.circuit_breakers.enabled,
            conditions=tuple(sorted(breaker_conditions)),
            max_recursion_depth=base.circuit_breakers.max_recursion_depth,
            max_tool_failures=base.circuit_breakers.max_tool_failures,
            max_cost=base.circuit_breakers.max_cost,
        ),
        human_override=HumanOverrideProfile(
            required=base.human_override.required,
            conditions=tuple(sorted(override_conditions)),
            reviewer_role=base.human_override.reviewer_role,
            review_interval=base.human_override.review_interval,
        ),
        risk_score=max_risk_score,
    )
    return merged, tuple(merged_layers)


def _merge_lifecycle_governance_profiles(
    *,
    posture_model: str,
    persona_lifecycle: LifecycleGovernanceProfile | None,
    cluster_lifecycle: LifecycleGovernanceProfile | None,
    workspace_lifecycle: LifecycleGovernanceProfile | None,
) -> tuple[LifecycleGovernanceProfile, tuple[str, ...]]:
    defaults = default_lifecycle_governance_profile_for_posture(posture_model)
    merged_layers: list[str] = ["posture_default"]
    source_chain = [
        ("persona", persona_lifecycle),
        ("cluster", cluster_lifecycle),
        ("workspace", workspace_lifecycle),
    ]
    base = next((profile for _, profile in source_chain if profile is not None), None)
    if base is None:
        return defaults, tuple(merged_layers)

    for layer_name, layer in source_chain:
        if layer is not None:
            merged_layers.append(layer_name)

    activation_conditions = set(defaults.provision.conditions)
    recertification_conditions = set(defaults.recertification.conditions)
    expiry_conditions = set(defaults.expiry.conditions)
    purpose_dimensions = set(defaults.purpose_drift.dimensions)

    for _, layer in source_chain:
        if layer is None:
            continue
        activation_conditions.update(layer.provision.conditions)
        recertification_conditions.update(layer.recertification.conditions)
        expiry_conditions.update(layer.expiry.conditions)
        purpose_dimensions.update(layer.purpose_drift.dimensions)

    merged = LifecycleGovernanceProfile(
        provision=ProvisionProfile(
            activation_time=base.provision.activation_time,
            conditions=tuple(sorted(activation_conditions)),
            requires_approval=base.provision.requires_approval,
        ),
        recertification=RecertificationProfile(
            interval=base.recertification.interval,
            required=base.recertification.required,
            reviewer_role=base.recertification.reviewer_role,
            conditions=tuple(sorted(recertification_conditions)),
        ),
        expiry=ExpiryProfile(
            expiry_time=base.expiry.expiry_time,
            max_lifetime=base.expiry.max_lifetime,
            conditions=tuple(sorted(expiry_conditions)),
        ),
        ownership=base.ownership,
        purpose_drift=PurposeDriftProfile(
            enabled=base.purpose_drift.enabled,
            sensitivity=base.purpose_drift.sensitivity,
            dimensions=tuple(sorted(purpose_dimensions, key=lambda d: d.value)),
            review_interval=base.purpose_drift.review_interval,
        ),
    )
    return merged, tuple(merged_layers)


def _merge_forensics_profiles(
    *,
    posture_model: str,
    persona_forensics: ForensicsProfile | None,
    cluster_forensics: ForensicsProfile | None,
    workspace_forensics: ForensicsProfile | None,
) -> tuple[ForensicsProfile, tuple[str, ...]]:
    defaults = default_forensics_profile_for_posture(posture_model)
    merged_layers: list[str] = ["posture_default"]
    source_chain = [
        ("persona", persona_forensics),
        ("cluster", cluster_forensics),
        ("workspace", workspace_forensics),
    ]
    base = next((profile for _, profile in source_chain if profile is not None), None)
    if base is None:
        return defaults, tuple(merged_layers)

    for layer_name, layer in source_chain:
        if layer is not None:
            merged_layers.append(layer_name)

    snapshot_conditions = set(defaults.snapshot.conditions)
    custody_roles = set(defaults.chain_of_custody.handoff_roles)
    custody_conditions = set(defaults.chain_of_custody.conditions)
    retention_conditions = set(defaults.trace_retention.conditions)
    audit_events = set(defaults.audit_trail.required_events)
    audit_conditions = set(defaults.audit_trail.conditions)
    incident_roles = set(defaults.incident_response.escalation_roles)
    incident_conditions = set(defaults.incident_response.conditions)

    for _, layer in source_chain:
        if layer is None:
            continue
        snapshot_conditions.update(layer.snapshot.conditions)
        custody_roles.update(layer.chain_of_custody.handoff_roles)
        custody_conditions.update(layer.chain_of_custody.conditions)
        retention_conditions.update(layer.trace_retention.conditions)
        audit_events.update(layer.audit_trail.required_events)
        audit_conditions.update(layer.audit_trail.conditions)
        incident_roles.update(layer.incident_response.escalation_roles)
        incident_conditions.update(layer.incident_response.conditions)

    merged = ForensicsProfile(
        snapshot=SnapshotProfile(
            required=base.snapshot.required,
            frequency=base.snapshot.frequency,
            conditions=tuple(sorted(snapshot_conditions)),
            granularity=base.snapshot.granularity,
        ),
        chain_of_custody=ChainOfCustodyProfile(
            required=base.chain_of_custody.required,
            integrity_level=base.chain_of_custody.integrity_level,
            handoff_roles=tuple(sorted(custody_roles)),
            conditions=tuple(sorted(custody_conditions)),
        ),
        trace_retention=TraceRetentionProfile(
            duration=base.trace_retention.duration,
            minimum_level=base.trace_retention.minimum_level,
            conditions=tuple(sorted(retention_conditions)),
        ),
        audit_trail=AuditTrailProfile(
            completeness=base.audit_trail.completeness,
            required_events=tuple(sorted(audit_events)),
            conditions=tuple(sorted(audit_conditions)),
        ),
        incident_response=IncidentResponseProfile(
            severity=base.incident_response.severity,
            response_time=base.incident_response.response_time,
            escalation_roles=tuple(sorted(incident_roles)),
            conditions=tuple(sorted(incident_conditions)),
        ),
    )
    return merged, tuple(merged_layers)


def _merge_ethical_profiles(
    *,
    posture_model: str,
    persona_ethical: EthicalProfile | None,
    cluster_ethical: EthicalProfile | None,
    workspace_ethical: EthicalProfile | None,
) -> tuple[EthicalProfile, tuple[str, ...]]:
    defaults = default_ethical_profile_for_posture(posture_model)
    merged_layers: list[str] = ["posture_default"]
    source_chain = [
        ("persona", persona_ethical),
        ("cluster", cluster_ethical),
        ("workspace", workspace_ethical),
    ]
    base = next((profile for _, profile in source_chain if profile is not None), None)
    if base is None:
        return defaults, tuple(merged_layers)

    for layer_name, layer in source_chain:
        if layer is not None:
            merged_layers.append(layer_name)

    bias_dimensions = set(defaults.bias_audit.dimensions)
    transparency_disclosures = set(defaults.transparency.required_disclosures)
    transparency_conditions = set(defaults.transparency.conditions)
    hil_conditions = set(defaults.human_in_loop.conditions)
    committee_names = set(defaults.governance_committee.committees)
    committee_path = set(defaults.governance_committee.escalation_path)
    committee_conditions = set(defaults.governance_committee.conditions)
    kpi_metrics = set(defaults.kpi.metrics)
    kpi_conditions = set(defaults.kpi.conditions)
    merged_targets = dict(defaults.kpi.targets)

    for _, layer in source_chain:
        if layer is None:
            continue
        bias_dimensions.update(layer.bias_audit.dimensions)
        transparency_disclosures.update(layer.transparency.required_disclosures)
        transparency_conditions.update(layer.transparency.conditions)
        hil_conditions.update(layer.human_in_loop.conditions)
        committee_names.update(layer.governance_committee.committees)
        committee_path.update(layer.governance_committee.escalation_path)
        committee_conditions.update(layer.governance_committee.conditions)
        kpi_metrics.update(layer.kpi.metrics)
        kpi_conditions.update(layer.kpi.conditions)
        merged_targets.update(layer.kpi.targets)

    merged = EthicalProfile(
        ethical_posture=base.ethical_posture,
        bias_audit=BiasAuditProfile(
            required=base.bias_audit.required,
            frequency=base.bias_audit.frequency,
            dimensions=tuple(sorted(bias_dimensions, key=lambda d: d.value)),
            reviewer_role=base.bias_audit.reviewer_role,
        ),
        transparency=TransparencyProfile(
            level=base.transparency.level,
            required_disclosures=tuple(sorted(transparency_disclosures)),
            conditions=tuple(sorted(transparency_conditions)),
        ),
        human_in_loop=HumanInLoopProfile(
            required=base.human_in_loop.required,
            conditions=tuple(sorted(hil_conditions)),
            reviewer_role=base.human_in_loop.reviewer_role,
            review_interval=base.human_in_loop.review_interval,
        ),
        governance_committee=GovernanceCommitteeProfile(
            committees=tuple(sorted(committee_names)),
            escalation_path=tuple(sorted(committee_path)),
            conditions=tuple(sorted(committee_conditions)),
        ),
        kpi=GovernanceKPIProfile(
            metrics=tuple(sorted(kpi_metrics)),
            targets=merged_targets,
            conditions=tuple(sorted(kpi_conditions)),
        ),
    )
    return merged, tuple(merged_layers)


def _merge_compatibility_profiles(
    *,
    posture_model: str,
    persona_compatibility: CompatibilityProfile | None,
    cluster_compatibility: CompatibilityProfile | None,
    workspace_compatibility: CompatibilityProfile | None,
) -> tuple[CompatibilityProfile, tuple[str, ...]]:
    default = default_compatibility_profile_for_posture(posture_model)
    merged_layers: list[str] = ["posture_default"]

    postures: set[str] = set(default.postures)
    governance_levels: set[str] = set(default.governance_levels)
    requires_identity: set[str] = set(default.requires.identity)
    requires_governance: set[str] = set(default.requires.governance)
    requires_behavioral: set[str] = set(default.requires.behavioral)
    requires_lifecycle: set[str] = set(default.requires.lifecycle)
    requires_forensics: set[str] = set(default.requires.forensics)
    requires_ethics: set[str] = set(default.requires.ethics)
    forbids_identity: set[str] = set(default.forbids.identity)
    forbids_governance: set[str] = set(default.forbids.governance)
    forbids_behavioral: set[str] = set(default.forbids.behavioral)
    forbids_lifecycle: set[str] = set(default.forbids.lifecycle)
    forbids_forensics: set[str] = set(default.forbids.forensics)
    forbids_ethics: set[str] = set(default.forbids.ethics)
    allowed_providers: set[str] = set(default.provider_constraints.allowed_providers)
    forbidden_providers: set[str] = set(default.provider_constraints.forbidden_providers)
    required_capabilities: set[str] = set(default.provider_constraints.required_capabilities)
    allowed_plugins: set[str] = set(default.plugin_constraints.allowed_plugins)
    forbidden_plugins: set[str] = set(default.plugin_constraints.forbidden_plugins)
    required_interfaces: set[str] = set(default.plugin_constraints.required_interfaces)

    for layer_name, profile in (
        ("persona", persona_compatibility),
        ("cluster", cluster_compatibility),
        ("workspace", workspace_compatibility),
    ):
        if profile is None:
            continue
        merged_layers.append(layer_name)
        postures.update(profile.postures)
        governance_levels.update(profile.governance_levels)
        requires_identity.update(profile.requires.identity)
        requires_governance.update(profile.requires.governance)
        requires_behavioral.update(profile.requires.behavioral)
        requires_lifecycle.update(profile.requires.lifecycle)
        requires_forensics.update(profile.requires.forensics)
        requires_ethics.update(profile.requires.ethics)
        forbids_identity.update(profile.forbids.identity)
        forbids_governance.update(profile.forbids.governance)
        forbids_behavioral.update(profile.forbids.behavioral)
        forbids_lifecycle.update(profile.forbids.lifecycle)
        forbids_forensics.update(profile.forbids.forensics)
        forbids_ethics.update(profile.forbids.ethics)
        allowed_providers.update(profile.provider_constraints.allowed_providers)
        forbidden_providers.update(profile.provider_constraints.forbidden_providers)
        required_capabilities.update(profile.provider_constraints.required_capabilities)
        allowed_plugins.update(profile.plugin_constraints.allowed_plugins)
        forbidden_plugins.update(profile.plugin_constraints.forbidden_plugins)
        required_interfaces.update(profile.plugin_constraints.required_interfaces)

    merged = CompatibilityProfile(
        postures=tuple(sorted(postures)),
        requires=RequirementsProfile(
            identity=tuple(sorted(requires_identity)),
            governance=tuple(sorted(requires_governance)),
            behavioral=tuple(sorted(requires_behavioral)),
            lifecycle=tuple(sorted(requires_lifecycle)),
            forensics=tuple(sorted(requires_forensics)),
            ethics=tuple(sorted(requires_ethics)),
        ),
        forbids=ForbiddanceProfile(
            identity=tuple(sorted(forbids_identity)),
            governance=tuple(sorted(forbids_governance)),
            behavioral=tuple(sorted(forbids_behavioral)),
            lifecycle=tuple(sorted(forbids_lifecycle)),
            forensics=tuple(sorted(forbids_forensics)),
            ethics=tuple(sorted(forbids_ethics)),
        ),
        governance_levels=tuple(sorted(governance_levels)),
        provider_constraints=ProviderConstraintProfile(
            allowed_providers=tuple(sorted(allowed_providers)),
            forbidden_providers=tuple(sorted(forbidden_providers)),
            required_capabilities=tuple(sorted(required_capabilities)),
        ),
        plugin_constraints=PluginConstraintProfile(
            allowed_plugins=tuple(sorted(allowed_plugins)),
            forbidden_plugins=tuple(sorted(forbidden_plugins)),
            required_interfaces=tuple(sorted(required_interfaces)),
        ),
    )
    return merged, tuple(sorted(set(merged_layers)))


def _validate_lifecycle(lifecycle: LifecycleProfile | None) -> tuple[str, ...]:
    if lifecycle is None:
        return ()
    errors: list[str] = []
    if not lifecycle.provision:
        errors.append("lifecycle_provision_empty")
    return tuple(sorted(set(errors)))


def _validate_behavioral_profile(
    profile: BehavioralProfile | None,
    *,
    selected_posture_model: str,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if profile is None:
        if selected_posture_model == "raise-aligned@1.0":
            return (("behavioral_profile_required_for_posture",), ())
        return ((), ())

    errors: list[str] = []
    warnings: list[str] = []

    overlap = set(profile.tool_constraints.allowed_tools).intersection(
        set(profile.tool_constraints.forbidden_tools)
    )
    if overlap:
        errors.append(f"tool_constraint_conflict:{','.join(sorted(overlap))}")

    if profile.human_override.required and not profile.human_override.reviewer_role:
        errors.append("human_override_reviewer_role_required")

    if profile.drift_detection.enabled and not profile.drift_detection.dimensions:
        errors.append("drift_dimensions_required_when_enabled")

    if selected_posture_model == "raise-aligned@1.0":
        if not profile.drift_detection.enabled:
            warnings.append("drift_detection_disabled_under_raise_aligned")
        if int(profile.risk_score) <= 0:
            errors.append("behavioral_risk_score_required_for_posture")

    return (tuple(sorted(set(errors))), tuple(sorted(set(warnings))))


def _validate_lifecycle_governance_profile(
    profile: LifecycleGovernanceProfile | None,
    *,
    selected_posture_model: str,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if profile is None:
        if selected_posture_model == "raise-aligned@1.0":
            return (("lifecycle_governance_profile_required_for_posture",), ())
        return ((), ())

    errors: list[str] = []
    warnings: list[str] = []

    if profile.recertification.required:
        if not profile.recertification.interval:
            errors.append("recertification_interval_required")
        if not profile.recertification.reviewer_role:
            errors.append("recertification_reviewer_role_required")

    if profile.ownership.attestation_required and not profile.ownership.attestation_interval:
        errors.append("ownership_attestation_interval_required")

    if profile.purpose_drift.enabled and not profile.purpose_drift.dimensions:
        errors.append("purpose_drift_dimensions_required_when_enabled")

    if selected_posture_model == "raise-aligned@1.0":
        if not profile.ownership.owner:
            errors.append("lifecycle_ownership_owner_required_for_posture")
        if not profile.purpose_drift.enabled:
            warnings.append("purpose_drift_disabled_under_raise_aligned")

    return (tuple(sorted(set(errors))), tuple(sorted(set(warnings))))


def _validate_forensics_profile(
    profile: ForensicsProfile | None,
    *,
    selected_posture_model: str,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if profile is None:
        if selected_posture_model == "raise-aligned@1.0":
            return (("forensics_profile_required_for_posture",), ())
        return ((), ())

    errors: list[str] = []
    warnings: list[str] = []

    if profile.snapshot.required and not profile.snapshot.frequency:
        errors.append("snapshot_frequency_required")

    if profile.chain_of_custody.required and not profile.chain_of_custody.handoff_roles:
        errors.append("chain_of_custody_handoff_roles_required")

    if profile.trace_retention.minimum_level != TraceRetentionLevel.NONE and not profile.trace_retention.duration:
        errors.append("trace_retention_duration_required")

    if profile.audit_trail.completeness == AuditTrailCompleteness.FULL and not profile.audit_trail.required_events:
        errors.append("audit_trail_required_events_missing")

    if profile.incident_response.severity in (IncidentSeverity.HIGH, IncidentSeverity.CRITICAL):
        if not profile.incident_response.response_time:
            errors.append("incident_response_time_required")
        if not profile.incident_response.escalation_roles:
            errors.append("incident_response_escalation_roles_required")

    if selected_posture_model == "raise-aligned@1.0":
        if not profile.chain_of_custody.required:
            warnings.append("chain_of_custody_not_required_under_raise_aligned")
        if profile.trace_retention.minimum_level == TraceRetentionLevel.NONE:
            warnings.append("trace_retention_minimum_level_none_under_raise_aligned")

    return (tuple(sorted(set(errors))), tuple(sorted(set(warnings))))


def _validate_ethical_profile(
    profile: EthicalProfile | None,
    *,
    selected_posture_model: str,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if profile is None:
        if selected_posture_model == "raise-aligned@1.0":
            return (("ethical_profile_required_for_posture",), ())
        return ((), ())

    errors: list[str] = []
    warnings: list[str] = []

    if profile.bias_audit.required:
        if not profile.bias_audit.frequency:
            errors.append("bias_audit_frequency_required")
        if not profile.bias_audit.reviewer_role:
            errors.append("bias_audit_reviewer_role_required")
        if not profile.bias_audit.dimensions:
            errors.append("bias_audit_dimensions_required")

    if profile.human_in_loop.required and not profile.human_in_loop.reviewer_role:
        errors.append("human_in_loop_reviewer_role_required")

    if profile.transparency.level in (TransparencyLevel.ENHANCED, TransparencyLevel.FULL):
        if not profile.transparency.required_disclosures:
            errors.append("transparency_disclosures_required")

    if profile.ethical_posture == EthicalPosture.CRITICAL and not profile.governance_committee.committees:
        errors.append("governance_committee_required_for_critical_posture")

    if profile.kpi.metrics and not profile.kpi.targets:
        warnings.append("kpi_metrics_without_targets")

    if selected_posture_model == "raise-aligned@1.0":
        if profile.ethical_posture == EthicalPosture.MINIMAL:
            warnings.append("ethical_posture_minimal_under_raise_aligned")
        if not profile.human_in_loop.required:
            warnings.append("human_in_loop_not_required_under_raise_aligned")

    return (tuple(sorted(set(errors))), tuple(sorted(set(warnings))))


def _validate_compatibility_profile(
    profile: CompatibilityProfile | None,
    *,
    selected_posture_model: str,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if profile is None:
        if selected_posture_model == "raise-aligned@1.0":
            return (("compatibility_profile_required_for_posture",), ())
        return ((), ())

    errors: list[str] = []
    warnings: list[str] = []

    if selected_posture_model not in profile.postures:
        errors.append("selected_posture_not_in_compatibility_postures")

    for dim in ("identity", "governance", "behavioral", "lifecycle", "forensics", "ethics"):
        req = set(getattr(profile.requires, dim))
        forb = set(getattr(profile.forbids, dim))
        conflict = req.intersection(forb)
        if conflict:
            errors.append(f"compatibility_requires_forbids_conflict:{dim}:{','.join(sorted(conflict))}")

    ap = set(profile.provider_constraints.allowed_providers)
    fp = set(profile.provider_constraints.forbidden_providers)
    provider_conflict = ap.intersection(fp)
    if provider_conflict:
        errors.append(f"compatibility_provider_allowed_forbidden_conflict:{','.join(sorted(provider_conflict))}")

    apl = set(profile.plugin_constraints.allowed_plugins)
    fpl = set(profile.plugin_constraints.forbidden_plugins)
    plugin_conflict = apl.intersection(fpl)
    if plugin_conflict:
        errors.append(f"compatibility_plugin_allowed_forbidden_conflict:{','.join(sorted(plugin_conflict))}")

    if selected_posture_model == "raise-aligned@1.0":
        if not profile.postures:
            errors.append("compatibility_postures_required_for_raise_aligned")

    return (tuple(sorted(set(errors))), tuple(sorted(set(warnings))))


def _build_behavioral_surface_binding(profile: BehavioralProfile) -> BehavioralSurfaceBinding:
    return BehavioralSurfaceBinding(
        drift_surface={
            "enabled": profile.drift_detection.enabled,
            "sensitivity": profile.drift_detection.sensitivity.value,
            "dimensions": tuple(item.value for item in profile.drift_detection.dimensions),
            "review_interval": profile.drift_detection.review_interval,
        },
        confidence_surface={
            "minimum_confidence": profile.confidence_thresholds.minimum_confidence,
            "tool_use_confidence": profile.confidence_thresholds.tool_use_confidence,
            "delegation_confidence": profile.confidence_thresholds.delegation_confidence,
            "explanation_confidence": profile.confidence_thresholds.explanation_confidence,
        },
        tool_surface={
            "allowed_tools": profile.tool_constraints.allowed_tools,
            "forbidden_tools": profile.tool_constraints.forbidden_tools,
            "require_explicit": profile.tool_constraints.require_explicit,
        },
        circuit_breaker_surface={
            "enabled": profile.circuit_breakers.enabled,
            "conditions": profile.circuit_breakers.conditions,
            "max_recursion_depth": profile.circuit_breakers.max_recursion_depth,
            "max_tool_failures": profile.circuit_breakers.max_tool_failures,
            "max_cost": profile.circuit_breakers.max_cost,
            "declarative_only": True,
        },
        human_override_surface={
            "required": profile.human_override.required,
            "conditions": profile.human_override.conditions,
            "reviewer_role": profile.human_override.reviewer_role,
            "review_interval": profile.human_override.review_interval,
        },
    )


def _build_lifecycle_governance_binding(
    profile: LifecycleGovernanceProfile,
) -> LifecycleGovernanceBinding:
    return LifecycleGovernanceBinding(
        provision_surface={
            "activation_time": profile.provision.activation_time,
            "conditions": profile.provision.conditions,
            "requires_approval": profile.provision.requires_approval,
        },
        recertification_surface={
            "interval": profile.recertification.interval,
            "required": profile.recertification.required,
            "reviewer_role": profile.recertification.reviewer_role,
            "conditions": profile.recertification.conditions,
        },
        expiry_surface={
            "expiry_time": profile.expiry.expiry_time,
            "max_lifetime": profile.expiry.max_lifetime,
            "conditions": profile.expiry.conditions,
        },
        ownership_surface={
            "owner": profile.ownership.owner,
            "attestation_required": profile.ownership.attestation_required,
            "attestation_interval": profile.ownership.attestation_interval,
        },
        purpose_drift_surface={
            "enabled": profile.purpose_drift.enabled,
            "sensitivity": profile.purpose_drift.sensitivity.value,
            "dimensions": tuple(item.value for item in profile.purpose_drift.dimensions),
            "review_interval": profile.purpose_drift.review_interval,
            "declarative_only": True,
        },
    )


def _build_forensics_governance_binding(profile: ForensicsProfile) -> ForensicsGovernanceBinding:
    return ForensicsGovernanceBinding(
        snapshot_surface={
            "required": profile.snapshot.required,
            "frequency": profile.snapshot.frequency,
            "conditions": profile.snapshot.conditions,
            "granularity": profile.snapshot.granularity.value,
            "declarative_only": True,
        },
        chain_of_custody_surface={
            "required": profile.chain_of_custody.required,
            "integrity_level": profile.chain_of_custody.integrity_level.value,
            "handoff_roles": profile.chain_of_custody.handoff_roles,
            "conditions": profile.chain_of_custody.conditions,
            "declarative_only": True,
        },
        trace_retention_surface={
            "duration": profile.trace_retention.duration,
            "minimum_level": profile.trace_retention.minimum_level.value,
            "conditions": profile.trace_retention.conditions,
            "declarative_only": True,
        },
        audit_trail_surface={
            "completeness": profile.audit_trail.completeness.value,
            "required_events": profile.audit_trail.required_events,
            "conditions": profile.audit_trail.conditions,
            "declarative_only": True,
        },
        incident_response_surface={
            "severity": profile.incident_response.severity.value,
            "response_time": profile.incident_response.response_time,
            "escalation_roles": profile.incident_response.escalation_roles,
            "conditions": profile.incident_response.conditions,
            "declarative_only": True,
        },
    )


def _build_ethical_governance_binding(profile: EthicalProfile) -> EthicalGovernanceBinding:
    return EthicalGovernanceBinding(
        posture_surface={
            "ethical_posture": profile.ethical_posture.value,
            "declarative_only": True,
        },
        bias_audit_surface={
            "required": profile.bias_audit.required,
            "frequency": profile.bias_audit.frequency,
            "dimensions": tuple(item.value for item in profile.bias_audit.dimensions),
            "reviewer_role": profile.bias_audit.reviewer_role,
            "declarative_only": True,
        },
        transparency_surface={
            "level": profile.transparency.level.value,
            "required_disclosures": profile.transparency.required_disclosures,
            "conditions": profile.transparency.conditions,
            "declarative_only": True,
        },
        human_in_loop_surface={
            "required": profile.human_in_loop.required,
            "conditions": profile.human_in_loop.conditions,
            "reviewer_role": profile.human_in_loop.reviewer_role,
            "review_interval": profile.human_in_loop.review_interval,
            "declarative_only": True,
        },
        committee_surface={
            "committees": profile.governance_committee.committees,
            "escalation_path": profile.governance_committee.escalation_path,
            "conditions": profile.governance_committee.conditions,
            "declarative_only": True,
        },
        kpi_surface={
            "metrics": profile.kpi.metrics,
            "targets": profile.kpi.targets,
            "conditions": profile.kpi.conditions,
            "declarative_only": True,
        },
    )


def _build_compatibility_governance_binding(profile: CompatibilityProfile) -> CompatibilityGovernanceBinding:
    return CompatibilityGovernanceBinding(
        posture_surface={
            "supported_postures": list(profile.postures),
            "governance_levels": list(profile.governance_levels),
            "declarative_only": True,
        },
        requirements_surface={
            "identity": list(profile.requires.identity),
            "governance": list(profile.requires.governance),
            "behavioral": list(profile.requires.behavioral),
            "lifecycle": list(profile.requires.lifecycle),
            "forensics": list(profile.requires.forensics),
            "ethics": list(profile.requires.ethics),
            "declarative_only": True,
        },
        forbiddance_surface={
            "identity": list(profile.forbids.identity),
            "governance": list(profile.forbids.governance),
            "behavioral": list(profile.forbids.behavioral),
            "lifecycle": list(profile.forbids.lifecycle),
            "forensics": list(profile.forbids.forensics),
            "ethics": list(profile.forbids.ethics),
            "declarative_only": True,
        },
        governance_level_surface={
            "levels": list(profile.governance_levels),
            "declarative_only": True,
        },
        provider_surface={
            "allowed_providers": list(profile.provider_constraints.allowed_providers),
            "forbidden_providers": list(profile.provider_constraints.forbidden_providers),
            "required_capabilities": list(profile.provider_constraints.required_capabilities),
            "declarative_only": True,
        },
        plugin_surface={
            "allowed_plugins": list(profile.plugin_constraints.allowed_plugins),
            "forbidden_plugins": list(profile.plugin_constraints.forbidden_plugins),
            "required_interfaces": list(profile.plugin_constraints.required_interfaces),
            "declarative_only": True,
        },
    )


def validate_chord_load_behavioral_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    behavioral_profile: BehavioralProfile | None,
    compatibility: CompatibilityDeclaration | None,
    registries: dict[str, dict[str, Any]] | None = None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    if placement_surface != "config":
        errors.append("behavioral_metadata_must_be_in_config_block")

    p_errors, p_warnings = _validate_behavioral_profile(
        behavioral_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    compatibility_errors = validate_posture_compatibility_declarations(
        selected_posture_model=selected_posture_model,
        registries=registries,
    )
    errors.extend(compatibility_errors)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("selected_posture_not_in_compatibility_declaration")

    return MetadataValidationResult(
        stage="chord_load_behavioral",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_behavioral_metadata(
    *,
    selected_posture_model: str,
    merged_behavioral_profile: BehavioralProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    p_errors, p_warnings = _validate_behavioral_profile(
        merged_behavioral_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("effective_ir_posture_incompatible_with_declaration")

    return MetadataValidationResult(
        stage="effective_ir_behavioral",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_chord_load_lifecycle_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    lifecycle_profile: LifecycleGovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
    registries: dict[str, dict[str, Any]] | None = None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    if placement_surface != "config":
        errors.append("lifecycle_metadata_must_be_in_config_block")

    p_errors, p_warnings = _validate_lifecycle_governance_profile(
        lifecycle_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    compatibility_errors = validate_posture_compatibility_declarations(
        selected_posture_model=selected_posture_model,
        registries=registries,
    )
    errors.extend(compatibility_errors)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("selected_posture_not_in_compatibility_declaration")

    return MetadataValidationResult(
        stage="chord_load_lifecycle",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_lifecycle_metadata(
    *,
    selected_posture_model: str,
    merged_lifecycle_profile: LifecycleGovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    p_errors, p_warnings = _validate_lifecycle_governance_profile(
        merged_lifecycle_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("effective_ir_posture_incompatible_with_declaration")

    return MetadataValidationResult(
        stage="effective_ir_lifecycle",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_chord_load_forensics_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    forensics_profile: ForensicsProfile | None,
    compatibility: CompatibilityDeclaration | None,
    registries: dict[str, dict[str, Any]] | None = None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    if placement_surface != "config":
        errors.append("forensics_metadata_must_be_in_config_block")

    p_errors, p_warnings = _validate_forensics_profile(
        forensics_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    compatibility_errors = validate_posture_compatibility_declarations(
        selected_posture_model=selected_posture_model,
        registries=registries,
    )
    errors.extend(compatibility_errors)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("selected_posture_not_in_compatibility_declaration")

    return MetadataValidationResult(
        stage="chord_load_forensics",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_forensics_metadata(
    *,
    selected_posture_model: str,
    merged_forensics_profile: ForensicsProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    p_errors, p_warnings = _validate_forensics_profile(
        merged_forensics_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("effective_ir_posture_incompatible_with_declaration")

    return MetadataValidationResult(
        stage="effective_ir_forensics",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_chord_load_ethical_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    ethical_profile: EthicalProfile | None,
    compatibility: CompatibilityDeclaration | None,
    registries: dict[str, dict[str, Any]] | None = None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    if placement_surface != "config":
        errors.append("ethical_metadata_must_be_in_config_block")

    p_errors, p_warnings = _validate_ethical_profile(
        ethical_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    compatibility_errors = validate_posture_compatibility_declarations(
        selected_posture_model=selected_posture_model,
        registries=registries,
    )
    errors.extend(compatibility_errors)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("selected_posture_not_in_compatibility_declaration")

    return MetadataValidationResult(
        stage="chord_load_ethical",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_ethical_metadata(
    *,
    selected_posture_model: str,
    merged_ethical_profile: EthicalProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    p_errors, p_warnings = _validate_ethical_profile(
        merged_ethical_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(p_errors)
    warnings.extend(p_warnings)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("effective_ir_posture_incompatible_with_declaration")

    return MetadataValidationResult(
        stage="effective_ir_ethical",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def resolve_effective_ir_behavioral_profile(
    *,
    selected_posture_model: str,
    persona_behavioral: BehavioralProfile | None,
    cluster_behavioral: BehavioralProfile | None,
    workspace_behavioral: BehavioralProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> EffectiveIRBehavioralResolution:
    merged_behavioral, merged_layers = _merge_behavioral_profiles(
        posture_model=selected_posture_model,
        persona_behavioral=persona_behavioral,
        cluster_behavioral=cluster_behavioral,
        workspace_behavioral=workspace_behavioral,
    )
    binding = _build_behavioral_surface_binding(merged_behavioral)
    validation = validate_effective_ir_behavioral_metadata(
        selected_posture_model=selected_posture_model,
        merged_behavioral_profile=merged_behavioral,
        compatibility=compatibility,
    )
    return EffectiveIRBehavioralResolution(
        selected_posture_model=selected_posture_model,
        resolved_behavioral_profile=merged_behavioral,
        behavioral_surface_binding=binding,
        merged_layers=merged_layers,
        compatibility_declarations_checked=(
            tuple(compatibility.compatible_postures) if compatibility is not None else ()
        ),
        validation=validation,
    )


def resolve_effective_ir_lifecycle_profile(
    *,
    selected_posture_model: str,
    persona_lifecycle: LifecycleGovernanceProfile | None,
    cluster_lifecycle: LifecycleGovernanceProfile | None,
    workspace_lifecycle: LifecycleGovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> EffectiveIRLifecycleResolution:
    merged_lifecycle, merged_layers = _merge_lifecycle_governance_profiles(
        posture_model=selected_posture_model,
        persona_lifecycle=persona_lifecycle,
        cluster_lifecycle=cluster_lifecycle,
        workspace_lifecycle=workspace_lifecycle,
    )
    binding = _build_lifecycle_governance_binding(merged_lifecycle)
    validation = validate_effective_ir_lifecycle_metadata(
        selected_posture_model=selected_posture_model,
        merged_lifecycle_profile=merged_lifecycle,
        compatibility=compatibility,
    )
    return EffectiveIRLifecycleResolution(
        selected_posture_model=selected_posture_model,
        resolved_lifecycle_profile=merged_lifecycle,
        lifecycle_governance_binding=binding,
        merged_layers=merged_layers,
        compatibility_declarations_checked=(
            tuple(compatibility.compatible_postures) if compatibility is not None else ()
        ),
        validation=validation,
    )


def resolve_effective_ir_forensics_profile(
    *,
    selected_posture_model: str,
    persona_forensics: ForensicsProfile | None,
    cluster_forensics: ForensicsProfile | None,
    workspace_forensics: ForensicsProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> EffectiveIRForensicsResolution:
    merged_forensics, merged_layers = _merge_forensics_profiles(
        posture_model=selected_posture_model,
        persona_forensics=persona_forensics,
        cluster_forensics=cluster_forensics,
        workspace_forensics=workspace_forensics,
    )
    binding = _build_forensics_governance_binding(merged_forensics)
    validation = validate_effective_ir_forensics_metadata(
        selected_posture_model=selected_posture_model,
        merged_forensics_profile=merged_forensics,
        compatibility=compatibility,
    )
    return EffectiveIRForensicsResolution(
        selected_posture_model=selected_posture_model,
        resolved_forensics_profile=merged_forensics,
        forensics_governance_binding=binding,
        merged_layers=merged_layers,
        compatibility_declarations_checked=(
            tuple(compatibility.compatible_postures) if compatibility is not None else ()
        ),
        validation=validation,
    )


def resolve_effective_ir_ethical_profile(
    *,
    selected_posture_model: str,
    persona_ethical: EthicalProfile | None,
    cluster_ethical: EthicalProfile | None,
    workspace_ethical: EthicalProfile | None,
    compatibility: CompatibilityDeclaration | None,
) -> EffectiveIREthicalResolution:
    merged_ethical, merged_layers = _merge_ethical_profiles(
        posture_model=selected_posture_model,
        persona_ethical=persona_ethical,
        cluster_ethical=cluster_ethical,
        workspace_ethical=workspace_ethical,
    )
    binding = _build_ethical_governance_binding(merged_ethical)
    validation = validate_effective_ir_ethical_metadata(
        selected_posture_model=selected_posture_model,
        merged_ethical_profile=merged_ethical,
        compatibility=compatibility,
    )
    return EffectiveIREthicalResolution(
        selected_posture_model=selected_posture_model,
        resolved_ethical_profile=merged_ethical,
        ethical_governance_binding=binding,
        merged_layers=merged_layers,
        compatibility_declarations_checked=(
            tuple(compatibility.compatible_postures) if compatibility is not None else ()
        ),
        validation=validation,
    )


def validate_chord_load_compatibility_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    compatibility_profile: CompatibilityProfile | None,
    compatibility: CompatibilityDeclaration | None = None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    if placement_surface != "config":
        errors.append("compatibility_metadata_must_be_in_config_block")

    profile_errors, profile_warnings = _validate_compatibility_profile(
        compatibility_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(profile_errors)
    warnings.extend(profile_warnings)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("selected_posture_not_in_compatibility_declaration")

    return MetadataValidationResult(
        stage="chord_load_compatibility",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_compatibility_metadata(
    *,
    selected_posture_model: str,
    merged_compatibility_profile: CompatibilityProfile | None,
    compatibility: CompatibilityDeclaration | None = None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    profile_errors, profile_warnings = _validate_compatibility_profile(
        merged_compatibility_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(profile_errors)
    warnings.extend(profile_warnings)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("effective_ir_posture_incompatible_with_declaration")

    return MetadataValidationResult(
        stage="effective_ir_compatibility",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def resolve_effective_ir_compatibility_profile(
    *,
    selected_posture_model: str,
    persona_compatibility: CompatibilityProfile | None,
    cluster_compatibility: CompatibilityProfile | None,
    workspace_compatibility: CompatibilityProfile | None,
    compatibility: CompatibilityDeclaration | None = None,
) -> EffectiveIRCompatibilityResolution:
    merged_compat, merged_layers = _merge_compatibility_profiles(
        posture_model=selected_posture_model,
        persona_compatibility=persona_compatibility,
        cluster_compatibility=cluster_compatibility,
        workspace_compatibility=workspace_compatibility,
    )
    binding = _build_compatibility_governance_binding(merged_compat)
    validation = validate_effective_ir_compatibility_metadata(
        selected_posture_model=selected_posture_model,
        merged_compatibility_profile=merged_compat,
        compatibility=compatibility,
    )
    return EffectiveIRCompatibilityResolution(
        selected_posture_model=selected_posture_model,
        resolved_compatibility_profile=merged_compat,
        compatibility_governance_binding=binding,
        merged_layers=merged_layers,
        compatibility_declarations_checked=(
            tuple(compatibility.compatible_postures) if compatibility is not None else ()
        ),
        validation=validation,
    )


def validate_posture_compatibility_declarations(
    *,
    selected_posture_model: str,
    registries: dict[str, dict[str, Any]] | None,
) -> tuple[str, ...]:
    if not registries:
        return ()

    errors: list[str] = []
    for category in ("persona", "cluster", "plugin", "provider"):
        registry = registries.get(category, {})
        if not isinstance(registry, dict):
            continue
        for entry_id, entry in sorted(registry.items(), key=lambda item: str(item[0])):
            if not isinstance(entry, dict):
                continue
            postures_raw = entry.get("compatible_postures")
            if postures_raw is None:
                continue
            if not isinstance(postures_raw, (list, tuple)):
                errors.append(f"{category}_invalid_compatible_postures:{entry_id}")
                continue
            declared = tuple(sorted(set(str(item) for item in postures_raw if str(item))))
            if selected_posture_model not in declared:
                errors.append(f"{category}_incompatible_posture:{entry_id}:{selected_posture_model}")
    return tuple(sorted(set(errors)))


def _build_identity_governance_binding(
    *,
    profile: IdentityProfile,
    roles: tuple[str, ...],
    capabilities: tuple[str, ...],
    authority_floors: tuple[str, ...],
    authority_ceilings: tuple[str, ...],
    security_classes: tuple[str, ...],
) -> IdentityGovernanceBinding:
    scope_bindings = {
        scope.value: dict(_SCOPE_TO_SURFACE_BINDING[scope])
        for scope in profile.scopes
    }

    derived_capabilities = {
        f"scope.{scope.value}"
        for scope in profile.scopes
    }

    capability_set = set(str(item) for item in capabilities if str(item))
    capability_set.update(derived_capabilities)

    return IdentityGovernanceBinding(
        scope_bindings=scope_bindings,
        roles=tuple(str(item) for item in roles if str(item)),
        capabilities=tuple(sorted(capability_set)),
        authority_floors=tuple(str(item) for item in authority_floors if str(item)),
        authority_ceilings=tuple(str(item) for item in authority_ceilings if str(item)),
        security_classes=tuple(str(item) for item in security_classes if str(item)),
    )


def _validate_governance_profile(
    governance_profile: GovernanceProfile | None,
    *,
    selected_posture_model: str,
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    if governance_profile is None:
        if selected_posture_model == "raise-aligned@1.0":
            return (("governance_profile_required_for_posture",), ())
        return ((), ())

    errors: list[str] = []
    warnings: list[str] = []

    if governance_profile.delegation.max_depth < 0:
        errors.append("delegation_max_depth_negative")

    overlap = set(governance_profile.delegation.allowed_targets).intersection(
        set(governance_profile.delegation.forbidden_targets)
    )
    if overlap:
        errors.append(f"delegation_target_conflict:{','.join(sorted(overlap))}")

    if selected_posture_model == "raise-aligned@1.0":
        if not governance_profile.compliance:
            errors.append("governance_compliance_required_for_posture")
        if governance_profile.auditability == AuditabilityLevel.NONE:
            warnings.append("auditability_none_under_raise_aligned")

    return (tuple(sorted(set(errors))), tuple(sorted(set(warnings))))


def _build_governance_surface_binding(
    *,
    governance_profile: GovernanceProfile,
    authority_floor_classes: tuple[str, ...],
    authority_ceiling_forbidden_classes: tuple[str, ...],
) -> GovernanceSurfaceBinding:
    authority_surface = {
        "risk_class": governance_profile.risk_class.value,
        "impact_class": governance_profile.impact_class.value,
        "floors": tuple(sorted(set(authority_floor_classes))),
        "ceilings": tuple(sorted(set(authority_ceiling_forbidden_classes))),
    }
    provider_surface = {
        "trust_boundary": governance_profile.trust_boundary.value,
        "provenance": {
            "model_origin": governance_profile.provenance.model_origin,
            "data_origin": governance_profile.provenance.data_origin,
            "vendor": governance_profile.provenance.vendor,
            "certifications": governance_profile.provenance.certifications,
        },
        "compliance": tuple(item.value for item in governance_profile.compliance),
    }
    memory_trace_surface = {
        "auditability": governance_profile.auditability.value,
        "lineage": {
            "inputs": governance_profile.lineage.inputs,
            "transforms": governance_profile.lineage.transforms,
            "outputs": governance_profile.lineage.outputs,
        },
    }
    delegation_surface = {
        "max_depth": governance_profile.delegation.max_depth,
        "allowed_targets": governance_profile.delegation.allowed_targets,
        "forbidden_targets": governance_profile.delegation.forbidden_targets,
        "require_explicit": governance_profile.delegation.require_explicit,
    }
    return GovernanceSurfaceBinding(
        authority_surface=authority_surface,
        provider_surface=provider_surface,
        memory_trace_surface=memory_trace_surface,
        delegation_surface=delegation_surface,
    )


def validate_chord_load_governance_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    governance_profile: GovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
    registries: dict[str, dict[str, Any]] | None = None,
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    if placement_surface != "config":
        errors.append("governance_metadata_must_be_in_config_block")

    profile_errors, profile_warnings = _validate_governance_profile(
        governance_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(profile_errors)
    warnings.extend(profile_warnings)

    compatibility_errors = validate_posture_compatibility_declarations(
        selected_posture_model=selected_posture_model,
        registries=registries,
    )
    errors.extend(compatibility_errors)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("selected_posture_not_in_compatibility_declaration")

    return MetadataValidationResult(
        stage="chord_load_governance",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_governance_metadata(
    *,
    selected_posture_model: str,
    merged_governance_profile: GovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
    authority_floor_classes: tuple[str, ...] = (),
    authority_ceiling_forbidden_classes: tuple[str, ...] = (),
) -> MetadataValidationResult:
    errors: list[str] = []
    warnings: list[str] = []

    profile_errors, profile_warnings = _validate_governance_profile(
        merged_governance_profile,
        selected_posture_model=selected_posture_model,
    )
    errors.extend(profile_errors)
    warnings.extend(profile_warnings)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("effective_ir_posture_incompatible_with_declaration")

    floor = set(item for item in authority_floor_classes if item)
    ceiling = set(item for item in authority_ceiling_forbidden_classes if item)
    if floor.intersection(ceiling):
        errors.append("governance_floor_ceiling_conflict")

    if merged_governance_profile is not None:
        if merged_governance_profile.risk_class == RiskClass.CRITICAL and merged_governance_profile.impact_class == ImpactClass.LOW:
            warnings.append("critical_risk_with_low_impact_review_recommended")

    return MetadataValidationResult(
        stage="effective_ir_governance",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={
            "authority_floor_classes": tuple(sorted(floor)),
            "authority_ceiling_forbidden_classes": tuple(sorted(ceiling)),
        },
        is_valid=len(errors) == 0,
    )


def resolve_effective_ir_governance_profile(
    *,
    selected_posture_model: str,
    persona_governance: GovernanceProfile | None,
    cluster_governance: GovernanceProfile | None,
    workspace_governance: GovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
    authority_floor_classes: tuple[str, ...] = (),
    authority_ceiling_forbidden_classes: tuple[str, ...] = (),
) -> EffectiveIRGovernanceResolution:
    merged_governance, merged_layers = _merge_governance_profiles(
        posture_model=selected_posture_model,
        persona_governance=persona_governance,
        cluster_governance=cluster_governance,
        workspace_governance=workspace_governance,
    )
    binding = _build_governance_surface_binding(
        governance_profile=merged_governance,
        authority_floor_classes=authority_floor_classes,
        authority_ceiling_forbidden_classes=authority_ceiling_forbidden_classes,
    )
    validation = validate_effective_ir_governance_metadata(
        selected_posture_model=selected_posture_model,
        merged_governance_profile=merged_governance,
        compatibility=compatibility,
        authority_floor_classes=authority_floor_classes,
        authority_ceiling_forbidden_classes=authority_ceiling_forbidden_classes,
    )

    return EffectiveIRGovernanceResolution(
        selected_posture_model=selected_posture_model,
        resolved_governance_profile=merged_governance,
        governance_surface_binding=binding,
        merged_layers=merged_layers,
        compatibility_declarations_checked=(
            tuple(compatibility.compatible_postures) if compatibility is not None else ()
        ),
        validation=validation,
    )


def validate_chord_load_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    identity_profile: IdentityProfile | None,
    governance_profile: GovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
    posture_models: dict[str, PostureModel] | None = None,
    registries: dict[str, dict[str, Any]] | None = None,
) -> MetadataValidationResult:
    models = posture_models or default_posture_models()
    errors: list[str] = []
    warnings: list[str] = []

    model = models.get(selected_posture_model)
    if model is None:
        errors.append(f"unknown_posture_model:{selected_posture_model}")
        return MetadataValidationResult(
            stage="chord_load",
            errors=tuple(errors),
            warnings=tuple(warnings),
            selected_posture_model=selected_posture_model,
            details={"known_postures": tuple(sorted(models.keys()))},
            is_valid=False,
        )

    if placement_surface != "config":
        errors.append("identity_governance_metadata_must_be_in_config_block")

    compatibility_errors = validate_posture_compatibility_declarations(
        selected_posture_model=selected_posture_model,
        registries=registries,
    )
    errors.extend(compatibility_errors)

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("selected_posture_not_in_compatibility_declaration")

    if selected_posture_model == "chorais@1.0.0":
        if identity_profile is None:
            warnings.append("identity_profile_missing_defaulting_to_minimal")
        if governance_profile is None:
            warnings.append("governance_profile_missing_defaulting_to_minimal")
    else:
        if identity_profile is None:
            errors.append("identity_profile_required_for_posture")
        if governance_profile is None:
            warnings.append("governance_profile_missing_for_posture_optional_in_x561")
        if compatibility is None:
            errors.append("compatibility_declaration_required_for_non_default_posture")

    if identity_profile is not None:
        if identity_profile.posture != selected_posture_model:
            errors.append("identity_profile_posture_mismatch")

        lifecycle_errors = _validate_lifecycle(identity_profile.lifecycle)
        errors.extend(lifecycle_errors)

        if selected_posture_model == "raise-aligned@1.0":
            if not identity_profile.owner:
                errors.append("identity_owner_required_for_posture")
            if not identity_profile.purpose:
                errors.append("identity_purpose_required_for_posture")
            if identity_profile.lifecycle is None:
                errors.append("identity_lifecycle_required_for_posture")
            if not identity_profile.scopes:
                errors.append("identity_scopes_must_be_explicit_for_posture")

    governance_validation = validate_chord_load_governance_metadata(
        selected_posture_model=selected_posture_model,
        placement_surface=placement_surface,
        governance_profile=governance_profile,
        compatibility=compatibility,
        registries=registries,
    )
    errors.extend(governance_validation.errors)
    warnings.extend(governance_validation.warnings)

    return MetadataValidationResult(
        stage="chord_load",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={"posture_rules": tuple(model.validation_rules)},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_metadata(
    *,
    selected_posture_model: str,
    merged_identity_profile: IdentityProfile | None,
    merged_governance_profile: GovernanceProfile | None,
    compatibility: CompatibilityDeclaration | None,
    authority_floor_classes: tuple[str, ...] = (),
    authority_ceiling_forbidden_classes: tuple[str, ...] = (),
    resolved_capabilities: tuple[str, ...] = (),
    posture_models: dict[str, PostureModel] | None = None,
) -> MetadataValidationResult:
    models = posture_models or default_posture_models()
    errors: list[str] = []
    warnings: list[str] = []

    model = models.get(selected_posture_model)
    if model is None:
        errors.append(f"unknown_posture_model:{selected_posture_model}")
        return MetadataValidationResult(
            stage="effective_ir",
            errors=tuple(errors),
            warnings=tuple(warnings),
            selected_posture_model=selected_posture_model,
            details={"known_postures": tuple(sorted(models.keys()))},
            is_valid=False,
        )

    if merged_identity_profile is None and selected_posture_model != "chorais@1.0.0":
        errors.append("missing_identity_profile_after_merge")
    if merged_governance_profile is None and selected_posture_model != "chorais@1.0.0":
        warnings.append("missing_governance_profile_after_merge")

    if compatibility is not None and selected_posture_model not in compatibility.compatible_postures:
        errors.append("effective_ir_posture_incompatible_with_declaration")

    floor = {item for item in authority_floor_classes if item}
    capabilities = {item for item in resolved_capabilities if item}
    if floor and not floor.issubset(capabilities):
        missing = tuple(sorted(floor.difference(capabilities)))
        errors.append(f"authority_floor_unsatisfied:{','.join(missing)}")

    forbidden = {item for item in authority_ceiling_forbidden_classes if item}
    intersections = tuple(sorted(forbidden.intersection(capabilities)))
    if intersections:
        errors.append(f"authority_ceiling_violated:{','.join(intersections)}")

    if merged_identity_profile is not None:
        if merged_identity_profile.posture != selected_posture_model:
            errors.append("merged_identity_posture_mismatch")
        lifecycle_errors = _validate_lifecycle(merged_identity_profile.lifecycle)
        errors.extend(lifecycle_errors)

    if merged_governance_profile is not None and merged_governance_profile.auditability == AuditabilityLevel.NONE:
        warnings.append("auditability_none_reduces_forensic_visibility")

    governance_validation = validate_effective_ir_governance_metadata(
        selected_posture_model=selected_posture_model,
        merged_governance_profile=merged_governance_profile,
        compatibility=compatibility,
        authority_floor_classes=authority_floor_classes,
        authority_ceiling_forbidden_classes=authority_ceiling_forbidden_classes,
    )
    errors.extend(governance_validation.errors)
    warnings.extend(governance_validation.warnings)

    return MetadataValidationResult(
        stage="effective_ir",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={
            "posture_rules": tuple(model.validation_rules),
            "authority_floor_classes": tuple(sorted(floor)),
            "authority_ceiling_forbidden_classes": tuple(sorted(forbidden)),
        },
        is_valid=len(errors) == 0,
    )


def resolve_effective_ir_identity_profile(
    *,
    selected_posture_model: str,
    persona_identity: IdentityProfile | None,
    cluster_identity: IdentityProfile | None,
    workspace_identity: IdentityProfile | None,
    compatibility: CompatibilityDeclaration | None,
    roles: tuple[str, ...] = (),
    capabilities: tuple[str, ...] = (),
    authority_floor_classes: tuple[str, ...] = (),
    authority_ceiling_forbidden_classes: tuple[str, ...] = (),
    security_classes: tuple[str, ...] = (),
    posture_models: dict[str, PostureModel] | None = None,
) -> EffectiveIRIdentityResolution:
    merged_identity, merged_layers = _merge_identity_profiles(
        posture_model=selected_posture_model,
        persona_identity=persona_identity,
        cluster_identity=cluster_identity,
        workspace_identity=workspace_identity,
    )

    binding = _build_identity_governance_binding(
        profile=merged_identity,
        roles=roles,
        capabilities=capabilities,
        authority_floors=authority_floor_classes,
        authority_ceilings=authority_ceiling_forbidden_classes,
        security_classes=security_classes,
    )

    validation = validate_effective_ir_metadata(
        selected_posture_model=selected_posture_model,
        merged_identity_profile=merged_identity,
        merged_governance_profile=default_governance_profile_for_posture(selected_posture_model),
        compatibility=compatibility,
        authority_floor_classes=authority_floor_classes,
        authority_ceiling_forbidden_classes=authority_ceiling_forbidden_classes,
        resolved_capabilities=binding.capabilities,
        posture_models=posture_models,
    )

    return EffectiveIRIdentityResolution(
        selected_posture_model=selected_posture_model,
        resolved_identity_profile=merged_identity,
        identity_governance_binding=binding,
        merged_layers=merged_layers,
        compatibility_declarations_checked=(
            tuple(compatibility.compatible_postures) if compatibility is not None else ()
        ),
        validation=validation,
    )


def _build_posture_model_binding(model: PostureModel) -> PostureModelBinding:
    return PostureModelBinding(
        model_id=model.model_id,
        required_identity_fields=model.required_identity_fields,
        required_governance_fields=model.required_governance_fields,
        required_behavioral_fields=model.required_behavioral_fields,
        required_lifecycle_fields=model.required_lifecycle_fields,
        required_forensics_fields=model.required_forensics_fields,
        required_ethics_fields=model.required_ethics_fields,
        validation_rules=model.validation_rules,
        compatibility_rules_count=len(model.compatibility_rules),
        declarative_only=True,
    )


def validate_chord_load_posture_metadata(
    *,
    selected_posture_model: str,
    placement_surface: str,
    behavioral_profile: BehavioralProfile | None = None,
    lifecycle_governance_profile: LifecycleGovernanceProfile | None = None,
    forensics_profile: ForensicsProfile | None = None,
    ethical_profile: EthicalProfile | None = None,
    compatibility: CompatibilityDeclaration | None = None,
    posture_models: dict[str, PostureModel] | None = None,
) -> MetadataValidationResult:
    """Validate posture model selection and required metadata surface presence at chord-load time."""
    models = posture_models or default_posture_models()
    errors: list[str] = []
    warnings: list[str] = []

    model = models.get(selected_posture_model)
    if model is None:
        errors.append(f"unknown_posture_model:{selected_posture_model}")
        return MetadataValidationResult(
            stage="chord_load_posture",
            errors=tuple(errors),
            warnings=tuple(warnings),
            selected_posture_model=selected_posture_model,
            details={"known_postures": tuple(sorted(models.keys()))},
            is_valid=False,
        )

    if placement_surface != "config":
        errors.append("posture_metadata_must_be_in_config_block")

    # Required surface checks: if any fields are required for a surface, the profile must be present
    if model.required_behavioral_fields and behavioral_profile is None:
        for fname in model.required_behavioral_fields:
            errors.append(f"required_behavioral_field_missing:{fname}")

    if model.required_lifecycle_fields and lifecycle_governance_profile is None:
        for fname in model.required_lifecycle_fields:
            errors.append(f"required_lifecycle_field_missing:{fname}")

    if model.required_forensics_fields and forensics_profile is None:
        for fname in model.required_forensics_fields:
            errors.append(f"required_forensics_field_missing:{fname}")

    if model.required_ethics_fields and ethical_profile is None:
        for fname in model.required_ethics_fields:
            errors.append(f"required_ethics_field_missing:{fname}")

    # Compatibility rule checks
    for rule in model.compatibility_rules:
        if rule.compatible_postures:
            if compatibility is None:
                errors.append(f"compatibility_declaration_required_for_rule:{rule.rule_id}")
            else:
                missing = set(rule.compatible_postures) - set(compatibility.compatible_postures)
                if missing:
                    errors.append(f"compatibility_rule_posture_declaration_missing:{rule.rule_id}")

    return MetadataValidationResult(
        stage="chord_load_posture",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={"posture_rules": tuple(model.validation_rules)},
        is_valid=len(errors) == 0,
    )


def validate_effective_ir_posture_metadata(
    *,
    selected_posture_model: str,
    behavioral_profile: BehavioralProfile | None = None,
    lifecycle_governance_profile: LifecycleGovernanceProfile | None = None,
    forensics_profile: ForensicsProfile | None = None,
    ethical_profile: EthicalProfile | None = None,
    compatibility: CompatibilityDeclaration | None = None,
    posture_models: dict[str, PostureModel] | None = None,
) -> MetadataValidationResult:
    """Validate posture model required metadata surfaces at EffectiveIR stage."""
    models = posture_models or default_posture_models()
    errors: list[str] = []
    warnings: list[str] = []

    model = models.get(selected_posture_model)
    if model is None:
        errors.append(f"unknown_posture_model:{selected_posture_model}")
        return MetadataValidationResult(
            stage="effective_ir_posture",
            errors=tuple(errors),
            warnings=tuple(warnings),
            selected_posture_model=selected_posture_model,
            details={"known_postures": tuple(sorted(models.keys()))},
            is_valid=False,
        )

    # Required surface checks: if any fields required, profile must be declared
    if model.required_behavioral_fields and behavioral_profile is None:
        for fname in model.required_behavioral_fields:
            errors.append(f"required_behavioral_field_missing:{fname}")

    if model.required_lifecycle_fields and lifecycle_governance_profile is None:
        for fname in model.required_lifecycle_fields:
            errors.append(f"required_lifecycle_field_missing:{fname}")

    if model.required_forensics_fields and forensics_profile is None:
        for fname in model.required_forensics_fields:
            errors.append(f"required_forensics_field_missing:{fname}")

    if model.required_ethics_fields and ethical_profile is None:
        for fname in model.required_ethics_fields:
            errors.append(f"required_ethics_field_missing:{fname}")

    # Compatibility rule checks
    for rule in model.compatibility_rules:
        if rule.compatible_postures:
            if compatibility is None:
                errors.append(f"compatibility_declaration_required_for_rule:{rule.rule_id}")
            else:
                missing = set(rule.compatible_postures) - set(compatibility.compatible_postures)
                if missing:
                    errors.append(f"compatibility_rule_posture_declaration_missing:{rule.rule_id}")

    # For raise-aligned: metadata chain completeness check
    if selected_posture_model == "raise-aligned@1.0":
        if behavioral_profile is None:
            errors.append("behavioral_profile_required_for_raise_aligned_posture")
        if lifecycle_governance_profile is None:
            errors.append("lifecycle_governance_profile_required_for_raise_aligned_posture")
        if forensics_profile is None:
            errors.append("forensics_profile_required_for_raise_aligned_posture")
        if ethical_profile is None:
            errors.append("ethical_profile_required_for_raise_aligned_posture")

    return MetadataValidationResult(
        stage="effective_ir_posture",
        errors=tuple(errors),
        warnings=tuple(warnings),
        selected_posture_model=selected_posture_model,
        details={"posture_rules": tuple(model.validation_rules)},
        is_valid=len(errors) == 0,
    )


def resolve_effective_ir_posture_profile(
    *,
    selected_posture_model: str,
    behavioral_profile: BehavioralProfile | None = None,
    lifecycle_governance_profile: LifecycleGovernanceProfile | None = None,
    forensics_profile: ForensicsProfile | None = None,
    ethical_profile: EthicalProfile | None = None,
    compatibility: CompatibilityDeclaration | None = None,
    merged_layers: tuple[str, ...] = (),
    posture_models: dict[str, PostureModel] | None = None,
) -> EffectiveIRPostureResolution:
    """Resolve posture model, check required field satisfaction, and return posture resolution."""
    models = posture_models or default_posture_models()
    model = models.get(selected_posture_model)

    if model is None:
        fallback = PostureModel(name="unknown", version="0.0.0")
        binding = _build_posture_model_binding(fallback)
        validation = MetadataValidationResult(
            stage="effective_ir_posture",
            errors=(f"unknown_posture_model:{selected_posture_model}",),
            selected_posture_model=selected_posture_model,
            is_valid=False,
        )
        return EffectiveIRPostureResolution(
            selected_posture_model=selected_posture_model,
            posture_model_binding=binding,
            merged_layers=merged_layers,
            validation=validation,
        )

    binding = _build_posture_model_binding(model)
    satisfied: list[str] = []
    missing: list[str] = []

    for fname in model.required_behavioral_fields:
        key = f"behavioral.{fname}"
        if behavioral_profile is not None:
            satisfied.append(key)
        else:
            missing.append(key)

    for fname in model.required_lifecycle_fields:
        key = f"lifecycle.{fname}"
        if lifecycle_governance_profile is not None:
            satisfied.append(key)
        else:
            missing.append(key)

    for fname in model.required_forensics_fields:
        key = f"forensics.{fname}"
        if forensics_profile is not None:
            satisfied.append(key)
        else:
            missing.append(key)

    for fname in model.required_ethics_fields:
        key = f"ethics.{fname}"
        if ethical_profile is not None:
            satisfied.append(key)
        else:
            missing.append(key)

    validation = validate_effective_ir_posture_metadata(
        selected_posture_model=selected_posture_model,
        behavioral_profile=behavioral_profile,
        lifecycle_governance_profile=lifecycle_governance_profile,
        forensics_profile=forensics_profile,
        ethical_profile=ethical_profile,
        compatibility=compatibility,
        posture_models=models,
    )

    return EffectiveIRPostureResolution(
        selected_posture_model=selected_posture_model,
        posture_model_binding=binding,
        merged_layers=merged_layers,
        required_fields_satisfied=tuple(satisfied),
        required_fields_missing=tuple(missing),
        compatibility_rules_checked=len(model.compatibility_rules),
        validation=validation,
    )


REGISTRY_LAYERING_RULES: tuple[str, ...] = (
    "merge order is std -> plugin -> workspace",
    "workspace layer may override std/plugin posture selections",
    "identity, governance, behavioral, lifecycle, forensics, ethics, and compatibility metadata merge structurally by key",
    "compatible_postures is merged as deterministic set union",
    "conflicting scalar values resolve by highest-precedence layer",
    "validation always runs after layered merge and before runtime execution",
)


__all__ = [
    "AuditabilityLevel",
    "BehavioralProfile",
    "BehavioralRiskScore",
    "BehavioralSurfaceBinding",
    "BiasAuditDimension",
    "BiasAuditProfile",
    "CompatibilityGovernanceBinding",
    "CompatibilityProfile",
    "EffectiveIRCompatibilityResolution",
    "ForbiddanceProfile",
    "ForensicsGovernanceBinding",
    "ForensicsProfile",
    "EthicalGovernanceBinding",
    "EthicalPosture",
    "EthicalProfile",
    "CircuitBreakerProfile",
    "ChainOfCustodyIntegrity",
    "ChainOfCustodyProfile",
    "ComplianceTag",
    "ConfidenceProfile",
    "CompatibilityDeclaration",
    "DelegationProfile",
    "EffectiveIRForensicsResolution",
    "EffectiveIREthicalResolution",
    "EffectiveIRLifecycleResolution",
    "DriftDimension",
    "DriftProfile",
    "DriftSensitivity",
    "EffectiveIRIdentityResolution",
    "EffectiveIRBehavioralResolution",
    "EffectiveIRGovernanceResolution",
    "ExplainabilityLevel",
    "IncidentResponseProfile",
    "IncidentSeverity",
    "GovernanceProfile",
    "GovernanceSurfaceBinding",
    "IdentityGovernanceBinding",
    "IdentityKind",
    "IdentityLifecycle",
    "IdentityProfile",
    "IdentityScope",
    "ImpactClass",
    "LineageProfile",
    "LifecycleProfile",
    "LifecycleGovernanceBinding",
    "LifecycleGovernanceProfile",
    "MetadataValidationResult",
    "OwnershipProfile",
    "PluginConstraintProfile",
    "PostureModel",
    "PostureProfile",
    "ProviderConstraintProfile",
    "ProvenanceProfile",
    "ProvisionProfile",
    "PurposeDriftDimension",
    "PurposeDriftProfile",
    "PurposeDriftSensitivity",
    "RecertificationProfile",
    "REGISTRY_LAYERING_RULES",
    "RegistryMetadataExtension",
    "RequirementsProfile",
    "RiskClass",
    "SnapshotGranularity",
    "SnapshotProfile",
    "TransparencyLevel",
    "TransparencyProfile",
    "HumanInLoopProfile",
    "GovernanceCommitteeProfile",
    "GovernanceKPIProfile",
    "TraceRetentionLevel",
    "TraceRetentionProfile",
    "AuditTrailCompleteness",
    "AuditTrailProfile",
    "TrustBoundary",
    "ToolConstraintProfile",
    "HumanOverrideProfile",
    "default_behavioral_profile_for_posture",
    "default_compatibility_profile_for_posture",
    "default_ethical_profile_for_posture",
    "default_forensics_profile_for_posture",
    "default_identity_profile_for_posture",
    "default_lifecycle_governance_profile_for_posture",
    "default_governance_profile_for_posture",
    "default_posture_models",
    "normalize_compatibility_postures",
    "normalize_compliance_tags",
    "normalize_drift_dimensions",
    "normalize_identity_scopes",
    "normalize_bias_audit_dimensions",
    "normalize_purpose_drift_dimensions",
    "resolve_effective_ir_behavioral_profile",
    "resolve_effective_ir_compatibility_profile",
    "resolve_effective_ir_ethical_profile",
    "resolve_effective_ir_forensics_profile",
    "resolve_effective_ir_governance_profile",
    "resolve_effective_ir_identity_profile",
    "resolve_effective_ir_lifecycle_profile",
    "validate_chord_load_behavioral_metadata",
    "validate_chord_load_compatibility_metadata",
    "validate_chord_load_ethical_metadata",
    "validate_chord_load_forensics_metadata",
    "validate_chord_load_governance_metadata",
    "validate_chord_load_lifecycle_metadata",
    "validate_chord_load_metadata",
    "validate_effective_ir_behavioral_metadata",
    "validate_effective_ir_compatibility_metadata",
    "validate_effective_ir_ethical_metadata",
    "validate_effective_ir_forensics_metadata",
    "validate_effective_ir_governance_metadata",
    "validate_effective_ir_lifecycle_metadata",
    "validate_effective_ir_metadata",
    "validate_posture_compatibility_declarations",
    "CompatibilityRule",
    "EffectiveIRPostureResolution",
    "PostureModelBinding",
    "ValidationRule",
    "resolve_effective_ir_posture_profile",
    "validate_chord_load_posture_metadata",
    "validate_effective_ir_posture_metadata",
]
