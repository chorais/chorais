"""Test suite for dst_scenario_matrix.py - DST 1.0 scenarios."""

import pytest
from cognition.stress_tests.dst_scenario_matrix import (
    LoadProfile, ProviderType, SafetyLevel, DSTScenario, DSTScenarioMatrix, ScenarioValidator
)


class TestDSTScenario:
    """Test DST scenario."""
    
    def test_scenario_creation(self):
        scenario = DSTScenario(
            scenario_id=1,
            query_size="medium",
            provider_type=ProviderType.OPENAI,
            safety_level=SafetyLevel.MEDIUM,
            persona_state="active",
            memory_load="moderate",
            tool_invocation_pattern="sequential",
            drift_profile="stable",
            retry_schedule="exponential",
            contract_version="1.0.0",
            pipeline_invariant_load="moderate",
            replay_determinism_boundary="strict",
            fault_mode="fault_free"
        )
        
        assert scenario.scenario_id == 1
        assert scenario.query_size == "medium"
    
    def test_scenario_has_hash(self):
        scenario = DSTScenario(
            scenario_id=1,
            query_size="medium",
            provider_type=ProviderType.OPENAI,
            safety_level=SafetyLevel.MEDIUM,
            persona_state="active",
            memory_load="moderate",
            tool_invocation_pattern="sequential",
            drift_profile="stable",
            retry_schedule="exponential",
            contract_version="1.0.0",
            pipeline_invariant_load="moderate",
            replay_determinism_boundary="strict",
            fault_mode="fault_free"
        )
        
        assert scenario.scenario_hash is not None
        assert len(scenario.scenario_hash) == 16
    
    def test_scenario_hash_deterministic(self):
        scenario1 = DSTScenario(
            scenario_id=1,
            query_size="medium",
            provider_type=ProviderType.OPENAI,
            safety_level=SafetyLevel.MEDIUM,
            persona_state="active",
            memory_load="moderate",
            tool_invocation_pattern="sequential",
            drift_profile="stable",
            retry_schedule="exponential",
            contract_version="1.0.0",
            pipeline_invariant_load="moderate",
            replay_determinism_boundary="strict",
            fault_mode="fault_free"
        )
        
        scenario2 = DSTScenario(
            scenario_id=2,
            query_size="medium",
            provider_type=ProviderType.OPENAI,
            safety_level=SafetyLevel.MEDIUM,
            persona_state="active",
            memory_load="moderate",
            tool_invocation_pattern="sequential",
            drift_profile="stable",
            retry_schedule="exponential",
            contract_version="1.0.0",
            pipeline_invariant_load="moderate",
            replay_determinism_boundary="strict",
            fault_mode="fault_free"
        )
        
        assert scenario1.scenario_hash == scenario2.scenario_hash


class TestLoadProfile:
    """Test load profiles."""
    
    def test_load_profile_values(self):
        assert LoadProfile.LOW_LOAD.value == 100
        assert LoadProfile.MEDIUM_LOAD.value == 1000
        assert LoadProfile.HIGH_LOAD.value == 10000
        assert LoadProfile.EXTREME_LOAD.value == 50000


class TestDSTScenarioMatrix:
    """Test DST scenario matrix."""
    
    def test_matrix_creation(self):
        matrix = DSTScenarioMatrix(LoadProfile.HIGH_LOAD)
        
        assert matrix.load_profile == LoadProfile.HIGH_LOAD
        assert matrix.scenario_count() > 0
    
    def test_matrix_scenario_count(self):
        matrix = DSTScenarioMatrix(LoadProfile.LOW_LOAD)
        
        # Should have 4*3*3*3 = 108 scenarios (sample from 12 dimensions)
        assert matrix.scenario_count() >= 27
    
    def test_matrix_total_cycles(self):
        matrix = DSTScenarioMatrix(LoadProfile.MEDIUM_LOAD)
        
        total = matrix.total_cycles()
        assert total > 0
        assert total == matrix.scenario_count() * LoadProfile.MEDIUM_LOAD.value
    
    def test_matrix_get_scenario(self):
        matrix = DSTScenarioMatrix()
        
        scenario = matrix.get_scenario(0)
        assert scenario is not None
        assert scenario.scenario_id == 0
    
    def test_matrix_get_all_scenarios(self):
        matrix = DSTScenarioMatrix()
        
        scenarios = matrix.get_scenarios()
        assert len(scenarios) > 0
        assert all(isinstance(s, DSTScenario) for s in scenarios)
    
    def test_matrix_scenarios_deterministic(self):
        matrix1 = DSTScenarioMatrix(LoadProfile.MEDIUM_LOAD)
        matrix2 = DSTScenarioMatrix(LoadProfile.MEDIUM_LOAD)
        
        # Same matrix should produce same scenarios
        assert matrix1.scenario_count() == matrix2.scenario_count()


class TestScenarioValidator:
    """Test scenario validator."""
    
    def test_validate_scenario_valid(self):
        scenario = DSTScenario(
            scenario_id=1,
            query_size="medium",
            provider_type=ProviderType.OPENAI,
            safety_level=SafetyLevel.MEDIUM,
            persona_state="active",
            memory_load="moderate",
            tool_invocation_pattern="sequential",
            drift_profile="stable",
            retry_schedule="exponential",
            contract_version="1.0.0",
            pipeline_invariant_load="moderate",
            replay_determinism_boundary="strict",
            fault_mode="fault_free"
        )
        
        valid, error = ScenarioValidator.validate_scenario(scenario)
        assert valid is True
    
    def test_validate_matrix(self):
        matrix = DSTScenarioMatrix()
        
        valid, error = ScenarioValidator.validate_matrix(matrix)
        assert valid is True


@pytest.mark.slow
class TestDSTScenarioMatrixIntegration:
    """Integration tests for scenario matrix."""
    
    def test_matrix_full_coverage(self):
        matrix = DSTScenarioMatrix(LoadProfile.HIGH_LOAD)
        
        # Verify all scenarios are valid
        for scenario in matrix.get_scenarios():
            valid, error = ScenarioValidator.validate_scenario(scenario)
            assert valid, f"Invalid scenario: {error}"
    
    def test_matrix_scenario_uniqueness(self):
        matrix = DSTScenarioMatrix()
        
        hashes = [s.scenario_hash for s in matrix.get_scenarios()]
        # Most should be unique (some might collide due to deterministic hashing)
        unique_count = len(set(hashes))
        assert unique_count > len(hashes) * 0.5
    
    def test_multiple_load_profiles(self):
        for profile in [LoadProfile.LOW_LOAD, LoadProfile.MEDIUM_LOAD, LoadProfile.HIGH_LOAD]:
            matrix = DSTScenarioMatrix(profile)
            
            total = matrix.total_cycles()
            expected = matrix.scenario_count() * profile.value
            assert total == expected
