"""Tests for EMM Mode Enforcer - 50 tests."""

import pytest
from cognition.runtime_orchestration.emm_mode_enforcer import (
    EMMEnforcer, EnforcementResult, ROLEnforcement, MESEnforcement, DREEnforcement,
    FailureGateEnforcement, EMMEnforcerValidator
)
from cognition.runtime_orchestration.emm_mode_model import (
    ExecutionMode, EMMMode, EMMNormalMode, EMMStressTestMode, EMMFaultInjectionMode,
    EMMCertificationMode, EMMReplayDeterminismMode, EMMProviderCertificationMode
)


class TestROLEnforcement:
    """Tests for ROL enforcement config."""
    
    def test_create_rol_enforcement(self):
        rol = ROLEnforcement()
        assert rol.stress_enabled is False
        assert rol.deterministic_routing is False
    
    def test_rol_to_dict(self):
        rol = ROLEnforcement(stress_enabled=True, deterministic_routing=True)
        d = rol.to_dict()
        assert d["stress_enabled"] is True
        assert d["deterministic_routing"] is True


class TestMESEnforcement:
    """Tests for MES enforcement config."""
    
    def test_create_mes_enforcement(self):
        mes = MESEnforcement()
        assert mes.aggressive_scheduling is False
    
    def test_mes_to_dict(self):
        mes = MESEnforcement(deterministic_scheduler=True)
        d = mes.to_dict()
        assert d["deterministic_scheduler"] is True


class TestDREEnforcement:
    """Tests for DRE enforcement config."""
    
    def test_create_dre_enforcement(self):
        dre = DREEnforcement()
        assert len([v for v in vars(dre).values() if v is False]) == 5
    
    def test_dre_to_dict(self):
        dre = DREEnforcement(fault_injection_enabled=True)
        d = dre.to_dict()
        assert d["fault_injection_enabled"] is True


class TestFailureGateEnforcement:
    """Tests for failure gate enforcement config."""
    
    def test_create_failure_gate_enforcement(self):
        fge = FailureGateEnforcement()
        assert fge.determinism_gate_threshold == 0.50
    
    def test_failure_gate_to_dict(self):
        fge = FailureGateEnforcement(determinism_gate_threshold=0.95)
        d = fge.to_dict()
        assert d["determinism_gate_threshold"] == 0.95


class TestEnforcementResult:
    """Tests for enforcement result."""
    
    def test_create_result(self):
        mode = EMMNormalMode.create()
        result = EnforcementResult(mode=mode, success=True)
        assert result.mode == mode
        assert result.success is True
    
    def test_result_to_dict(self):
        mode = EMMNormalMode.create()
        result = EnforcementResult(mode=mode, success=True, rol_applied=True)
        d = result.to_dict()
        assert d["mode"] == "normal"
        assert d["rol_applied"] is True


class TestEMMEnforcer:
    """Tests for EMM enforcer."""
    
    def test_create_enforcer(self):
        enforcer = EMMEnforcer()
        assert enforcer.current_mode is None
        assert len(enforcer.enforcement_history) == 0
    
    def test_enforce_normal_mode(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        result = enforcer.enforce_mode(mode)
        
        assert result.success is True
        assert result.rol_applied is True
        assert result.mes_applied is True
        assert result.dre_applied is True
        assert enforcer.current_mode == mode


class TestROLEnforcement:
    """Tests for ROL-specific enforcement."""
    
    def test_enforce_stress_test_rol(self):
        enforcer = EMMEnforcer()
        mode = EMMStressTestMode.create()
        
        enforcer.enforce_mode(mode)
        rol = enforcer.get_rol_enforcement()
        
        assert rol.stress_enabled is True
    
    def test_enforce_replay_determinism_rol(self):
        enforcer = EMMEnforcer()
        mode = EMMReplayDeterminismMode.create()
        
        enforcer.enforce_mode(mode)
        rol = enforcer.get_rol_enforcement()
        
        assert rol.deterministic_routing is True
    
    def test_enforce_certification_rol(self):
        enforcer = EMMEnforcer()
        mode = EMMCertificationMode.create()
        
        enforcer.enforce_mode(mode)
        rol = enforcer.get_rol_enforcement()
        
        assert rol.certification_mode is True
        assert rol.deterministic_routing is True


class TestMESEnforcement:
    """Tests for MES-specific enforcement."""
    
    def test_enforce_stress_test_mes(self):
        enforcer = EMMEnforcer()
        mode = EMMStressTestMode.create()
        
        enforcer.enforce_mode(mode)
        mes = enforcer.get_mes_enforcement()
        
        assert mes.aggressive_scheduling is True
    
    def test_enforce_replay_determinism_mes(self):
        enforcer = EMMEnforcer()
        mode = EMMReplayDeterminismMode.create()
        
        enforcer.enforce_mode(mode)
        mes = enforcer.get_mes_enforcement()
        
        assert mes.deterministic_scheduler is True
        assert mes.replay_tracking is True
    
    def test_enforce_provider_certification_mes(self):
        enforcer = EMMEnforcer()
        mode = EMMProviderCertificationMode.create()
        
        enforcer.enforce_mode(mode)
        mes = enforcer.get_mes_enforcement()
        
        assert mes.provider_aware is True


class TestDREEnforcement:
    """Tests for DRE-specific enforcement."""
    
    def test_enforce_stress_test_dre(self):
        enforcer = EMMEnforcer()
        mode = EMMStressTestMode.create()
        
        enforcer.enforce_mode(mode)
        dre = enforcer.get_dre_enforcement()
        
        assert dre.stress_test_enabled is True
    
    def test_enforce_fault_injection_dre(self):
        enforcer = EMMEnforcer()
        mode = EMMFaultInjectionMode.create()
        
        enforcer.enforce_mode(mode)
        dre = enforcer.get_dre_enforcement()
        
        assert dre.fault_injection_enabled is True
    
    def test_enforce_certification_dre(self):
        enforcer = EMMEnforcer()
        mode = EMMCertificationMode.create()
        
        enforcer.enforce_mode(mode)
        dre = enforcer.get_dre_enforcement()
        
        assert dre.certification_enabled is True
        assert dre.replay_tracking_enabled is True


class TestFailureGateEnforcement:
    """Tests for failure gate enforcement."""
    
    def test_enforce_replay_determinism_gates(self):
        enforcer = EMMEnforcer()
        mode = EMMReplayDeterminismMode.create()
        
        enforcer.enforce_mode(mode)
        fge = enforcer.get_failure_gate_enforcement()
        
        assert fge.determinism_gate_threshold == 0.80
        assert fge.determinism_gate_strict is True
    
    def test_enforce_certification_gates(self):
        enforcer = EMMEnforcer()
        mode = EMMCertificationMode.create()
        
        enforcer.enforce_mode(mode)
        fge = enforcer.get_failure_gate_enforcement()
        
        assert fge.determinism_gate_threshold == 0.95
        assert fge.strict_verification is True
    
    def test_enforce_provider_certification_gates(self):
        enforcer = EMMEnforcer()
        mode = EMMProviderCertificationMode.create()
        
        enforcer.enforce_mode(mode)
        fge = enforcer.get_failure_gate_enforcement()
        
        assert fge.provider_gate_strict is True


class TestEnforcementHistory:
    """Tests for enforcement history."""
    
    def test_enforcement_history_recorded(self):
        enforcer = EMMEnforcer()
        mode1 = EMMNormalMode.create()
        mode2 = EMMCertificationMode.create()
        
        enforcer.enforce_mode(mode1)
        enforcer.enforce_mode(mode2)
        
        assert len(enforcer.get_enforcement_history()) == 2
    
    def test_enforcement_history_tracks_success(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        result = enforcer.enforce_mode(mode)
        history = enforcer.get_enforcement_history()
        
        assert history[0].success is True


class TestModeTransitions:
    """Tests for mode transitions."""
    
    def test_transition_from_normal_to_stress(self):
        enforcer = EMMEnforcer()
        mode1 = EMMNormalMode.create()
        mode2 = EMMStressTestMode.create()
        
        enforcer.enforce_mode(mode1)
        enforcer.enforce_mode(mode2)
        
        assert enforcer.current_mode == mode2
    
    def test_transition_from_stress_to_normal(self):
        enforcer = EMMEnforcer()
        mode1 = EMMStressTestMode.create()
        mode2 = EMMNormalMode.create()
        
        enforcer.enforce_mode(mode1)
        enforcer.enforce_mode(mode2)
        
        assert enforcer.current_mode == mode2


class TestOverrideApplication:
    """Tests for override application."""
    
    def test_apply_routing_override(self):
        enforcer = EMMEnforcer()
        mode = EMMCertificationMode.create()
        mode.overrides.add_routing_override("certification_enabled", True)
        
        enforcer.enforce_mode(mode)
        rol = enforcer.get_rol_enforcement()
        
        assert rol.certification_mode is True
    
    def test_apply_scheduler_override(self):
        enforcer = EMMEnforcer()
        mode = EMMReplayDeterminismMode.create()
        mode.overrides.add_scheduler_override("deterministic_scheduler", True)
        
        enforcer.enforce_mode(mode)
        mes = enforcer.get_mes_enforcement()
        
        assert mes.deterministic_scheduler is True
    
    def test_apply_failure_gate_override(self):
        enforcer = EMMEnforcer()
        mode = EMMFaultInjectionMode.create()
        mode.overrides.add_failure_gate_override("fault_gate_enabled", True)
        
        enforcer.enforce_mode(mode)
        fge = enforcer.get_failure_gate_enforcement()
        
        assert fge.fault_gate_enabled is True


class TestEMMEnforcerValidator:
    """Tests for enforcer validator."""
    
    def test_validate_successful_enforcement(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        result = enforcer.enforce_mode(mode)
        
        passed, error = EMMEnforcerValidator.validate_enforcement_result(result)
        assert passed is True
    
    def test_validate_consistency(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        enforcer.enforce_mode(mode)
        
        passed, error = EMMEnforcerValidator.validate_enforcement_consistency(enforcer)
        assert passed is True


class TestAllModeEnforcement:
    """Tests for all 6 modes."""
    
    def test_enforce_normal_mode(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        result = enforcer.enforce_mode(mode)
        assert result.success is True
    
    def test_enforce_stress_test_mode(self):
        enforcer = EMMEnforcer()
        mode = EMMStressTestMode.create()
        result = enforcer.enforce_mode(mode)
        assert result.success is True
    
    def test_enforce_fault_injection_mode(self):
        enforcer = EMMEnforcer()
        mode = EMMFaultInjectionMode.create()
        result = enforcer.enforce_mode(mode)
        assert result.success is True
    
    def test_enforce_certification_mode(self):
        enforcer = EMMEnforcer()
        mode = EMMCertificationMode.create()
        result = enforcer.enforce_mode(mode)
        assert result.success is True
    
    def test_enforce_replay_determinism_mode(self):
        enforcer = EMMEnforcer()
        mode = EMMReplayDeterminismMode.create()
        result = enforcer.enforce_mode(mode)
        assert result.success is True
    
    def test_enforce_provider_certification_mode(self):
        enforcer = EMMEnforcer()
        mode = EMMProviderCertificationMode.create()
        result = enforcer.enforce_mode(mode)
        assert result.success is True


class TestCrossLayerEnforcement:
    """Tests for cross-layer enforcement."""
    
    def test_all_layers_applied_on_success(self):
        enforcer = EMMEnforcer()
        mode = EMMCertificationMode.create()
        result = enforcer.enforce_mode(mode)
        
        assert result.rol_applied is True
        assert result.mes_applied is True
        assert result.dre_applied is True
        assert result.failure_gates_adjusted is True
    
    def test_consistent_enforcement_across_layers(self):
        enforcer = EMMEnforcer()
        mode = EMMReplayDeterminismMode.create()
        
        enforcer.enforce_mode(mode)
        
        rol = enforcer.get_rol_enforcement()
        mes = enforcer.get_mes_enforcement()
        dre = enforcer.get_dre_enforcement()
        fge = enforcer.get_failure_gate_enforcement()
        
        # All should reflect REPLAY_DETERMINISM mode
        assert rol.deterministic_routing is True
        assert mes.deterministic_scheduler is True
        assert dre.replay_tracking_enabled is True
        assert fge.determinism_gate_strict is True


class TestEnforcementConsistency:
    """Tests for enforcement consistency."""
    
    def test_enforce_then_check_state(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        enforcer.enforce_mode(mode)
        
        assert enforcer.current_mode == mode
    
    def test_multiple_enforcements_tracked(self):
        enforcer = EMMEnforcer()
        mode1 = EMMNormalMode.create()
        mode2 = EMMCertificationMode.create()
        
        enforcer.enforce_mode(mode1)
        enforcer.enforce_mode(mode2)
        
        history = enforcer.get_enforcement_history()
        assert len(history) >= 2
    
    def test_enforcement_success_flag(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        result = enforcer.enforce_mode(mode)
        assert result.success is True


class TestLayerInvariance:
    """Tests for layer invariance."""
    
    def test_rol_enforcement_values(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        enforcer.enforce_mode(mode)
        rol = enforcer.get_rol_enforcement()
        
        # NORMAL mode should have reasonable ROL settings
        assert rol is not None
    
    def test_mes_enforcement_values(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        enforcer.enforce_mode(mode)
        mes = enforcer.get_mes_enforcement()
        
        # NORMAL mode should have reasonable MES settings
        assert mes is not None
    
    def test_dre_enforcement_values(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        enforcer.enforce_mode(mode)
        dre = enforcer.get_dre_enforcement()
        
        # NORMAL mode should have reasonable DRE settings
        assert dre is not None
    
    def test_failure_gate_defaults(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        
        enforcer.enforce_mode(mode)
        fge = enforcer.get_failure_gate_enforcement()
        
        # Should have sensible defaults
        assert fge.determinism_gate_threshold >= 0.0
        assert fge.determinism_gate_threshold <= 1.0


class TestEnforcementValidation:
    """Tests for enforcement validation."""
    
    def test_validate_successful_enforcement(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        result = enforcer.enforce_mode(mode)
        
        passed, error = EMMEnforcerValidator.validate_enforcement_result(result)
        assert passed is True
    
    def test_validate_consistency(self):
        enforcer = EMMEnforcer()
        mode = EMMNormalMode.create()
        enforcer.enforce_mode(mode)
        
        passed, error = EMMEnforcerValidator.validate_enforcement_consistency(enforcer)
        assert passed is True
