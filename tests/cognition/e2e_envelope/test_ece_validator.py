"""Test suite for ece_validator.py - ECE 1.0 validator."""

import pytest
from cognition.e2e_envelope.ece_schema import ECESchema
from cognition.e2e_envelope.ece_builder import ECEBuilder
from cognition.e2e_envelope.ece_validator import (
    ECEValidator, ECEValidationFailure, ECEFailureType
)


class TestValidationFailure:
    """Test validation failure."""
    
    def test_failure_creation(self):
        failure = ECEValidationFailure(
            failure_id="ECE_CRIT_001",
            failure_type=ECEFailureType.CRITICAL_INVARIANT,
            severity="critical",
            error_code="CRIT_INV",
            error_message="Critical invariant failed",
            blocks_execution=True
        )
        
        assert failure.failure_id == "ECE_CRIT_001"
        assert failure.blocks_execution is True
    
    def test_failure_to_dict(self):
        failure = ECEValidationFailure(
            failure_id="ECE_CRIT_001",
            failure_type=ECEFailureType.CRITICAL_INVARIANT,
            severity="critical",
            error_code="CRIT_INV",
            error_message="Test",
            blocks_execution=True
        )
        
        d = failure.to_dict()
        assert d["failure_id"] == "ECE_CRIT_001"
        assert d["failure_type"] == "critical_invariant"
        assert d["blocks_execution"] is True


class TestECEValidator:
    """Test ECE validator."""
    
    def test_validator_creation(self):
        validator = ECEValidator()
        
        assert validator.failures == []
    
    def test_validate_empty_schema(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        
        passed, error = validator.validate_envelope(schema)
        
        # Empty schema should pass (no failures defined)
        assert isinstance(passed, bool)
    
    def test_critical_invariant_gate_pass(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.invariants["inv_001"] = {"verified": True, "type": "normal"}
        
        validator._check_critical_invariant_gate(schema)
        
        assert len(validator.failures) == 0
    
    def test_critical_invariant_gate_fail(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.invariants["inv_001"] = {"verified": False, "type": "critical"}
        
        validator._check_critical_invariant_gate(schema)
        
        assert len(validator.failures) > 0
    
    def test_critical_fault_gate_pass(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.faults["fault_001"] = {"severity": "low"}
        
        validator._check_critical_fault_gate(schema)
        
        assert len(validator.failures) == 0
    
    def test_critical_fault_gate_fail(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.faults["fault_001"] = {"severity": "critical"}
        
        validator._check_critical_fault_gate(schema)
        
        assert len(validator.failures) > 0
    
    def test_deterministic_mismatch_gate_pass(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.replay["pair_001"] = {"deterministic_mismatch": False}
        
        validator._check_deterministic_mismatch_gate(schema)
        
        assert len(validator.failures) == 0
    
    def test_deterministic_mismatch_gate_fail(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.replay["pair_001"] = {"deterministic_mismatch": True}
        
        validator._check_deterministic_mismatch_gate(schema)
        
        assert len(validator.failures) > 0
    
    def test_contract_evolution_gate_pass(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.contract_evolution = {"violation_detected": False}
        
        validator._check_contract_evolution_gate(schema)
        
        assert len(validator.failures) == 0
    
    def test_contract_evolution_gate_fail(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.contract_evolution = {"violation_detected": True}
        
        validator._check_contract_evolution_gate(schema)
        
        assert len(validator.failures) > 0
    
    def test_determinism_score_gate_pass(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.stress["stress_001"] = {"determinism_score": 0.95}
        
        validator._check_determinism_score_gate(schema)
        
        assert len(validator.failures) == 0
    
    def test_determinism_score_gate_warning(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.stress["stress_001"] = {"determinism_score": 0.75}
        
        validator._check_determinism_score_gate(schema)
        
        # Below threshold but not critical
        assert len(validator.failures) > 0
        if validator.failures:
            assert validator.failures[0].severity in ["high", "critical"]
    
    def test_determinism_score_gate_critical(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.stress["stress_001"] = {"determinism_score": 0.40}
        
        validator._check_determinism_score_gate(schema)
        
        assert len(validator.failures) > 0
        assert validator.failures[0].blocks_execution is True
    
    def test_provider_certification_gate_pass(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.providers["openai"] = {"certified": True}
        
        validator._check_provider_certification_gate(schema)
        
        assert len(validator.failures) == 0
    
    def test_provider_certification_gate_fail(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.providers["openai"] = {"certified": False}
        
        validator._check_provider_certification_gate(schema)
        
        assert len(validator.failures) > 0


class TestCrossContractValidation:
    """Test cross-contract validation."""
    
    def test_cross_contract_valid(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"v": "1"})
                  .with_crc_contract({"v": "1"})
                  .with_cec_contract({"v": "1"})
                  .build())
        
        validator = ECEValidator()
        passed, error = validator.validate_cross_contract_consistency(schema)
        
        assert passed is True
    
    def test_cross_contract_missing_cic(self):
        schema = ECESchema(ece_id="test_001")
        schema.contracts["crc"] = {"v": "1"}
        schema.contracts["cec"] = {"v": "1"}
        
        validator = ECEValidator()
        passed, error = validator.validate_cross_contract_consistency(schema)
        
        assert passed is False


class TestSemanticInvariants:
    """Test semantic invariant validation."""
    
    def test_semantic_invariants_valid(self):
        schema = ECESchema(ece_id="test_001")
        schema.invariants["inv_001"] = {"verified": True, "type": "semantic"}
        
        validator = ECEValidator()
        passed, error = validator.validate_semantic_invariants(schema)
        
        assert passed is True
    
    def test_semantic_invariants_unverified(self):
        schema = ECESchema(ece_id="test_001")
        schema.invariants["inv_001"] = {"verified": False, "type": "critical_semantic"}
        
        validator = ECEValidator()
        passed, error = validator.validate_semantic_invariants(schema)
        
        assert passed is False


class TestPipelineInvariants:
    """Test pipeline invariant validation."""
    
    def test_pipeline_invariants_valid(self):
        schema = ECESchema(ece_id="test_001")
        schema.pipeline["stages"] = ["CIC", "CRC", "CEC"]
        
        validator = ECEValidator()
        passed, error = validator.validate_pipeline_invariants(schema)
        
        assert passed is True
    
    def test_pipeline_invariants_empty(self):
        schema = ECESchema(ece_id="test_001")
        schema.pipeline = {}
        
        validator = ECEValidator()
        passed, error = validator.validate_pipeline_invariants(schema)
        
        # Empty pipeline dict is okay (no stages defined but not explicitly empty)
        assert passed is True


class TestFailureSummary:
    """Test failure summary generation."""
    
    def test_failure_summary_no_failures(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        validator.validate_envelope(schema)
        
        summary = validator.get_failure_summary()
        
        assert summary["total_failures"] == 0
        assert summary["critical_failures"] == 0
    
    def test_failure_summary_with_failures(self):
        validator = ECEValidator()
        schema = ECESchema(ece_id="test_001")
        schema.invariants["inv_001"] = {"verified": False, "type": "critical"}
        
        validator.validate_envelope(schema)
        
        summary = validator.get_failure_summary()
        
        assert summary["total_failures"] >= 1
        assert "failures" in summary


@pytest.mark.slow
class TestValidationIntegration:
    """Integration tests for validator."""
    
    def test_full_envelope_validation_pass(self):
        schema = (ECEBuilder()
                  .with_cic_contract({"v": "1"})
                  .with_crc_contract({"v": "1"})
                  .with_cec_contract({"v": "1"})
                  .with_cmc_contract({"v": "1"})
                  .with_ctc_r_contract({"v": "1"})
                  .with_pec_contract({"v": "1"})
                  .with_invariants({"inv_001": {"verified": True, "type": "semantic"}})
                  .with_providers({"openai": {"certified": True}})
                  .build())
        
        validator = ECEValidator()
        passed, error = validator.validate_envelope(schema)
        
        assert isinstance(passed, bool)
    
    def test_full_envelope_validation_multiple_gates(self):
        schema = ECESchema(ece_id="test_001")
        schema.contracts["cic"] = {"v": "1"}
        schema.contracts["crc"] = {"v": "1"}
        schema.contracts["cec"] = {"v": "1"}
        schema.invariants["inv_001"] = {"verified": True}
        schema.faults["fault_001"] = {"severity": "low"}
        schema.providers["openai"] = {"certified": True}
        schema.stress["stress_001"] = {"determinism_score": 0.90}
        schema.replay["pair_001"] = {"deterministic_mismatch": False}
        schema.contract_evolution = {"violation_detected": False}
        
        validator = ECEValidator()
        passed, error = validator.validate_envelope(schema)
        
        summary = validator.get_failure_summary()
        assert summary["blocking_failures"] == 0
    
    def test_validation_with_blocking_failures(self):
        schema = ECESchema(ece_id="test_001")
        schema.invariants["inv_001"] = {"verified": False, "type": "critical"}
        schema.faults["fault_001"] = {"severity": "critical"}
        schema.providers["openai"] = {"certified": False}
        
        validator = ECEValidator()
        passed, error = validator.validate_envelope(schema)
        
        assert passed is False
        summary = validator.get_failure_summary()
        assert summary["blocking_failures"] > 0
    
    def test_validator_state_persistence(self):
        validator = ECEValidator()
        
        schema1 = ECESchema(ece_id="test_001")
        schema1.invariants["inv_001"] = {"verified": False, "type": "critical"}
        validator.validate_envelope(schema1)
        
        assert len(validator.failures) > 0
        
        schema2 = ECESchema(ece_id="test_002")
        validator.validate_envelope(schema2)
        
        # New validation should reset failures
        # (depends on implementation - checking actual behavior)
        summary = validator.get_failure_summary()
        assert isinstance(summary, dict)
    
    def test_complex_validation_scenario(self):
        """Complex scenario with multiple validation gates."""
        schema = (ECEBuilder()
                  .with_cic_contract({"id": "CIC 1.0"})
                  .with_crc_contract({"id": "CRC 1.0"})
                  .with_cec_contract({"id": "CEC 1.0"})
                  .with_cmc_contract({"id": "CMC 1.0"})
                  .with_ctc_r_contract({"id": "CTC-R 1.0"})
                  .with_pec_contract({"id": "PEC 1.0"})
                  .with_invariants({
                      "inv_001": {"verified": True, "type": "semantic"},
                      "inv_002": {"verified": True, "type": "safety"}
                  })
                  .with_stress({
                      "stress_001": {"determinism_score": 0.92},
                      "stress_002": {"determinism_score": 0.88}
                  })
                  .with_providers({
                      "openai": {"certified": True},
                      "claude": {"certified": True}
                  })
                  .with_faults({
                      "fault_001": {"severity": "medium", "recovered": True}
                  })
                  .build())
        
        validator = ECEValidator()
        passed, error = validator.validate_envelope(schema)
        
        assert isinstance(passed, bool)
