"""
Provider Governance Engine — CEIT-2.8.6
Handles provider governance decisions, trust ranking, posture assessment,
and compliance tracking.
"""

from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Set
import uuid

from chorais.providers.governance_models import (
    ProviderPosture, ProviderTrustRank, ComplianceStatus,
    ProviderCapability, ProviderComplianceMetrics, ProviderGovernanceDecision,
    ProviderGovernanceStatus, ProviderGovernancePolicy, ProviderGovernanceAudit,
)


class ProviderGovernanceEngine:
    """Engine for provider governance management."""
    
    def __init__(self):
        """Initialize governance engine."""
        self.provider_states: Dict[str, ProviderGovernanceStatus] = {}
        self.governance_decisions: Dict[str, List[ProviderGovernanceDecision]] = {}
        self.compliance_metrics: Dict[str, ProviderComplianceMetrics] = {}
        self.audit_records: Dict[str, List[ProviderGovernanceAudit]] = {}
        self.policies: Dict[str, ProviderGovernancePolicy] = {}
        self.trust_scores: Dict[str, float] = {}
        self.posture_scores: Dict[str, float] = {}
    
    def create_governance_policy(
        self,
        policy_name: str,
        applicable_to: List[str],
        required_posture: str,
        required_compliance_percent: float,
        max_violations_allowed: int,
        audit_frequency_days: int,
    ) -> ProviderGovernancePolicy:
        """Create new governance policy."""
        policy_id = f"policy_{uuid.uuid4().hex[:12]}"
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        policy = ProviderGovernancePolicy(
            policy_id=policy_id,
            policy_name=policy_name,
            policy_version="1.0",
            applicable_to=applicable_to,
            required_posture=ProviderPosture(required_posture),
            required_compliance_percent=required_compliance_percent,
            max_violations_allowed=max_violations_allowed,
            audit_frequency_days=audit_frequency_days,
            created_at=now,
            last_modified_at=now,
        )
        
        self.policies[policy_id] = policy
        return policy
    
    def register_provider(
        self,
        provider_id: str,
        provider_name: str,
        capabilities: List[ProviderCapability],
    ) -> ProviderGovernanceStatus:
        """Register provider in governance system."""
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        # Initialize compliance metrics
        metrics = ProviderComplianceMetrics(
            provider_id=provider_id,
            policy_compliance_percent=0.0,
            safety_violations_count=0,
            performance_violations_count=0,
            availability_violations_count=0,
            total_violations=0,
            compliance_status=ComplianceStatus.UNKNOWN,
            last_audit_date=now,
            next_audit_date=(datetime.now(timezone.utc) + timedelta(days=90)).isoformat() + "Z",
        )
        
        self.compliance_metrics[provider_id] = metrics
        self.trust_scores[provider_id] = 50.0  # Initial trust score
        self.posture_scores[provider_id] = 0.0  # No posture yet
        
        # Create status
        status = ProviderGovernanceStatus(
            provider_id=provider_id,
            provider_name=provider_name,
            trust_rank=ProviderTrustRank.UNVERIFIED,
            posture=ProviderPosture.UNKNOWN,
            compliance_status=ComplianceStatus.UNKNOWN,
            capabilities=capabilities,
            compliance_metrics=metrics,
            active_restrictions=[],
            governance_decisions=[],
            last_updated=now,
            is_active=True,
        )
        
        self.provider_states[provider_id] = status
        return status
    
    def make_governance_decision(
        self,
        provider_id: str,
        decision_type: str,  # approval, suspension, revocation, capability_restriction
        reason: str,
        made_by: str,
        expiration_days: Optional[int] = None,
        metadata: Optional[Dict[str, str]] = None,
    ) -> ProviderGovernanceDecision:
        """Make governance decision for provider."""
        decision_id = f"decision_{uuid.uuid4().hex[:12]}"
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        expiration = None
        if expiration_days:
            expiration = (datetime.now(timezone.utc) + timedelta(days=expiration_days)).isoformat() + "Z"
        
        decision = ProviderGovernanceDecision(
            decision_id=decision_id,
            provider_id=provider_id,
            decision_type=decision_type,
            reason=reason,
            made_by=made_by,
            timestamp_utc=now,
            effective_date=now,
            expiration_date=expiration,
            metadata=metadata or {},
        )
        
        if provider_id not in self.governance_decisions:
            self.governance_decisions[provider_id] = []
        
        self.governance_decisions[provider_id].append(decision)
        
        # Update trust score based on decision
        if decision_type == "approval":
            self.trust_scores[provider_id] = min(100.0, self.trust_scores.get(provider_id, 50.0) + 15.0)
        elif decision_type == "suspension":
            self.trust_scores[provider_id] = max(0.0, self.trust_scores.get(provider_id, 50.0) - 30.0)
        elif decision_type == "revocation":
            self.trust_scores[provider_id] = 0.0
        
        return decision
    
    def assess_provider_posture(
        self,
        provider_id: str,
        security_score: float,
        hardening_level: str,
    ) -> ProviderPosture:
        """Assess provider security posture."""
        if security_score < 20:
            posture = ProviderPosture.INSECURE
        elif security_score < 40:
            posture = ProviderPosture.BASIC
        elif security_score < 70:
            posture = ProviderPosture.HARDENED
        else:
            posture = ProviderPosture.HIGHEST
        
        self.posture_scores[provider_id] = security_score
        return posture
    
    def record_violation(
        self,
        provider_id: str,
        violation_type: str,  # safety, performance, availability
        severity: str,
    ) -> None:
        """Record compliance violation for provider."""
        if provider_id not in self.compliance_metrics:
            return
        
        metrics = self.compliance_metrics[provider_id]
        
        # Create updated metrics with violation recorded
        updated_metrics = ProviderComplianceMetrics(
            provider_id=metrics.provider_id,
            policy_compliance_percent=max(0.0, metrics.policy_compliance_percent - 5.0),
            safety_violations_count=metrics.safety_violations_count + (1 if violation_type == "safety" else 0),
            performance_violations_count=metrics.performance_violations_count + (1 if violation_type == "performance" else 0),
            availability_violations_count=metrics.availability_violations_count + (1 if violation_type == "availability" else 0),
            total_violations=metrics.total_violations + 1,
            compliance_status=ComplianceStatus.NON_COMPLIANT if metrics.total_violations > 5 else ComplianceStatus.PARTIALLY_COMPLIANT,
            last_audit_date=metrics.last_audit_date,
            next_audit_date=metrics.next_audit_date,
        )
        
        self.compliance_metrics[provider_id] = updated_metrics
    
    def conduct_audit(
        self,
        provider_id: str,
        auditor: str,
        findings: List[str],
        compliance_score: float,
        violations_found: int,
        recommendations: List[str],
    ) -> ProviderGovernanceAudit:
        """Conduct governance audit for provider."""
        audit_id = f"audit_{uuid.uuid4().hex[:12]}"
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        status = "passed" if compliance_score >= 80 else "failed"
        if 70 <= compliance_score < 80:
            status = "passed_with_exceptions"
        
        audit = ProviderGovernanceAudit(
            audit_id=audit_id,
            provider_id=provider_id,
            audit_date=now,
            auditor=auditor,
            findings=findings,
            compliance_score=compliance_score,
            violations_found=violations_found,
            recommendations=recommendations,
            status=status,
        )
        
        if provider_id not in self.audit_records:
            self.audit_records[provider_id] = []
        
        self.audit_records[provider_id].append(audit)
        
        # Update compliance metrics based on audit
        if provider_id in self.compliance_metrics:
            old_metrics = self.compliance_metrics[provider_id]
            updated_metrics = ProviderComplianceMetrics(
                provider_id=old_metrics.provider_id,
                policy_compliance_percent=compliance_score,
                safety_violations_count=old_metrics.safety_violations_count,
                performance_violations_count=old_metrics.performance_violations_count,
                availability_violations_count=old_metrics.availability_violations_count,
                total_violations=violations_found,
                compliance_status=ComplianceStatus.COMPLIANT if status == "passed" else ComplianceStatus.PARTIALLY_COMPLIANT,
                last_audit_date=now,
                next_audit_date=(datetime.now(timezone.utc) + timedelta(days=90)).isoformat() + "Z",
            )
            self.compliance_metrics[provider_id] = updated_metrics
        
        return audit
    
    def get_provider_governance_status(
        self,
        provider_id: str,
    ) -> Optional[ProviderGovernanceStatus]:
        """Get provider governance status."""
        if provider_id not in self.provider_states:
            return None
        
        status = self.provider_states[provider_id]
        
        # Determine trust rank
        trust_score = self.trust_scores.get(provider_id, 50.0)
        if trust_score >= 90:
            trust_rank = ProviderTrustRank.CRITICAL
        elif trust_score >= 70:
            trust_rank = ProviderTrustRank.HIGH
        elif trust_score >= 50:
            trust_rank = ProviderTrustRank.MEDIUM
        elif trust_score >= 20:
            trust_rank = ProviderTrustRank.LOW
        else:
            trust_rank = ProviderTrustRank.UNVERIFIED
        
        # Determine posture
        posture_score = self.posture_scores.get(provider_id, 0.0)
        if posture_score < 20:
            posture = ProviderPosture.INSECURE
        elif posture_score < 40:
            posture = ProviderPosture.BASIC
        elif posture_score < 70:
            posture = ProviderPosture.HARDENED
        else:
            posture = ProviderPosture.HIGHEST
        
        # Get latest metrics
        metrics = self.compliance_metrics.get(provider_id)
        if not metrics:
            metrics = ProviderComplianceMetrics(
                provider_id=provider_id,
                policy_compliance_percent=0.0,
                safety_violations_count=0,
                performance_violations_count=0,
                availability_violations_count=0,
                total_violations=0,
                compliance_status=ComplianceStatus.UNKNOWN,
                last_audit_date=datetime.now(timezone.utc).isoformat() + "Z",
                next_audit_date=(datetime.now(timezone.utc) + timedelta(days=90)).isoformat() + "Z",
            )
        
        # Get decisions
        decisions = self.governance_decisions.get(provider_id, [])
        
        return ProviderGovernanceStatus(
            provider_id=provider_id,
            provider_name=status.provider_name,
            trust_rank=trust_rank,
            posture=posture,
            compliance_status=metrics.compliance_status,
            capabilities=status.capabilities,
            compliance_metrics=metrics,
            active_restrictions=status.active_restrictions,
            governance_decisions=decisions,
            last_updated=datetime.now(timezone.utc).isoformat() + "Z",
            is_active=status.is_active,
        )


# Global singleton
_governance_engine: Optional[ProviderGovernanceEngine] = None

def get_governance_engine() -> ProviderGovernanceEngine:
    """Get global governance engine."""
    global _governance_engine
    if _governance_engine is None:
        _governance_engine = ProviderGovernanceEngine()
    return _governance_engine
