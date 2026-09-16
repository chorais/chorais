"""Runtime certification envelope tests (CEIT-2.8.4.9).

Tests runtime certificate lifecycle, validation, and chain management.
"""

import pytest
import time
from datetime import datetime, timezone, timedelta
from chorais.web.security.certification import (
    RuntimeCertificate,
    CertificateChainEntry,
    CertificateScope,
    CertificateVersion,
    CertificateStatus,
    CertificateManager,
    CertificateValidationError,
    create_runtime_certificate,
    get_certificate_manager,
    reset_certificate_manager,
    issue_runtime_certificate,
    validate_runtime_certificate,
    revoke_runtime_certificate,
)


class TestCertificateEnums:
    """Test certificate enums."""

    def test_scope_enum_values(self):
        """Test scope enum values."""
        assert CertificateScope.LOCAL.value == "local"
        assert CertificateScope.SUBSYSTEM.value == "subsystem"
        assert CertificateScope.GLOBAL.value == "global"

    def test_status_enum_values(self):
        """Test status enum values."""
        assert CertificateStatus.ISSUED.value == "issued"
        assert CertificateStatus.ACTIVE.value == "active"
        assert CertificateStatus.REVOKED.value == "revoked"
        assert CertificateStatus.EXPIRED.value == "expired"
        assert CertificateStatus.SUSPENDED.value == "suspended"

    def test_version_enum_values(self):
        """Test version enum values."""
        assert CertificateVersion.V1.value == "1.0"
        assert CertificateVersion.V2.value == "2.0"


class TestCertificateChainEntry:
    """Test certificate chain entry."""

    def test_chain_entry_creation(self):
        """Create chain entry."""
        now = datetime.now(timezone.utc)
        expires = (now + timedelta(hours=24)).isoformat()

        entry = CertificateChainEntry(
            certificate_id="cert_1",
            issuer="backend",
            subject="user_123",
            issued_at=now.isoformat(),
            expires_at=expires,
            signature="sig_hash_123",
            scope=CertificateScope.SUBSYSTEM,
        )

        assert entry.certificate_id == "cert_1"
        assert entry.issuer == "backend"
        assert entry.subject == "user_123"

    def test_chain_entry_to_dict(self):
        """Test serializing chain entry to dict."""
        now = datetime.now(timezone.utc)
        expires = (now + timedelta(hours=24)).isoformat()

        entry = CertificateChainEntry(
            certificate_id="cert_1",
            issuer="backend",
            subject="user_123",
            issued_at=now.isoformat(),
            expires_at=expires,
            signature="sig_hash_123",
            scope=CertificateScope.SUBSYSTEM,
        )

        entry_dict = entry.to_dict()

        assert entry_dict["certificate_id"] == "cert_1"
        assert entry_dict["scope"] == "subsystem"


class TestRuntimeCertificateCreation:
    """Test runtime certificate creation."""

    def test_create_certificate_factory(self):
        """Test creating certificate via factory."""
        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        assert cert.issuer == "backend"
        assert cert.subject == "user_123"
        assert cert.subject_type == "user"
        assert cert.status == CertificateStatus.ACTIVE
        assert len(cert.signature) == 64  # SHA-256 hex

    def test_certificate_immutability(self):
        """Test certificate is frozen."""
        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        with pytest.raises(Exception):  # FrozenInstanceError
            cert.subject = "modified"

    def test_certificate_to_dict(self):
        """Test serializing certificate to dict."""
        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            certificate_metadata={"department": "engineering"},
        )

        cert_dict = cert.to_dict()

        assert cert_dict["issuer"] == "backend"
        assert cert_dict["subject"] == "user_123"
        assert cert_dict["certificate_metadata"]["department"] == "engineering"
        assert "signature" in cert_dict


class TestCertificateSignature:
    """Test certificate signature computation and verification."""

    def test_compute_signature_deterministic(self):
        """Test signature is deterministic."""
        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        sig1 = cert.compute_signature()
        sig2 = cert.compute_signature()

        assert sig1 == sig2
        assert len(sig1) == 64  # SHA-256 hex

    def test_compute_signature_differs_by_content(self):
        """Test different content produces different signatures."""
        cert1 = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        cert2 = create_runtime_certificate(
            issuer="backend",
            subject="user_456",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        assert cert1.compute_signature() != cert2.compute_signature()

    def test_verify_signature_success(self):
        """Test verifying valid signature."""
        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        assert cert.verify_signature() is True

    def test_with_signature_updates_timestamp(self):
        """Test with_signature updates timestamp."""
        cert1 = RuntimeCertificate(
            certificate_id="cert_123",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=datetime.now(timezone.utc).isoformat(),
            expires_at=(datetime.now(timezone.utc) + timedelta(hours=24)).isoformat(),
            status=CertificateStatus.ACTIVE,
        )

        cert2 = cert1.with_signature()

        assert cert2.signature_timestamp != ""
        assert len(cert2.signature) == 64


class TestCertificateValidity:
    """Test certificate expiry and validity checks."""

    def test_is_expired_active(self):
        """Test active certificate is not expired."""
        now = datetime.now(timezone.utc)
        future = (now + timedelta(hours=1)).isoformat()

        cert = RuntimeCertificate(
            certificate_id="cert_1",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=now.isoformat(),
            expires_at=future,
            status=CertificateStatus.ACTIVE,
        )

        assert cert.is_expired() is False

    def test_is_expired_past(self):
        """Test expired certificate."""
        now = datetime.now(timezone.utc)
        past = (now - timedelta(hours=1)).isoformat()

        cert = RuntimeCertificate(
            certificate_id="cert_1",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=(now - timedelta(hours=2)).isoformat(),
            expires_at=past,
            status=CertificateStatus.ACTIVE,
        )

        assert cert.is_expired() is True

    def test_is_valid_active(self):
        """Test valid active certificate."""
        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        assert cert.is_valid() is True

    def test_is_valid_revoked(self):
        """Test revoked certificate is invalid."""
        now = datetime.now(timezone.utc)
        future = (now + timedelta(hours=24)).isoformat()

        cert = RuntimeCertificate(
            certificate_id="cert_1",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=now.isoformat(),
            expires_at=future,
            status=CertificateStatus.REVOKED,
            revocation_reason="Compromised",
            revoked_at=now.isoformat(),
        )

        assert cert.is_valid() is False

    def test_is_valid_expired(self):
        """Test expired certificate is invalid."""
        now = datetime.now(timezone.utc)
        past = (now - timedelta(hours=1)).isoformat()

        cert = RuntimeCertificate(
            certificate_id="cert_1",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=(now - timedelta(hours=2)).isoformat(),
            expires_at=past,
            status=CertificateStatus.ACTIVE,
        )

        assert cert.is_valid() is False


class TestCertificateManager:
    """Test certificate manager."""

    def teardown_method(self):
        """Reset manager after each test."""
        reset_certificate_manager()

    def test_manager_creation(self):
        """Create certificate manager."""
        manager = CertificateManager()

        assert len(manager.certificates) == 0
        assert len(manager.revocation_list) == 0

    def test_issue_certificate(self):
        """Test issuing certificate."""
        manager = CertificateManager()

        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        assert cert.certificate_id in manager.certificates
        assert cert.status == CertificateStatus.ACTIVE

    def test_validate_certificate_success(self):
        """Test validating valid certificate."""
        manager = CertificateManager()

        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        valid, error = manager.validate_certificate(cert.certificate_id, raise_on_failure=False)

        assert valid is True
        assert error is None

    def test_validate_certificate_not_found(self):
        """Test validating nonexistent certificate."""
        manager = CertificateManager()

        valid, error = manager.validate_certificate("nonexistent", raise_on_failure=False)

        assert valid is False
        assert "not found" in error.lower()

    def test_validate_certificate_expired(self):
        """Test validating expired certificate."""
        manager = CertificateManager()

        now = datetime.now(timezone.utc)
        past = (now - timedelta(hours=1)).isoformat()

        cert = RuntimeCertificate(
            certificate_id="cert_expired",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=(now - timedelta(hours=2)).isoformat(),
            expires_at=past,
            status=CertificateStatus.ACTIVE,
            signature="sig",
            signature_timestamp=now.isoformat(),
        )

        manager.certificates[cert.certificate_id] = cert

        valid, error = manager.validate_certificate(cert.certificate_id, raise_on_failure=False)

        assert valid is False
        assert "expired" in error.lower()

    def test_validate_certificate_revoked(self):
        """Test validating revoked certificate."""
        manager = CertificateManager()

        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        # Revoke it
        manager.revoke_certificate(cert.certificate_id, "Compromised")

        valid, error = manager.validate_certificate(cert.certificate_id, raise_on_failure=False)

        assert valid is False
        assert "revoked" in error.lower()

    def test_validate_certificate_raises_on_failure(self):
        """Test validate raises exception when configured."""
        manager = CertificateManager()

        with pytest.raises(CertificateValidationError):
            manager.validate_certificate("nonexistent", raise_on_failure=True)

    def test_revoke_certificate(self):
        """Test revoking certificate."""
        manager = CertificateManager()

        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        success = manager.revoke_certificate(cert.certificate_id, "Compromised")

        assert success is True
        assert cert.certificate_id in manager.revocation_list

        revoked = manager.get_certificate(cert.certificate_id)
        assert revoked.status == CertificateStatus.REVOKED

    def test_suspend_certificate(self):
        """Test suspending certificate."""
        manager = CertificateManager()

        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        suspend_until = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()

        success = manager.suspend_certificate(cert.certificate_id, "Under review", suspend_until)

        assert success is True

        suspended = manager.get_certificate(cert.certificate_id)
        assert suspended.status == CertificateStatus.SUSPENDED

    def test_renew_certificate(self):
        """Test renewing certificate."""
        manager = CertificateManager()

        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            lifetime_hours=1,
        )

        old_expires = cert.expires_at

        # Renew with longer lifetime
        new_cert = manager.renew_certificate(cert.certificate_id, lifetime_hours=48)

        assert new_cert is not None
        assert new_cert.certificate_id != cert.certificate_id
        assert new_cert.expires_at > old_expires

    def test_cleanup_expired(self):
        """Test cleaning up expired certificates."""
        manager = CertificateManager()

        # Create active cert
        active = manager.issue_certificate(
            issuer="backend",
            subject="user_active",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        # Create expired cert
        now = datetime.now(timezone.utc)
        past = (now - timedelta(hours=1)).isoformat()

        expired = RuntimeCertificate(
            certificate_id="cert_expired",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_expired",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=(now - timedelta(hours=2)).isoformat(),
            expires_at=past,
            status=CertificateStatus.ACTIVE,
            signature="sig",
            signature_timestamp=now.isoformat(),
        )

        manager.certificates[expired.certificate_id] = expired

        # Cleanup
        cleaned = manager.cleanup_expired()

        assert cleaned == 1
        assert active.certificate_id in manager.certificates
        assert "cert_expired" not in manager.certificates


class TestCertificateChainValidation:
    """Test certificate chain validation."""

    def teardown_method(self):
        """Reset manager after each test."""
        reset_certificate_manager()

    def test_validate_chain_single_entry(self):
        """Test validating chain with single entry."""
        manager = CertificateManager()

        now = datetime.now(timezone.utc)
        future = (now + timedelta(hours=24)).isoformat()

        chain_entry = CertificateChainEntry(
            certificate_id="root",
            issuer="system",
            subject="backend",
            issued_at=now.isoformat(),
            expires_at=future,
            signature="sig",
            scope=CertificateScope.GLOBAL,
        )

        # Create root certificate
        root_cert = create_runtime_certificate(
            issuer="system",
            subject="backend",
            subject_type="subsystem",
            scope=CertificateScope.GLOBAL,
        )

        manager.certificates["root"] = root_cert

        # Create cert with chain
        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            chain=[chain_entry],
        )

        valid, error = manager.validate_certificate_chain(cert.certificate_id, raise_on_failure=False)

        # Should be valid because root cert exists
        assert valid is True

    def test_validate_chain_missing_parent(self):
        """Test chain validation fails with missing parent."""
        manager = CertificateManager()

        now = datetime.now(timezone.utc)
        future = (now + timedelta(hours=24)).isoformat()

        chain_entry = CertificateChainEntry(
            certificate_id="missing_root",
            issuer="system",
            subject="backend",
            issued_at=now.isoformat(),
            expires_at=future,
            signature="sig",
            scope=CertificateScope.GLOBAL,
        )

        cert = manager.issue_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            chain=[chain_entry],
        )

        valid, error = manager.validate_certificate_chain(cert.certificate_id, raise_on_failure=False)

        assert valid is False
        assert "not found" in error.lower()


class TestGlobalCertificateHelpers:
    """Test global certificate helper functions."""

    def teardown_method(self):
        """Reset manager after each test."""
        reset_certificate_manager()

    def test_get_certificate_manager_singleton(self):
        """Test manager is singleton."""
        mgr1 = get_certificate_manager()
        mgr2 = get_certificate_manager()

        assert mgr1 is mgr2

    def test_global_issue_certificate(self):
        """Test global issue helper."""
        cert = issue_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        assert cert is not None
        assert len(cert.signature) == 64

    def test_global_validate_certificate(self):
        """Test global validate helper."""
        cert = issue_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        valid = validate_runtime_certificate(cert.certificate_id, raise_on_failure=False)

        assert valid is True

    def test_global_revoke_certificate(self):
        """Test global revoke helper."""
        cert = issue_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        success = revoke_runtime_certificate(cert.certificate_id, "Compromised")

        assert success is True


class TestCertificateDeterminism:
    """Test certificate determinism and reproducibility."""

    def test_signature_determinism_across_instances(self):
        """Test signatures are identical across instances."""
        # Fixed timestamp for determinism
        fixed_now = datetime(2026, 1, 1, 0, 0, 0, tzinfo=timezone.utc).isoformat()

        now = datetime.now(timezone.utc)
        expires = (now + timedelta(hours=24)).isoformat()

        cert1 = RuntimeCertificate(
            certificate_id="cert_123",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=fixed_now,
            expires_at=expires,
            status=CertificateStatus.ACTIVE,
        )

        cert2 = RuntimeCertificate(
            certificate_id="cert_123",
            certificate_version=CertificateVersion.V1,
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
            issued_at=fixed_now,
            expires_at=expires,
            status=CertificateStatus.ACTIVE,
        )

        sig1 = cert1.compute_signature()
        sig2 = cert2.compute_signature()

        assert sig1 == sig2

    def test_to_dict_deterministic_order(self):
        """Test to_dict maintains key ordering."""
        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        dict1 = cert.to_dict()
        dict2 = cert.to_dict()

        import json
        json1 = json.dumps(dict1, sort_keys=True)
        json2 = json.dumps(dict2, sort_keys=True)

        assert json1 == json2
