"""Runtime Certification Envelopes (CEIT-2.8.4.9).

Adds cryptographic certification to unified security envelopes, enabling:
- Certificate lifecycle management (issue, validate, revoke, rotate)
- Deterministic certificate signatures (SHA-256)
- Certificate chain validation across subsystems
- Provenance chain enrichment with certification metadata
- Cross-subsystem certificate propagation
"""

import hashlib
import json
import time
import uuid
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Tuple
from enum import Enum

# ============================================================================
# Certificate Enums & Constants
# ============================================================================


class CertificateScope(str, Enum):
    """Scope of certificate authority."""
    LOCAL = "local"  # Single machine
    SUBSYSTEM = "subsystem"  # Backend, Presence, or Distributed
    GLOBAL = "global"  # All subsystems


class CertificateVersion(str, Enum):
    """Certificate schema version."""
    V1 = "1.0"
    V2 = "2.0"


class CertificateStatus(str, Enum):
    """Certificate lifecycle status."""
    ISSUED = "issued"
    ACTIVE = "active"
    REVOKED = "revoked"
    EXPIRED = "expired"
    SUSPENDED = "suspended"


# ============================================================================
# Certificate Models
# ============================================================================


@dataclass(frozen=True)
class CertificateChainEntry:
    """Single entry in a certificate chain."""

    certificate_id: str
    issuer: str
    subject: str
    issued_at: str  # ISO format UTC
    expires_at: str  # ISO format UTC
    signature: str  # SHA-256 hex
    scope: CertificateScope

    def to_dict(self) -> Dict:
        """Serialize to dict."""
        return {
            "certificate_id": self.certificate_id,
            "issuer": self.issuer,
            "subject": self.subject,
            "issued_at": self.issued_at,
            "expires_at": self.expires_at,
            "signature": self.signature,
            "scope": self.scope.value,
        }


@dataclass(frozen=True)
class RuntimeCertificate:
    """Cryptographically signed runtime certificate."""

    certificate_id: str
    certificate_version: CertificateVersion
    issuer: str  # Backend, Presence, Distributed, or system entity
    subject: str  # Entity being certified (user_id, session_id, plugin_id, etc.)
    subject_type: str  # user, session, plugin, distributed_node, operation
    scope: CertificateScope
    issued_at: str  # ISO format UTC
    expires_at: str  # ISO format UTC
    status: CertificateStatus
    
    # Certificate metadata
    certificate_metadata: Dict = field(default_factory=dict)  # Custom metadata
    certificate_chain: List[CertificateChainEntry] = field(default_factory=list)  # Chain of trust
    
    # Cryptographic signature
    signature: str = ""  # SHA-256 of deterministic JSON
    signature_algorithm: str = "SHA-256"
    signature_timestamp: str = ""  # When signature was computed
    
    # Revocation/suspension metadata
    revocation_reason: Optional[str] = None
    revoked_at: Optional[str] = None
    suspension_reason: Optional[str] = None
    suspended_until: Optional[str] = None

    def to_dict(self, include_signature: bool = True, include_timestamp: bool = True) -> Dict:
        """Serialize to dict, optionally excluding signature and timestamp for hashing."""
        data = {
            "certificate_id": self.certificate_id,
            "certificate_version": self.certificate_version.value,
            "issuer": self.issuer,
            "subject": self.subject,
            "subject_type": self.subject_type,
            "scope": self.scope.value,
            "issued_at": self.issued_at,
            "expires_at": self.expires_at,
            "status": self.status.value,
            "certificate_metadata": self.certificate_metadata,
            "certificate_chain": [entry.to_dict() for entry in self.certificate_chain],
            "signature_algorithm": self.signature_algorithm,
        }
        
        if include_timestamp:
            data["signature_timestamp"] = self.signature_timestamp
        
        if include_signature:
            data["signature"] = self.signature
        
        if self.revocation_reason:
            data["revocation_reason"] = self.revocation_reason
        if self.revoked_at:
            data["revoked_at"] = self.revoked_at
        if self.suspension_reason:
            data["suspension_reason"] = self.suspension_reason
        if self.suspended_until:
            data["suspended_until"] = self.suspended_until
        
        return data

    def compute_signature(self) -> str:
        """Compute deterministic SHA-256 signature of certificate.
        
        Excludes signature and signature_timestamp fields to ensure determinism.
        """
        # Serialize without signature and timestamp for deterministic hashing
        cert_dict = self.to_dict(include_signature=False, include_timestamp=False)
        cert_json = json.dumps(cert_dict, sort_keys=True, separators=(',', ':'))
        return hashlib.sha256(cert_json.encode()).hexdigest()

    def with_signature(self) -> "RuntimeCertificate":
        """Return copy with computed signature."""
        signature = self.compute_signature()
        return RuntimeCertificate(
            certificate_id=self.certificate_id,
            certificate_version=self.certificate_version,
            issuer=self.issuer,
            subject=self.subject,
            subject_type=self.subject_type,
            scope=self.scope,
            issued_at=self.issued_at,
            expires_at=self.expires_at,
            status=self.status,
            certificate_metadata=self.certificate_metadata,
            certificate_chain=self.certificate_chain,
            signature=signature,
            signature_algorithm=self.signature_algorithm,
            signature_timestamp=datetime.now(timezone.utc).isoformat(),
            revocation_reason=self.revocation_reason,
            revoked_at=self.revoked_at,
            suspension_reason=self.suspension_reason,
            suspended_until=self.suspended_until,
        )

    def is_expired(self) -> bool:
        """Check if certificate has expired."""
        expires_dt = datetime.fromisoformat(self.expires_at)
        return datetime.now(timezone.utc) > expires_dt

    def is_valid(self) -> bool:
        """Check if certificate is currently valid (active, not expired, not revoked)."""
        if self.is_expired():
            return False
        if self.status == CertificateStatus.REVOKED:
            return False
        if self.status == CertificateStatus.SUSPENDED:
            if self.suspended_until:
                suspended_dt = datetime.fromisoformat(self.suspended_until)
                if datetime.now(timezone.utc) < suspended_dt:
                    return False
            else:
                return False
        return self.status in (CertificateStatus.ACTIVE, CertificateStatus.ISSUED)

    def verify_signature(self) -> bool:
        """Verify certificate signature is valid."""
        expected_signature = self.compute_signature()
        return self.signature == expected_signature


def create_runtime_certificate(
    issuer: str,
    subject: str,
    subject_type: str,
    scope: CertificateScope,
    certificate_metadata: Optional[Dict] = None,
    certificate_chain: Optional[List[CertificateChainEntry]] = None,
    cert_lifetime_hours: int = 24,
) -> RuntimeCertificate:
    """Factory: create and sign new runtime certificate."""
    now = datetime.now(timezone.utc)
    expires = now + timedelta(hours=cert_lifetime_hours)
    cert_id = str(uuid.uuid4())

    cert = RuntimeCertificate(
        certificate_id=cert_id,
        certificate_version=CertificateVersion.V1,
        issuer=issuer,
        subject=subject,
        subject_type=subject_type,
        scope=scope,
        issued_at=now.isoformat(),
        expires_at=expires.isoformat(),
        status=CertificateStatus.ACTIVE,
        certificate_metadata=certificate_metadata or {},
        certificate_chain=certificate_chain or [],
    )

    # Sign the certificate
    return cert.with_signature()


# ============================================================================
# Certificate Manager
# ============================================================================


class CertificateManager:
    """Centralized runtime certificate lifecycle management."""

    def __init__(self):
        """Initialize certificate manager."""
        self.certificates: Dict[str, RuntimeCertificate] = {}
        self.revocation_list: Dict[str, str] = {}  # cert_id -> revocation_reason

    def issue_certificate(
        self,
        issuer: str,
        subject: str,
        subject_type: str,
        scope: CertificateScope,
        metadata: Optional[Dict] = None,
        chain: Optional[List[CertificateChainEntry]] = None,
        lifetime_hours: int = 24,
    ) -> RuntimeCertificate:
        """Issue new certificate."""
        cert = create_runtime_certificate(
            issuer=issuer,
            subject=subject,
            subject_type=subject_type,
            scope=scope,
            certificate_metadata=metadata,
            certificate_chain=chain,
            cert_lifetime_hours=lifetime_hours,
        )
        self.certificates[cert.certificate_id] = cert
        return cert

    def validate_certificate(
        self,
        certificate_id: str,
        raise_on_failure: bool = True,
    ) -> Tuple[bool, Optional[str]]:
        """Validate certificate exists, is valid, and signature matches.
        
        Returns (is_valid, error_message).
        """
        if certificate_id not in self.certificates:
            error = "Certificate not found"
            if raise_on_failure:
                raise CertificateValidationError(error)
            return (False, error)

        cert = self.certificates[certificate_id]

        # Check if revoked
        if certificate_id in self.revocation_list:
            error = f"Certificate revoked: {self.revocation_list[certificate_id]}"
            if raise_on_failure:
                raise CertificateValidationError(error)
            return (False, error)

        # Check if expired
        if cert.is_expired():
            error = "Certificate expired"
            if raise_on_failure:
                raise CertificateValidationError(error)
            return (False, error)

        # Check status
        if not cert.is_valid():
            error = f"Certificate status invalid: {cert.status.value}"
            if raise_on_failure:
                raise CertificateValidationError(error)
            return (False, error)

        # Verify signature
        if not cert.verify_signature():
            error = "Certificate signature verification failed"
            if raise_on_failure:
                raise CertificateValidationError(error)
            return (False, error)

        return (True, None)

    def validate_certificate_chain(
        self,
        certificate_id: str,
        raise_on_failure: bool = True,
    ) -> Tuple[bool, Optional[str]]:
        """Validate entire certificate chain."""
        if certificate_id not in self.certificates:
            error = "Certificate not found"
            if raise_on_failure:
                raise CertificateValidationError(error)
            return (False, error)

        cert = self.certificates[certificate_id]

        # Validate each entry in chain
        for i, chain_entry in enumerate(cert.certificate_chain):
            # Check if parent certificate exists
            if chain_entry.certificate_id not in self.certificates:
                error = f"Chain entry {i} certificate not found: {chain_entry.certificate_id}"
                if raise_on_failure:
                    raise CertificateValidationError(error)
                return (False, error)

            parent = self.certificates[chain_entry.certificate_id]

            # Validate parent signature
            if not parent.verify_signature():
                error = f"Chain entry {i} signature verification failed"
                if raise_on_failure:
                    raise CertificateValidationError(error)
                return (False, error)

            # Check parent is not expired
            if parent.is_expired():
                error = f"Chain entry {i} certificate expired"
                if raise_on_failure:
                    raise CertificateValidationError(error)
                return (False, error)

        return (True, None)

    def get_certificate(self, certificate_id: str) -> Optional[RuntimeCertificate]:
        """Get certificate by ID."""
        return self.certificates.get(certificate_id)

    def revoke_certificate(self, certificate_id: str, reason: str) -> bool:
        """Revoke certificate."""
        if certificate_id not in self.certificates:
            return False

        cert = self.certificates[certificate_id]
        revoked = RuntimeCertificate(
            certificate_id=cert.certificate_id,
            certificate_version=cert.certificate_version,
            issuer=cert.issuer,
            subject=cert.subject,
            subject_type=cert.subject_type,
            scope=cert.scope,
            issued_at=cert.issued_at,
            expires_at=cert.expires_at,
            status=CertificateStatus.REVOKED,
            certificate_metadata=cert.certificate_metadata,
            certificate_chain=cert.certificate_chain,
            signature=cert.signature,
            signature_algorithm=cert.signature_algorithm,
            signature_timestamp=cert.signature_timestamp,
            revocation_reason=reason,
            revoked_at=datetime.now(timezone.utc).isoformat(),
        )

        self.certificates[certificate_id] = revoked
        self.revocation_list[certificate_id] = reason
        return True

    def suspend_certificate(self, certificate_id: str, reason: str, suspend_until: Optional[str] = None) -> bool:
        """Suspend certificate temporarily."""
        if certificate_id not in self.certificates:
            return False

        cert = self.certificates[certificate_id]
        suspended = RuntimeCertificate(
            certificate_id=cert.certificate_id,
            certificate_version=cert.certificate_version,
            issuer=cert.issuer,
            subject=cert.subject,
            subject_type=cert.subject_type,
            scope=cert.scope,
            issued_at=cert.issued_at,
            expires_at=cert.expires_at,
            status=CertificateStatus.SUSPENDED,
            certificate_metadata=cert.certificate_metadata,
            certificate_chain=cert.certificate_chain,
            signature=cert.signature,
            signature_algorithm=cert.signature_algorithm,
            signature_timestamp=cert.signature_timestamp,
            suspension_reason=reason,
            suspended_until=suspend_until,
        )

        self.certificates[certificate_id] = suspended
        return True

    def renew_certificate(self, certificate_id: str, lifetime_hours: int = 24) -> Optional[RuntimeCertificate]:
        """Renew certificate (create new with extended expiry)."""
        if certificate_id not in self.certificates:
            return None

        old_cert = self.certificates[certificate_id]

        # Create new certificate with extended expiry
        new_cert = create_runtime_certificate(
            issuer=old_cert.issuer,
            subject=old_cert.subject,
            subject_type=old_cert.subject_type,
            scope=old_cert.scope,
            certificate_metadata=old_cert.certificate_metadata,
            certificate_chain=old_cert.certificate_chain,
            cert_lifetime_hours=lifetime_hours,
        )

        self.certificates[new_cert.certificate_id] = new_cert
        return new_cert

    def cleanup_expired(self) -> int:
        """Remove expired certificates."""
        expired_count = 0
        for cert_id, cert in list(self.certificates.items()):
            if cert.is_expired():
                del self.certificates[cert_id]
                expired_count += 1

        return expired_count

    def clear_all(self) -> None:
        """Clear all certificates (for testing)."""
        self.certificates.clear()
        self.revocation_list.clear()


class CertificateValidationError(Exception):
    """Raised when certificate validation fails."""
    pass


# ============================================================================
# Global Singleton
# ============================================================================


_global_cert_manager: Optional[CertificateManager] = None


def get_certificate_manager() -> CertificateManager:
    """Get or create global certificate manager."""
    global _global_cert_manager
    if _global_cert_manager is None:
        _global_cert_manager = CertificateManager()
    return _global_cert_manager


def reset_certificate_manager() -> None:
    """Reset global certificate manager (for testing)."""
    global _global_cert_manager
    _global_cert_manager = None


# ============================================================================
# Global Helper Functions
# ============================================================================


def issue_runtime_certificate(
    issuer: str,
    subject: str,
    subject_type: str,
    scope: CertificateScope,
    metadata: Optional[Dict] = None,
) -> RuntimeCertificate:
    """Global helper: issue certificate."""
    manager = get_certificate_manager()
    return manager.issue_certificate(issuer, subject, subject_type, scope, metadata)


def validate_runtime_certificate(
    certificate_id: str,
    raise_on_failure: bool = True,
) -> bool:
    """Global helper: validate certificate."""
    manager = get_certificate_manager()
    valid, _ = manager.validate_certificate(certificate_id, raise_on_failure)
    return valid


def revoke_runtime_certificate(certificate_id: str, reason: str) -> bool:
    """Global helper: revoke certificate."""
    manager = get_certificate_manager()
    return manager.revoke_certificate(certificate_id, reason)
