"""Test suite for mpdc_provider_matrix.py - MPDC 1.0 provider matrix."""

import pytest
from cognition.provider_certification.mpdc_provider_matrix import (
    ProviderType, ProviderDeterminism, ProviderScenario, MPDCMatrix, MatrixValidator
)


class TestProviderType:
    """Test provider types."""
    
    def test_all_providers(self):
        assert ProviderType.OPENAI
        assert ProviderType.CLAUDE
        assert ProviderType.OLLAMA
        assert ProviderType.DEFAULT
    
    def test_provider_count(self):
        assert len(list(ProviderType)) == 4
    
    def test_provider_values(self):
        assert ProviderType.OPENAI.value == "openai"
        assert ProviderType.CLAUDE.value == "claude"


class TestProviderDeterminism:
    """Test provider determinism."""
    
    def test_determinism_types(self):
        assert ProviderDeterminism.DETERMINISTIC
        assert ProviderDeterminism.NON_DETERMINISTIC


class TestProviderScenario:
    """Test provider scenario."""
    
    def test_scenario_creation(self):
        scenario = ProviderScenario(
            scenario_id=0,
            origin_provider=ProviderType.OPENAI,
            origin_determinism=ProviderDeterminism.DETERMINISTIC,
            target_provider=ProviderType.CLAUDE,
            target_determinism=ProviderDeterminism.NON_DETERMINISTIC
        )
        
        assert scenario.scenario_id == 0
        assert scenario.cycle_count == 5000
    
    def test_scenario_hash_computed(self):
        scenario = ProviderScenario(
            scenario_id=0,
            origin_provider=ProviderType.OPENAI,
            origin_determinism=ProviderDeterminism.DETERMINISTIC,
            target_provider=ProviderType.CLAUDE,
            target_determinism=ProviderDeterminism.NON_DETERMINISTIC
        )
        
        assert scenario.scenario_hash is not None
        assert len(scenario.scenario_hash) == 16
    
    def test_scenario_hash_deterministic(self):
        scenario1 = ProviderScenario(
            scenario_id=0,
            origin_provider=ProviderType.OPENAI,
            origin_determinism=ProviderDeterminism.DETERMINISTIC,
            target_provider=ProviderType.CLAUDE,
            target_determinism=ProviderDeterminism.NON_DETERMINISTIC
        )
        
        scenario2 = ProviderScenario(
            scenario_id=1,
            origin_provider=ProviderType.OPENAI,
            origin_determinism=ProviderDeterminism.DETERMINISTIC,
            target_provider=ProviderType.CLAUDE,
            target_determinism=ProviderDeterminism.NON_DETERMINISTIC
        )
        
        # Same configuration should have same hash despite different ID
        assert scenario1.scenario_hash == scenario2.scenario_hash


class TestMPDCMatrix:
    """Test MPDC matrix."""
    
    def test_matrix_creation(self):
        matrix = MPDCMatrix()
        assert matrix.scenario_count() == 16
    
    def test_matrix_has_all_combinations(self):
        matrix = MPDCMatrix()
        
        # Check that all 4×4 combinations are present
        provider_pairs = set()
        for scenario in matrix.get_scenarios():
            pair = (scenario.origin_provider, scenario.target_provider)
            provider_pairs.add(pair)
        
        # Should have 16 unique pairs (4×4)
        assert len(provider_pairs) == 16
    
    def test_get_scenario(self):
        matrix = MPDCMatrix()
        
        scenario = matrix.get_scenario(0)
        assert scenario is not None
        assert scenario.scenario_id == 0
    
    def test_get_scenarios(self):
        matrix = MPDCMatrix()
        
        scenarios = matrix.get_scenarios()
        assert len(scenarios) == 16
    
    def test_get_scenarios_by_determinism(self):
        matrix = MPDCMatrix()
        
        det_scenarios = matrix.get_scenarios_by_determinism(ProviderDeterminism.DETERMINISTIC)
        assert len(det_scenarios) > 0
        
        for scenario in det_scenarios:
            assert (scenario.origin_determinism == ProviderDeterminism.DETERMINISTIC or
                    scenario.target_determinism == ProviderDeterminism.DETERMINISTIC)
    
    def test_get_provider_pairs(self):
        matrix = MPDCMatrix()
        
        pairs = matrix.get_provider_pairs()
        assert len(pairs) == 16


class TestMatrixValidator:
    """Test matrix validator."""
    
    def test_validate_valid_scenario(self):
        scenario = ProviderScenario(
            scenario_id=0,
            origin_provider=ProviderType.OPENAI,
            origin_determinism=ProviderDeterminism.DETERMINISTIC,
            target_provider=ProviderType.CLAUDE,
            target_determinism=ProviderDeterminism.NON_DETERMINISTIC
        )
        
        valid, error = MatrixValidator.validate_scenario(scenario)
        assert valid is True
    
    def test_validate_invalid_scenario_id(self):
        scenario = ProviderScenario(
            scenario_id=-1,
            origin_provider=ProviderType.OPENAI,
            origin_determinism=ProviderDeterminism.DETERMINISTIC,
            target_provider=ProviderType.CLAUDE,
            target_determinism=ProviderDeterminism.NON_DETERMINISTIC
        )
        
        valid, error = MatrixValidator.validate_scenario(scenario)
        assert valid is False
    
    def test_validate_invalid_cycle_count(self):
        scenario = ProviderScenario(
            scenario_id=0,
            origin_provider=ProviderType.OPENAI,
            origin_determinism=ProviderDeterminism.DETERMINISTIC,
            target_provider=ProviderType.CLAUDE,
            target_determinism=ProviderDeterminism.NON_DETERMINISTIC,
            cycle_count=1000  # Should be 5000
        )
        
        valid, error = MatrixValidator.validate_scenario(scenario)
        assert valid is False
    
    def test_validate_matrix(self):
        matrix = MPDCMatrix()
        
        valid, error = MatrixValidator.validate_matrix(matrix)
        assert valid is True
    
    def test_validate_matrix_size(self):
        matrix = MPDCMatrix()
        # Modify matrix to have invalid size
        matrix.scenarios = matrix.scenarios[:15]
        
        valid, error = MatrixValidator.validate_matrix(matrix)
        assert valid is False


@pytest.mark.slow
class TestMPDCMatrixIntegration:
    """Integration tests for MPDC matrix."""
    
    def test_matrix_full_coverage(self):
        matrix = MPDCMatrix()
        
        for scenario in matrix.get_scenarios():
            valid, error = MatrixValidator.validate_scenario(scenario)
            assert valid, f"Invalid scenario: {error}"
    
    def test_matrix_deterministic(self):
        matrix1 = MPDCMatrix()
        matrix2 = MPDCMatrix()
        
        assert matrix1.scenario_count() == matrix2.scenario_count()
        
        for s1, s2 in zip(matrix1.get_scenarios(), matrix2.get_scenarios()):
            assert s1.scenario_hash == s2.scenario_hash
    
    def test_all_determinism_combinations(self):
        matrix = MPDCMatrix()
        
        det_to_det = 0
        det_to_non_det = 0
        non_det_to_det = 0
        non_det_to_non_det = 0
        
        for scenario in matrix.get_scenarios():
            if scenario.origin_determinism == ProviderDeterminism.DETERMINISTIC:
                if scenario.target_determinism == ProviderDeterminism.DETERMINISTIC:
                    det_to_det += 1
                else:
                    det_to_non_det += 1
            else:
                if scenario.target_determinism == ProviderDeterminism.DETERMINISTIC:
                    non_det_to_det += 1
                else:
                    non_det_to_non_det += 1
        
        assert det_to_det > 0
        assert det_to_non_det > 0
        assert non_det_to_det > 0
        assert non_det_to_non_det > 0
    
    def test_matrix_has_all_providers(self):
        matrix = MPDCMatrix()
        
        providers_as_origin = set()
        providers_as_target = set()
        
        for scenario in matrix.get_scenarios():
            providers_as_origin.add(scenario.origin_provider)
            providers_as_target.add(scenario.target_provider)
        
        assert len(providers_as_origin) == 4
        assert len(providers_as_target) == 4
