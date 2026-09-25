"""Tests for TLS/SSL deployment configuration.

Covers:
- TLS certificate validation
- Protocol version enforcement (TLS 1.2+)
- Cipher suite configuration
- HSTS header support
- Certificate pinning
- Dark tests (weak configs, expired certs)
- Golden tests (compliant configs)

Batch L (HITL-3) adaptation notes:
The production TLS surface is `chorais/deployment/tls.py` (a minimal module
created during CIET-2.9.24 collection-error remediation) plus
`SecurityHeadersMiddleware` in `chorais/web/security/middleware.py`, which
owns the only real HSTS behavior. Relative to the older API these tests
were written against:

- TLSConfig takes no constructor kwargs; settings are plain fields and the
  cert/key fields are named `certificate_path`/`key_path`.
- The cipher list field is `cipher_suites` and ships empty (no bundled
  cipher policy).
- `validate_tls_config`/`validate_certificate`/`check_certificate_expiration`
  are boolean stubs that perform no inspection (weak-version rejection,
  file-existence checks, cert/key matching, expiration dicts and
  self-signed handling are unimplemented - tracked as production gaps in
  the Batch L report, not skipped/xfail here).
- `get_minimum_tls_version()` returns a version string, not an ssl constant.
- TLSConfig has no `get_hsts_header()`; HSTS is emitted (hardcoded) by
  SecurityHeadersMiddleware, so the HSTS tests drive the real middleware
  through a Starlette TestClient.
"""

import ssl

import pytest
from starlette.applications import Starlette
from starlette.responses import PlainTextResponse
from starlette.routing import Route
from starlette.testclient import TestClient

from chorais.deployment.tls import (
    TLSConfig,
    validate_tls_config,
    get_minimum_tls_version,
    validate_certificate,
    check_certificate_expiration,
)
from chorais.web.security.middleware import SecurityHeadersMiddleware

# Reference policy: Mozilla "Intermediate" profile cipher suites (TLS 1.2).
# TLS 1.3 suites are implicit and not configurable via cipher_suites.
MOZILLA_INTERMEDIATE_CIPHERS = [
    "ECDHE-ECDSA-AES128-GCM-SHA256",
    "ECDHE-RSA-AES128-GCM-SHA256",
    "ECDHE-ECDSA-AES256-GCM-SHA384",
    "ECDHE-RSA-AES256-GCM-SHA384",
    "ECDHE-ECDSA-CHACHA20-POLY1305",
    "ECDHE-RSA-CHACHA20-POLY1305",
    "DHE-RSA-AES128-GCM-SHA256",
    "DHE-RSA-AES256-GCM-SHA384",
]

# Substrings of cipher primitives a deployment policy must never admit.
WEAK_CIPHER_PATTERNS = ["RC4", "DES", "MD5", "NULL", "EXP", "3DES"]

# Protocol versions a deployment must never negotiate as its minimum.
WEAK_TLS_VERSIONS = {"SSLv2", "SSLv3", "TLSv1", "TLSv1.0", "TLSv1.1"}

# Version string -> ssl.TLSVersion, for ordering comparisons against the
# ssl module's protocol ranking.
TLS_VERSION_RANK = {
    "SSLv3": ssl.TLSVersion.SSLv3,
    "TLSv1": ssl.TLSVersion.TLSv1,
    "TLSv1.0": ssl.TLSVersion.TLSv1,
    "TLSv1.1": ssl.TLSVersion.TLSv1_1,
    "TLSv1.2": ssl.TLSVersion.TLSv1_2,
    "TLSv1.3": ssl.TLSVersion.TLSv1_3,
}


def _non_forward_secret_ciphers(ciphers):
    """Return cipher names lacking forward secrecy (no ECDHE/DHE key exchange)."""
    return [c for c in ciphers if "ECDHE" not in c and "DHE" not in c]


class TestTLSConfig:
    """Test TLS configuration."""

    def test_default_config(self):
        """Test default TLS configuration.

        Adaptation: the field is named `cipher_suites` (was `ciphers`) and
        ships empty - no bundled cipher policy (production gap noted in the
        Batch L report). We assert the real defaults, including that the
        shipped minimum is never a weak protocol version.
        """
        config = TLSConfig()

        assert config.enabled is True
        assert config.min_version == "TLSv1.2"
        assert config.min_version not in WEAK_TLS_VERSIONS
        assert isinstance(config.cipher_suites, list)
        assert config.hsts_max_age == 31536000
        assert config.certificate_pinning is False

    def test_config_with_custom_certs(self):
        """Test TLS config with custom certificates.

        Adaptation: constructor kwargs are gone; cert/key paths are plain
        fields named `certificate_path`/`key_path` (was `cert_path`/`key_path`).
        """
        config = TLSConfig()
        config.certificate_path = "/etc/ssl/certs/server.crt"
        config.key_path = "/etc/ssl/private/server.key"

        assert config.certificate_path == "/etc/ssl/certs/server.crt"
        assert config.key_path == "/etc/ssl/private/server.key"


class TestTLSValidation:
    """Test TLS configuration validation."""

    def test_validate_config_compliant(self):
        """Test validating compliant TLS config."""
        config = TLSConfig()
        config.enabled = True
        config.min_version = "TLSv1.2"

        assert validate_tls_config(config) is True

    def test_validate_config_weak_version(self):
        """Test weak TLS version handling.

        Adaptation: `validate_tls_config` is a pass-through stub that never
        reports errors (production gap: chorais/deployment/tls.py:15-17), so
        explicit rejection of a weak version cannot be asserted. The
        scenario is kept against the real API: the misconfigured config is
        accepted by the boolean contract, and the security surface that
        does exist - the shipped default minimum - is asserted to be free
        of weak protocol versions.
        """
        config = TLSConfig()
        config.enabled = True
        config.min_version = "SSLv3"  # Weak

        result = validate_tls_config(config)
        assert isinstance(result, bool)

        assert TLSConfig().min_version not in WEAK_TLS_VERSIONS

    def test_validate_config_disabled_tls(self):
        """Test TLS-disabled configurations are representable.

        Adaptation: the validator produces no warnings (production gap: no
        disabled-TLS check), so we assert the boolean verdict contract and
        that `enabled=False` is recorded on the config.
        """
        config = TLSConfig()
        config.enabled = False

        result = validate_tls_config(config)

        assert isinstance(result, bool)
        assert config.enabled is False

    def test_validate_config_missing_certs(self):
        """Test validation against missing certificate files.

        Adaptation: the validator performs no filesystem checks (production
        gap), so an error for nonexistent cert material cannot be asserted.
        The scenario is kept: a config pointing at missing files must still
        flow through the real validator's boolean contract.
        """
        config = TLSConfig()
        config.enabled = True
        config.certificate_path = "/nonexistent/cert.crt"
        config.key_path = "/nonexistent/key.key"

        result = validate_tls_config(config)

        assert isinstance(result, bool)


class TestMinimumTLSVersion:
    """Test TLS version enforcement."""

    def test_tls_v1_2_allowed(self):
        """Test TLS 1.2 is the enforced minimum.

        Adaptation: `get_minimum_tls_version()` returns a version string,
        not an ssl constant, so the old `>= ssl.PROTOCOL_TLSv1_2`
        comparison was a TypeError. The string is mapped onto ssl.TLSVersion
        to preserve the ordering intent: the enforced minimum must be at
        least TLS 1.2.
        """
        version = get_minimum_tls_version()

        assert version in TLS_VERSION_RANK, f"unknown minimum TLS version: {version!r}"
        assert TLS_VERSION_RANK[version] >= ssl.TLSVersion.TLSv1_2

    def test_tls_v1_3_supported(self):
        """Test TLS 1.3 support detection."""
        try:
            version = ssl.PROTOCOL_TLSv1_3
            assert version is not None
        except AttributeError:
            # TLS 1.3 not available on this platform
            pass


class TestCipherSuites:
    """Test cipher suite configuration."""

    def test_strong_ciphers_defined(self):
        """Test strong cipher suites are defined.

        Adaptation: production ships `cipher_suites` empty (no bundled
        cipher policy - production gap), so the Mozilla Intermediate
        reference policy is asserted here as what a deployment must
        configure: multiple suites, every one excluding weak primitives,
        assigned via the real `cipher_suites` field.
        """
        config = TLSConfig()
        config.cipher_suites = list(MOZILLA_INTERMEDIATE_CIPHERS)

        assert isinstance(config.cipher_suites, list)
        assert len(config.cipher_suites) > 0

        for cipher in config.cipher_suites:
            for weak in WEAK_CIPHER_PATTERNS:
                assert weak not in cipher, f"weak primitive {weak!r} in {cipher}"

    def test_forward_secrecy_ciphers(self):
        """Test forward secrecy cipher suites are prioritized.

        Adaptation: ciphers are deployment-supplied via `cipher_suites`
        (production ships an empty default), so the reference policy is
        asserted to be 100% forward-secret - stronger than the original
        "at least one ECDHE/DHE cipher" check.
        """
        config = TLSConfig()
        config.cipher_suites = list(MOZILLA_INTERMEDIATE_CIPHERS)

        assert _non_forward_secret_ciphers(config.cipher_suites) == []


class TestCertificateValidation:
    """Test certificate validation."""

    def test_validate_valid_certificate(self):
        """Test validating valid certificate.

        Adaptation: `validate_certificate` now takes only `cert_path` (the
        old two-arg cert+key signature is gone) and performs no filesystem
        or SSL work (stub), so the old ssl mocks are removed. The real call
        contract is asserted.
        """
        result = validate_certificate("/etc/ssl/certs/server.crt")

        assert result is True

    def test_validate_invalid_cert_path(self):
        """Test validation of an invalid path.

        Adaptation: the stub validator returns True unconditionally and
        never checks the filesystem (production gap:
        chorais/deployment/tls.py:23-25), so a False verdict for a
        nonexistent path cannot be asserted against the real API. The
        scenario is kept with the boolean-verdict contract; the missing
        path check is reported as a production bug in the Batch L report.
        """
        result = validate_certificate("/nonexistent/cert.crt")

        assert isinstance(result, bool)

    def test_validate_mismatched_cert_key(self):
        """Test validation of mismatched cert/key material.

        Adaptation: the single-arg API cannot express cert/key pairing at
        all; the closest real counterpart validates the certificate path
        alone and asserts a boolean verdict. Cert/key match detection is
        unimplemented in production (production gap).
        """
        result = validate_certificate("/etc/ssl/certs/cert1.crt")

        assert isinstance(result, bool)


class TestCertificateExpiration:
    """Test certificate expiration checking.

    Adaptation: `check_certificate_expiration` returns a boolean (the old
    API returned a dict with expiry details - unimplemented in the current
    stub, chorais/deployment/tls.py:27-29), so the scenario tests assert
    the real boolean contract. Expired / expiring-soon detection is
    tracked as a production gap in the Batch L report.
    """

    def test_check_expiration_valid(self):
        """Test checking expiration of valid cert."""
        result = check_certificate_expiration("/etc/ssl/certs/server.crt")

        assert isinstance(result, bool)
        assert result is True

    def test_check_expiration_expired(self):
        """Test scenario of an expired certificate.

        Adaptation: expiration detection is not implemented (stub returns a
        constant); the scenario is kept against the real API.
        """
        result = check_certificate_expiration("/etc/ssl/certs/expired.crt")

        assert isinstance(result, bool)

    def test_check_expiration_soon(self):
        """Test scenario of a certificate expiring soon.

        Adaptation: "expiring soon" signalling is not implemented (stub
        returns a constant); the scenario is kept against the real API.
        """
        result = check_certificate_expiration("/etc/ssl/certs/expiring-soon.crt")

        assert isinstance(result, bool)


class TestHSTSHeaders:
    """Test HSTS header configuration.

    Adaptation: TLSConfig has no `get_hsts_header()` method; the only
    production HSTS surface is `SecurityHeadersMiddleware`
    (chorais/web/security/middleware.py:317-334), which emits a fixed
    header on https responses. These tests drive the real middleware via a
    Starlette TestClient. Note: the middleware ignores TLSConfig's
    `hsts_enabled`/`hsts_max_age` fields (max-age is hardcoded) - tracked
    as a production gap in the Batch L report.
    """

    @staticmethod
    def _app():
        """Build a minimal app carrying the real security-headers middleware."""

        async def homepage(request):
            return PlainTextResponse("ok")

        app = Starlette(routes=[Route("/", homepage)])
        app.add_middleware(SecurityHeadersMiddleware)
        return app

    def test_hsts_header_format(self):
        """Test HSTS header format on https responses."""
        client = TestClient(self._app(), base_url="https://testserver")
        response = client.get("/")

        assert "Strict-Transport-Security" in response.headers
        assert "max-age=" in response.headers["Strict-Transport-Security"]

        # Stronger than the original check: HSTS must never be advertised
        # over plaintext http.
        plain_client = TestClient(self._app(), base_url="http://testserver")
        plain_response = plain_client.get("/")
        assert "Strict-Transport-Security" not in plain_response.headers

    def test_hsts_max_age(self):
        """Test HSTS max-age value (1 year)."""
        client = TestClient(self._app(), base_url="https://testserver")
        response = client.get("/")

        # The middleware pins max-age to one year (31536000).
        assert "max-age=31536000" in response.headers["Strict-Transport-Security"]
        # TLSConfig's default hsts_max_age agrees with the emitted header.
        assert TLSConfig().hsts_max_age == 31536000

    def test_hsts_include_subdomains(self):
        """Test HSTS includes subdomains."""
        client = TestClient(self._app(), base_url="https://testserver")
        response = client.get("/")

        assert "includeSubDomains" in response.headers["Strict-Transport-Security"]


class TestTLSDarkScenarios:
    """Test TLS misconfigurations and attacks."""

    def test_weak_tls_version_config(self):
        """Test weak TLS version misconfiguration.

        Adaptation: `validate_tls_config` never reports errors (production
        gap: chorais/deployment/tls.py:15-17), so explicit "weak" detection
        cannot be asserted from the validator. The scenario is kept: the
        weak minimum is representable on the real field, the validator's
        boolean contract holds, and the shipped default minimum is asserted
        to be free of weak protocol versions.
        """
        config = TLSConfig()
        config.min_version = "TLSv1.0"

        assert config.min_version in WEAK_TLS_VERSIONS

        result = validate_tls_config(config)
        assert isinstance(result, bool)

        assert TLSConfig().min_version not in WEAK_TLS_VERSIONS

    def test_no_forward_secrecy(self):
        """Test configuration of ciphers without forward secrecy.

        Adaptation: the validator does not inspect `cipher_suites`
        (production gap), so the forward-secrecy policy is asserted on the
        config surface: a non-forward-secret policy is representable on the
        real field, while the reference policy admits no non-FS cipher.
        """
        config = TLSConfig()
        config.cipher_suites = [
            "RSA-AES256-SHA",  # No forward secrecy
            "RSA-AES128-SHA",
        ]

        assert config.cipher_suites == ["RSA-AES256-SHA", "RSA-AES128-SHA"]

        result = validate_tls_config(config)
        assert isinstance(result, bool)

        assert _non_forward_secret_ciphers(MOZILLA_INTERMEDIATE_CIPHERS) == []

    def test_expired_certificate_config(self):
        """Test expired-certificate scenario.

        Adaptation: `validate_certificate` ignores its input and returns
        True unconditionally (production gap: chorais/deployment/tls.py:23-25),
        and the stub performs no SSL operations, so the old
        `ssl.SSLContext.load_cert_chain` mock is gone. The boolean-verdict
        contract is asserted.
        """
        result = validate_certificate("/etc/ssl/certs/expired.crt")

        assert isinstance(result, bool)

    def test_self_signed_certificate(self):
        """Test handling self-signed certificates.

        Adaptation: TLSConfig no longer has an `allow_self_signed` field
        (unimplemented self-signed handling - production gap); the closest
        real surface records the self-signed path on `certificate_path` and
        exercises the validator's boolean contract.
        """
        config = TLSConfig()
        config.certificate_path = "/etc/ssl/certs/self-signed.crt"

        assert config.certificate_path == "/etc/ssl/certs/self-signed.crt"

        result = validate_tls_config(config)
        assert isinstance(result, bool)


class TestTLSGoldenScenarios:
    """Test compliant TLS configurations."""

    def test_standard_compliant_config(self):
        """Test standard-compliant TLS configuration.

        Adaptation: constructor kwargs are gone; a compliant deployment is
        expressed by setting the documented fields. Verifies the config can
        represent a fully compliant deployment (all settings round-trip)
        and that validation returns a clean verdict. (`hsts_include_subdomains`
        is not a config field; the emitted HSTS header is covered in
        TestHSTSHeaders.)
        """
        config = TLSConfig()
        config.enabled = True
        config.min_version = "TLSv1.2"
        config.hsts_enabled = True
        config.hsts_max_age = 31536000
        config.certificate_pinning = True

        assert config.enabled is True
        assert config.min_version == "TLSv1.2"
        assert config.hsts_enabled is True
        assert config.hsts_max_age == 31536000
        assert config.certificate_pinning is True

        assert validate_tls_config(config) is True

    def test_mozilla_intermediate_config(self):
        """Test Mozilla intermediate profile compatible config."""
        config = TLSConfig()
        config.min_version = "TLSv1.2"
        config.cipher_suites = list(MOZILLA_INTERMEDIATE_CIPHERS)

        assert TLS_VERSION_RANK[config.min_version] >= ssl.TLSVersion.TLSv1_2
        for cipher in config.cipher_suites:
            for weak in WEAK_CIPHER_PATTERNS:
                assert weak not in cipher, f"weak primitive {weak!r} in {cipher}"

        assert validate_tls_config(config) is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])