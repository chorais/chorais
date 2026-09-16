"""
SIT 1.0: Semantic Invariant Tests - Persona Invariants

Checks persona stability, version determinism, and atomic mutations.
"""

from typing import Optional, Tuple, Dict, Any
from cognition.invariants.invariant_base import (
    InvariantType, InvariantCheckResult, InvariantSeverity, SemanticInvariant
)


class PersonaInvariantChecker:
    """Checks persona semantic invariants."""
    
    @staticmethod
    def check_persona_id_stability(
        original_persona_id: str,
        current_persona_id: str
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that persona_id remains stable across envelopes.
        Returns (valid, error_code).
        """
        if original_persona_id != current_persona_id:
            return False, "SIT_PERSONA_001"
        
        return True, None
    
    @staticmethod
    def check_persona_version_determinism(
        version_sequence: list
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that persona_version increments deterministically.
        Returns (valid, error_code).
        """
        if len(version_sequence) < 1:
            return True, None
        
        # Check that versions increment by exactly 1
        for i in range(1, len(version_sequence)):
            if version_sequence[i] != version_sequence[i-1] + 1:
                return False, "SIT_PERSONA_002"
        
        return True, None
    
    @staticmethod
    def check_behaviour_state_invariants(
        behaviour_state: Dict[str, Any]
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that behaviour_state satisfies CEIT-2.2 invariants.
        Returns (valid, error_code).
        """
        if not isinstance(behaviour_state, dict):
            return False, "SIT_PERSONA_003"
        
        # Check required fields
        required_fields = ["state_name", "capabilities", "transitions"]
        for field in required_fields:
            if field not in behaviour_state:
                return False, "SIT_PERSONA_004"
        
        # Check capabilities is list
        if not isinstance(behaviour_state.get("capabilities"), list):
            return False, "SIT_PERSONA_005"
        
        return True, None
    
    @staticmethod
    def check_persona_mutation_atomicity(
        mutation_log: list
    ) -> Tuple[bool, Optional[str]]:
        """
        Check that persona mutations are atomic and conflict-free.
        Returns (valid, error_code).
        """
        if not isinstance(mutation_log, list):
            return False, "SIT_PERSONA_006"
        
        # Check for conflicting mutations
        seen_mutations = set()
        for mutation in mutation_log:
            mutation_id = mutation.get("mutation_id")
            if mutation_id in seen_mutations:
                return False, "SIT_PERSONA_007"
            seen_mutations.add(mutation_id)
        
        return True, None


class PersonaInvariant(SemanticInvariant):
    """Persona semantic invariant."""
    
    def __init__(self):
        super().__init__(InvariantType.PERSONA, "persona_stability")
    
    def check(
        self,
        original_persona_id: str,
        current_persona_id: str,
        **kwargs
    ) -> InvariantCheckResult:
        """Check persona ID stability."""
        valid, error_code = PersonaInvariantChecker.check_persona_id_stability(
            original_persona_id, current_persona_id
        )
        
        return InvariantCheckResult(
            passed=valid,
            invariant_type=InvariantType.PERSONA,
            invariant_name=self.name,
            error_code=error_code,
            error_message="Persona ID changed unexpectedly" if not valid else None,
            severity=InvariantSeverity.CRITICAL if not valid else InvariantSeverity.INFO
        )
