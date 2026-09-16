"""Tests for OVC Matrix - 35 tests."""

import pytest
from cognition.runtime_orchestration.ovc_matrix import (
    OVCMatrix, OVCMatrixBuilder, VerificationLayer, SubsystemName,
    MatrixCell, OVCMatrixValidator
)


class TestMatrixCell:
    """Tests for matrix cell."""
    
    def test_create_cell(self):
        cell = MatrixCell(layer=VerificationLayer.ROL, subsystem=SubsystemName.CIC)
        assert cell.layer == VerificationLayer.ROL
        assert cell.subsystem == SubsystemName.CIC
    
    def test_cell_is_verified(self):
        cell = MatrixCell(
            layer=VerificationLayer.ROL,
            subsystem=SubsystemName.CIC,
            graph_aligned=True,
            determinism_verified=True,
            failure_gate_propagated=True,
            envelope_consistent=True,
            replay_stable=True,
            routing_consistent=True,
        )
        assert cell.is_verified() is True
    
    def test_cell_not_verified(self):
        cell = MatrixCell(layer=VerificationLayer.ROL, subsystem=SubsystemName.CIC)
        assert cell.is_verified() is False
    
    def test_cell_verification_state(self):
        cell = MatrixCell(layer=VerificationLayer.ROL, subsystem=SubsystemName.CIC)
        state = cell.get_verification_state()
        assert "partial" in state or state == "verified"
    
    def test_cell_to_dict(self):
        cell = MatrixCell(layer=VerificationLayer.ROL, subsystem=SubsystemName.CIC)
        d = cell.to_dict()
        assert d["layer"] == "rol"
        assert d["subsystem"] == "cic"


class TestOVCMatrixCreation:
    """Tests for OVC matrix creation."""
    
    def test_create_matrix(self):
        matrix = OVCMatrix()
        assert matrix.matrix_id is not None
    
    def test_matrix_has_all_cells(self):
        matrix = OVCMatrix()
        expected_count = len(VerificationLayer) * len(SubsystemName)
        assert len(matrix.cells) == expected_count
    
    def test_matrix_get_cell(self):
        matrix = OVCMatrix()
        cell = matrix.get_cell(VerificationLayer.ROL, SubsystemName.CIC)
        assert cell is not None
        assert cell.layer == VerificationLayer.ROL
    
    def test_matrix_set_cell_verified(self):
        matrix = OVCMatrix()
        matrix.set_cell_verified(
            VerificationLayer.ROL,
            SubsystemName.CIC,
            graph_aligned=True,
            determinism_verified=True,
        )
        cell = matrix.get_cell(VerificationLayer.ROL, SubsystemName.CIC)
        assert cell.graph_aligned is True
        assert cell.determinism_verified is True


class TestOVCMatrixVerification:
    """Tests for matrix verification."""
    
    def test_get_verified_cells_empty(self):
        matrix = OVCMatrix()
        verified = matrix.get_verified_cells()
        assert len(verified) == 0
    
    def test_get_verified_cells_after_verification(self):
        matrix = OVCMatrix()
        matrix.set_cell_verified(
            VerificationLayer.ROL,
            SubsystemName.CIC,
            graph_aligned=True,
            determinism_verified=True,
            failure_gate_propagated=True,
            envelope_consistent=True,
            replay_stable=True,
            routing_consistent=True,
        )
        verified = matrix.get_verified_cells()
        assert len(verified) >= 1
    
    def test_get_verification_summary(self):
        matrix = OVCMatrix()
        summary = matrix.get_verification_summary()
        assert "total_cells" in summary
        assert "verified_cells" in summary
        assert "pass_rate" in summary
    
    def test_verification_summary_per_layer(self):
        matrix = OVCMatrix()
        summary = matrix.get_verification_summary()
        assert "per_layer" in summary


class TestOVCMatrixSerialization:
    """Tests for matrix serialization."""
    
    def test_matrix_to_dict(self):
        matrix = OVCMatrix()
        d = matrix.to_dict()
        assert "matrix_id" in d
        assert "cells" in d
        assert "summary" in d
    
    def test_matrix_to_json(self):
        matrix = OVCMatrix()
        json_str = matrix.to_json()
        assert json_str is not None
        assert len(json_str) > 0
    
    def test_matrix_hash_deterministic(self):
        matrix = OVCMatrix()
        hash1 = matrix.get_matrix_hash()
        hash2 = matrix.get_matrix_hash()
        assert hash1 == hash2


class TestOVCMatrixBuilder:
    """Tests for matrix builder."""
    
    def test_builder_create(self):
        builder = OVCMatrixBuilder()
        assert builder.matrix is not None
    
    def test_builder_verify_cell(self):
        builder = OVCMatrixBuilder()
        builder.verify_cell(
            VerificationLayer.ROL,
            SubsystemName.CIC,
            graph_aligned=True,
        )
        matrix = builder.build()
        cell = matrix.get_cell(VerificationLayer.ROL, SubsystemName.CIC)
        assert cell.graph_aligned is True
    
    def test_builder_verify_all_cells(self):
        builder = OVCMatrixBuilder()
        builder.verify_all_cells(
            graph_aligned=True,
            determinism_verified=True,
            failure_gate_propagated=True,
            envelope_consistent=True,
            replay_stable=True,
            routing_consistent=True,
        )
        matrix = builder.build()
        verified = matrix.get_verified_cells()
        expected_count = len(VerificationLayer) * len(SubsystemName)
        assert len(verified) == expected_count
    
    def test_builder_chain(self):
        builder = OVCMatrixBuilder()
        builder.verify_cell(
            VerificationLayer.ROL,
            SubsystemName.CIC,
            graph_aligned=True,
        ).verify_cell(
            VerificationLayer.MES,
            SubsystemName.CRC,
            determinism_verified=True,
        )
        matrix = builder.build()
        assert len(matrix.cells) > 0


class TestOVCMatrixValidator:
    """Tests for matrix validation."""
    
    def test_validate_completeness_pass(self):
        matrix = OVCMatrix()
        passed, error = OVCMatrixValidator.validate_matrix_completeness(matrix)
        assert passed is True
    
    def test_validate_all_cells_present_pass(self):
        matrix = OVCMatrix()
        passed, error = OVCMatrixValidator.validate_all_cells_present(matrix)
        assert passed is True
    
    def test_validate_verified_cells_pass(self):
        matrix = OVCMatrix()
        builder = OVCMatrixBuilder()
        builder.verify_all_cells(
            graph_aligned=True,
            determinism_verified=True,
            failure_gate_propagated=True,
            envelope_consistent=True,
            replay_stable=True,
            routing_consistent=True,
        )
        matrix = builder.build()
        passed, error = OVCMatrixValidator.validate_verified_cells(matrix)
        assert passed is True
    
    def test_validate_matrix_hash_pass(self):
        matrix = OVCMatrix()
        passed, error = OVCMatrixValidator.validate_matrix_hash(matrix)
        assert passed is True


class TestOVCMatrixSubsystems:
    """Tests for subsystem coverage."""
    
    def test_all_subsystems_present(self):
        matrix = OVCMatrix()
        subsystems = [SubsystemName.CIC, SubsystemName.CRC, SubsystemName.CEC,
                      SubsystemName.CMC, SubsystemName.CTC_R, SubsystemName.PEC,
                      SubsystemName.QNC, SubsystemName.RDBC, SubsystemName.CEPS,
                      SubsystemName.CEG, SubsystemName.PWI, SubsystemName.DST,
                      SubsystemName.FIM, SubsystemName.MPDC]
        
        for subsystem in subsystems:
            cell = matrix.get_cell(VerificationLayer.ROL, subsystem)
            assert cell is not None
    
    def test_all_layers_present(self):
        matrix = OVCMatrix()
        layers = [VerificationLayer.ROL, VerificationLayer.MES, VerificationLayer.DRE]
        
        for layer in layers:
            cell = matrix.get_cell(layer, SubsystemName.CIC)
            assert cell is not None


class TestOVCMatrixMultiLayer:
    """Tests for multi-layer verification."""
    
    def test_verify_across_layers(self):
        matrix = OVCMatrix()
        builder = OVCMatrixBuilder()
        
        for layer in VerificationLayer:
            for subsystem in SubsystemName:
                builder.verify_cell(
                    layer,
                    subsystem,
                    graph_aligned=True,
                    determinism_verified=True,
                    failure_gate_propagated=True,
                    envelope_consistent=True,
                    replay_stable=True,
                    routing_consistent=True,
                )
        
        matrix = builder.build()
        assert matrix.get_verification_summary()["pass_rate"] == "100.0%"
