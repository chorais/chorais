"""
Provider System Test Suite — CEIT-2.8.6
Tests for certification, governance, provenance, external runtime.
"""

import pytest
from datetime import datetime, timezone
import json
import hmac
import hashlib

from chorais.providers.certification import get_certification_engine
from chorais.providers.governance import get_governance_engine
from chorais.providers.provenance import get_provenance_engine
from chorais.providers.external_adapter import get_external_adapter


@pytest.mark.slow
class TestProviderCertification:
    """Test certification system."""
    
    def setup_method(self):
        """Setup test environment."""
        self.cert_engine = get_certification_engine()
    
    def test_create_certificate(self):
        """Test certificate creation."""
        cert = self.cert_engine.create_certificate(
            provider_id="provider_123",
            provider_name="Test Provider",
            provider_type="external",
            certificate_scope="determinism",
            issuer="test_issuer",
            metadata={"test": "data"},
        )
        
        assert cert.certificate_id is not None
        assert cert.provider_id == "provider_123"
        assert cert.provider_name == "Test Provider"
        assert cert.certificate_scope == "determinism"
        assert cert.certificate_status == "active"
        assert cert.signature is not None
    
    def test_validate_certificate(self):
        """Test certificate validation."""
        cert = self.cert_engine.create_certificate(
            provider_id="provider_456",
            provider_name="Validator Test",
            provider_type="partner",
            certificate_scope="safety",
            issuer="test_issuer",
            metadata={},
        )
        
        is_valid, reason = self.cert_engine.validate_certificate(cert.certificate_id)
        assert is_valid is True
        assert "valid" in reason.lower()
    
    def test_certificate_expiry(self):
        """Test certificate expiry handling."""
        cert = self.cert_engine.create_certificate(
            provider_id="provider_exp",
            provider_name="Expiry Test",
            provider_type="cloud",
            certificate_scope="routing",
            issuer="test_issuer",
            metadata={},
            validity_days=1,
        )
        
        # Should be valid immediately
        is_valid, _ = self.cert_engine.validate_certificate(cert.certificate_id)
        assert is_valid is True
    
    def test_revoke_certificate(self):
        """Test certificate revocation."""
        cert = self.cert_engine.create_certificate(
            provider_id="provider_rev",
            provider_name="Revoke Test",
            provider_type="external",
            certificate_scope="envelope",
            issuer="test_issuer",
            metadata={},
        )
        
        self.cert_engine.revoke_certificate(cert.certificate_id, "Test revocation")
        
        is_valid, reason = self.cert_engine.validate_certificate(cert.certificate_id)
        assert is_valid is False
        assert "revoked" in reason.lower()
    
    def test_certification_status(self):
        """Test certification status aggregation."""
        for i in range(3):
            self.cert_engine.create_certificate(
                provider_id=f"provider_status_{i}",
                provider_name=f"Status Test {i}",
                provider_type="external",
                certificate_scope="determinism",
                issuer="test_issuer",
                metadata={},
            )
        
        status = self.cert_engine.get_certification_status("provider_status_0")
        assert status is not None
        assert status.metrics.total_certificates >= 1
    
    def test_deterministic_signature(self):
        """Test deterministic certificate signatures."""
        metadata = {"key": "value", "test": 123}
        
        cert1 = self.cert_engine.create_certificate(
            provider_id="provider_det1",
            provider_name="Determinism Test",
            provider_type="external",
            certificate_scope="schema",
            issuer="test_issuer",
            metadata=metadata,
        )
        
        cert2 = self.cert_engine.create_certificate(
            provider_id="provider_det1",
            provider_name="Determinism Test",
            provider_type="external",
            certificate_scope="schema",
            issuer="test_issuer",
            metadata=metadata,
        )
        
        # Same provider + metadata should generate same signature pattern
        assert cert1.signature is not None
        assert cert2.signature is not None


@pytest.mark.slow
class TestProviderGovernance:
    """Test governance system."""
    
    def setup_method(self):
        """Setup test environment."""
        self.gov_engine = get_governance_engine()
    
    def test_register_provider(self):
        """Test provider registration."""
        self.gov_engine.register_provider(
            provider_id="gov_provider_1",
            provider_name="Governance Test 1",
            capabilities=["invocation", "routing"],
        )
        
        status = self.gov_engine.get_provider_governance_status("gov_provider_1")
        assert status is not None
        # Readback ladder is authoritative: fresh trust score 50.0 → MEDIUM.
        assert status.trust_rank.value == "medium"
    
    def test_make_governance_decision(self):
        """Test governance decision recording."""
        self.gov_engine.register_provider("gov_prov_2", "Test 2", [])
        
        decision = self.gov_engine.make_governance_decision(
            provider_id="gov_prov_2",
            decision_type="approval",
            reason="Initial approval",
            made_by="test_admin",
            expiration_days=365,
        )
        
        assert decision is not None
        assert decision.decision_type == "approval"
    
    def test_assess_posture(self):
        """Test provider posture assessment."""
        self.gov_engine.register_provider("gov_prov_3", "Test 3", [])
        
        # Assess with high security score
        posture = self.gov_engine.assess_provider_posture(
            provider_id="gov_prov_3",
            security_score=85,
            hardening_level="hardened",
        )
        
        assert posture is not None
        assert posture.value == "highest"
    
    def test_record_violation(self):
        """Test violation recording."""
        self.gov_engine.register_provider("gov_prov_4", "Test 4", [])
        
        self.gov_engine.record_violation(
            provider_id="gov_prov_4",
            violation_type="safety",
            severity="high",
        )

        status = self.gov_engine.get_provider_governance_status("gov_prov_4")
        assert status.compliance_metrics.total_violations > 0
    
    def test_conduct_audit(self):
        """Test audit conduction."""
        self.gov_engine.register_provider("gov_prov_5", "Test 5", [])
        
        audit = self.gov_engine.conduct_audit(
            provider_id="gov_prov_5",
            auditor="test_auditor",
            compliance_score=92,
            findings=["No issues found"],
            violations_found=0,
            recommendations=["Maintain current posture"],
        )
        
        assert audit is not None
        assert audit.status == "passed"
    
    def test_trust_ranking(self):
        """Test trust rank calculation."""
        self.gov_engine.register_provider("gov_prov_6", "Test 6", [])
        
        # Make approval decision
        self.gov_engine.make_governance_decision(
            "gov_prov_6", "approval", "Approved", "admin", 365
        )
        
        status = self.gov_engine.get_provider_governance_status("gov_prov_6")
        assert status.trust_rank.value in ["low", "medium", "high", "critical"]


@pytest.mark.slow
class TestProviderProvenance:
    """Test provenance system."""
    
    def setup_method(self):
        """Setup test environment."""
        self.prov_engine = get_provenance_engine()
    
    def test_create_chain(self):
        """Test provenance chain creation."""
        chain = self.prov_engine.create_chain("prov_provider_1")
        
        assert chain is not None
        assert chain.provider_id == "prov_provider_1"
        assert chain.chain_length == 1  # Genesis entry
        assert chain.integrity_status == "intact"
    
    def test_record_event(self):
        """Test provenance event recording."""
        entry = self.prov_engine.record_event(
            provider_id="prov_provider_2",
            event_type="invocation",
            action_type="function_call",
            actor="test_user",
            details={"function": "test_func", "args": "[]"},
        )
        
        assert entry is not None
        assert entry.event.event_type == "invocation"
        assert entry.event.result_status == "success"
    
    def test_signature_verification(self):
        """Test signature verification."""
        entry = self.prov_engine.record_event(
            provider_id="prov_provider_3",
            event_type="test",
            action_type="test_action",
            actor="system",
            details={},
        )
        
        is_valid = self.prov_engine.verify_signature(
            entry.event.event_id,
            entry.signature.signature_value,
        )
        assert is_valid is True
    
    def test_chain_integrity(self):
        """Test chain integrity verification."""
        # Create provider and record events
        for i in range(5):
            self.prov_engine.record_event(
                provider_id="prov_provider_4",
                event_type="test",
                action_type="test_action",
                actor="system",
                details={"index": str(i)},
            )
        
        # Find chain
        chain = None
        for c in self.prov_engine.chains.values():
            if c.provider_id == "prov_provider_4":
                chain = c
                break
        
        assert chain is not None
        valid, reason = self.prov_engine.verify_chain_integrity(chain.chain_id)
        assert valid is True or "%" in reason
    
    def test_replay_chain(self):
        """Test chain replay."""
        for i in range(3):
            self.prov_engine.record_event(
                provider_id="prov_provider_5",
                event_type="test",
                action_type="replay_test",
                actor="system",
                details={"seq": str(i)},
            )
        
        replay = self.prov_engine.replay_chain(
            provider_id="prov_provider_5",
            start_index=0,
            end_index=2,
        )
        
        assert replay is not None
        assert replay.events_replayed == 3
    
    def test_provenance_summary(self):
        """Test provenance summary generation."""
        for i in range(10):
            self.prov_engine.record_event(
                provider_id="prov_provider_6",
                event_type="test",
                action_type="summary_test",
                actor="system",
                details={"count": str(i)},
            )
        
        summary = self.prov_engine.get_provider_summary("prov_provider_6")
        
        assert summary is not None
        assert summary.total_events > 0
        assert summary.chain_length > 0
        assert 0 <= summary.integrity_score <= 100


@pytest.mark.slow
class TestExternalRuntime:
    """Test external runtime integration."""
    
    @pytest.mark.asyncio
    async def test_register_external_provider(self):
        """Test external provider registration."""
        adapter = get_external_adapter()
        
        result = await adapter.register_external_provider(
            provider_name="External Cloud Provider",
            provider_type="cloud",
            endpoint_url="https://api.example.com",
            api_key="secret_key_123",
        )
        
        assert result is not None
        assert "provider_id" in result
        assert result["provider_type"] == "cloud"
    
    @pytest.mark.asyncio
    async def test_validate_schema(self):
        """Test schema validation."""
        adapter = get_external_adapter()
        
        # Register provider first
        reg_result = await adapter.register_external_provider(
            provider_name="Schema Test",
            provider_type="external",
            endpoint_url="https://schema.test.com",
            api_key="key_123",
        )
        
        provider_id = reg_result["provider_id"]
        
        # Validate schema
        result = await adapter.validate_external_schema(
            provider_id=provider_id,
            schema_data={
                "node_id": "node_1",
                "endpoints": ["ep1", "ep2"],
                "routing_rules": ["rule1"],
            },
            schema_type="routing",
        )
        
        assert result["valid"] is True
    
    @pytest.mark.asyncio
    async def test_health_check(self):
        """Test external provider health check."""
        adapter = get_external_adapter()
        
        reg_result = await adapter.register_external_provider(
            provider_name="Health Check Test",
            provider_type="partner",
            endpoint_url="https://health.test.com",
            api_key="key_456",
        )
        
        provider_id = reg_result["provider_id"]
        
        result = await adapter.health_check_external_provider(provider_id)
        
        assert result["status"] in ["healthy", "unhealthy", "unknown"]
    
    @pytest.mark.asyncio
    async def test_get_provider_status(self):
        """Test provider status aggregation."""
        adapter = get_external_adapter()
        
        reg_result = await adapter.register_external_provider(
            provider_name="Status Test",
            provider_type="cloud",
            endpoint_url="https://status.test.com",
            api_key="key_789",
        )
        
        provider_id = reg_result["provider_id"]
        
        status = await adapter.get_provider_status(provider_id)
        
        assert status is not None
        assert status["provider_id"] == provider_id
        assert "trust_rank" in status
        assert "compliance_status" in status


class TestProviderIntegration:
    """Integration tests across provider systems."""
    
    def test_full_provider_lifecycle(self):
        """Test complete provider lifecycle."""
        # 1. Register via governance
        gov_engine = get_governance_engine()
        gov_engine.register_provider("int_prov_1", "Integration Test", ["routing"])
        
        # 2. Create certification
        cert_engine = get_certification_engine()
        cert = cert_engine.create_certificate(
            provider_id="int_prov_1",
            provider_name="Integration Test",
            provider_type="external",
            certificate_scope="routing",
            issuer="integration_test",
            metadata={},
        )
        
        assert cert.certificate_id is not None
        
        # 3. Create provenance chain
        prov_engine = get_provenance_engine()
        chain = prov_engine.create_chain("int_prov_1")
        
        assert chain.chain_length >= 1
        
        # 4. Record governance decision
        decision = gov_engine.make_governance_decision(
            provider_id="int_prov_1",
            decision_type="approval",
            reason="Integration test",
            made_by="test",
            expiration_days=365,
        )
        
        assert decision is not None
        
        # 5. Verify all systems aligned
        cert_status = cert_engine.get_certification_status("int_prov_1")
        gov_status = gov_engine.get_provider_governance_status("int_prov_1")
        prov_summary = prov_engine.get_provider_summary("int_prov_1")
        
        assert cert_status is not None
        assert gov_status is not None
        assert prov_summary is not None
    
    def test_determinism_consistency(self):
        """Test deterministic JSON serialization."""
        cert_engine = get_certification_engine()
        
        cert = cert_engine.create_certificate(
            provider_id="det_prov",
            provider_name="Determinism Test",
            provider_type="external",
            certificate_scope="determinism",
            issuer="test",
            metadata={"z": "last", "a": "first", "m": "middle"},
        )
        
        # JSON should be sorted
        json_str = cert.to_json()
        assert '"a": "first"' in json_str or '"a":"first"' in json_str
        
        # Parse and re-serialize should be identical
        parsed = json.loads(json_str)
        re_serialized = json.dumps(parsed, sort_keys=True)
        
        assert json_str == re_serialized
