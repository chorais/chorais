"""Test suite for fim_fault_matrix.py - FIM 1.0 matrix."""

import pytest
from cognition.fault_injection.fim_fault_matrix import (
    FaultType, FaultMode, FaultScenario, FIMMatrix, MatrixValidator
)


class TestFaultType:
    """Test fault types."""
    
    def test_all_fault_types(self):
        assert FaultType.PROVIDER
        assert FaultType.TOOL
        assert FaultType.MEMORY
        assert FaultType.PERSONA
        assert FaultType.SAFETY
        assert FaultType.REPLAY
        assert FaultType.CONTRACT
        assert FaultType.PIPELINE
    
    def test_fault_type_count(self):
        assert len(list(FaultType)) == 8


class TestFaultMode:
    """Test fault modes."""
    
    def test_fault_modes(self):
        assert FaultMode.TRANSIENT
        assert FaultMode.PERMANENT
        assert FaultMode.INTERMITTENT
        assert FaultMode.CASCADING


class TestFaultScenario:
    """Test fault scenario."""
    
    def test_scenario_creation(self):
        scenario = FaultScenario(
            scenario_id=1,
            fault_type=FaultType.PROVIDER,
            fault_mode=FaultMode.TRANSIENT,
            target_component="openai",
            injection_point="provider_entry",
            failure_pattern="transient_pattern",
            recovery_path="provider_recovery"
        )
        
        assert scenario.scenario_id == 1
        assert scenario.fault_type == FaultType.PROVIDER
    
    def test_scenario_hash_computed(self):
        scenario = FaultScenario(
            scenario_id=1,
            fault_type=FaultType.PROVIDER,
            fault_mode=FaultMode.TRANSIENT,
            target_component="openai",
            injection_point="provider_entry",
            failure_pattern="transient_pattern",
            recovery_path="provider_recovery"
        )
        
        assert scenario.scenario_hash is not None
        assert len(scenario.scenario_hash) == 16
    
    def test_scenario_hash_deterministic(self):
        scenario1 = FaultScenario(
            scenario_id=1,
            fault_type=FaultType.PROVIDER,
            fault_mode=FaultMode.TRANSIENT,
            target_component="openai",
            injection_point="provider_entry",
            failure_pattern="transient_pattern",
            recovery_path="provider_recovery"
        )
        
        scenario2 = FaultScenario(
            scenario_id=2,
            fault_type=FaultType.PROVIDER,
            fault_mode=FaultMode.TRANSIENT,
            target_component="openai",
            injection_point="provider_entry",
            failure_pattern="transient_pattern",
            recovery_path="provider_recovery"
        )
        
        assert scenario1.scenario_hash == scenario2.scenario_hash


class TestFIMMatrix:
    """Test FIM matrix."""
    
    def test_matrix_creation(self):
        matrix = FIMMatrix()
        
        assert matrix.scenario_count() > 0
    
    def test_matrix_coverage(self):
        matrix = FIMMatrix()
        
        covered_types = set()
        for scenario in matrix.get_scenarios():
            covered_types.add(scenario.fault_type)
        
        assert len(covered_types) == 8
    
    def test_get_scenario(self):
        matrix = FIMMatrix()
        
        scenario = matrix.get_scenario(0)
        assert scenario is not None
        assert scenario.scenario_id == 0
    
    def test_get_scenarios(self):
        matrix = FIMMatrix()
        
        scenarios = matrix.get_scenarios()
        assert len(scenarios) > 0
    
    def test_get_scenarios_by_fault_type(self):
        matrix = FIMMatrix()
        
        provider_scenarios = matrix.get_scenarios_by_fault_type(FaultType.PROVIDER)
        assert len(provider_scenarios) > 0
        
        for scenario in provider_scenarios:
            assert scenario.fault_type == FaultType.PROVIDER
    
    def test_get_scenarios_by_fault_mode(self):
        matrix = FIMMatrix()
        
        transient_scenarios = matrix.get_scenarios_by_fault_mode(FaultMode.TRANSIENT)
        assert len(transient_scenarios) > 0


class TestMatrixValidator:
    """Test matrix validator."""
    
    def test_validate_valid_scenario(self):
        scenario = FaultScenario(
            scenario_id=1,
            fault_type=FaultType.PROVIDER,
            fault_mode=FaultMode.TRANSIENT,
            target_component="openai",
            injection_point="provider_entry",
            failure_pattern="transient_pattern",
            recovery_path="provider_recovery"
        )
        
        valid, error = MatrixValidator.validate_scenario(scenario)
        assert valid is True
    
    def test_validate_invalid_scenario_id(self):
        scenario = FaultScenario(
            scenario_id=-1,
            fault_type=FaultType.PROVIDER,
            fault_mode=FaultMode.TRANSIENT,
            target_component="openai",
            injection_point="provider_entry",
            failure_pattern="transient_pattern",
            recovery_path="provider_recovery"
        )
        
        valid, error = MatrixValidator.validate_scenario(scenario)
        assert valid is False
    
    def test_validate_matrix(self):
        matrix = FIMMatrix()
        
        valid, error = MatrixValidator.validate_matrix(matrix)
        assert valid is True


@pytest.mark.slow
class TestFIMMatrixIntegration:
    """Integration tests for FIM matrix."""
    
    def test_matrix_full_coverage(self):
        matrix = FIMMatrix()
        
        for scenario in matrix.get_scenarios():
            valid, error = MatrixValidator.validate_scenario(scenario)
            assert valid, f"Invalid scenario: {error}"
    
    def test_all_fault_types_represented(self):
        matrix = FIMMatrix()
        
        fault_types_found = {}
        for fault_type in FaultType:
            fault_types_found[fault_type] = False
        
        for scenario in matrix.get_scenarios():
            fault_types_found[scenario.fault_type] = True
        
        for fault_type in FaultType:
            assert fault_types_found[fault_type], f"{fault_type} not found in matrix"
    
    def test_matrix_deterministic(self):
        matrix1 = FIMMatrix()
        matrix2 = FIMMatrix()
        
        assert matrix1.scenario_count() == matrix2.scenario_count()
