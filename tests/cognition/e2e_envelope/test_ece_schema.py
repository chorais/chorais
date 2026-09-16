"""Test suite for ece_schema.py - ECE 1.0 schema."""

import pytest
from cognition.e2e_envelope.ece_schema import (
    ECESchema, ECEStatus, ECEContractComponent, ECEInvariant, ECEFailureGate,
    SchemaValidator
)


class TestECESchema:
    """Test ECE schema creation."""
    
    def test_schema_creation(self):
        schema = ECESchema(ece_id="ece_001")
        
        assert schema.ece_id == "ece_001"
        assert schema.status == ECEStatus.CREATED
    
    def test_schema_status_values(self):
        assert ECEStatus.CREATED.value == "created"
        assert ECEStatus.VALIDATED.value == "validated"
        assert ECEStatus.EXECUTED.value == "executed"
        assert ECEStatus.FAILED.value == "failed"
    
    def test_schema_contracts_dict(self):
        schema = ECESchema(ece_id="ece_001")
        schema.contracts["cic"] = {"name": "CIC 1.0"}
        
        assert schema.contracts["cic"]["name"] == "CIC 1.0"
    
    def test_schema_invariants_dict(self):
        schema = ECESchema(ece_id="ece_001")
        schema.invariants["inv_001"] = {"type": "semantic"}
        
        assert schema.invariants["inv_001"]["type"] == "semantic"
    
    def test_schema_compute_hash(self):
        schema = ECESchema(ece_id="ece_001")
        hash1 = schema.compute_hash()
        
        assert len(hash1) == 16
        assert hash1 == schema.ece_hash
    
    def test_schema_hash_deterministic(self):
        schema1 = ECESchema(ece_id="ece_001", timestamp="2026-07-13T00:00:00Z")
        schema2 = ECESchema(ece_id="ece_001", timestamp="2026-07-13T00:00:00Z")
        
        hash1 = schema1.compute_hash()
        hash2 = schema2.compute_hash()
        
        assert hash1 == hash2
    
    def test_schema_to_dict(self):
        schema = ECESchema(ece_id="ece_001")
        d = schema.to_dict()
        
        assert d["ece_id"] == "ece_001"
        assert "timestamp" in d
        assert "status" in d
    
    def test_schema_timestamp_iso8601(self):
        schema = ECESchema(ece_id="ece_001")
        
        assert schema.timestamp.endswith("Z")
        assert "T" in schema.timestamp


class TestContractComponent:
    """Test contract component."""
    
    def test_component_creation(self):
        component = ECEContractComponent(
            contract_name="CIC 1.0",
            contract_version="1.0",
            contract_status="complete",
            requirements_met=5,
            requirements_total=5
        )
        
        assert component.contract_name == "CIC 1.0"
        assert component.requirements_met == 5
    
    def test_component_to_dict(self):
        component = ECEContractComponent(
            contract_name="CIC 1.0",
            contract_version="1.0",
            contract_status="complete",
            requirements_met=5,
            requirements_total=5
        )
        
        d = component.to_dict()
        assert d["name"] == "CIC 1.0"
        assert d["requirements"] == "5/5"
    
    def test_component_with_error(self):
        component = ECEContractComponent(
            contract_name="CIC 1.0",
            contract_version="1.0",
            contract_status="failed",
            requirements_met=2,
            requirements_total=5,
            error_code="CRIT_001"
        )
        
        assert component.error_code == "CRIT_001"
    
    def test_component_partial_completion(self):
        component = ECEContractComponent(
            contract_name="CIC 1.0",
            contract_version="1.0",
            contract_status="partial",
            requirements_met=3,
            requirements_total=5
        )
        
        d = component.to_dict()
        assert d["requirements"] == "3/5"


class TestInvariant:
    """Test ECE invariant."""
    
    def test_invariant_creation(self):
        invariant = ECEInvariant(
            invariant_id="inv_001",
            invariant_type="semantic",
            description="Test invariant",
            verified=True
        )
        
        assert invariant.invariant_id == "inv_001"
        assert invariant.verified is True
    
    def test_invariant_to_dict(self):
        invariant = ECEInvariant(
            invariant_id="inv_001",
            invariant_type="semantic",
            description="Test invariant",
            verified=True
        )
        
        d = invariant.to_dict()
        assert d["id"] == "inv_001"
        assert d["verified"] is True
    
    def test_invariant_unverified(self):
        invariant = ECEInvariant(
            invariant_id="inv_002",
            invariant_type="critical",
            description="Critical invariant",
            verified=False,
            error_code="INV_FAILED"
        )
        
        assert invariant.verified is False
        assert invariant.error_code == "INV_FAILED"
    
    def test_invariant_types(self):
        types = ["semantic", "critical", "safety", "determinism"]
        
        for inv_type in types:
            invariant = ECEInvariant(
                invariant_id=f"inv_{inv_type}",
                invariant_type=inv_type,
                description=f"{inv_type} invariant",
                verified=True
            )
            assert invariant.invariant_type == inv_type


class TestFailureGate:
    """Test ECE failure gate."""
    
    def test_gate_creation(self):
        gate = ECEFailureGate(
            gate_id="gate_001",
            gate_type="critical_invariant",
            threshold=1.0,
            current_value=0.5,
            passes=True
        )
        
        assert gate.gate_id == "gate_001"
        assert gate.passes is True
    
    def test_gate_threshold_check(self):
        gate_pass = ECEFailureGate(
            gate_id="gate_001",
            gate_type="score",
            threshold=0.80,
            current_value=0.95,
            passes=True
        )
        
        gate_fail = ECEFailureGate(
            gate_id="gate_002",
            gate_type="score",
            threshold=0.80,
            current_value=0.70,
            passes=False
        )
        
        assert gate_pass.passes is True
        assert gate_fail.passes is False
    
    def test_gate_to_dict(self):
        gate = ECEFailureGate(
            gate_id="gate_001",
            gate_type="critical_invariant",
            threshold=1.0,
            current_value=0.5,
            passes=True
        )
        
        d = gate.to_dict()
        assert d["id"] == "gate_001"
        assert d["passes"] is True
    
    def test_gate_with_error(self):
        gate = ECEFailureGate(
            gate_id="gate_001",
            gate_type="critical_invariant",
            threshold=1.0,
            current_value=2.0,
            passes=False,
            error_code="GATE_EXCEEDED"
        )
        
        assert gate.error_code == "GATE_EXCEEDED"


class TestSchemaValidator:
    """Test schema validator."""
    
    def test_validate_schema_valid(self):
        schema = ECESchema(ece_id="ece_001")
        
        passed, error = SchemaValidator.validate_schema(schema)
        
        assert passed is True
        assert error is None
    
    def test_validate_schema_missing_id(self):
        schema = ECESchema(ece_id="")
        
        passed, error = SchemaValidator.validate_schema(schema)
        
        assert passed is False
        assert error is not None
    
    def test_validate_component_valid(self):
        component = ECEContractComponent(
            contract_name="CIC 1.0",
            contract_version="1.0",
            contract_status="complete",
            requirements_met=5,
            requirements_total=5
        )
        
        passed, error = SchemaValidator.validate_component(component)
        
        assert passed is True
    
    def test_validate_component_invalid_name(self):
        component = ECEContractComponent(
            contract_name="",
            contract_version="1.0",
            contract_status="complete",
            requirements_met=5,
            requirements_total=5
        )
        
        passed, error = SchemaValidator.validate_component(component)
        
        assert passed is False
    
    def test_validate_invariant_valid(self):
        invariant = ECEInvariant(
            invariant_id="inv_001",
            invariant_type="semantic",
            description="Test",
            verified=True
        )
        
        passed, error = SchemaValidator.validate_invariant(invariant)
        
        assert passed is True
    
    def test_validate_invariant_missing_id(self):
        invariant = ECEInvariant(
            invariant_id="",
            invariant_type="semantic",
            description="Test",
            verified=True
        )
        
        passed, error = SchemaValidator.validate_invariant(invariant)
        
        assert passed is False
    
    def test_validate_gate_valid(self):
        gate = ECEFailureGate(
            gate_id="gate_001",
            gate_type="score",
            threshold=0.80,
            current_value=0.85,
            passes=True
        )
        
        passed, error = SchemaValidator.validate_failure_gate(gate)
        
        assert passed is True
    
    def test_validate_gate_invalid_threshold(self):
        gate = ECEFailureGate(
            gate_id="gate_001",
            gate_type="score",
            threshold=1.5,
            current_value=0.85,
            passes=True
        )
        
        passed, error = SchemaValidator.validate_failure_gate(gate)
        
        assert passed is False
    
    def test_validate_gate_invalid_value(self):
        gate = ECEFailureGate(
            gate_id="gate_001",
            gate_type="score",
            threshold=0.80,
            current_value=-0.1,
            passes=True
        )
        
        passed, error = SchemaValidator.validate_failure_gate(gate)
        
        assert passed is False


@pytest.mark.slow
class TestSchemaIntegration:
    """Integration tests for ECE schema."""
    
    def test_full_schema_with_components(self):
        schema = ECESchema(ece_id="ece_001")
        
        component1 = ECEContractComponent(
            contract_name="CIC 1.0",
            contract_version="1.0",
            contract_status="complete",
            requirements_met=5,
            requirements_total=5
        )
        
        component2 = ECEContractComponent(
            contract_name="CRC 1.0",
            contract_version="1.0",
            contract_status="complete",
            requirements_met=4,
            requirements_total=4
        )
        
        schema.contracts["cic"] = component1.to_dict()
        schema.contracts["crc"] = component2.to_dict()
        
        d = schema.to_dict()
        assert len(d["contracts"]) == 2
    
    def test_schema_with_invariants(self):
        schema = ECESchema(ece_id="ece_001")
        
        inv1 = ECEInvariant(
            invariant_id="inv_001",
            invariant_type="semantic",
            description="Test",
            verified=True
        )
        
        inv2 = ECEInvariant(
            invariant_id="inv_002",
            invariant_type="critical",
            description="Critical test",
            verified=True
        )
        
        schema.invariants["inv_001"] = inv1.to_dict()
        schema.invariants["inv_002"] = inv2.to_dict()
        
        d = schema.to_dict()
        assert len(d["invariants"]) == 2
    
    def test_schema_status_transitions(self):
        schema = ECESchema(ece_id="ece_001")
        
        assert schema.status == ECEStatus.CREATED
        
        schema.status = ECEStatus.VALIDATED
        assert schema.status == ECEStatus.VALIDATED
        
        schema.status = ECEStatus.EXECUTED
        assert schema.status == ECEStatus.EXECUTED
    
    def test_schema_hash_changes_with_content(self):
        schema1 = ECESchema(ece_id="ece_001")
        hash1 = schema1.compute_hash()
        
        schema1.contracts["cic"] = {"test": "data"}
        hash2 = schema1.compute_hash()
        
        assert hash1 != hash2
    
    def test_schema_all_sections_populated(self):
        schema = ECESchema(ece_id="ece_001")
        
        schema.contracts["cic"] = {"version": "1.0"}
        schema.invariants["inv_001"] = {"verified": True}
        schema.stress["stress_001"] = {"score": 0.95}
        schema.faults["fault_001"] = {"type": "critical"}
        schema.providers["openai"] = {"certified": True}
        
        d = schema.to_dict()
        
        assert "contracts" in d
        assert "invariants" in d
        assert "stress" in d
        assert "faults" in d
        assert "providers" in d
