"""
Tests for Replay Validation Pipeline (HITL-3 Batch D)

Validates:
- Replay mode validates scena before execution
- Replay mode validates governance before execution
- Replay mode validates persona/profile before execution
- Replay mode validates registry before execution
- Replay mode validates EffectiveIR before execution
- Replay produces deterministic validation errors
- Replay matches real execution behavior
"""

import json
import pytest
from chorais.runtime.replay_validation import (
    ReplayValidationPipeline,
    ValidationResult,
    ValidationError,
    ValidationPhase,
    ValidationErrorCode,
)


class TestValidationErrorStructure:
    """Test ValidationError structure and determinism."""
    
    def test_validation_error_fields(self):
        """Test validation error has required fields."""
        error = ValidationError(
            code="E-TEST-CODE",
            phase="test_phase",
            message="Test message",
            path="$.test.path",
            details={"key": "value"},
        )
        
        assert error.code == "E-TEST-CODE"
        assert error.phase == "test_phase"
        assert error.message == "Test message"
        assert error.path == "$.test.path"
        assert error.details["key"] == "value"
    
    def test_validation_error_to_dict_sorted_keys(self):
        """Test validation error dict has sorted keys."""
        error = ValidationError(
            code="E-CODE",
            phase="phase",
            message="msg",
            path="path",
            details={"z": 1, "a": 2, "m": 3},
        )
        
        error_dict = error.to_dict()
        
        # Top-level keys should be sorted
        expected_keys = ["code", "details", "message", "path", "phase"]
        assert list(error_dict.keys()) == expected_keys
        
        # Details should also be sorted
        assert list(error_dict["details"].keys()) == ["a", "m", "z"]
    
    def test_validation_error_dict_deterministic(self):
        """Test validation error dict is deterministic."""
        error = ValidationError(
            code="E-CODE",
            phase="phase",
            message="msg",
            path="path",
            details={"z": 1, "a": 2},
        )
        
        dict1 = error.to_dict()
        dict2 = error.to_dict()
        
        # Convert to JSON to ensure determinism
        json1 = json.dumps(dict1, sort_keys=True)
        json2 = json.dumps(dict2, sort_keys=True)
        
        assert json1 == json2


class TestValidationResultStructure:
    """Test ValidationResult structure."""
    
    def test_validation_result_valid(self):
        """Test valid validation result."""
        result = ValidationResult(
            is_valid=True,
            errors=(),
            warnings=(),
        )
        
        assert result.is_valid is True
        assert len(result.errors) == 0
        assert len(result.warnings) == 0
    
    def test_validation_result_with_errors(self):
        """Test validation result with errors."""
        error = ValidationError(
            code="E-CODE",
            phase="scena",
            message="Error message",
            path="$.scena",
            details={},
        )
        
        result = ValidationResult(
            is_valid=False,
            errors=(error,),
            warnings=(),
        )
        
        assert result.is_valid is False
        assert len(result.errors) == 1
    
    def test_validation_result_to_dict(self):
        """Test validation result converts to dict with sorted keys."""
        error = ValidationError(
            code="E-CODE",
            phase="scena",
            message="msg",
            path="path",
            details={},
        )
        
        result = ValidationResult(
            is_valid=False,
            errors=(error,),
            warnings=(),
        )
        
        result_dict = result.to_dict()
        
        # Check structure
        assert "is_valid" in result_dict
        assert "error_count" in result_dict
        assert "warning_count" in result_dict
        assert "errors" in result_dict
        assert "warnings" in result_dict
        
        # Check keys are sorted
        expected_keys = ["error_count", "errors", "is_valid", "warning_count", "warnings"]
        assert list(result_dict.keys()) == expected_keys
    
    def test_validation_result_to_json_deterministic(self):
        """Test validation result JSON is deterministic."""
        error1 = ValidationError(
            code="E-CODE",
            phase="scena",
            message="msg",
            path="path",
            details={"z": 1, "a": 2},
        )
        
        result = ValidationResult(
            is_valid=False,
            errors=(error1,),
            warnings=(),
        )
        
        json1 = result.to_json()
        json2 = result.to_json()
        
        assert json1 == json2
        
        # Verify valid JSON
        parsed = json.loads(json1)
        assert parsed["is_valid"] is False
        assert parsed["error_count"] == 1


class TestScenaValidation:
    """Test scena validation."""
    
    def test_missing_scena(self):
        """Test validation detects missing scena."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "governance": {},
            "persona": {},
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.SCENA_MISSING_REQUIRED in error_codes
    
    def test_scena_missing_required_fields(self):
        """Test validation detects missing scena fields."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                # Missing version and transitions
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.SCENA_MISSING_REQUIRED in error_codes
    
    def test_scena_invalid_transitions(self):
        """Test validation detects invalid transitions."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": "not a list",  # Should be list
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.SCENA_INVALID_STRUCTURE in error_codes
    
    def test_scena_transition_missing_fields(self):
        """Test validation detects transition missing fields."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [
                    {
                        "transition_id": "t1",
                        # Missing from_state and to_state
                    }
                ],
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.SCENA_INVALID_TRANSITION in error_codes
    
    def test_valid_scena(self):
        """Test validation passes for valid scena."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [
                    {
                        "transition_id": "t1",
                        "from_state": "s1",
                        "to_state": "s2",
                    }
                ],
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        # Should have no errors (warnings for missing governance/persona OK)
        scena_errors = [e for e in result.errors if e.phase == ValidationPhase.SCENA]
        assert len(scena_errors) == 0


class TestGovernanceValidation:
    """Test governance validation."""
    
    def test_missing_governance_warning(self):
        """Test missing governance creates warning, not error."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        # Should warn but not error
        governance_warnings = [w for w in result.warnings if w.phase == ValidationPhase.GOVERNANCE]
        assert len(governance_warnings) > 0
        governance_errors = [e for e in result.errors if e.phase == ValidationPhase.GOVERNANCE]
        assert len(governance_errors) == 0
    
    def test_governance_invalid_posture(self):
        """Test validation detects invalid governance posture."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "governance": {
                "posture": "not a dict",  # Should be dict
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.GOVERNANCE_INVALID_POSTURE in error_codes


class TestPersonaValidation:
    """Test persona validation."""
    
    def test_missing_persona_warning(self):
        """Test missing persona creates warning."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        persona_warnings = [w for w in result.warnings if w.phase == ValidationPhase.PERSONA]
        assert len(persona_warnings) > 0
    
    def test_persona_invalid_version(self):
        """Test validation detects invalid persona version."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "persona": {
                "persona_id": "p1",
                "version": "invalid",  # Invalid SemVer format
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.PERSONA_VERSION_MISMATCH in error_codes


class TestRegistryValidation:
    """Test registry validation."""
    
    def test_missing_registry_warning(self):
        """Test missing registry creates warning."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "effective_ir": {"ir_id": "ir-1", "tool_map": {}},
        }
        
        result = pipeline.validate(envelope)
        
        registry_warnings = [w for w in result.warnings if w.phase == ValidationPhase.REGISTRY]
        assert len(registry_warnings) > 0


class TestEffectiveIRValidation:
    """Test EffectiveIR validation."""
    
    def test_missing_effective_ir(self):
        """Test validation detects missing EffectiveIR."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.EFFECTIVE_IR_INVALID in error_codes
    
    def test_effective_ir_missing_ir_id(self):
        """Test validation detects missing ir_id."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "effective_ir": {
                # Missing ir_id
                "tool_map": {},
            },
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.EFFECTIVE_IR_INVALID in error_codes
    
    def test_effective_ir_invalid_tool_map(self):
        """Test validation detects invalid tool_map."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": "not a dict",  # Should be dict
            },
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is False
        error_codes = [e.code for e in result.errors]
        assert ValidationErrorCode.EFFECTIVE_IR_INVALID in error_codes
    
    def test_valid_effective_ir(self):
        """Test validation passes for valid EffectiveIR."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [],
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {
                    "tool-1": {
                        "name": "Tool 1",
                    }
                },
            },
        }
        
        result = pipeline.validate(envelope)
        
        eir_errors = [e for e in result.errors if e.phase == ValidationPhase.EFFECTIVE_IR]
        assert len(eir_errors) == 0


class TestCompleteValidation:
    """Test complete validation with full envelope."""
    
    def test_completely_valid_envelope(self):
        """Test validation passes for completely valid envelope."""
        pipeline = ReplayValidationPipeline()
        envelope = {
            "scena": {
                "scena_id": "scena-1",
                "version": "1.0.0",
                "transitions": [
                    {
                        "transition_id": "t1",
                        "from_state": "s1",
                        "to_state": "s2",
                    }
                ],
            },
            "governance": {
                "posture": {"level": "strict"},
                "profiles": {},
            },
            "persona": {
                "persona_id": "persona-1",
                "version": "1.0.0",
                "profile": {},
            },
            "registry": {
                "entries": {
                    "entry-1": {
                        "name": "Entry 1",
                    }
                },
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {
                    "tool-1": {
                        "name": "Tool 1",
                    }
                },
            },
        }
        
        result = pipeline.validate(envelope)
        
        assert result.is_valid is True
        assert len(result.errors) == 0
    
    def test_validation_errors_sorted_by_phase_and_code(self):
        """Test validation errors are sorted deterministically."""
        pipeline = ReplayValidationPipeline()
        envelope = {}  # Empty envelope will create multiple errors
        
        result = pipeline.validate(envelope)
        
        # Errors should be sorted by (phase, code)
        for i in range(len(result.errors) - 1):
            curr = (result.errors[i].phase, result.errors[i].code)
            next_err = (result.errors[i + 1].phase, result.errors[i + 1].code)
            assert curr <= next_err, f"Errors not sorted: {curr} > {next_err}"


@pytest.mark.slow
class TestReplayValidationDeterminism:
    """Comprehensive determinism tests for replay validation."""
    
    def test_same_envelope_produces_same_validation_100_times(self):
        """Test same envelope always produces same validation result."""
        envelope = {
            "scena": {
                "scena_id": "test",
                "version": "1.0",
                "transitions": [{"transition_id": "t1", "from_state": "s1", "to_state": "s2"}],
            },
            "effective_ir": {
                "ir_id": "ir-1",
                "tool_map": {"tool-1": {"name": "Tool 1"}},
            },
        }
        
        results = []
        for _ in range(100):
            pipeline = ReplayValidationPipeline()
            result = pipeline.validate(envelope)
            results.append(result.to_json())
        
        # All JSON outputs should be identical
        assert len(set(results)) == 1
    
    def test_invalid_envelope_produces_deterministic_errors_100_times(self):
        """Test invalid envelope always produces same errors."""
        envelope = {
            "scena": {
                # Missing required fields
            },
        }
        
        json_outputs = []
        for _ in range(100):
            pipeline = ReplayValidationPipeline()
            result = pipeline.validate(envelope)
            json_outputs.append(result.to_json())
        
        # All outputs should be identical
        assert len(set(json_outputs)) == 1
