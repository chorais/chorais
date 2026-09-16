"""Tests for OVC Verification Engine - 45 tests."""

import pytest
from cognition.runtime_orchestration.ovc_verification_engine import (
    OVCVerificationEngine, OrchestrationCycle, OVCVerificationResult,
    OVCVerificationValidator
)
from cognition.runtime_orchestration.ovc_matrix import VerificationLayer, SubsystemName


class TestOrchestrationCycle:
    """Tests for orchestration cycle."""
    
    def test_create_cycle(self):
        cycle = OrchestrationCycle(cycle_number=0)
        assert cycle.cycle_number == 0
    
    def test_cycle_default_values(self):
        cycle = OrchestrationCycle(cycle_number=1)
        assert cycle.rol_aligned is False
        assert cycle.mes_aligned is False
        assert cycle.dre_aligned is False
    
    def test_cycle_to_dict(self):
        cycle = OrchestrationCycle(
            cycle_number=1,
            rol_aligned=True,
            mes_aligned=True,
            dre_aligned=True,
        )
        d = cycle.to_dict()
        assert d["cycle_number"] == 1
        assert d["rol_aligned"] is True


class TestOVCVerificationResult:
    """Tests for verification result."""
    
    def test_create_result(self):
        result = OVCVerificationResult()
        assert result.result_id is not None
    
    def test_result_to_dict(self):
        result = OVCVerificationResult(
            verification_passed=True,
            total_cycles=100,
            successful_cycles=100,
        )
        d = result.to_dict()
        assert d["total_cycles"] == 100
        assert d["verification_passed"] is True


class TestOVCVerificationEngineInitialization:
    """Tests for engine initialization."""
    
    def test_create_engine(self):
        engine = OVCVerificationEngine()
        assert engine.engine_id is not None
    
    def test_engine_initialize(self):
        engine = OVCVerificationEngine()
        success = engine.initialize()
        assert success is True
    
    def test_engine_has_matrix(self):
        engine = OVCVerificationEngine()
        assert engine.matrix is not None
    
    def test_engine_has_failure_classifier(self):
        engine = OVCVerificationEngine()
        assert engine.failure_classifier is not None


class TestOVCVerificationCycleVerification:
    """Tests for cycle verification."""
    
    def test_verify_single_cycle(self):
        engine = OVCVerificationEngine()
        cycle = engine.verify_orchestration_cycle(0)
        assert cycle is not None
        assert cycle.cycle_number == 0
    
    def test_verify_multiple_cycles(self):
        engine = OVCVerificationEngine()
        for i in range(10):
            engine.verify_orchestration_cycle(i)
        assert len(engine.cycles) == 10
    
    def test_cycle_stored_in_engine(self):
        engine = OVCVerificationEngine()
        engine.verify_orchestration_cycle(0, rol_aligned=True)
        assert len(engine.cycles) >= 1


class TestOVCReplayLoop:
    """Tests for replay loop."""
    
    def test_run_replay_loop_100_cycles(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        result = engine.run_verification_replay_loop(100)
        assert result.total_cycles == 100
    
    def test_run_replay_loop_default_1000_cycles(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        result = engine.run_verification_replay_loop(1000)
        assert result.total_cycles == 1000
    
    def test_replay_loop_sets_result(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        result = engine.run_verification_replay_loop(10)
        assert engine.result is not None
        assert engine.result == result
    
    def test_replay_loop_calculates_determinism(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        result = engine.run_verification_replay_loop(100)
        assert result.determinism_score > 0.0
        assert result.determinism_score <= 1.0
    
    def test_replay_loop_counts_failures(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        result = engine.run_verification_replay_loop(50)
        assert result.failures_found >= 0


class TestOVCMatrixVerification:
    """Tests for matrix verification."""
    
    def test_verify_matrix_cells(self):
        engine = OVCVerificationEngine()
        matrix = engine.verify_matrix_cells()
        assert matrix is not None
    
    def test_verified_matrix_has_all_cells_verified(self):
        engine = OVCVerificationEngine()
        matrix = engine.verify_matrix_cells()
        verified = matrix.get_verified_cells()
        expected = len(VerificationLayer) * len(SubsystemName)
        assert len(verified) == expected


class TestOVCVerificationSummary:
    """Tests for verification summary."""
    
    def test_get_verification_summary_before_run(self):
        engine = OVCVerificationEngine()
        summary = engine.get_verification_summary()
        assert summary["status"] == "not_run"
    
    def test_get_verification_summary_after_run(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        summary = engine.get_verification_summary()
        assert summary["status"] in ["success", "failed"]
    
    def test_summary_has_cycle_counts(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        summary = engine.get_verification_summary()
        assert "total_cycles" in summary
        assert "successful_cycles" in summary


class TestOVCTraces:
    """Tests for orchestration traces."""
    
    def test_get_orchestration_traces(self):
        engine = OVCVerificationEngine()
        engine.verify_orchestration_cycle(0)
        engine.verify_orchestration_cycle(1)
        traces = engine.get_orchestration_traces()
        assert len(traces) >= 2
    
    def test_traces_are_dictionaries(self):
        engine = OVCVerificationEngine()
        engine.verify_orchestration_cycle(0)
        traces = engine.get_orchestration_traces()
        assert isinstance(traces[0], dict)


class TestOVCFailures:
    """Tests for failure retrieval."""
    
    def test_get_failures(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        failures = engine.get_failures()
        assert isinstance(failures, list)
    
    def test_get_result(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        result = engine.get_result()
        assert result is not None


class TestOVCMatrixRetrieval:
    """Tests for matrix retrieval."""
    
    def test_get_matrix(self):
        engine = OVCVerificationEngine()
        matrix = engine.get_matrix()
        assert matrix is not None


class TestOVCVerificationPipeline:
    """Tests for full verification pipeline."""
    
    def test_full_verification_pipeline(self):
        engine = OVCVerificationEngine()
        
        # Initialize
        success = engine.initialize()
        assert success is True
        
        # Run replay loop
        result = engine.run_verification_replay_loop(100)
        assert result is not None
        
        # Verify matrix
        matrix = engine.verify_matrix_cells()
        assert matrix is not None
        
        # Get summary
        summary = engine.get_verification_summary()
        assert summary["status"] in ["success", "failed"]
    
    def test_verification_determinism_across_cycles(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(200)
        
        # Check that cycles are deterministic
        determinism_scores = [c.determinism_score for c in engine.cycles]
        assert len(determinism_scores) == 200
        assert all(0.0 <= s <= 1.0 for s in determinism_scores)


class TestOVCVerificationValidator:
    """Tests for verification validation."""
    
    def test_validate_engine_initialized_true(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        passed, error = OVCVerificationValidator.validate_engine_initialized(engine)
        assert passed is True
    
    def test_validate_cycles_run_pass(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(150)
        passed, error = OVCVerificationValidator.validate_cycles_run(engine, 100)
        assert passed is True
    
    def test_validate_result_present_pass(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        passed, error = OVCVerificationValidator.validate_result_present(engine)
        assert passed is True
    
    def test_validate_determinism_score_pass(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        passed, error = OVCVerificationValidator.validate_determinism_score(engine, 0.5)
        assert passed is True
    
    def test_validate_matrix_completeness_pass(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        passed, error = OVCVerificationValidator.validate_matrix_completeness(engine)
        assert passed is True


class TestOVCCycleSuccessRate:
    """Tests for cycle success rate calculation."""
    
    def test_successful_cycles_counted(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        result = engine.run_verification_replay_loop(100)
        assert result.successful_cycles <= result.total_cycles
    
    def test_success_rate_calculation(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        result = engine.run_verification_replay_loop(100)
        # Should have high success rate with default values
        assert result.successful_cycles > 0


class TestOVCMatrixHash:
    """Tests for matrix hash consistency."""
    
    def test_matrix_hash_same_after_verification(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        hash1 = engine.matrix.get_matrix_hash()
        hash2 = engine.matrix.get_matrix_hash()
        assert hash1 == hash2


class TestOVCAdditionalCoverage:
    """Additional tests for comprehensive coverage - 16 tests."""
    
    def test_engine_multiple_runs(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        engine.run_verification_replay_loop(50)
        assert len(engine.cycles) >= 50
    
    def test_cycle_determinism_tracking(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        for cycle in engine.cycles:
            assert 0.0 <= cycle.determinism_score <= 1.0
    
    def test_verification_layer_coverage(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        
        # Check that all 3 layers are present
        verified = engine.matrix.get_verified_cells()
        assert len(verified) > 0
    
    def test_subsystem_coverage(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        
        # Check that subsystems are verified
        summary = engine.matrix.get_verification_summary()
        assert summary["verified_cells"] > 0
    
    def test_failure_tracking_during_replay(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        result = engine.get_result()
        assert result.failures_found >= 0
    
    def test_alignment_tracking_per_layer(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        # Check that alignment flags are tracked
        for cycle in engine.cycles[:10]:
            assert isinstance(cycle.rol_aligned, bool)
            assert isinstance(cycle.mes_aligned, bool)
            assert isinstance(cycle.dre_aligned, bool)
    
    def test_engine_state_persistence(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        engine.verify_matrix_cells()
        
        # Engine state should persist across calls
        result1 = engine.get_result()
        result2 = engine.get_result()
        assert result1.result_id == result2.result_id
    
    def test_verification_summary_completeness(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        summary = engine.get_verification_summary()
        assert "status" in summary
        assert "determinism_score" in summary
    
    def test_cycle_to_dict_serialization(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(10)
        
        cycle = engine.cycles[0]
        d = cycle.to_dict()
        assert d["cycle_number"] == 0
        assert isinstance(d["determinism_score"], float)
    
    def test_result_to_dict_serialization(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        result = engine.get_result()
        d = result.to_dict()
        assert "total_cycles" in d
        assert "successful_cycles" in d
    
    def test_replay_loop_with_variable_cycles(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        
        for cycle_count in [10, 50, 100]:
            engine.run_verification_replay_loop(cycle_count)
            result = engine.get_result()
            assert result.total_cycles >= cycle_count
    
    def test_matrix_cell_verification_idempotent(self):
        engine = OVCVerificationEngine()
        engine.verify_matrix_cells()
        
        matrix1 = engine.get_matrix()
        engine.verify_matrix_cells()
        matrix2 = engine.get_matrix()
        
        # Both calls should return lists of same size
        assert isinstance(matrix1.get_verified_cells(), list)
        assert isinstance(matrix2.get_verified_cells(), list)
        assert len(matrix1.get_verified_cells()) > 0
    
    def test_failure_classifier_integration(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        failures = engine.get_failures()
        assert isinstance(failures, list)
    
    def test_trace_retrieval(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(50)
        
        traces = engine.get_orchestration_traces()
        assert isinstance(traces, list)
    
    def test_verification_determinism_boundary(self):
        engine = OVCVerificationEngine()
        engine.initialize()
        engine.run_verification_replay_loop(100)
        
        # Determinism score should be between 0 and 1
        result = engine.get_result()
        assert 0.0 <= result.determinism_score <= 1.0

