"""
Provider Certification Engine — CEIT-2.8.6
Handles provider certificate validation, chain verification, status management,
and certification decision tracking.
"""

from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Set, Tuple
import uuid
import hashlib
import hmac
import json

from chorais.providers.certification_models import (
    ProviderType, CertificateScope, CertificateStatus, CertificateTrustLevel,
    ProviderCertificate, ProviderCertificationChain, ProviderCertificationMetrics,
    ProviderCertificationStatus, ProviderCertificationDecision, ProviderCertificateMetadata,
)


class ProviderCertificationEngine:
    """Engine for provider certification management."""
    
    def __init__(self):
        """Initialize certification engine."""
        self.certificates: Dict[str, ProviderCertificate] = {}
        self.certificate_chains: Dict[str, ProviderCertificationChain] = {}
        self.certification_decisions: Dict[str, List[ProviderCertificationDecision]] = {}
        self.revocation_list: Set[str] = set()
        self.trust_scores: Dict[str, float] = {}
    
    def create_certificate(
        self,
        provider_id: str,
        provider_name: str,
        provider_type: ProviderType,
        certificate_scope: CertificateScope,
        issuer: str = "chorais-ca",
        validity_days: int = 365,
        metadata: Optional[Dict[str, str]] = None,
    ) -> ProviderCertificate:
        """Create new provider certificate."""
        # Callers may pass plain-string identifiers; coerce to the str-Enum members
        # so downstream `.value` access and enum-typed fields remain valid.
        provider_type = ProviderType(provider_type)
        certificate_scope = CertificateScope(certificate_scope)
        certificate_id = f"cert_{uuid.uuid4().hex[:16]}"
        now = datetime.now(timezone.utc).isoformat() + "Z"
        # isoformat() already carries +00:00 for tz-aware datetimes; appending "Z"
        # would produce a nonstandard suffix that breaks fromisoformat parsing.
        expires_at = (datetime.now(timezone.utc) + timedelta(days=validity_days)).isoformat()
        
        # Generate signature
        public_key_id = f"key_{uuid.uuid4().hex[:12]}"
        signature_data = f"{certificate_id}_{provider_id}_{certificate_scope.value}_{now}"
        signature = hmac.new(
            b"chorais-cert-secret",
            signature_data.encode(),
            hashlib.sha256
        ).hexdigest()
        
        certificate = ProviderCertificate(
            certificate_id=certificate_id,
            provider_id=provider_id,
            provider_name=provider_name,
            provider_type=provider_type,
            certificate_scope=certificate_scope,
            # Certificates are valid from issuance; validate_certificate gates on
            # expiry and revocation, matching create_runtime_certificate semantics.
            certificate_status=CertificateStatus.ACTIVE,
            certificate_expiry=expires_at,
            issued_at=now,
            issuer=issuer,
            public_key_id=public_key_id,
            certificate_chain=[certificate_id],
            signature=signature,
            metadata=metadata or {},
            validation_metadata={},
        )
        
        self.certificates[certificate_id] = certificate
        return certificate
    
    def validate_certificate(
        self,
        certificate_id: str,
        validation_data: Optional[Dict[str, str]] = None,
    ) -> Tuple[bool, str]:
        """Validate provider certificate against determinism/safety/routing criteria."""
        if certificate_id not in self.certificates:
            return False, "Certificate not found"
        
        if certificate_id in self.revocation_list:
            return False, "Certificate has been revoked"
        
        certificate = self.certificates[certificate_id]
        
        # Check expiry
        expires_at = datetime.fromisoformat(certificate.certificate_expiry.replace("Z", "+00:00"))
        if datetime.now(timezone.utc) > expires_at:
            return False, "Certificate has expired"
        
        # Verify signature
        signature_data = f"{certificate_id}_{certificate.provider_id}_{certificate.certificate_scope.value}_{certificate.issued_at}"
        expected_signature = hmac.new(
            b"chorais-cert-secret",
            signature_data.encode(),
            hashlib.sha256
        ).hexdigest()
        
        if certificate.signature != expected_signature:
            return False, "Certificate signature is invalid"
        
        return True, "Certificate is valid"
    
    def verify_certification_chain(
        self,
        provider_id: str,
        certificate_ids: List[str],
    ) -> Tuple[bool, str]:
        """Verify certificate chain from root to leaf."""
        if not certificate_ids:
            return False, "Empty certificate chain"
        
        # Verify each certificate in chain
        for cert_id in certificate_ids:
            valid, reason = self.validate_certificate(cert_id, {})
            if not valid:
                return False, f"Chain validation failed at {cert_id}: {reason}"
        
        # Verify chain order (all must belong to same provider)
        for cert_id in certificate_ids:
            if cert_id not in self.certificates:
                return False, f"Certificate {cert_id} not found in chain"
            cert = self.certificates[cert_id]
            if cert.provider_id != provider_id:
                return False, f"Certificate {cert_id} belongs to different provider"
        
        return True, "Certificate chain is valid"
    
    def create_certification_decision(
        self,
        provider_id: str,
        decision: str,  # "approved", "rejected", "pending", "revoked"
        reason: str,
        scopes_certified: List[CertificateScope],
        certified_by: str,
        validity_days: int = 365,
        revocation_reason: Optional[str] = None,
    ) -> ProviderCertificationDecision:
        """Create certification decision for provider."""
        now = datetime.now(timezone.utc).isoformat() + "Z"
        
        cert_decision = ProviderCertificationDecision(
            provider_id=provider_id,
            decision=decision,
            reason=reason,
            timestamp_utc=now,
            certified_by=certified_by,
            scopes_certified=scopes_certified,
            validity_period_days=validity_days,
            revocation_reason=revocation_reason,
        )
        
        if provider_id not in self.certification_decisions:
            self.certification_decisions[provider_id] = []
        
        self.certification_decisions[provider_id].append(cert_decision)
        
        # Update trust score
        if decision == "approved":
            self.trust_scores[provider_id] = min(100.0, self.trust_scores.get(provider_id, 50.0) + 10.0)
        elif decision == "rejected":
            self.trust_scores[provider_id] = max(0.0, self.trust_scores.get(provider_id, 50.0) - 20.0)
        elif decision == "revoked":
            self.trust_scores[provider_id] = max(0.0, self.trust_scores.get(provider_id, 50.0) - 30.0)
        
        return cert_decision
    
    def get_certification_status(
        self,
        provider_id: str,
    ) -> Optional[ProviderCertificationStatus]:
        """Get complete certification status for provider."""
        # Find active certificates for provider
        active_certs = [
            cert for cert in self.certificates.values()
            if cert.provider_id == provider_id
            and cert.certificate_status == CertificateStatus.ACTIVE
            and cert.certificate_id not in self.revocation_list
        ]
        
        if not active_certs:
            return None
        
        # Determine overall status
        provider = active_certs[0]
        now = datetime.now(timezone.utc)
        
        overall_status = CertificateStatus.ACTIVE
        if all(
            datetime.fromisoformat(cert.certificate_expiry.replace("Z", "+00:00")) < now
            for cert in active_certs
        ):
            overall_status = CertificateStatus.EXPIRED
        
        # Determine trust level
        trust_score = self.trust_scores.get(provider_id, 50.0)
        if trust_score >= 90:
            trust_level = CertificateTrustLevel.HIGHLY_TRUSTED
        elif trust_score >= 70:
            trust_level = CertificateTrustLevel.TRUSTED
        elif trust_score >= 50:
            trust_level = CertificateTrustLevel.PROVISIONAL
        else:
            trust_level = CertificateTrustLevel.UNTRUSTED
        
        # Calculate metrics
        total_certs = len([c for c in self.certificates.values() if c.provider_id == provider_id])
        active_count = len(active_certs)
        expired_count = len([
            c for c in self.certificates.values()
            if c.provider_id == provider_id and c.certificate_status == CertificateStatus.EXPIRED
        ])
        revoked_count = len([
            c for c in self.certificates.values()
            if c.provider_id == provider_id and c.certificate_id in self.revocation_list
        ])
        
        metrics = ProviderCertificationMetrics(
            provider_id=provider_id,
            total_certificates=total_certs,
            active_certificates=active_count,
            expired_certificates=expired_count,
            revoked_certificates=revoked_count,
            total_scopes_certified=len(set(c.certificate_scope for c in active_certs)),
            certification_score=trust_score,
            last_certified_at=max(c.issued_at for c in active_certs),
            next_review_date=(
                datetime.now(timezone.utc) + timedelta(days=90)
            ).isoformat() + "Z",
        )
        
        # Get certification decision
        decisions = self.certification_decisions.get(provider_id, [])
        certified_at = decisions[-1].timestamp_utc if decisions and decisions[-1].decision == "approved" else None
        expires_at = active_certs[0].certificate_expiry if active_certs else None
        
        return ProviderCertificationStatus(
            provider_id=provider_id,
            provider_name=provider.provider_name,
            provider_type=provider.provider_type,
            overall_status=overall_status,
            trust_level=trust_level,
            active_certificates=active_certs,
            certification_chain=None,  # Could be populated from chain data
            metrics=metrics,
            last_updated=datetime.now(timezone.utc).isoformat() + "Z",
            certified_at=certified_at,
            expires_at=expires_at,
        )
    
    def revoke_certificate(self, certificate_id: str, reason: str) -> bool:
        """Revoke provider certificate."""
        if certificate_id not in self.certificates:
            return False
        
        self.revocation_list.add(certificate_id)
        
        # Update trust score
        cert = self.certificates[certificate_id]
        self.trust_scores[cert.provider_id] = max(
            0.0,
            self.trust_scores.get(cert.provider_id, 50.0) - 25.0
        )
        
        return True


# Global singleton
_certification_engine: Optional[ProviderCertificationEngine] = None

def get_certification_engine() -> ProviderCertificationEngine:
    """Get global certification engine."""
    global _certification_engine
    if _certification_engine is None:
        _certification_engine = ProviderCertificationEngine()
    return _certification_engine
