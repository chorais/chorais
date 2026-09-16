"""Tests for EMM Mode Model - 40 tests."""

import pytest
from cognition.runtime_orchestration.emm_mode_model import (
    ExecutionMode, ConstraintType, Constraint, EMMConstraints, Override,
    EMMOverrides, EMMMode, EMMNormalMode, EMMStressTestMode, EMMFaultInjectionMode,
    EMMCertificationMode, EMMReplayDeterminismMode, EMMProviderCertificationMode,
    EMMValidator
)


class TestExecutionMode:
    """Tests for ExecutionMode enum."""
    
    def test_normal_mode_exists(self):
        assert ExecutionMode.NORMAL.value == "normal"
    
    def test_stress_test_mode_exists(self):
        assert ExecutionMode.STRESS_TEST.value == "stress_test"
    
    def test_all_modes_defined(self):
        assert len(ExecutionMode) == 6


class TestConstraint:
    """Tests for constraint model."""
    
    def test_create_constraint(self):
        c = Constraint(ConstraintType.DETERMINISM_SCORE_MIN, 0.95)
        assert c.constraint_type == ConstraintType.DETERMINISM_SCORE_MIN
        assert c.value == 0.95
    
    def test_constraint_to_dict(self):
        c = Constraint(ConstraintType.SAFETY_LEVEL_MIN, 3)
        d = c.to_dict()
        assert d["constraint_type"] == "safety_level_min"
        assert d["value"] == 3


class TestEMMConstraints:
    """Tests for constraints collection."""
    
    def test_create_constraints(self):
        constraints = EMMConstraints()
        assert len(constraints.constraints) == 0
    
    def test_add_constraint(self):
        constraints = EMMConstraints()
        constraints.add_constraint(ConstraintType.DETERMINISM_SCORE_MIN, 0.9)
        assert len(constraints.constraints) == 1
    
    def test_get_constraint(self):
        constraints = EMMConstraints()
        constraints.add_constraint(ConstraintType.SAFETY_LEVEL_MIN, 4)
        c = constraints.get_constraint(ConstraintType.SAFETY_LEVEL_MIN)
        assert c is not None
        assert c.value == 4
    
    def test_constraints_to_dict(self):
        constraints = EMMConstraints()
        constraints.add_constraint(ConstraintType.DETERMINISM_SCORE_MIN, 0.95)
        d = constraints.to_dict()
        assert d["count"] == 1


class TestOverride:
    """Tests for override model."""
    
    def test_create_override(self):
        o = Override("key1", "value1", "rol")
        assert o.override_key == "key1"
        assert o.override_value == "value1"
    
    def test_override_to_dict(self):
        o = Override("routing_key", True, "dre")
        d = o.to_dict()
        assert d["override_key"] == "routing_key"
        assert d["override_value"] is True


class TestEMMOverrides:
    """Tests for overrides collection."""
    
    def test_create_overrides(self):
        overrides = EMMOverrides()
        assert len(overrides.routing_overrides) == 0
    
    def test_add_routing_override(self):
        overrides = EMMOverrides()
        overrides.add_routing_override("key1", "value1")
        assert overrides.routing_overrides["key1"] == "value1"
    
    def test_add_scheduler_override(self):
        overrides = EMMOverrides()
        overrides.add_scheduler_override("key2", True)
        assert overrides.scheduler_overrides["key2"] is True
    
    def test_add_failure_gate_override(self):
        overrides = EMMOverrides()
        overrides.add_failure_gate_override("key3", 0.95)
        assert overrides.failure_gate_overrides["key3"] == 0.95
    
    def test_overrides_to_dict(self):
        overrides = EMMOverrides()
        overrides.add_routing_override("r1", "v1")
        overrides.add_scheduler_override("s1", "v2")
        d = overrides.to_dict()
        assert "routing_overrides" in d
        assert "scheduler_overrides" in d


class TestEMMMode:
    """Tests for EMM mode model."""
    
    def test_create_mode(self):
        mode = EMMMode(mode_name=ExecutionMode.NORMAL, description="Normal mode")
        assert mode.mode_name == ExecutionMode.NORMAL
        assert mode.enabled is True
    
    def test_mode_to_dict(self):
        mode = EMMMode(mode_name=ExecutionMode.NORMAL)
        d = mode.to_dict()
        assert d["mode_name"] == "normal"
        assert d["enabled"] is True
    
    def test_mode_to_json(self):
        mode = EMMMode(mode_name=ExecutionMode.STRESS_TEST)
        json_str = mode.to_json()
        assert "stress_test" in json_str
    
    def test_mode_compatibility_same_name(self):
        mode1 = EMMMode(mode_name=ExecutionMode.NORMAL)
        mode2 = EMMMode(mode_name=ExecutionMode.NORMAL)
        assert mode1.is_compatible_with(mode2)
    
    def test_mode_compatibility_different_names(self):
        mode1 = EMMMode(mode_name=ExecutionMode.NORMAL)
        mode2 = EMMMode(mode_name=ExecutionMode.STRESS_TEST)
        assert not mode1.is_compatible_with(mode2)


class TestEMMNormalMode:
    """Tests for NORMAL mode builder."""
    
    def test_create_normal_mode(self):
        mode = EMMNormalMode.create()
        assert mode.mode_name == ExecutionMode.NORMAL
        assert mode.enabled is True
    
    def test_normal_mode_priority(self):
        mode = EMMNormalMode.create()
        assert mode.priority == 0


class TestEMMStressTestMode:
    """Tests for STRESS_TEST mode builder."""
    
    def test_create_stress_test_mode(self):
        mode = EMMStressTestMode.create()
        assert mode.mode_name == ExecutionMode.STRESS_TEST
        assert mode.enabled is True
    
    def test_stress_test_mode_has_constraints(self):
        mode = EMMStressTestMode.create()
        assert len(mode.constraints.constraints) > 0
    
    def test_stress_test_mode_has_overrides(self):
        mode = EMMStressTestMode.create()
        assert len(mode.overrides.routing_overrides) > 0 or len(mode.overrides.scheduler_overrides) > 0


class TestEMMFaultInjectionMode:
    """Tests for FAULT_INJECTION mode builder."""
    
    def test_create_fault_injection_mode(self):
        mode = EMMFaultInjectionMode.create()
        assert mode.mode_name == ExecutionMode.FAULT_INJECTION
        assert mode.enabled is True


class TestEMMCertificationMode:
    """Tests for CERTIFICATION mode builder."""
    
    def test_create_certification_mode(self):
        mode = EMMCertificationMode.create()
        assert mode.mode_name == ExecutionMode.CERTIFICATION
        assert mode.enabled is True
    
    def test_certification_mode_high_priority(self):
        mode = EMMCertificationMode.create()
        assert mode.priority >= 15
    
    def test_certification_mode_strict_constraints(self):
        mode = EMMCertificationMode.create()
        assert len(mode.constraints.constraints) >= 2


class TestEMMReplayDeterminismMode:
    """Tests for REPLAY_DETERMINISM mode builder."""
    
    def test_create_replay_mode(self):
        mode = EMMReplayDeterminismMode.create()
        assert mode.mode_name == ExecutionMode.REPLAY_DETERMINISM
        assert mode.enabled is True


class TestEMMProviderCertificationMode:
    """Tests for PROVIDER_CERTIFICATION mode builder."""
    
    def test_create_provider_cert_mode(self):
        mode = EMMProviderCertificationMode.create()
        assert mode.mode_name == ExecutionMode.PROVIDER_CERTIFICATION
        assert mode.enabled is True


class TestEMMValidator:
    """Tests for mode validator."""
    
    def test_validate_valid_mode(self):
        mode = EMMMode(mode_name=ExecutionMode.NORMAL, priority=0)
        passed, error = EMMValidator.validate_mode(mode)
        assert passed is True
    
    def test_validate_mode_no_name(self):
        mode = EMMMode(mode_name=None, priority=0)
        passed, error = EMMValidator.validate_mode(mode)
        assert passed is False
    
    def test_validate_mode_compatibility(self):
        mode1 = EMMMode(mode_name=ExecutionMode.NORMAL)
        mode2 = EMMMode(mode_name=ExecutionMode.NORMAL)
        passed, error = EMMValidator.validate_mode_combination(mode1, mode2)
        assert passed is True
    
    def test_validate_mode_incompatibility(self):
        mode1 = EMMMode(mode_name=ExecutionMode.STRESS_TEST)
        mode2 = EMMMode(mode_name=ExecutionMode.CERTIFICATION)
        passed, error = EMMValidator.validate_mode_combination(mode1, mode2)
        assert passed is False


class TestConstraintTypes:
    """Tests for constraint types."""
    
    def test_all_constraint_types_available(self):
        assert ConstraintType.DETERMINISM_SCORE_MIN.value == "determinism_score_min"
        assert ConstraintType.SAFETY_LEVEL_MIN.value == "safety_level_min"
        assert ConstraintType.PROVIDER_CERTIFIED.value == "provider_certified"


class TestModeMetadata:
    """Tests for mode metadata."""
    
    def test_mode_with_metadata(self):
        metadata = {"key": "value"}
        mode = EMMMode(mode_name=ExecutionMode.NORMAL, metadata=metadata)
        assert mode.metadata == metadata
    
    def test_mode_to_dict_includes_metadata(self):
        metadata = {"test": "data"}
        mode = EMMMode(mode_name=ExecutionMode.NORMAL, metadata=metadata)
        d = mode.to_dict()
        assert d["metadata"] == metadata
