"""Test suite for fim_fault_engine.py - FIM 1.0 fault engine."""

import pytest
from cognition.fault_injection.fim_fault_engine import (
    RecoveryStrategy, FaultInjection, FaultResult, FaultPropagator, RecoveryEngine, FaultEngine
)


class TestRecoveryStrategy:
    """Test recovery strategies."""
    
    def test_strategies(self):
        assert RecoveryStrategy.RETRY
        assert RecoveryStrategy.FALLBACK
        assert RecoveryStrategy.ROLLBACK
        assert RecoveryStrategy.SKIP
        assert RecoveryStrategy.ABORT


class TestFaultInjection:
    """Test fault injection."""
    
    def test_creation(self):
        injection = FaultInjection(
            injection_id="INJ_1",
            scenario_id=1,
            fault_type="provider",
            target="openai",
            injection_point="provider_entry"
        )
        
        assert injection.injection_id == "INJ_1"
        assert injection.scenario_id == 1
        assert injection.injected is True
    
    def test_to_dict(self):
        injection = FaultInjection(
            injection_id="INJ_1",
            scenario_id=1,
            fault_type="provider",
            target="openai",
            injection_point="provider_entry"
        )
        
        d = injection.to_dict()
        assert d["injection_id"] == "INJ_1"
        assert d["injected"] is True


class TestFaultResult:
    """Test fault result."""
    
    def test_creation(self):
        result = FaultResult(
            injection_id="INJ_1",
            fault_detected=True,
            recovery_succeeded=True
        )
        
        assert result.injection_id == "INJ_1"
        assert result.fault_detected is True
        assert result.recovery_succeeded is True


class TestFaultPropagator:
    """Test fault propagator."""
    
    def test_creation(self):
        propagator = FaultPropagator()
        
        assert propagator.propagation_chain is not None
    
    def test_propagate_fault(self):
        propagator = FaultPropagator()
        
        passed, error = propagator.propagate_fault("provider", "CIC", "CRC")
        
        assert passed is True
        assert len(propagator.propagation_chain) == 1
    
    def test_propagate_fault_invalid(self):
        propagator = FaultPropagator()
        
        passed, error = propagator.propagate_fault("provider", "", "CRC")
        
        assert passed is False
    
    def test_get_propagation_chain(self):
        propagator = FaultPropagator()
        
        propagator.propagate_fault("provider", "CIC", "CRC")
        propagator.propagate_fault("provider", "CRC", "CEC")
        
        chain = propagator.get_propagation_chain()
        assert len(chain) == 2


class TestRecoveryEngine:
    """Test recovery engine."""
    
    def test_creation(self):
        engine = RecoveryEngine()
        
        assert engine.max_retries == 3
    
    def test_attempt_recovery_retry(self):
        engine = RecoveryEngine()
        
        result = engine.attempt_recovery("INJ_1", "provider", RecoveryStrategy.RETRY)
        
        assert result.recovery_attempted is True
        assert result.recovery_succeeded is True
    
    def test_attempt_recovery_fallback(self):
        engine = RecoveryEngine()
        
        result = engine.attempt_recovery("INJ_1", "provider", RecoveryStrategy.FALLBACK)
        
        assert result.recovery_succeeded is True
    
    def test_attempt_recovery_abort(self):
        engine = RecoveryEngine()
        
        result = engine.attempt_recovery("INJ_1", "provider", RecoveryStrategy.ABORT)
        
        assert result.recovery_succeeded is False
    
    def test_get_recovery_success_rate(self):
        engine = RecoveryEngine()
        
        engine.attempt_recovery("INJ_1", "provider", RecoveryStrategy.RETRY)
        engine.attempt_recovery("INJ_2", "provider", RecoveryStrategy.RETRY)
        
        rate = engine.get_recovery_success_rate()
        assert rate > 0.0


class TestFaultEngine:
    """Test fault engine."""
    
    def test_creation(self):
        engine = FaultEngine()
        
        assert engine.propagator is not None
        assert engine.recovery is not None
    
    def test_inject_fault(self):
        engine = FaultEngine()
        
        injection = engine.inject_fault("INJ_1", 1, "provider", "openai", "provider_entry")
        
        assert injection.injection_id == "INJ_1"
        assert engine.get_injection_count() == 1
    
    def test_propagate_injection(self):
        engine = FaultEngine()
        
        engine.inject_fault("INJ_1", 1, "provider", "openai", "provider_entry")
        passed, error = engine.propagate_injection("INJ_1", "CIC", "CRC")
        
        assert passed is True
    
    def test_recover_from_fault(self):
        engine = FaultEngine()
        
        engine.inject_fault("INJ_1", 1, "provider", "openai", "provider_entry")
        result = engine.recover_from_fault("INJ_1", "provider", RecoveryStrategy.RETRY)
        
        assert result.recovery_attempted is True
        assert engine.get_recovery_count() == 1
    
    def test_execute_fault_scenario(self):
        engine = FaultEngine()
        
        stages = [
            ("CIC", "CRC"),
            ("CRC", "CEC"),
            ("CEC", "CMC")
        ]
        
        success, results = engine.execute_fault_scenario(1, "provider", "openai", stages)
        
        assert success is True
        assert len(results) > 0


@pytest.mark.slow
class TestFaultEngineIntegration:
    """Integration tests for fault engine."""
    
    def test_full_fault_lifecycle(self):
        engine = FaultEngine()
        
        # Inject
        injection = engine.inject_fault("INJ_1", 1, "provider", "openai", "provider_entry")
        assert engine.get_injection_count() == 1
        
        # Propagate
        engine.propagate_injection("INJ_1", "CIC", "CRC")
        engine.propagate_injection("INJ_1", "CRC", "CEC")
        chain = engine.get_propagation_chain()
        assert len(chain) == 2
        
        # Recover
        result = engine.recover_from_fault("INJ_1", "provider", RecoveryStrategy.RETRY)
        assert engine.get_recovery_count() == 1
    
    def test_multiple_fault_scenarios(self):
        engine = FaultEngine()
        
        stages = [("CIC", "CRC"), ("CRC", "CEC")]
        
        success1, results1 = engine.execute_fault_scenario(1, "provider", "openai", stages)
        success2, results2 = engine.execute_fault_scenario(2, "tool", "search", stages)
        success3, results3 = engine.execute_fault_scenario(3, "memory", "extraction", stages)
        
        assert success1 is True
        assert success2 is True
        assert success3 is True
    
    def test_recovery_success_rate(self):
        engine = FaultEngine()
        
        for i in range(10):
            stages = [("CIC", "CRC")]
            engine.execute_fault_scenario(i, "provider", "openai", stages)
        
        rate = engine.get_recovery_success_rate()
        assert rate >= 0.0
        assert rate <= 1.0
