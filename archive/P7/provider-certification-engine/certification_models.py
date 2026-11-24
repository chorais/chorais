"""
Provider Certification Models — CEIT-2.8.6
Frozen dataclasses for provider certificate management, certificate chains,
certificate scopes, certificate status tracking, and certification metadata.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Dict, List, Optional, Set, Tuple
from enum import Enum
import json


class ProviderType(str, Enum):
    """Provider type classification."""
    INTERNAL = "internal"
    EXTERNAL = "external"
    CLOUD = "cloud"
    PARTNER = "partner"


class CertificateScope(str, Enum):
    """Certificate scope — what the certificate covers."""
    DETERMINISM = "determinism"
    SAFETY = "safety"
    PROVENANCE = "provenance"
    ROUTING = "routing"
    SCHEMA = "schema"
    FASTLANE = "fastlane"
    ENVELOPE = "envelope"
    GOVERNANCE = "governance"


class CertificateStatus(str, Enum):
    """Certificate lifecycle status."""
    CREATED = "created"
    VALIDATED = "validated"
    ACTIVE = "active"
    REVOKED = "revoked"
    EXPIRED = "expired"
    SUSPENDED = "suspended"


class CertificateTrustLevel(str, Enum):
    """Certificate trust level."""
    UNTRUSTED = "untrusted"
    PROVISIONAL = "provisional"
    TRUSTED = "trusted"
    HIGHLY_TRUSTED = "highly_trusted"


@dataclass(frozen=True)
class ProviderCertificateMetadata:
    """Metadata for provider certificate."""
    certificate_id: str
    provider_id: str
    provider_name: str
    provider_type: ProviderType
    issuer: str  # Authority that issued the certificate
    issued_at: str  # ISO 8601 UTC timestamp
    expires_at: str
    scopes: List[CertificateScope]
    trust_level: CertificateTrustLevel
    status: CertificateStatus
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = asdict(self)
        data['provider_type'] = self.provider_type.value
        data['scopes'] = [s.value for s in self.scopes]
        data['trust_level'] = self.trust_level.value
        data['status'] = self.status.value
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderCertificate:
    """Provider certificate with chain and validation metadata."""
    certificate_id: str
    provider_id: str
    provider_name: str
    provider_type: ProviderType
    certificate_scope: CertificateScope
    certificate_status: CertificateStatus
    certificate_expiry: str  # ISO 8601 UTC timestamp
    issued_at: str
    issuer: str
    public_key_id: str
    certificate_chain: List[str]  # Chain of certificate IDs from root to leaf
    signature: str  # HMAC-SHA256 signature
    metadata: Dict[str, str] = field(default_factory=dict)
    validation_metadata: Dict[str, str] = field(default_factory=dict)
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = {
            'certificate_id': self.certificate_id,
            'provider_id': self.provider_id,
            'provider_name': self.provider_name,
            'provider_type': self.provider_type.value,
            'certificate_scope': self.certificate_scope.value,
            'certificate_status': self.certificate_status.value,
            'certificate_expiry': self.certificate_expiry,
            'issued_at': self.issued_at,
            'issuer': self.issuer,
            'public_key_id': self.public_key_id,
            'certificate_chain': sorted(self.certificate_chain),
            'signature': self.signature,
            'metadata': self.metadata,
            'validation_metadata': self.validation_metadata,
        }
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderCertificationDecision:
    """Certification decision for provider."""
    provider_id: str
    decision: str  # "approved", "rejected", "pending", "revoked"
    reason: str
    timestamp_utc: str
    certified_by: str  # User/role that made the decision
    scopes_certified: List[CertificateScope]
    validity_period_days: int
    revocation_reason: Optional[str] = None
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = {
            'provider_id': self.provider_id,
            'decision': self.decision,
            'reason': self.reason,
            'timestamp_utc': self.timestamp_utc,
            'certified_by': self.certified_by,
            'scopes_certified': [s.value for s in self.scopes_certified],
            'validity_period_days': self.validity_period_days,
            'revocation_reason': self.revocation_reason,
        }
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderCertificationChain:
    """Certificate chain for provider (root → intermediate → leaf)."""
    chain_id: str
    provider_id: str
    root_certificate_id: str
    intermediate_certificates: List[str]  # IDs of intermediate certs
    leaf_certificate_id: str
    created_at: str
    validation_status: str  # "valid", "invalid", "expired"
    chain_depth: int
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = {
            'chain_id': self.chain_id,
            'provider_id': self.provider_id,
            'root_certificate_id': self.root_certificate_id,
            'intermediate_certificates': sorted(self.intermediate_certificates),
            'leaf_certificate_id': self.leaf_certificate_id,
            'created_at': self.created_at,
            'validation_status': self.validation_status,
            'chain_depth': self.chain_depth,
        }
        return json.dumps(data, sort_keys=True)


@dataclass(frozen=True)
class ProviderCertificationMetrics:
    """Metrics for provider certification."""
    provider_id: str
    total_certificates: int
    active_certificates: int
    expired_certificates: int
    revoked_certificates: int
    total_scopes_certified: int
    certification_score: float  # 0-100
    last_certified_at: str
    next_review_date: str
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        return json.dumps(asdict(self), sort_keys=True)


@dataclass(frozen=True)
class ProviderCertificationStatus:
    """Complete certification status for provider."""
    provider_id: str
    provider_name: str
    provider_type: ProviderType
    overall_status: CertificateStatus
    trust_level: CertificateTrustLevel
    active_certificates: List[ProviderCertificate]
    certification_chain: Optional[ProviderCertificationChain]
    metrics: ProviderCertificationMetrics
    last_updated: str
    certified_at: Optional[str] = None
    expires_at: Optional[str] = None
    
    def to_json(self) -> str:
        """Deterministic JSON serialization."""
        data = {
            'provider_id': self.provider_id,
            'provider_name': self.provider_name,
            'provider_type': self.provider_type.value,
            'overall_status': self.overall_status.value,
            'trust_level': self.trust_level.value,
            'active_certificates': [json.loads(c.to_json()) for c in self.active_certificates],
            'certification_chain': json.loads(self.certification_chain.to_json()) if self.certification_chain else None,
            'metrics': json.loads(self.metrics.to_json()),
            'last_updated': self.last_updated,
            'certified_at': self.certified_at,
            'expires_at': self.expires_at,
        }
        return json.dumps(data, sort_keys=True)
