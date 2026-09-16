"""Tests for FVC Matrix."""

import pytest
from cognition.final_verification.fvc_matrix import (
    SubsystemType, VerificationMatrixCell, VerificationMatrix, 
    FVCMatrixBuilder, MatrixValidator
)


class TestVerificationMatrixCell:
    """Tests for VerificationMatrixCell."""
    
    def test_cell_creation(self):
        cell = VerificationMatrixCell(
            source_subsystem="cic",
            target_subsystem="crc",
            consistency_passed=True,
            invariants_verified=True,
            replay_determinism_passed=True,
            stress_determinism_passed=True,
            fault_injection_passed=True,
            provider_certification_passed=True,
            contract_evolution_compliant=True,
            ece_envelope_valid=True
        )
        assert cell.source_subsystem == "cic"
        assert cell.all_passed() is True
    
    def test_cell_with_failure(self):
        cell = VerificationMatrixCell(
            source_subsystem="cic",
            target_subsystem="crc",
            consistency_passed=False,
            invariants_verified=True,
            replay_determinism_passed=True,
            stress_determinism_passed=True,
            fault_injection_passed=True,
            provider_certification_passed=True,
            contract_evolution_compliant=True,
            ece_envelope_valid=True,
            error_code="CONSISTENCY_FAIL"
        )
        assert cell.all_passed() is False
        assert cell.error_code == "CONSISTENCY_FAIL"
    
    def test_cell_to_dict(self):
        cell = VerificationMatrixCell(
            source_subsystem="cic",
            target_subsystem="crc",
            consistency_passed=True,
            invariants_verified=True,
            replay_determinism_passed=True,
            stress_determinism_passed=True,
            fault_injection_passed=True,
            provider_certification_passed=True,
            contract_evolution_compliant=True,
            ece_envelope_valid=True
        )
        cell_dict = cell.to_dict()
        assert cell_dict["source"] == "cic"
        assert cell_dict["target"] == "crc"
        assert cell_dict["consistency"] is True
    
    def test_multiple_failures(self):
        cell = VerificationMatrixCell(
            source_subsystem="cic",
            target_subsystem="crc",
            consistency_passed=False,
            invariants_verified=False,
            replay_determinism_passed=True,
            stress_determinism_passed=True,
            fault_injection_passed=True,
            provider_certification_passed=True,
            contract_evolution_compliant=True,
            ece_envelope_valid=True
        )
        assert cell.all_passed() is False


class TestVerificationMatrix:
    """Tests for VerificationMatrix."""
    
    def test_matrix_creation(self):
        matrix = VerificationMatrix()
        assert matrix.matrix_id is not None
        assert len(matrix.cells) == 0
    
    def test_matrix_to_dict(self):
        matrix = VerificationMatrix()
        matrix_dict = matrix.to_dict()
        assert "matrix_id" in matrix_dict
        assert "cell_count" in matrix_dict
    
    def test_matrix_hash_computation(self):
        matrix = VerificationMatrix()
        hash1 = matrix.compute_hash()
        assert len(hash1) == 16
        assert matrix.matrix_hash == hash1
    
    def test_get_failures_empty(self):
        matrix = VerificationMatrix()
        failures = matrix.get_failures()
        assert len(failures) == 0
    
    def test_get_failures_with_cells(self):
        matrix = VerificationMatrix()
        cell = VerificationMatrixCell(
            source_subsystem="cic",
            target_subsystem="crc",
            consistency_passed=False,
            invariants_verified=True,
            replay_determinism_passed=True,
            stress_determinism_passed=True,
            fault_injection_passed=True,
            provider_certification_passed=True,
            contract_evolution_compliant=True,
            ece_envelope_valid=True
        )
        matrix.cells.append(cell)
        failures = matrix.get_failures()
        assert len(failures) == 1


class TestFVCMatrixBuilder:
    """Tests for FVCMatrixBuilder."""
    
    def test_builder_initialization(self):
        builder = FVCMatrixBuilder()
        assert builder.matrix is not None
    
    def test_builder_generate_full_matrix(self):
        builder = FVCMatrixBuilder()
        builder.generate_full_matrix()
        matrix = builder.build()
        assert len(matrix.cells) == 16 ** 2  # 16 subsystems squared
    
    def test_builder_build(self):
        builder = FVCMatrixBuilder()
        builder.generate_full_matrix()
        matrix = builder.build()
        assert matrix.matrix_hash != ""
    
    def test_builder_add_cell(self):
        builder = FVCMatrixBuilder()
        cell = VerificationMatrixCell(
            source_subsystem="cic",
            target_subsystem="crc",
            consistency_passed=True,
            invariants_verified=True,
            replay_determinism_passed=True,
            stress_determinism_passed=True,
            fault_injection_passed=True,
            provider_certification_passed=True,
            contract_evolution_compliant=True,
            ece_envelope_valid=True
        )
        builder.add_cell(cell)
        assert len(builder.matrix.cells) == 1


class TestMatrixValidator:
    """Tests for MatrixValidator."""
    
    def test_validate_matrix_completeness_incomplete(self):
        matrix = VerificationMatrix()
        passed, error = MatrixValidator.validate_matrix_completeness(matrix)
        assert passed is False
    
    def test_validate_matrix_completeness_complete(self):
        builder = FVCMatrixBuilder()
        builder.generate_full_matrix()
        matrix = builder.build()
        passed, error = MatrixValidator.validate_matrix_completeness(matrix)
        assert passed is True
    
    def test_validate_matrix_consistency(self):
        builder = FVCMatrixBuilder()
        builder.generate_full_matrix()
        matrix = builder.build()
        passed, error = MatrixValidator.validate_matrix_consistency(matrix)
        assert passed is True
    
    def test_validate_all_cells_pass_fail(self):
        matrix = VerificationMatrix()
        cell = VerificationMatrixCell(
            source_subsystem="cic",
            target_subsystem="crc",
            consistency_passed=False,
            invariants_verified=True,
            replay_determinism_passed=True,
            stress_determinism_passed=True,
            fault_injection_passed=True,
            provider_certification_passed=True,
            contract_evolution_compliant=True,
            ece_envelope_valid=True
        )
        matrix.cells.append(cell)
        passed, error = MatrixValidator.validate_all_cells_pass(matrix)
        assert passed is False
    
    def test_subsystem_enum_count(self):
        subsystems = [s.value for s in SubsystemType]
        assert len(subsystems) == 16
    
    def test_subsystem_names(self):
        names = [s.value for s in SubsystemType]
        assert "cic" in names
        assert "ece" in names


class TestMatrixIntegration:
    """Integration tests for verification matrix."""
    
    def test_full_matrix_generation(self):
        builder = FVCMatrixBuilder()
        matrix = builder.generate_full_matrix().build()
        assert len(matrix.cells) == 256
        assert matrix.matrix_hash != ""
    
    def test_matrix_failure_tracking(self):
        matrix = VerificationMatrix()
        for i in range(5):
            cell = VerificationMatrixCell(
                source_subsystem=f"sys{i}",
                target_subsystem=f"sys{i+1}",
                consistency_passed=(i % 2 == 0),
                invariants_verified=True,
                replay_determinism_passed=True,
                stress_determinism_passed=True,
                fault_injection_passed=True,
                provider_certification_passed=True,
                contract_evolution_compliant=True,
                ece_envelope_valid=True
            )
            matrix.cells.append(cell)
        
        failures = matrix.get_failures()
        assert len(failures) == 2  # i=1,3 failed consistency
    
    def test_matrix_determinism_failure_count(self):
        matrix = VerificationMatrix()
        for i in range(5):
            cell = VerificationMatrixCell(
                source_subsystem=f"sys{i}",
                target_subsystem=f"sys{i+1}",
                consistency_passed=True,
                invariants_verified=True,
                replay_determinism_passed=(i % 2 == 0),
                stress_determinism_passed=True,
                fault_injection_passed=True,
                provider_certification_passed=True,
                contract_evolution_compliant=True,
                ece_envelope_valid=True
            )
            matrix.cells.append(cell)
        
        failures = matrix.get_determinism_failures()
        assert failures == 2


@pytest.mark.slow
class TestMatrixPerformance:
    """Performance tests for verification matrix."""
    
    def test_full_matrix_generation_speed(self):
        builder = FVCMatrixBuilder()
        matrix = builder.generate_full_matrix().build()
        assert len(matrix.cells) == 256
    
    def test_matrix_hash_computation_speed(self):
        builder = FVCMatrixBuilder()
        builder.generate_full_matrix()
        matrix = builder.build()
        hash1 = matrix.compute_hash()
        hash2 = matrix.compute_hash()
        assert hash1 == hash2
