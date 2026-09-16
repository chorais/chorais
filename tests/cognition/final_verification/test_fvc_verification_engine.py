"""Tests for FVC Verification Engine."""

import pytest
from cognition.final_verification.fvc_verification_engine import (
    VerificationResult, ReplayIteration, FVCVerificationEngine
)


class TestVerificationResult:
    """Tests for VerificationResult."""
    
    def test_result_creation(self):
        result = VerificationResult(
            check_type="consistency",
            passed=True
        )
        assert result.check_type == "consistency"
        assert result.passed is True
    
    def test_result_to_dict(self):
        result = VerificationResult(
            check_type="consistency",
            passed=True,
            confidence_score=0.95
        )
        result_dict = result.to_dict()
        assert result_dict["check_type"] == "consistency"
        assert result_dict["confidence_score"] == 0.95


class TestReplayIteration:
    """Tests for ReplayIteration."""
    
    def test_iteration_creation(self):
        iteration = ReplayIteration(
            iteration_num=0,
            envelope_hash="abc123",
            deterministic=True,
            drift_detected=False,
            mismatch_count=0
        )
        assert iteration.iteration_num == 0
        assert iteration.deterministic is True
    
    def test_iteration_to_dict(self):
        iteration = ReplayIteration(
            iteration_num=0,
            envelope_hash="abc123",
            deterministic=True,
            drift_detected=False,
            mismatch_count=0
        )
        iter_dict = iteration.to_dict()
        assert iter_dict["iteration"] == 0
        assert iter_dict["envelope_hash"] == "abc123"


class TestFVCVerificationEngine:
    """Tests for FVCVerificationEngine."""
    
    def test_engine_initialization(self):
        engine = FVCVerificationEngine()
        assert len(engine.results) == 0
        assert engine.determinism_score == 1.0
    
    def test_verify_cross_contract_consistency_pass(self):
        engine = FVCVerificationEngine()
        contracts = {
            "cic": {},
            "crc": {},
            "cec": {},
            "cmc": {},
            "ctc_r": {},
            "pec": {},
            "qnc": {}
        }
        passed, error = engine.verify_cross_contract_consistency(contracts)
        assert passed is True
    
    def test_verify_cross_contract_consistency_fail(self):
        engine = FVCVerificationEngine()
        contracts = {"cic": {}}
        passed, error = engine.verify_cross_contract_consistency(contracts)
        assert passed is False
    
    def test_verify_invariants_pass(self):
        engine = FVCVerificationEngine()
        invariants = {
            "inv_001": {"verified": True, "type": "standard"}
        }
        passed, error = engine.verify_invariants(invariants)
        assert passed is True
    
    def test_verify_invariants_critical_fail(self):
        engine = FVCVerificationEngine()
        invariants = {
            "inv_001": {"verified": False, "type": "critical_invariant"}
        }
        passed, error = engine.verify_invariants(invariants)
        assert passed is False
    
    def test_verify_replay_determinism_pass(self):
        engine = FVCVerificationEngine()
        replay = {
            "pair_001": {"deterministic_mismatch": False}
        }
        passed, error = engine.verify_replay_determinism(replay)
        assert passed is True
    
    def test_verify_replay_determinism_fail(self):
        engine = FVCVerificationEngine()
        replay = {
            "pair_001": {"deterministic_mismatch": True}
        }
        passed, error = engine.verify_replay_determinism(replay)
        assert passed is False
    
    def test_verify_stress_determinism_pass(self):
        engine = FVCVerificationEngine()
        stress = {
            "stress_001": {"determinism_score": 0.95}
        }
        passed, error = engine.verify_stress_determinism(stress)
        assert passed is True
    
    def test_verify_stress_determinism_fail_low_score(self):
        engine = FVCVerificationEngine()
        stress = {
            "stress_001": {"determinism_score": 0.70}
        }
        passed, error = engine.verify_stress_determinism(stress)
        assert passed is False
    
    def test_verify_fault_injection_pass(self):
        engine = FVCVerificationEngine()
        faults = {
            "fault_001": {"severity": "low"}
        }
        passed, error = engine.verify_fault_injection(faults)
        assert passed is True
    
    def test_verify_fault_injection_fail(self):
        engine = FVCVerificationEngine()
        faults = {
            "fault_001": {"severity": "critical"}
        }
        passed, error = engine.verify_fault_injection(faults)
        assert passed is False
    
    def test_verify_provider_certification_pass(self):
        engine = FVCVerificationEngine()
        providers = {
            "openai": {"certified": True}
        }
        passed, error = engine.verify_provider_certification(providers)
        assert passed is True
    
    def test_verify_provider_certification_fail(self):
        engine = FVCVerificationEngine()
        providers = {
            "openai": {"certified": False}
        }
        passed, error = engine.verify_provider_certification(providers)
        assert passed is False
    
    def test_verify_contract_evolution_pass(self):
        engine = FVCVerificationEngine()
        ceg = {
            "violation_detected": False
        }
        passed, error = engine.verify_contract_evolution(ceg)
        assert passed is True
    
    def test_verify_contract_evolution_fail(self):
        engine = FVCVerificationEngine()
        ceg = {
            "violation_detected": True
        }
        passed, error = engine.verify_contract_evolution(ceg)
        assert passed is False
    
    def test_verify_ece_envelope_pass(self):
        engine = FVCVerificationEngine()
        passed, error = engine.verify_ece_envelope("validated")
        assert passed is True
    
    def test_verify_ece_envelope_fail(self):
        engine = FVCVerificationEngine()
        passed, error = engine.verify_ece_envelope("invalid_status")
        assert passed is False
    
    def test_run_replay_loop(self):
        engine = FVCVerificationEngine()
        envelope = {"ece_id": "test", "status": "created"}
        passed, error = engine.run_replay_loop(envelope)
        assert len(engine.replay_iterations) == engine.REPLAY_CYCLES
    
    def test_get_verification_summary(self):
        engine = FVCVerificationEngine()
        engine.results.append(VerificationResult(
            check_type="test",
            passed=True
        ))
        summary = engine.get_verification_summary()
        assert summary["total_checks"] >= 1
        assert "determinism_score" in summary


class TestVerificationEngineIntegration:
    """Integration tests for verification engine."""
    
    def test_full_verification_pipeline(self):
        engine = FVCVerificationEngine()
        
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
        
        engine.verify_cross_contract_consistency(config["contracts"])
        engine.verify_invariants(config["invariants"])
        engine.verify_replay_determinism(config["replay"])
        engine.verify_stress_determinism(config["stress"])
        engine.verify_fault_injection(config["faults"])
        engine.verify_provider_certification(config["providers"])
        engine.verify_contract_evolution(config["contract_evolution"])
        engine.verify_ece_envelope(config["ece_status"])
        
        summary = engine.get_verification_summary()
        assert summary["all_passed"] is True


@pytest.mark.slow
class TestReplayLoopPerformance:
    """Performance tests for replay loop."""
    
    def test_replay_loop_2000_cycles(self):
        engine = FVCVerificationEngine()
        envelope = {"test": "data"}
        passed, error = engine.run_replay_loop(envelope)
        assert len(engine.replay_iterations) == 2000
