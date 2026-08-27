"""
Provider Governance Models — CEIT-2.8.6
Frozen dataclasses for provider trust, posture, capabilities, compliance,
governance decisions, and governance history.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Optional, Set
from enum import Enum
import json


class ProviderPosture(str, Enum):
    """Provider security posture."""
    UNKNOWN = "unknown"
    INSECURE = "insecure"
    BASIC = "basic"
    HARDENED = "hardened"
    HIGHEST = "highest"


class ProviderTrustRank(str, Enum):
    """Provider trust ranking."""
    UNVERIFIED = "unverified"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ComplianceStatus(str, Enum):
    """Compliance with policies."""
    UNKNOWN = "unknown"
    COMPLIANT = "compliant"
    PARTIALLY_COMPLIANT = "partially_compliant"
    NON_COMPLIANT = "non_compliant"
    SUSPENDED = "suspended"


@dataclass(frozen=True)
class ProviderCapability:
    """Provider capability declaration."""
    capability_id: str
    name: str
    description: str
    version: str
    required_scopes: List[str]
    supported_models: List[str]
    performance_tier: str  # basic, standard, premium
    availability_sla: float  # 0-100%
    max_concurrent_requests: int
    rate_limit_requests_per_minute: int
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class ProviderComplianceMetrics:
    """Provider compliance metrics."""
    provider_id: str
    policy_compliance_percent: float  # 0-100%
    safety_violations_count: int
    performance_violations_count: int
    availability_violations_count: int
    total_violations: int
    compliance_status: ComplianceStatus
    last_audit_date: str
    next_audit_date: str
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = asdict(self)
        data['compliance_status'] = self.compliance_status.value
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderGovernanceDecision:
    """Governance decision for provider."""
    decision_id: str
    provider_id: str
    decision_type: str  # approval, suspension, revocation, capability_restriction
    reason: str
    made_by: str  # User/role making decision
    timestamp_utc: str
    effective_date: str
    expiration_date: Optional[str]
    metadata: Dict[str, str] = field(default_factory=dict)
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class ProviderGovernanceStatus:
    """Complete governance status for provider."""
    provider_id: str
    provider_name: str
    trust_rank: ProviderTrustRank
    posture: ProviderPosture
    compliance_status: ComplianceStatus
    capabilities: List[ProviderCapability]
    compliance_metrics: ProviderComplianceMetrics
    active_restrictions: List[str]  # List of applied restrictions
    governance_decisions: List[ProviderGovernanceDecision]
    last_updated: str
    is_active: bool
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = {
            'provider_id': self.provider_id,
            'provider_name': self.provider_name,
            'trust_rank': self.trust_rank.value,
            'posture': self.posture.value,
            'compliance_status': self.compliance_status.value,
            'capabilities': [json.loads(c.to_json()) for c in self.capabilities],
            'compliance_metrics': json.loads(self.compliance_metrics.to_json()),
            'active_restrictions': sorted(self.active_restrictions),
            'governance_decisions': [json.loads(d.to_json()) for d in self.governance_decisions],
            'last_updated': self.last_updated,
            'is_active': self.is_active,
        }
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderGovernancePolicy:
    """Governance policy for providers."""
    policy_id: str
    policy_name: str
    policy_version: str
    applicable_to: List[str]  # Provider types this applies to
    required_posture: ProviderPosture
    required_compliance_percent: float
    max_violations_allowed: int
    audit_frequency_days: int
    created_at: str
    last_modified_at: str
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = asdict(self)
        data['required_posture'] = self.required_posture.value
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderGovernanceAudit:
    """Governance audit record for provider."""
    audit_id: str
    provider_id: str
    audit_date: str
    auditor: str
    findings: List[str]
    compliance_score: float
    violations_found: int
    recommendations: List[str]
    status: str  # "passed", "failed", "passed_with_exceptions"
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)
