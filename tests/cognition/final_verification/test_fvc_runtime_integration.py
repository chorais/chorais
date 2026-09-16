"""Tests for FVC Runtime Integration."""

import pytest
from cognition.final_verification.fvc_runtime_integration import (
    FVCVerificationLogEntry, FVCFailureLogEntry, FVCMatrixLogEntry,
    FVCEnvelopeLogEntry, FVCVerificationLog, FVCFailureLog,
    FVCMatrixLog, FVCEnvelopeLog, FVCRuntime
)


class TestFVCVerificationLogEntry:
    """Tests for FVCVerificationLogEntry."""
    
    def test_entry_creation(self):
        entry = FVCVerificationLogEntry(
            verification_id="VER_001",
            subsystem_pair="cic-crc",
            passed=True,
            checks_passed=8,
            checks_total=8
        )
        assert entry.verification_id == "VER_001"
        assert entry.passed is True
    
    def test_entry_to_dict(self):
        entry = FVCVerificationLogEntry(
            verification_id="VER_001",
            subsystem_pair="cic-crc",
            passed=True,
            checks_passed=8,
            checks_total=8
        )
        entry_dict = entry.to_dict()
        assert entry_dict["verification_id"] == "VER_001"
        assert entry_dict["checks_passed"] == 8


class TestFVCFailureLogEntry:
    """Tests for FVCFailureLogEntry."""
    
    def test_entry_creation(self):
        entry = FVCFailureLogEntry(
            failure_id="FVC_FAIL_001",
            failure_type="critical_invariant",
            severity="critical",
            error_code="CRIT_INV",
            error_message="Critical invariant failed",
            blocks_execution=True
        )
        assert entry.failure_id == "FVC_FAIL_001"
        assert entry.blocks_execution is True
    
    def test_entry_to_dict(self):
        entry = FVCFailureLogEntry(
            failure_id="FVC_FAIL_001",
            failure_type="critical_invariant",
            severity="critical",
            error_code="CRIT_INV",
            error_message="Critical invariant failed",
            blocks_execution=True
        )
        entry_dict = entry.to_dict()
        assert entry_dict["failure_id"] == "FVC_FAIL_001"


class TestFVCMatrixLogEntry:
    """Tests for FVCMatrixLogEntry."""
    
    def test_entry_creation(self):
        entry = FVCMatrixLogEntry(
            matrix_id="MAT_001",
            cell_count=256,
            passed_cells=256,
            failed_cells=0,
            determinism_score=0.99
        )
        assert entry.matrix_id == "MAT_001"
        assert entry.cell_count == 256
    
    def test_entry_to_dict(self):
        entry = FVCMatrixLogEntry(
            matrix_id="MAT_001",
            cell_count=256,
            passed_cells=256,
            failed_cells=0,
            determinism_score=0.99
        )
        entry_dict = entry.to_dict()
        assert entry_dict["cell_count"] == 256


class TestFVCEnvelopeLogEntry:
    """Tests for FVCEnvelopeLogEntry."""
    
    def test_entry_creation(self):
        entry = FVCEnvelopeLogEntry(
            envelope_id="ECE_001",
            envelope_hash="abc123",
            pipeline_stage="entry",
            status="created",
            subsystem_count=16
        )
        assert entry.envelope_id == "ECE_001"
        assert entry.subsystem_count == 16
    
    def test_entry_to_dict(self):
        entry = FVCEnvelopeLogEntry(
            envelope_id="ECE_001",
            envelope_hash="abc123",
            pipeline_stage="entry",
            status="created",
            subsystem_count=16
        )
        entry_dict = entry.to_dict()
        assert entry_dict["envelope_id"] == "ECE_001"


class TestFVCVerificationLog:
    """Tests for FVCVerificationLog."""
    
    def test_log_creation(self):
        log = FVCVerificationLog()
        assert len(log.entries) == 0
    
    def test_log_to_dict(self):
        log = FVCVerificationLog()
        log_dict = log.to_dict()
        assert "entries" in log_dict


class TestFVCFailureLog:
    """Tests for FVCFailureLog."""
    
    def test_log_creation(self):
        log = FVCFailureLog()
        assert len(log.entries) == 0
    
    def test_log_to_dict(self):
        log = FVCFailureLog()
        log_dict = log.to_dict()
        assert "entries" in log_dict


class TestFVCMatrixLog:
    """Tests for FVCMatrixLog."""
    
    def test_log_creation(self):
        log = FVCMatrixLog()
        assert len(log.entries) == 0


class TestFVCEnvelopeLog:
    """Tests for FVCEnvelopeLog."""
    
    def test_log_creation(self):
        log = FVCEnvelopeLog()
        assert len(log.entries) == 0


class TestFVCRuntime:
    """Tests for FVCRuntime."""
    
    def test_runtime_initialization(self):
        runtime = FVCRuntime()
        assert runtime.verification_engine is not None
        assert runtime.failure_classifier is not None
    
    def test_run_verification_matrix(self):
        runtime = FVCRuntime()
        passed, error = runtime.run_verification_matrix()
        assert passed is True
        assert runtime.matrix is not None
    
    def test_verify_pipeline_pass(self):
        runtime = FVCRuntime()
        config = {
            "contracts": {
                "cic": {}, "crc": {}, "cec": {}, "cmc": {},
                "ctc_r": {}, "pec": {}, "qnc": {}
            },
            "invariants": {"inv_001": {"verified": True, "type": "standard"}},
            "replay": {"pair_001": {"deterministic_mismatch": False}},
            "stress": {"stress_001": {"determinism_score": 0.95}},
            "faults": {"fault_001": {"severity": "low"}},
            "providers": {"openai": {"certified": True}},
            "contract_evolution": {"violation_detected": False},
            "ece_status": "validated"
        }
        passed, error = runtime.verify_pipeline(config)
        assert passed is True
    
    def test_verify_pipeline_fail(self):
        runtime = FVCRuntime()
        config = {
            "contracts": {"cic": {}},
            "invariants": {},
            "replay": {},
            "stress": {},
            "faults": {},
            "providers": {},
            "contract_evolution": {},
            "ece_status": "validated"
        }
        passed, error = runtime.verify_pipeline(config)
        assert passed is False
    
    def test_run_replay_loop(self):
        runtime = FVCRuntime()
        envelope = {"test": "data"}
        passed, error = runtime.run_replay_loop(envelope)
        assert len(runtime.verification_engine.replay_iterations) > 0
    
    def test_classify_failures(self):
        runtime = FVCRuntime()
        config = {
            "invariants": {},
            "faults": {},
            "replay": {},
            "contract_evolution": {},
            "providers": {},
            "ece_status": "validated"
        }
        passed, error = runtime.classify_failures(config)
        assert passed is True
    
    def test_generate_certification_bundle(self):
        runtime = FVCRuntime()
        passed, _ = runtime.run_verification_matrix()
        bundle = runtime.generate_certification_bundle()
        assert bundle is not None
        assert bundle.bundle_id is not None
    
    def test_execute_pipeline_entry_verification(self):
        runtime = FVCRuntime()
        config = {
            "contracts": {
                "cic": {}, "crc": {}, "cec": {}, "cmc": {},
                "ctc_r": {}, "pec": {}, "qnc": {}
            },
            "invariants": {},
            "replay": {},
            "stress": {},
            "faults": {},
            "providers": {},
            "contract_evolution": {},
            "ece_status": "validated"
        }
        passed, error = runtime.execute_pipeline_entry_verification(config)
        assert passed is True
    
    def test_execute_pipeline_exit_verification(self):
        runtime = FVCRuntime()
        config = {
            "envelope": {"test": "data"},
            "envelope_id": "ECE_001",
            "envelope_hash": "abc123"
        }
        passed, error = runtime.execute_pipeline_exit_verification(config)
        assert passed is True
    
    def test_get_audit_trail(self):
        runtime = FVCRuntime()
        runtime.run_verification_matrix()
        trail = runtime.get_audit_trail()
        assert "verification_log" in trail
        assert "failure_log" in trail
        assert "matrix_log" in trail
        assert "envelope_log" in trail
    
    def test_generate_fvc_report(self):
        runtime = FVCRuntime()
        runtime.run_verification_matrix()
        report = runtime.generate_fvc_report()
        assert "FVC" in report
        assert "Verification" in report


class TestFVCRuntimeIntegration:
    """Integration tests for FVC runtime."""
    
    def test_full_fvc_workflow(self):
        runtime = FVCRuntime()
        
        # Run matrix
        passed, _ = runtime.run_verification_matrix()
        assert passed is True
        
        # Verify pipeline
        config = {
            "contracts": {
                "cic": {}, "crc": {}, "cec": {}, "cmc": {},
                "ctc_r": {}, "pec": {}, "qnc": {}
            },
            "invariants": {},
            "replay": {},
            "stress": {},
            "faults": {},
            "providers": {},
            "contract_evolution": {},
            "ece_status": "validated"
        }
        passed, _ = runtime.verify_pipeline(config)
        assert passed is True
        
        # Classify failures
        passed, _ = runtime.classify_failures(config)
        assert passed is True
        
        # Generate bundle
        bundle = runtime.generate_certification_bundle()
        assert bundle is not None
    
    def test_audit_trail_completeness(self):
        runtime = FVCRuntime()
        runtime.run_verification_matrix()
        runtime.verify_pipeline({
            "contracts": {
                "cic": {}, "crc": {}, "cec": {}, "cmc": {},
                "ctc_r": {}, "pec": {}, "qnc": {}
            },
            "invariants": {},
            "replay": {},
            "stress": {},
            "faults": {},
            "providers": {},
            "contract_evolution": {},
            "ece_status": "validated"
        })
        
        trail = runtime.get_audit_trail()
        assert len(trail["matrix_log"]["entries"]) >= 1
        assert len(trail["verification_log"]["entries"]) >= 1


@pytest.mark.slow
class TestFVCRuntimePerformance:
    """Performance tests for FVC runtime."""
    
    def test_full_matrix_and_verification(self):
        runtime = FVCRuntime()
        passed, _ = runtime.run_verification_matrix()
        assert passed is True
