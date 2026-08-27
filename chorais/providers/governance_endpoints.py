"""
Provider Governance Endpoints — CEIT-2.8.6
REST API for provider governance with RBAC enforcement.
"""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from typing import List, Optional, Dict

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import get_current_envelope, SecurityEnvelopeRequest

from chorais.providers.governance import get_governance_engine


router = APIRouter(prefix="/api/providers/governance", tags=["provider_governance"])


# Request/Response Models
class RegisterProviderRequest(BaseModel):
    """Request to register provider for governance."""
    provider_id: str
    provider_name: str
    provider_type: str


class GovernanceDecisionRequest(BaseModel):
    """Request to make governance decision."""
    provider_id: str
    decision_type: str  # approval, suspension, revocation, capability_restriction
    reason: str
    expiration_days: Optional[int] = None
    metadata: Optional[Dict[str, str]] = None


class PostureAssessmentRequest(BaseModel):
    """Request to assess provider posture."""
    provider_id: str
    security_score: float
    hardening_level: str


class ViolationReportRequest(BaseModel):
    """Request to report compliance violation."""
    provider_id: str
    violation_type: str  # safety, performance, availability
    severity: str
    description: str


class AuditRequest(BaseModel):
    """Request to conduct provider audit."""
    provider_id: str
    findings: List[str]
    compliance_score: float
    violations_found: int
    recommendations: List[str]


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_provider(
    request: RegisterProviderRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Register provider for governance.
    
    Requires: provider:governance:write permission
    """
    enforce_permission(envelope, "provider:governance:write")
    
    engine = get_governance_engine()
    
    # Register with empty capabilities initially
    status_obj = engine.register_provider(
        provider_id=request.provider_id,
        provider_name=request.provider_name,
        capabilities=[],
    )
    
    return {
        "provider_id": status_obj.provider_id,
        "provider_name": status_obj.provider_name,
        "trust_rank": status_obj.trust_rank.value,
        "posture": status_obj.posture.value,
        "is_active": status_obj.is_active,
    }


@router.post("/decisions", status_code=status.HTTP_201_CREATED)
async def make_governance_decision(
    request: GovernanceDecisionRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Make governance decision for provider.
    
    Requires: provider:governance:approve permission
    """
    enforce_permission(envelope, "provider:governance:approve")
    
    engine = get_governance_engine()
    
    decision = engine.make_governance_decision(
        provider_id=request.provider_id,
        decision_type=request.decision_type,
        reason=request.reason,
        made_by=envelope.user_id,
        expiration_days=request.expiration_days,
        metadata=request.metadata,
    )
    
    return {
        "decision_id": decision.decision_id,
        "provider_id": decision.provider_id,
        "decision_type": decision.decision_type,
        "reason": decision.reason,
        "timestamp_utc": decision.timestamp_utc,
        "effective_date": decision.effective_date,
        "expiration_date": decision.expiration_date,
    }


@router.post("/posture/assess", status_code=status.HTTP_201_CREATED)
async def assess_posture(
    request: PostureAssessmentRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Assess provider security posture.
    
    Requires: provider:governance:assess permission
    """
    enforce_permission(envelope, "provider:governance:assess")
    
    engine = get_governance_engine()
    
    posture = engine.assess_provider_posture(
        provider_id=request.provider_id,
        security_score=request.security_score,
        hardening_level=request.hardening_level,
    )
    
    return {
        "provider_id": request.provider_id,
        "posture": posture.value,
        "security_score": request.security_score,
        "hardening_level": request.hardening_level,
    }


@router.post("/compliance/violation", status_code=status.HTTP_201_CREATED)
async def report_violation(
    request: ViolationReportRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Report compliance violation for provider.
    
    Requires: provider:compliance:report permission
    """
    enforce_permission(envelope, "provider:compliance:report")
    
    engine = get_governance_engine()
    
    engine.record_violation(
        provider_id=request.provider_id,
        violation_type=request.violation_type,
        severity=request.severity,
    )
    
    return {
        "provider_id": request.provider_id,
        "violation_type": request.violation_type,
        "severity": request.severity,
        "recorded_at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat() + "Z",
    }


@router.post("/audit", status_code=status.HTTP_201_CREATED)
async def conduct_audit(
    request: AuditRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Conduct governance audit for provider.
    
    Requires: provider:audit:conduct permission
    """
    enforce_permission(envelope, "provider:audit:conduct")
    
    engine = get_governance_engine()
    
    audit = engine.conduct_audit(
        provider_id=request.provider_id,
        auditor=envelope.user_id,
        findings=request.findings,
        compliance_score=request.compliance_score,
        violations_found=request.violations_found,
        recommendations=request.recommendations,
    )
    
    return {
        "audit_id": audit.audit_id,
        "provider_id": audit.provider_id,
        "audit_date": audit.audit_date,
        "compliance_score": audit.compliance_score,
        "status": audit.status,
        "violations_found": audit.violations_found,
    }


@router.get("/providers/{provider_id}/status")
async def get_governance_status(
    provider_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Get provider governance status.
    
    Requires: provider:governance:read permission
    """
    enforce_permission(envelope, "provider:governance:read")
    
    engine = get_governance_engine()
    
    status_obj = engine.get_provider_governance_status(provider_id)
    
    if not status_obj:
        return {"error": f"Provider {provider_id} not registered"}
    
    return {
        "provider_id": status_obj.provider_id,
        "provider_name": status_obj.provider_name,
        "trust_rank": status_obj.trust_rank.value,
        "posture": status_obj.posture.value,
        "compliance_status": status_obj.compliance_status.value,
        "compliance_score": status_obj.compliance_metrics.policy_compliance_percent,
        "total_violations": status_obj.compliance_metrics.total_violations,
        "last_updated": status_obj.last_updated,
        "is_active": status_obj.is_active,
    }


@router.get("/providers/{provider_id}/audit-history")
async def get_audit_history(
    provider_id: str,
    limit: int = 10,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Get provider audit history.
    
    Requires: provider:audit:read permission
    """
    enforce_permission(envelope, "provider:audit:read")
    
    engine = get_governance_engine()
    
    audits = engine.audit_records.get(provider_id, [])
    
    return {
        "provider_id": provider_id,
        "audits": [
            {
                "audit_id": a.audit_id,
                "audit_date": a.audit_date,
                "compliance_score": a.compliance_score,
                "status": a.status,
                "violations_found": a.violations_found,
            }
            for a in audits[-limit:]
        ],
        "total_audits": len(audits),
    }


@router.get("/stats")
async def get_governance_stats(
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Get governance statistics.
    
    Requires: provider:governance:read permission
    """
    enforce_permission(envelope, "provider:governance:read")
    
    engine = get_governance_engine()
    
    providers = list(engine.provider_states.values())
    
    stats = {
        "total_providers": len(providers),
        "active_providers": len([p for p in providers if p.is_active]),
        "providers_by_trust_rank": {
            "unverified": len([p for p in providers if p.trust_rank.value == "unverified"]),
            "low": len([p for p in providers if p.trust_rank.value == "low"]),
            "medium": len([p for p in providers if p.trust_rank.value == "medium"]),
            "high": len([p for p in providers if p.trust_rank.value == "high"]),
            "critical": len([p for p in providers if p.trust_rank.value == "critical"]),
        },
        "compliance_status_distribution": {
            "compliant": len([p for p in providers if p.compliance_status.value == "compliant"]),
            "partially_compliant": len([p for p in providers if p.compliance_status.value == "partially_compliant"]),
            "non_compliant": len([p for p in providers if p.compliance_status.value == "non_compliant"]),
        },
    }
    
    return stats
