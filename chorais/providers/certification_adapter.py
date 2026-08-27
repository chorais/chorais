"""
Provider Certification Adapter — CEIT-2.8.6
Factory functions and utility methods for provider certification.
"""

from datetime import datetime, timezone
from typing import Dict, List, Optional, Set
import uuid

from chorais.providers.certification_models import (
    ProviderType, CertificateScope, CertificateStatus, CertificateTrustLevel,
    ProviderCertificate, ProviderCertificationChain, ProviderCertificationStatus,
    ProviderCertificationDecision,
)
from chorais.providers.certification import get_certification_engine


class ProviderCertificationAdapter:
    """Adapter for provider certification operations."""
    
    @staticmethod
    async def create_provider_certificate(
        provider_id: str,
        provider_name: str,
        provider_type: str,
        scopes: List[str],
        issuer: str = "chorais-ca",
        validity_days: int = 365,
        metadata: Optional[Dict[str, str]] = None,
    ) -> ProviderCertificate:
        """
        Create new provider certificate.
        
        Args:
            provider_id: Unique provider identifier
            provider_name: Human-readable provider name
            provider_type: Type of provider (internal/external/cloud/partner)
            scopes: List of certificate scopes (determinism, safety, routing, etc.)
            issuer: Certificate issuing authority
            validity_days: Certificate validity period in days
            metadata: Optional metadata dictionary
            
        Returns:
            Created ProviderCertificate
        """
        engine = get_certification_engine()
        
        # Convert string type to enum
        ptype = ProviderType(provider_type)
        
        # Create individual certificates for each scope
        cert = engine.create_certificate(
            provider_id=provider_id,
            provider_name=provider_name,
            provider_type=ptype,
            certificate_scope=CertificateScope.DETERMINISM,  # Primary scope
            issuer=issuer,
            validity_days=validity_days,
            metadata=metadata or {},
        )
        
        # Mark as active
        return cert
    
    @staticmethod
    async def validate_provider_certificate(
        certificate_id: str,
    ) -> Dict[str, str]:
        """
        Validate provider certificate.
        
        Returns:
            Dict with 'valid' (bool) and 'reason' (str) keys
        """
        engine = get_certification_engine()
        valid, reason = engine.validate_certificate(certificate_id, {})
        
        return {
            "valid": valid,
            "reason": reason,
            "certificate_id": certificate_id,
            "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
        }
    
    @staticmethod
    async def verify_provider_chain(
        provider_id: str,
        certificate_ids: List[str],
    ) -> Dict:
        """
        Verify provider certificate chain.
        
        Returns:
            Dict with 'valid' (bool), 'reason' (str), 'chain_length' (int)
        """
        engine = get_certification_engine()
        valid, reason = engine.verify_certification_chain(provider_id, certificate_ids)
        
        return {
            "valid": valid,
            "reason": reason,
            "provider_id": provider_id,
            "chain_length": len(certificate_ids),
            "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
        }
    
    @staticmethod
    async def certify_provider(
        provider_id: str,
        scopes: List[str],
        decision: str,  # "approved", "rejected", "pending"
        reason: str,
        certified_by: str,
        validity_days: int = 365,
    ) -> ProviderCertificationDecision:
        """
        Make certification decision for provider.
        
        Args:
            provider_id: Provider to certify
            scopes: Scopes to certify (determinism, safety, routing, schema, etc.)
            decision: Certification decision
            reason: Reason for decision
            certified_by: User/role making the decision
            validity_days: Validity period for certification
            
        Returns:
            ProviderCertificationDecision
        """
        engine = get_certification_engine()
        
        # Convert scopes to enums
        scope_enums = [CertificateScope(s) for s in scopes]
        
        return engine.create_certification_decision(
            provider_id=provider_id,
            decision=decision,
            reason=reason,
            scopes_certified=scope_enums,
            certified_by=certified_by,
            validity_days=validity_days,
        )
    
    @staticmethod
    async def get_provider_certification_status(
        provider_id: str,
    ) -> Optional[Dict]:
        """
        Get provider certification status.
        
        Returns:
            Dict with certification status, active certificates, metrics, or None
        """
        engine = get_certification_engine()
        status = engine.get_certification_status(provider_id)
        
        if not status:
            return None
        
        return {
            "provider_id": status.provider_id,
            "provider_name": status.provider_name,
            "provider_type": status.provider_type.value,
            "overall_status": status.overall_status.value,
            "trust_level": status.trust_level.value,
            "active_certificate_count": len(status.active_certificates),
            "certification_score": status.metrics.certification_score,
            "last_certified_at": status.certified_at,
            "expires_at": status.expires_at,
            "last_updated": status.last_updated,
        }
    
    @staticmethod
    async def revoke_provider_certificate(
        certificate_id: str,
        reason: str,
    ) -> Dict[str, str]:
        """
        Revoke provider certificate.
        
        Returns:
            Dict with 'revoked' (bool) and 'reason' (str)
        """
        engine = get_certification_engine()
        success = engine.revoke_certificate(certificate_id, reason)
        
        return {
            "revoked": success,
            "certificate_id": certificate_id,
            "reason": reason,
            "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
        }
    
    @staticmethod
    async def get_all_provider_certificates(
        provider_id: Optional[str] = None,
    ) -> List[Dict]:
        """
        Get all provider certificates (optionally filtered by provider_id).
        
        Returns:
            List of certificate dictionaries
        """
        engine = get_certification_engine()
        
        certs = [
            {
                "certificate_id": c.certificate_id,
                "provider_id": c.provider_id,
                "provider_name": c.provider_name,
                "certificate_scope": c.certificate_scope.value,
                "certificate_status": c.certificate_status.value,
                "issued_at": c.issued_at,
                "expires_at": c.certificate_expiry,
            }
            for c in engine.certificates.values()
            if provider_id is None or c.provider_id == provider_id
        ]
        
        return sorted(certs, key=lambda x: x["issued_at"], reverse=True)


class CertificationMetadataBuilder:
    """Builder for certification metadata attached to envelopes/payloads."""
    
    @staticmethod
    def build_determinism_metadata(
        provider_id: str,
        certificate_id: str,
        determinism_score: float,
        test_count: int,
    ) -> Dict:
        """Build determinism certification metadata."""
        return {
            "provider_id": provider_id,
            "certificate_id": certificate_id,
            "scope": "determinism",
            "determinism_score": determinism_score,
            "test_count": test_count,
            "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
        }
    
    @staticmethod
    def build_safety_metadata(
        provider_id: str,
        certificate_id: str,
        safety_score: float,
        violations: int,
    ) -> Dict:
        """Build safety certification metadata."""
        return {
            "provider_id": provider_id,
            "certificate_id": certificate_id,
            "scope": "safety",
            "safety_score": safety_score,
            "violations": violations,
            "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
        }
    
    @staticmethod
    def build_routing_metadata(
        provider_id: str,
        certificate_id: str,
        routing_capability: float,
        compatible_providers: int,
    ) -> Dict:
        """Build routing certification metadata."""
        return {
            "provider_id": provider_id,
            "certificate_id": certificate_id,
            "scope": "routing",
            "routing_capability": routing_capability,
            "compatible_providers": compatible_providers,
            "timestamp_utc": datetime.now(timezone.utc).isoformat() + "Z",
        }
