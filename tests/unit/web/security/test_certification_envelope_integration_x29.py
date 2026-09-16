"""Certification envelope integration tests (CEIT-2.8.4.9).

Tests enriching security envelopes with certification metadata.
"""

import pytest
from chorais.web.security.certification_envelope import (
    CertificationEnvelopeExtension,
    enrich_envelope_with_certification,
)
from chorais.web.security.certification import (
    create_runtime_certificate,
    CertificateScope,
)


class TestCertificationEnvelopeExtension:
    """Test certification envelope extension."""

    def test_create_extension(self):
        """Create certification envelope extension."""
        ext = CertificationEnvelopeExtension(
            certificate_id="cert_123",
            certificate_scope="subsystem",
            certification_issuer="backend",
        )

        assert ext.certificate_id == "cert_123"
        assert ext.certificate_scope == "subsystem"

    def test_extension_to_dict(self):
        """Test serializing extension to dict."""
        ext = CertificationEnvelopeExtension(
            certificate_id="cert_123",
            certificate_scope="subsystem",
            certificate_signature_verified=True,
            certificate_expiry_valid=True,
        )

        ext_dict = ext.to_dict()

        assert ext_dict["certificate_id"] == "cert_123"
        assert ext_dict["certificate_signature_verified"] is True
        assert ext_dict["certificate_expiry_valid"] is True


class TestEnvelopeEnrichment:
    """Test envelope enrichment with certification."""

    def test_enrich_envelope_with_certificate(self):
        """Test enriching envelope with certificate."""
        base_envelope = {
            "request_id": "req_1",
            "user_id": "user_123",
            "session_id": "session_abc",
        }

        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        enriched = enrich_envelope_with_certification(
            base_envelope,
            certificate=cert,
        )

        assert "certification" in enriched
        assert enriched["certification"]["certificate_id"] == cert.certificate_id
        assert enriched["certification"]["certificate_signature_verified"] is True
        assert enriched["certification"]["certificate_expiry_valid"] is True

    def test_enrich_envelope_without_certificate(self):
        """Test enriching envelope without certificate."""
        base_envelope = {
            "request_id": "req_1",
            "user_id": "user_123",
        }

        enriched = enrich_envelope_with_certification(base_envelope)

        assert "certification" in enriched
        assert enriched["certification"]["certificate_id"] is None

    def test_enrich_with_provenance_certificate(self):
        """Test enriching with provenance certificate link."""
        base_envelope = {"request_id": "req_1"}

        cert = create_runtime_certificate(
            issuer="backend",
            subject="user_123",
            subject_type="user",
            scope=CertificateScope.SUBSYSTEM,
        )

        enriched = enrich_envelope_with_certification(
            base_envelope,
            certificate=cert,
            provenance_certificate_id="prov_cert_123",
            governance_certificate_id="gov_cert_456",
        )

        assert enriched["certification"]["provenance_certificate_id"] == "prov_cert_123"
        assert enriched["certification"]["governance_certificate_id"] == "gov_cert_456"

    def test_enrich_preserves_base_fields(self):
        """Test enrichment preserves base envelope fields."""
        base_envelope = {
            "request_id": "req_1",
            "user_id": "user_123",
            "session_id": "session_abc",
            "custom_field": "custom_value",
        }

        enriched = enrich_envelope_with_certification(base_envelope)

        assert enriched["request_id"] == "req_1"
        assert enriched["user_id"] == "user_123"
        assert enriched["session_id"] == "session_abc"
        assert enriched["custom_field"] == "custom_value"
        assert "certification" in enriched
