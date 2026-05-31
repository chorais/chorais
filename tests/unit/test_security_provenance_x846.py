"""X.8.4.6 — Security provenance model unit and integration tests."""

from __future__ import annotations

import pytest
from datetime import datetime, timedelta

from chorais.execution.security_provenance import (
    SecurityProvenance,
    TrustLevel,
    SecurityProvenanceValidationError,
    SecurityProvenanceChainError,
    validate_provenance_signature,
    validate_provenance_authority,
    validate_provenance_subject,
    validate_provenance_chain,
    serialize_provenance_chain,
    is_provenance_chain_complete,
    is_provenance_chain_canonical,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def current_time() -> str:
    """Current timestamp in ISO8601 format."""
    return datetime.utcnow().isoformat() + "Z"


@pytest.fixture
def future_time() -> str:
    """Future timestamp (1 hour from now) in ISO8601 format."""
    future = datetime.utcnow() + timedelta(hours=1)
    return future.isoformat() + "Z"


@pytest.fixture
def past_time() -> str:
    """Past timestamp (1 hour ago) in ISO8601 format."""
    past = datetime.utcnow() - timedelta(hours=1)
    return past.isoformat() + "Z"


@pytest.fixture
def expired_time() -> str:
    """Expired timestamp (1 hour ago) for expires_at in ISO8601 format."""
    past = datetime.utcnow() - timedelta(hours=1)
    return past.isoformat() + "Z"


@pytest.fixture
def future_expiry() -> str:
    """Future expiration timestamp (1 hour from now) in ISO8601 format."""
    future = datetime.utcnow() + timedelta(hours=1)
    return future.isoformat() + "Z"


# ---------------------------------------------------------------------------
# Tests: SecurityProvenance construction and validation
# ---------------------------------------------------------------------------


class TestSecurityProvenanceConstruction:
    """Tests for SecurityProvenance dataclass construction and invariant validation."""

    def test_provenance_construction_valid(self, current_time, future_expiry):
        """Valid provenance construction with all required fields."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        assert prov.authority == "trusted-ca"
        assert prov.trust_level == 2
        assert prov.parent is None

    def test_provenance_construction_with_parent(self, current_time, future_expiry):
        """Provenance construction with parent link."""
        parent = SecurityProvenance(
            authority="root-ca",
            signature="root-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="ca:root",
            subject_version="1.0",
            trust_level=2,
        )
        child = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
            parent=parent,
        )
        assert child.parent is parent
        assert child.trust_level <= parent.trust_level

    def test_provenance_empty_authority_raises(self, current_time, future_expiry):
        """Empty authority raises ValidationError."""
        with pytest.raises(SecurityProvenanceValidationError, match="Invalid authority"):
            SecurityProvenance(
                authority="",
                signature="sig123",
                signature_algorithm="sha256",
                issued_at=current_time,
                expires_at=future_expiry,
                subject="loader:example",
                subject_version="1.0",
                trust_level=2,
            )

    def test_provenance_empty_signature_raises(self, current_time, future_expiry):
        """Empty signature raises ValidationError."""
        with pytest.raises(SecurityProvenanceValidationError, match="Invalid signature"):
            SecurityProvenance(
                authority="trusted-ca",
                signature="",
                signature_algorithm="sha256",
                issued_at=current_time,
                expires_at=future_expiry,
                subject="loader:example",
                subject_version="1.0",
                trust_level=2,
            )

    def test_provenance_invalid_trust_level_raises(self, current_time, future_expiry):
        """Invalid trust_level raises ValidationError."""
        with pytest.raises(SecurityProvenanceValidationError, match="Invalid trust_level"):
            SecurityProvenance(
                authority="trusted-ca",
                signature="sig123",
                signature_algorithm="sha256",
                issued_at=current_time,
                expires_at=future_expiry,
                subject="loader:example",
                subject_version="1.0",
                trust_level=5,  # Invalid: not 0, 1, or 2
            )

    def test_provenance_monotonic_trust_violation_raises(self, current_time, future_expiry):
        """Parent with lower trust than child raises ChainError."""
        parent = SecurityProvenance(
            authority="root-ca",
            signature="root-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="ca:root",
            subject_version="1.0",
            trust_level=1,  # Lower trust
        )
        with pytest.raises(SecurityProvenanceChainError, match="Monotonic trust violation"):
            SecurityProvenance(
                authority="trusted-ca",
                signature="sig123",
                signature_algorithm="sha256",
                issued_at=current_time,
                expires_at=future_expiry,
                subject="loader:example",
                subject_version="1.0",
                trust_level=2,  # Higher than parent
                parent=parent,
            )


# ---------------------------------------------------------------------------
# Tests: Signature validation
# ---------------------------------------------------------------------------


class TestSignatureValidation:
    """Tests for provenance signature validation."""

    def test_signature_valid_non_expired(self, current_time, future_expiry):
        """Valid signature that has not expired."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_signature(
            prov,
            current_time=current_time,
            known_algorithms={"sha256", "sha512"},
        )
        assert is_valid is True
        assert len(reasons) == 0

    def test_signature_empty_fails(self, current_time, future_expiry):
        """Empty signature fails validation."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="sig",  # Non-empty due to constructor validation
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        # Manually empty signature (bypass constructor)
        object.__setattr__(prov, "signature", "")
        is_valid, reasons = validate_provenance_signature(prov, current_time=current_time)
        assert is_valid is False
        assert any("empty" in r.lower() for r in reasons)

    def test_signature_algorithm_unknown_fails(self, current_time, future_expiry):
        """Unknown signature algorithm fails if list is provided."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="unknown-algo",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_signature(
            prov,
            current_time=current_time,
            known_algorithms={"sha256", "sha512"},
        )
        assert is_valid is False
        assert any("algorithm" in r.lower() for r in reasons)

    def test_signature_issued_in_future_fails(self, current_time, future_time, future_expiry):
        """Signature issued in future fails validation."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=future_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_signature(prov, current_time=current_time)
        assert is_valid is False
        assert any("future" in r.lower() for r in reasons)

    def test_signature_expired_fails(self, current_time, past_time, expired_time):
        """Expired signature fails validation."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=past_time,
            expires_at=expired_time,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_signature(prov, current_time=current_time)
        assert is_valid is False
        assert any("expired" in r.lower() for r in reasons)


# ---------------------------------------------------------------------------
# Tests: Authority validation
# ---------------------------------------------------------------------------


class TestAuthorityValidation:
    """Tests for provenance authority validation."""

    def test_authority_known_trusted_valid(self, current_time, future_expiry):
        """Known and trusted authority passes validation."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_authority(
            prov,
            known_authorities={"trusted-ca", "other-ca"},
            trusted_authorities={"trusted-ca"},
        )
        assert is_valid is True
        assert len(reasons) == 0

    def test_authority_unknown_fails(self, current_time, future_expiry):
        """Unknown authority fails if known_authorities provided."""
        prov = SecurityProvenance(
            authority="unknown-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_authority(
            prov,
            known_authorities={"trusted-ca"},
        )
        assert is_valid is False
        assert any("not in known_authorities" in r for r in reasons)

    def test_authority_known_not_trusted_valid_as_guest(self, current_time, future_expiry):
        """Known but not trusted authority passes if in known list."""
        prov = SecurityProvenance(
            authority="guest-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=1,
        )
        is_valid, reasons = validate_provenance_authority(
            prov,
            known_authorities={"guest-ca", "trusted-ca"},
            trusted_authorities={"trusted-ca"},
        )
        assert is_valid is True
        assert len(reasons) == 0


# ---------------------------------------------------------------------------
# Tests: Subject validation
# ---------------------------------------------------------------------------


class TestSubjectValidation:
    """Tests for provenance subject and version validation."""

    def test_subject_matches_valid(self, current_time, future_expiry):
        """Matching subject passes validation."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_subject(
            prov,
            expected_subject="loader:example",
            expected_version="1.0",
        )
        assert is_valid is True
        assert len(reasons) == 0

    def test_subject_mismatch_fails(self, current_time, future_expiry):
        """Mismatched subject fails validation."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_subject(
            prov,
            expected_subject="loader:other",
        )
        assert is_valid is False
        assert any("mismatch" in r.lower() for r in reasons)

    def test_version_mismatch_fails(self, current_time, future_expiry):
        """Mismatched version fails validation."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_subject(
            prov,
            expected_subject="loader:example",
            expected_version="2.0",
        )
        assert is_valid is False
        assert any("version mismatch" in r.lower() for r in reasons)


# ---------------------------------------------------------------------------
# Tests: Chain validation
# ---------------------------------------------------------------------------


class TestChainValidation:
    """Tests for complete provenance chain validation."""

    def test_valid_chain_single_link(self, current_time, future_expiry):
        """Single-link chain with valid signature and authority."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="valid-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        is_valid, reasons = validate_provenance_chain(
            prov,
            current_time=current_time,
            trusted_authorities={"trusted-ca"},
            known_algorithms={"sha256"},
        )
        assert is_valid is True
        assert len(reasons) == 0

    def test_valid_chain_multi_link(self, current_time, future_expiry):
        """Multi-link chain with monotonic trust and valid signatures."""
        root = SecurityProvenance(
            authority="root-ca",
            signature="root-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="ca:root",
            subject_version="1.0",
            trust_level=2,
        )
        leaf = SecurityProvenance(
            authority="trusted-ca",
            signature="leaf-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
            parent=root,
        )
        is_valid, reasons = validate_provenance_chain(
            leaf,
            current_time=current_time,
            trusted_authorities={"root-ca", "trusted-ca"},
            known_algorithms={"sha256"},
        )
        assert is_valid is True
        assert len(reasons) == 0

    def test_chain_expired_link_fails(self, current_time, past_time, expired_time):
        """Chain with expired link fails validation."""
        root = SecurityProvenance(
            authority="root-ca",
            signature="root-sig",
            signature_algorithm="sha256",
            issued_at=past_time,
            expires_at=expired_time,
            subject="ca:root",
            subject_version="1.0",
            trust_level=2,
        )
        leaf = SecurityProvenance(
            authority="trusted-ca",
            signature="leaf-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=expired_time,  # Will be expired
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
            parent=root,
        )
        is_valid, reasons = validate_provenance_chain(
            leaf,
            current_time=current_time,
            trusted_authorities={"root-ca", "trusted-ca"},
        )
        assert is_valid is False
        assert any("expired" in r.lower() for r in reasons)


# ---------------------------------------------------------------------------
# Tests: Serialization and determinism
# ---------------------------------------------------------------------------


class TestSerializationAndDeterminism:
    """Tests for deterministic serialization and canonical hashing."""

    def test_canonical_payload_deterministic(self, current_time, future_expiry):
        """Canonical payload is deterministic."""
        prov1 = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        prov2 = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        assert prov1.canonical_payload() == prov2.canonical_payload()

    def test_canonical_hash_deterministic(self, current_time, future_expiry):
        """Canonical hash is deterministic."""
        prov1 = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        prov2 = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        assert prov1.canonical_hash() == prov2.canonical_hash()

    def test_chain_hash_tuple_deterministic(self, current_time, future_expiry):
        """Chain hash tuple is deterministic."""
        root = SecurityProvenance(
            authority="root-ca",
            signature="root-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="ca:root",
            subject_version="1.0",
            trust_level=2,
        )
        leaf = SecurityProvenance(
            authority="trusted-ca",
            signature="leaf-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
            parent=root,
        )
        hashes1 = leaf.chain_hashes()
        hashes2 = leaf.chain_hashes()
        assert hashes1 == hashes2
        assert len(hashes1) == 2  # root + leaf

    def test_serialize_provenance_chain_deterministic(self, current_time, future_expiry):
        """Serialize function produces deterministic results."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        chain1 = serialize_provenance_chain(prov)
        chain2 = serialize_provenance_chain(prov)
        assert chain1 == chain2


# ---------------------------------------------------------------------------
# Tests: Chain completeness and canonicality
# ---------------------------------------------------------------------------


class TestChainCompleteness:
    """Tests for chain completeness and canonical ordering."""

    def test_single_link_is_complete(self, current_time, future_expiry):
        """Single-link chain is complete."""
        prov = SecurityProvenance(
            authority="trusted-ca",
            signature="sig123",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
        )
        assert is_provenance_chain_complete(prov) is True

    def test_multi_link_is_complete(self, current_time, future_expiry):
        """Multi-link chain is complete."""
        root = SecurityProvenance(
            authority="root-ca",
            signature="root-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="ca:root",
            subject_version="1.0",
            trust_level=2,
        )
        leaf = SecurityProvenance(
            authority="trusted-ca",
            signature="leaf-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
            parent=root,
        )
        assert is_provenance_chain_complete(leaf) is True

    def test_chain_is_canonical(self, current_time, future_expiry):
        """Chain with correct parent pointers is canonical."""
        root = SecurityProvenance(
            authority="root-ca",
            signature="root-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="ca:root",
            subject_version="1.0",
            trust_level=2,
        )
        leaf = SecurityProvenance(
            authority="trusted-ca",
            signature="leaf-sig",
            signature_algorithm="sha256",
            issued_at=current_time,
            expires_at=future_expiry,
            subject="loader:example",
            subject_version="1.0",
            trust_level=2,
            parent=root,
        )
        assert is_provenance_chain_canonical(leaf) is True


# ---------------------------------------------------------------------------
# Tests: Trust level coercion
# ---------------------------------------------------------------------------


class TestTrustLevelCoercion:
    """Tests for TrustLevel enum coercion."""

    def test_trust_level_from_int(self):
        """TrustLevel coercion from int."""
        assert TrustLevel.from_value(0) == TrustLevel.UNTRUSTED
        assert TrustLevel.from_value(1) == TrustLevel.GUEST
        assert TrustLevel.from_value(2) == TrustLevel.TRUSTED

    def test_trust_level_from_string(self):
        """TrustLevel coercion from string."""
        assert TrustLevel.from_value("untrusted") == TrustLevel.UNTRUSTED
        assert TrustLevel.from_value("guest") == TrustLevel.GUEST
        assert TrustLevel.from_value("trusted") == TrustLevel.TRUSTED
        assert TrustLevel.from_value("authorized") == TrustLevel.TRUSTED

    def test_trust_level_invalid_raises(self):
        """Invalid trust level raises ValueError."""
        with pytest.raises(ValueError):
            TrustLevel.from_value(5)
        with pytest.raises(ValueError):
            TrustLevel.from_value("invalid")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
