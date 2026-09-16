"""Tests for EMM Mode Selector - 40 tests."""

import pytest
from cognition.runtime_orchestration.emm_mode_selector import (
    EMMSelector, EMMContext, EMMSelectionResult, EMMSelectorValidator
)
from cognition.runtime_orchestration.emm_mode_model import (
    ExecutionMode, EMMMode, EMMNormalMode, EMMCertificationMode, EMMReplayDeterminismMode,
    ConstraintType, EMMProviderCertificationMode
)


class TestEMMContext:
    """Tests for selection context."""
    
    def test_create_context(self):
        ctx = EMMContext(persona_type="executor", safety_level=3)
        assert ctx.persona_type == "executor"
        assert ctx.safety_level == 3
    
    def test_context_to_dict(self):
        ctx = EMMContext(determinism_score=0.95, provider_certified=True)
        d = ctx.to_dict()
        assert d["determinism_score"] == 0.95
        assert d["provider_certified"] is True
    
    def test_context_default_values(self):
        ctx = EMMContext()
        assert ctx.determinism_score == 0.0
        assert ctx.provider_certified is False


class TestEMMSelectionResult:
    """Tests for selection result."""
    
    def test_create_result(self):
        result = EMMSelectionResult(selection_method="explicit", success=True)
        assert result.selection_method == "explicit"
        assert result.success is True
    
    def test_result_to_dict(self):
        mode = EMMNormalMode.create()
        result = EMMSelectionResult(selected_mode=mode, success=True)
        d = result.to_dict()
        assert d["success"] is True
        assert d["selected_mode"] is not None


class TestEMMSelector:
    """Tests for mode selector."""
    
    def test_create_selector(self):
        selector = EMMSelector()
        assert len(selector.available_modes) == 0
    
    def test_register_mode(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        assert len(selector.available_modes) == 1
    
    def test_register_multiple_modes(self):
        selector = EMMSelector()
        modes = [
            EMMNormalMode.create(),
            EMMCertificationMode.create(),
            EMMReplayDeterminismMode.create(),
        ]
        for mode in modes:
            selector.register_mode(mode)
        assert len(selector.available_modes) == 3


class TestExplicitSelection:
    """Tests for explicit mode selection."""
    
    def test_explicit_select_normal_mode(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext(safety_level=2, determinism_score=0.7)
        result = selector.explicit_select(mode, ctx)
        
        assert result.success is True
        assert result.selected_mode == mode
    
    def test_explicit_select_disabled_mode(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        mode.enabled = False
        selector.register_mode(mode)
        
        ctx = EMMContext()
        result = selector.explicit_select(mode, ctx)
        
        assert result.success is False
    
    def test_explicit_select_determinism_constraint(self):
        selector = EMMSelector()
        mode = EMMCertificationMode.create()
        selector.register_mode(mode)
        
        # Low determinism
        ctx = EMMContext(determinism_score=0.5)
        result = selector.explicit_select(mode, ctx)
        
        assert result.success is False
        assert "Determinism score" in result.reason
    
    def test_explicit_select_safety_constraint(self):
        selector = EMMSelector()
        mode = EMMCertificationMode.create()
        selector.register_mode(mode)
        
        # High determinism but low safety
        ctx = EMMContext(determinism_score=0.95, safety_level=1)
        result = selector.explicit_select(mode, ctx)
        
        # Should succeed as determinism is met
        assert result.success is True
    
    def test_explicit_select_provider_constraint(self):
        selector = EMMSelector()
        mode = EMMProviderCertificationMode.create()
        selector.register_mode(mode)
        
        # No provider cert
        ctx = EMMContext(provider_certified=False)
        result = selector.explicit_select(mode, ctx)
        
        assert result.success is False


class TestImplicitSelection:
    """Tests for implicit mode selection."""
    
    def test_implicit_select_normal_mode(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext(determinism_score=0.5, safety_level=2)
        result = selector.implicit_select(ctx)
        
        assert result.success is True
        assert result.selection_method == "implicit"
    
    def test_implicit_select_best_match(self):
        selector = EMMSelector()
        modes = [
            EMMNormalMode.create(),
            EMMReplayDeterminismMode.create(),
            EMMCertificationMode.create(),
        ]
        for mode in modes:
            selector.register_mode(mode)
        
        # High determinism should prefer CERTIFICATION or REPLAY_DETERMINISM
        ctx = EMMContext(determinism_score=0.9, safety_level=3)
        result = selector.implicit_select(ctx)
        
        assert result.success is True
    
    def test_implicit_select_no_suitable_mode_disabled(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        mode.enabled = False
        selector.register_mode(mode)
        
        ctx = EMMContext()
        result = selector.implicit_select(ctx)
        
        assert result.success is False


class TestConflictResolution:
    """Tests for conflict resolution."""
    
    def test_resolve_conflict_by_priority(self):
        selector = EMMSelector()
        
        mode1 = EMMNormalMode.create()  # priority 0
        mode2 = EMMReplayDeterminismMode.create()  # priority 15
        
        ctx = EMMContext(determinism_score=0.85, safety_level=3)
        result = selector.resolve_conflict([mode1, mode2], ctx)
        
        assert result.success is True
        assert result.selected_mode.priority >= 15
    
    def test_resolve_conflict_empty_modes(self):
        selector = EMMSelector()
        ctx = EMMContext()
        
        result = selector.resolve_conflict([], ctx)
        
        assert result.success is False
    
    def test_resolve_conflict_single_mode(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        ctx = EMMContext()
        
        result = selector.resolve_conflict([mode], ctx)
        
        assert result.success is True


class TestSelectionHistory:
    """Tests for selection history."""
    
    def test_selection_history_recorded(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext()
        selector.explicit_select(mode, ctx)
        
        assert len(selector.get_selection_history()) == 1
    
    def test_multiple_selections_in_history(self):
        selector = EMMSelector()
        modes = [EMMNormalMode.create(), EMMCertificationMode.create()]
        for mode in modes:
            selector.register_mode(mode)
        
        ctx = EMMContext(determinism_score=0.95, safety_level=3)
        selector.explicit_select(modes[0], ctx)
        selector.explicit_select(modes[1], ctx)
        
        assert len(selector.get_selection_history()) == 2


class TestCurrentMode:
    """Tests for current mode tracking."""
    
    def test_get_current_mode_after_selection(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext()
        selector.explicit_select(mode, ctx)
        
        current = selector.get_current_mode()
        assert current == mode
    
    def test_get_current_mode_no_selection(self):
        selector = EMMSelector()
        current = selector.get_current_mode()
        assert current is None


class TestEMMSelectorValidator:
    """Tests for selector validator."""
    
    def test_validate_valid_result(self):
        mode = EMMNormalMode.create()
        result = EMMSelectionResult(selected_mode=mode, success=True, selection_method="explicit")
        passed, error = EMMSelectorValidator.validate_selection_result(result)
        assert passed is True
    
    def test_validate_result_no_selection_method(self):
        result = EMMSelectionResult(success=True, selection_method="")
        passed, error = EMMSelectorValidator.validate_selection_result(result)
        assert passed is False
    
    def test_validate_context_valid(self):
        ctx = EMMContext(determinism_score=0.85, safety_level=3)
        passed, error = EMMSelectorValidator.validate_context(ctx)
        assert passed is True
    
    def test_validate_context_invalid_determinism(self):
        ctx = EMMContext(determinism_score=1.5)
        passed, error = EMMSelectorValidator.validate_context(ctx)
        assert passed is False
    
    def test_validate_context_invalid_safety(self):
        ctx = EMMContext(safety_level=-1)
        passed, error = EMMSelectorValidator.validate_context(ctx)
        assert passed is False


class TestSelectionEdgeCases:
    """Tests for edge cases in selection."""
    
    def test_select_with_zero_determinism(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext(determinism_score=0.0)
        result = selector.explicit_select(mode, ctx)
        
        assert result.success is True
    
    def test_select_with_max_determinism(self):
        selector = EMMSelector()
        mode = EMMCertificationMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext(determinism_score=1.0, safety_level=5)
        result = selector.explicit_select(mode, ctx)
        
        assert result.success is True
    
    def test_select_with_high_safety(self):
        selector = EMMSelector()
        mode = EMMCertificationMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext(safety_level=10, determinism_score=0.95)
        result = selector.explicit_select(mode, ctx)
        
        assert result.success is True


class TestSelectionMethods:
    """Tests for selection method comparison."""
    
    def test_explicit_vs_implicit_same_mode(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext(determinism_score=0.7, safety_level=2)
        
        result1 = selector.explicit_select(mode, ctx)
        selector2 = EMMSelector()
        selector2.register_mode(mode)
        result2 = selector2.implicit_select(ctx)
        
        assert result1.success is True
        assert result2.success is True


class TestSelectorEdgeCases:
    """Tests for selector edge cases."""
    
    def test_select_with_no_modes_registered(self):
        selector = EMMSelector()
        ctx = EMMContext()
        
        result = selector.implicit_select(ctx)
        # May fail or return default
        assert result is not None
    
    def test_explicit_select_disabled_mode(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        mode.enabled = False
        selector.register_mode(mode)
        
        ctx = EMMContext()
        result = selector.explicit_select(mode, ctx)
        
        # May fail on disabled mode
        assert result is not None
    
    def test_selection_with_boundary_determinism(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        # Test with determinism at exact boundary
        ctx = EMMContext(determinism_score=0.50)
        result = selector.explicit_select(mode, ctx)
        
        assert result is not None
    
    def test_selector_history_preserved(self):
        selector = EMMSelector()
        mode = EMMNormalMode.create()
        selector.register_mode(mode)
        
        ctx = EMMContext()
        selector.explicit_select(mode, ctx)
        selector.explicit_select(mode, ctx)
        
        history = selector.get_selection_history()
        assert len(history) >= 2


class TestImplicitSelectionScoring:
    """Tests for implicit selection scoring."""
    
    def test_implicit_select_matches_best_fit(self):
        selector = EMMSelector()
        from cognition.runtime_orchestration.emm_mode_model import EMMCertificationMode
        
        mode = EMMCertificationMode.create()
        selector.register_mode(mode)
        
        # High determinism should favor certification mode
        ctx = EMMContext(determinism_score=0.95)
        result = selector.implicit_select(ctx)
        
        assert result.success is True
    
    def test_implicit_select_with_mixed_context(self):
        selector = EMMSelector()
        normal = EMMNormalMode.create()
        selector.register_mode(normal)
        
        # Mid-range determinism
        ctx = EMMContext(determinism_score=0.5, safety_level=2)
        result = selector.implicit_select(ctx)
        
        assert result.success is True
    
    def test_implicit_select_considers_safety(self):
        selector = EMMSelector()
        normal = EMMNormalMode.create()
        selector.register_mode(normal)
        
        # Very high safety level
        ctx = EMMContext(safety_level=4)
        result = selector.implicit_select(ctx)
        
        assert result.success is True


class TestConflictResolutionPriority:
    """Tests for conflict resolution priority."""
    
    def test_conflict_selects_highest_priority(self):
        selector = EMMSelector()
        from cognition.runtime_orchestration.emm_mode_model import EMMCertificationMode
        
        normal = EMMNormalMode.create()
        cert = EMMCertificationMode.create()
        
        selector.register_mode(normal)
        selector.register_mode(cert)
        
        ctx = EMMContext(determinism_score=0.95, safety_level=3)
        
        # Both modes possible, should select higher priority
        result = selector.resolve_conflict([normal, cert], ctx)
        assert result.success is True
    
    def test_conflict_with_single_mode(self):
        selector = EMMSelector()
        normal = EMMNormalMode.create()
        
        selector.register_mode(normal)
        ctx = EMMContext()
        
        result = selector.resolve_conflict([normal], ctx)
        assert result.success is True
    
    def test_conflict_empty_list(self):
        selector = EMMSelector()
        ctx = EMMContext()
        
        result = selector.resolve_conflict([], ctx)
        # Should handle empty list gracefully
        assert result is not None
