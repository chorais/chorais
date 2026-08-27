"""
Provider Certification Endpoints — CEIT-2.8.6
REST API for provider certificate management with RBAC enforcement.
"""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel
from typing import List, Optional, Dict

from chorais.web.rbac.enforcer import enforce_permission
from chorais.web.security.envelope import get_current_envelope, SecurityEnvelopeRequest

from chorais.providers.certification_adapter import (
    ProviderCertificationAdapter,
    CertificationMetadataBuilder,
)


router = APIRouter(prefix="/api/providers/certification", tags=["provider_certification"])


# Request/Response Models
class CreateCertificateRequest(BaseModel):
    """Request to create provider certificate."""
    provider_id: str
    provider_name: str
    provider_type: str  # internal, external, cloud, partner
    scopes: List[str]  # determinism, safety, routing, schema, fastlane, etc.
    issuer: str = "chorais-ca"
    validity_days: int = 365
    metadata: Optional[Dict[str, str]] = None


class CertifyProviderRequest(BaseModel):
    """Request to certify provider."""
    provider_id: str
    scopes: List[str]
    decision: str  # "approved", "rejected", "pending"
    reason: str
    validity_days: int = 365


class VerifyChainRequest(BaseModel):
    """Request to verify certificate chain."""
    provider_id: str
    certificate_ids: List[str]


class RevokeCertificateRequest(BaseModel):
    """Request to revoke certificate."""
    certificate_id: str
    reason: str


class CertificateResponse(BaseModel):
    """Provider certificate response."""
    certificate_id: str
    provider_id: str
    provider_name: str
    certificate_scope: str
    certificate_status: str
    issued_at: str
    expires_at: str


@router.post("/certificates", status_code=status.HTTP_201_CREATED)
async def create_certificate(
    request: CreateCertificateRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Create new provider certificate.
    
    Requires: provider:certificate:create permission
    """
    enforce_permission(envelope, "provider:certificate:create")
    
    cert = await ProviderCertificationAdapter.create_provider_certificate(
        provider_id=request.provider_id,
        provider_name=request.provider_name,
        provider_type=request.provider_type,
        scopes=request.scopes,
        issuer=request.issuer,
        validity_days=request.validity_days,
        metadata=request.metadata,
    )
    
    return CertificateResponse(
        certificate_id=cert.certificate_id,
        provider_id=cert.provider_id,
        provider_name=cert.provider_name,
        certificate_scope=cert.certificate_scope.value,
        certificate_status=cert.certificate_status.value,
        issued_at=cert.issued_at,
        expires_at=cert.certificate_expiry,
    )


@router.get("/certificates/{certificate_id}/validate")
async def validate_certificate(
    certificate_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Validate provider certificate.
    
    Requires: provider:certificate:read permission
    """
    enforce_permission(envelope, "provider:certificate:read")
    
    result = await ProviderCertificationAdapter.validate_provider_certificate(
        certificate_id=certificate_id,
    )
    
    return result


@router.post("/certificates/verify-chain")
async def verify_chain(
    request: VerifyChainRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Verify provider certificate chain.
    
    Requires: provider:certificate:read permission
    """
    enforce_permission(envelope, "provider:certificate:read")
    
    result = await ProviderCertificationAdapter.verify_provider_chain(
        provider_id=request.provider_id,
        certificate_ids=request.certificate_ids,
    )
    
    return result


@router.post("/certify", status_code=status.HTTP_201_CREATED)
async def certify_provider(
    request: CertifyProviderRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Make provider certification decision.
    
    Requires: provider:certification:approve permission
    """
    enforce_permission(envelope, "provider:certification:approve")
    
    decision = await ProviderCertificationAdapter.certify_provider(
        provider_id=request.provider_id,
        scopes=request.scopes,
        decision=request.decision,
        reason=request.reason,
        certified_by=envelope.user_id,
        validity_days=request.validity_days,
    )
    
    return {
        "provider_id": decision.provider_id,
        "decision": decision.decision,
        "reason": decision.reason,
        "scopes_certified": [s.value for s in decision.scopes_certified],
        "timestamp_utc": decision.timestamp_utc,
        "certified_by": decision.certified_by,
    }


@router.get("/providers/{provider_id}/status")
async def get_certification_status(
    provider_id: str,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Get provider certification status.
    
    Requires: provider:certificate:read permission
    """
    enforce_permission(envelope, "provider:certificate:read")
    
    status = await ProviderCertificationAdapter.get_provider_certification_status(
        provider_id=provider_id,
    )
    
    if not status:
        return {"error": f"No certification status found for provider {provider_id}"}
    
    return status


@router.post("/certificates/{certificate_id}/revoke")
async def revoke_certificate(
    certificate_id: str,
    request: RevokeCertificateRequest,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Revoke provider certificate.
    
    Requires: provider:certificate:revoke permission
    """
    enforce_permission(envelope, "provider:certificate:revoke")
    
    result = await ProviderCertificationAdapter.revoke_provider_certificate(
        certificate_id=certificate_id,
        reason=request.reason,
    )
    
    return result


@router.get("/certificates")
async def list_certificates(
    provider_id: Optional[str] = None,
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    List provider certificates.
    
    Requires: provider:certificate:read permission
    """
    enforce_permission(envelope, "provider:certificate:read")
    
    certs = await ProviderCertificationAdapter.get_all_provider_certificates(
        provider_id=provider_id,
    )
    
    return {
        "certificates": certs,
        "total_count": len(certs),
    }


@router.get("/stats")
async def get_certification_stats(
    envelope: SecurityEnvelopeRequest = Depends(get_current_envelope),
):
    """
    Get provider certification statistics.
    
    Requires: provider:certificate:read permission
    """
    enforce_permission(envelope, "provider:certificate:read")
    
    certs = await ProviderCertificationAdapter.get_all_provider_certificates()
    
    # Aggregate statistics
    stats = {
        "total_certificates": len(certs),
        "active_certificates": len([c for c in certs if c["certificate_status"] == "active"]),
        "expired_certificates": len([c for c in certs if c["certificate_status"] == "expired"]),
        "revoked_certificates": len([c for c in certs if c["certificate_status"] == "revoked"]),
        "scopes_represented": len(set(c["certificate_scope"] for c in certs)),
        "providers_certified": len(set(c["provider_id"] for c in certs)),
    }
    
    return stats
