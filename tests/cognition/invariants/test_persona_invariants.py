"""Test suite for persona_invariants.py - SIT 1.0 persona checks."""

import pytest
from cognition.invariants.persona_invariants import PersonaInvariantChecker, PersonaInvariant
from cognition.invariants.invariant_base import InvariantType, InvariantSeverity


class TestPersonaInvariantChecker:
    """Test persona invariant checker."""
    
    def test_check_persona_id_stability_same(self):
        valid, error = PersonaInvariantChecker.check_persona_id_stability("p1", "p1")
        assert valid is True
        assert error is None
    
    def test_check_persona_id_stability_different(self):
        valid, error = PersonaInvariantChecker.check_persona_id_stability("p1", "p2")
        assert valid is False
        assert error == "SIT_PERSONA_001"
    
    def test_check_persona_version_determinism_valid(self):
        versions = [1, 2, 3, 4, 5]
        valid, error = PersonaInvariantChecker.check_persona_version_determinism(versions)
        assert valid is True
        assert error is None
    
    def test_check_persona_version_determinism_skip(self):
        versions = [1, 2, 4, 5]  # Skips 3
        valid, error = PersonaInvariantChecker.check_persona_version_determinism(versions)
        assert valid is False
        assert error == "SIT_PERSONA_002"
    
    def test_check_behaviour_state_invariants_valid(self):
        behaviour_state = {
            "state_name": "active",
            "capabilities": ["read", "write"],
            "transitions": ["init->active", "active->idle"]
        }
        valid, error = PersonaInvariantChecker.check_behaviour_state_invariants(behaviour_state)
        assert valid is True
        assert error is None
    
    def test_check_behaviour_state_invariants_missing_field(self):
        behaviour_state = {
            "state_name": "active",
            "capabilities": ["read"]
            # Missing transitions
        }
        valid, error = PersonaInvariantChecker.check_behaviour_state_invariants(behaviour_state)
        assert valid is False
        assert error == "SIT_PERSONA_004"
    
    def test_check_persona_mutation_atomicity_valid(self):
        mutations = [
            {"mutation_id": "m1", "type": "update"},
            {"mutation_id": "m2", "type": "create"}
        ]
        valid, error = PersonaInvariantChecker.check_persona_mutation_atomicity(mutations)
        assert valid is True
        assert error is None
    
    def test_check_persona_mutation_atomicity_duplicate(self):
        mutations = [
            {"mutation_id": "m1", "type": "update"},
            {"mutation_id": "m1", "type": "create"}  # Duplicate
        ]
        valid, error = PersonaInvariantChecker.check_persona_mutation_atomicity(mutations)
        assert valid is False
        assert error == "SIT_PERSONA_007"


class TestPersonaInvariant:
    """Test persona invariant class."""
    
    def test_persona_invariant_check_passed(self):
        invariant = PersonaInvariant()
        result = invariant.check(original_persona_id="p1", current_persona_id="p1")
        
        assert result.passed is True
        assert result.invariant_type == InvariantType.PERSONA
        assert result.error_code is None
    
    def test_persona_invariant_check_failed(self):
        invariant = PersonaInvariant()
        result = invariant.check(original_persona_id="p1", current_persona_id="p2")
        
        assert result.passed is False
        assert result.error_code == "SIT_PERSONA_001"
        assert result.severity == InvariantSeverity.CRITICAL


@pytest.mark.slow
class TestPersonaInvariantIntegration:
    """Integration tests for persona invariants."""
    
    def test_complete_persona_lifecycle(self):
        # Persona creation
        persona_id = "p1"
        version = 1
        state = "active"
        
        # Checkpoint 1
        assert persona_id == persona_id
        assert version == 1
        
        # Persona mutation
        version = 2
        
        # Checkpoint 2
        assert version == 2
        
        # Validate stability
        valid, error = PersonaInvariantChecker.check_persona_id_stability(persona_id, persona_id)
        assert valid is True
    
    def test_version_sequence_validation(self):
        # Simulate version increments
        versions = []
        for i in range(1, 11):
            versions.append(i)
        
        valid, error = PersonaInvariantChecker.check_persona_version_determinism(versions)
        assert valid is True
