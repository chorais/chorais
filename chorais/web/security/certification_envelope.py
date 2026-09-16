"""Certification integration into security envelope (CEIT-2.8.4.9).

Extends SecurityEnvelopeRequest/Response to include certificate and provenance metadata.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
from chorais.web.security.certification import RuntimeCertificate, CertificateScope


@dataclass(frozen=True)
class CertificationEnvelopeExtension:
    """Certification metadata extension for security envelopes."""

    # Certificate binding
    certificate_id: Optional[str] = None  # Primary certificate for this request
    certificate_chain: List[str] = field(default_factory=list)  # Chain of cert IDs
    certificate_scope: Optional[str] = None  # Local, subsystem, or global
    
    # Provenance & audit enrichment
    provenance_certificate_id: Optional[str] = None  # Link to provenance cert
    provenance_hash: Optional[str] = None  # Hash of provenance chain
    
    # Governance enrichment
    governance_certificate_id: Optional[str] = None  # Link to governance cert
    governance_decisions_certified: bool = False  # Whether governance decision was certified
    
    # Signature & integrity
    certificate_signature_verified: bool = False
    certificate_chain_verified: bool = False
    certificate_expiry_valid: bool = False
    
    # Metadata
    certification_timestamp: Optional[str] = None  # When certificate was bound
    certification_issuer: Optional[str] = None  # Who issued the certificate

    def to_dict(self) -> Dict:
        """Serialize to dict."""
        return {
            "certificate_id": self.certificate_id,
            "certificate_chain": self.certificate_chain,
            "certificate_scope": self.certificate_scope,
            "provenance_certificate_id": self.provenance_certificate_id,
            "provenance_hash": self.provenance_hash,
            "governance_certificate_id": self.governance_certificate_id,
            "governance_decisions_certified": self.governance_decisions_certified,
            "certificate_signature_verified": self.certificate_signature_verified,
            "certificate_chain_verified": self.certificate_chain_verified,
            "certificate_expiry_valid": self.certificate_expiry_valid,
            "certification_timestamp": self.certification_timestamp,
            "certification_issuer": self.certification_issuer,
        }


def enrich_envelope_with_certification(
    base_dict: Dict,
    certificate: Optional[RuntimeCertificate] = None,
    provenance_certificate_id: Optional[str] = None,
    governance_certificate_id: Optional[str] = None,
) -> Dict:
    """Enrich envelope dict with certification metadata.
    
    Takes base envelope dict and adds certification extension.
    """
    cert_ext = CertificationEnvelopeExtension(
        certificate_id=certificate.certificate_id if certificate else None,
        certificate_chain=[c.value for c in certificate.certificate_chain] if certificate else [],
        certificate_scope=certificate.scope.value if certificate else None,
        provenance_certificate_id=provenance_certificate_id,
        governance_certificate_id=governance_certificate_id,
        certificate_signature_verified=certificate.verify_signature() if certificate else False,
        certificate_expiry_valid=certificate.is_valid() if certificate else False,
        certification_timestamp=certificate.signature_timestamp if certificate else None,
        certification_issuer=certificate.issuer if certificate else None,
    )
    
    # Add certification extension to envelope
    base_dict["certification"] = cert_ext.to_dict()
    return base_dict
