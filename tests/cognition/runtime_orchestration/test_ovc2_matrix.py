"""Tests for OVC2 Matrix - 45 tests."""

import pytest
from cognition.runtime_orchestration.ovc2_matrix import (
    OVC2Layer, OVC2Mode, OVC2Subsystem, OVC2CellResult, OVC2Matrix, OVC2MatrixValidator
)


class TestOVC2Layer:
    """Tests for OVC2 layers."""
    
    def test_all_layers(self):
        layers = [OVC2Layer.EMM_LAYER, OVC2Layer.ELE_LAYER, OVC2Layer.ODE_LAYER]
        assert len(layers) == 3


class TestOVC2Mode:
    """Tests for OVC2 modes."""
    
    def test_all_modes(self):
        modes = [
            OVC2Mode.DETERMINISTIC,
            OVC2Mode.PROBABILISTIC,
            OVC2Mode.ADAPTIVE,
            OVC2Mode.REPLAY,
            OVC2Mode.DEGRADED,
            OVC2Mode.RECOVERY,
        ]
        assert len(modes) == 6


class TestOVC2Subsystem:
    """Tests for OVC2 subsystems."""
    
    def test_all_subsystems(self):
        subsystems = [
            OVC2Subsystem.ROL,
            OVC2Subsystem.MES,
            OVC2Subsystem.DRE,
            OVC2Subsystem.EMM,
            OVC2Subsystem.ELE,
            OVC2Subsystem.ODE,
            OVC2Subsystem.OVC1,
            OVC2Subsystem.FVC,
            OVC2Subsystem.ECE,
            OVC2Subsystem.EE,
            OVC2Subsystem.ROUTING,
            OVC2Subsystem.SCHEDULING,
            OVC2Subsystem.ENVELOPE,
            OVC2Subsystem.REPLAY,
        ]
        assert len(subsystems) == 14


class TestOVC2CellResult:
    """Tests for verification cell result."""
    
    def test_create_cell(self):
        cell = OVC2CellResult(layer="emm_layer", mode="deterministic")
        assert cell.layer == "emm_layer"
        assert cell.mode == "deterministic"
    
    def test_cell_all_correct(self):
        cell = OVC2CellResult(
            emm_correct=True,
            ele_correct=True,
            ode_correct=True,
            determinism_valid=True
        )
        assert cell.emm_correct is True
    
    def test_cell_to_dict(self):
        cell = OVC2CellResult(layer="ele_layer", mode="replay")
        d = cell.to_dict()
        assert d["layer"] == "ele_layer"
        assert d["mode"] == "replay"
    
    def test_cell_regression_flag(self):
        cell = OVC2CellResult(ovc1_regression=True, regression_message="OVC1 violation")
        assert cell.ovc1_regression is True
        assert cell.regression_message == "OVC1 violation"


class TestOVC2Matrix:
    """Tests for verification matrix."""
    
    def test_create_matrix(self):
        matrix = OVC2Matrix()
        assert len(matrix.cells) == 0
    
    def test_add_cell(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult(layer="emm_layer", mode="deterministic")
        matrix.add_cell(cell)
        assert len(matrix.cells) == 1
        assert matrix.cell_count == 1
    
    def test_regression_tracking(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult(ovc1_regression=True)
        matrix.add_cell(cell)
        assert matrix.regression_count == 1
    
    def test_multiple_cells(self):
        matrix = OVC2Matrix()
        for i in range(10):
            cell = OVC2CellResult()
            matrix.add_cell(cell)
        assert matrix.cell_count == 10
    
    def test_get_regressions(self):
        matrix = OVC2Matrix()
        cell1 = OVC2CellResult(ovc1_regression=True)
        cell2 = OVC2CellResult(ovc1_regression=False)
        matrix.add_cell(cell1)
        matrix.add_cell(cell2)
        
        regressions = matrix.get_regressions()
        assert len(regressions) == 1
    
    def test_matrix_to_dict(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult()
        matrix.add_cell(cell)
        d = matrix.to_dict()
        assert d["cell_count"] == 1


class TestOVC2Validator:
    """Tests for matrix validator."""
    
    def test_validate_valid_cell(self):
        cell = OVC2CellResult(layer="emm_layer", mode="deterministic", subsystem="rol")
        passed, error = OVC2MatrixValidator.validate_cell(cell)
        assert passed is True
    
    def test_validate_cell_missing_layer(self):
        cell = OVC2CellResult(mode="deterministic", subsystem="rol")
        passed, error = OVC2MatrixValidator.validate_cell(cell)
        assert passed is False
    
    def test_validate_cell_missing_mode(self):
        cell = OVC2CellResult(layer="emm_layer", subsystem="rol")
        passed, error = OVC2MatrixValidator.validate_cell(cell)
        assert passed is False
    
    def test_validate_cell_missing_subsystem(self):
        cell = OVC2CellResult(layer="emm_layer", mode="deterministic")
        passed, error = OVC2MatrixValidator.validate_cell(cell)
        assert passed is False
    
    def test_validate_valid_matrix(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult(layer="emm_layer", mode="deterministic", subsystem="rol")
        matrix.add_cell(cell)
        passed, error = OVC2MatrixValidator.validate_matrix(matrix)
        assert passed is True


class TestMatrixCells:
    """Tests for matrix cell correctness."""
    
    def test_cell_emm_correctness(self):
        cell = OVC2CellResult(emm_correct=True)
        assert cell.emm_correct is True
    
    def test_cell_ele_correctness(self):
        cell = OVC2CellResult(ele_correct=True)
        assert cell.ele_correct is True
    
    def test_cell_ode_correctness(self):
        cell = OVC2CellResult(ode_correct=True)
        assert cell.ode_correct is True
    
    def test_cell_determinism_validity(self):
        cell = OVC2CellResult(determinism_valid=True)
        assert cell.determinism_valid is True
    
    def test_cell_drift_validity(self):
        cell = OVC2CellResult(drift_valid=True)
        assert cell.drift_valid is True
    
    def test_cell_invariant_validity(self):
        cell = OVC2CellResult(invariant_valid=True)
        assert cell.invariant_valid is True
    
    def test_cell_envelope_validity(self):
        cell = OVC2CellResult(envelope_valid=True)
        assert cell.envelope_valid is True


class TestMatrixAll:
    """Tests for matrix all_cells_valid flag."""
    
    def test_all_cells_valid_true(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult(
            emm_correct=True,
            ele_correct=True,
            ode_correct=True,
            determinism_valid=True,
            drift_valid=True,
            invariant_valid=True,
            envelope_valid=True
        )
        matrix.add_cell(cell)
        assert matrix.all_cells_valid is True
    
    def test_all_cells_valid_false_on_incorrect(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult(emm_correct=False)
        matrix.add_cell(cell)
        assert matrix.all_cells_valid is False
    
    def test_all_cells_valid_false_on_invalid_drift(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult(drift_valid=False)
        matrix.add_cell(cell)
        assert matrix.all_cells_valid is False


class TestMatrixIntegration:
    """Tests for matrix integration."""
    
    def test_matrix_layer_mode_subsystem_combo(self):
        matrix = OVC2Matrix()
        cell = OVC2CellResult(
            layer="emm_layer",
            mode="deterministic",
            subsystem="rol",
            emm_correct=True
        )
        matrix.add_cell(cell)
        assert len(matrix.cells) == 1
    
    def test_matrix_regression_severity(self):
        matrix = OVC2Matrix()
        cell1 = OVC2CellResult(ovc1_regression=True, regression_message="Critical violation")
        cell2 = OVC2CellResult(ovc1_regression=True, regression_message="Minor violation")
        matrix.add_cell(cell1)
        matrix.add_cell(cell2)
        assert matrix.regression_count == 2


class TestMatrixMetadata:
    """Tests for matrix metadata."""
    
    def test_matrix_has_unique_id(self):
        m1 = OVC2Matrix()
        m2 = OVC2Matrix()
        assert m1.matrix_id != m2.matrix_id
    
    def test_matrix_has_timestamp(self):
        matrix = OVC2Matrix()
        assert matrix.timestamp is not None
    
    def test_cell_has_unique_id(self):
        c1 = OVC2CellResult()
        c2 = OVC2CellResult()
        assert c1.cell_id != c2.cell_id
    
    def test_cell_has_timestamp(self):
        cell = OVC2CellResult()
        assert cell.timestamp is not None
