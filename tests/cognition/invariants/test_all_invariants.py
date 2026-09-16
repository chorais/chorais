"""Test suite for all invariants - SIT 1.0 cross-invariant tests."""

import pytest
from cognition.invariants.persona_invariants import PersonaInvariantChecker
from cognition.invariants.safety_invariants import SafetyInvariantChecker
from cognition.invariants.memory_invariants import MemoryInvariantChecker
from cognition.invariants.tool_invariants import ToolInvariantChecker
from cognition.invariants.query_invariants import QueryInvariantChecker
from cognition.invariants.provider_invariants import ProviderInvariantChecker
from cognition.invariants.replay_invariants import ReplayInvariantChecker


@pytest.mark.slow
class TestAllInvariantsCombined:
    """Cross-invariant integration tests."""
    
    def test_persona_safety_interaction(self):
        # Persona stable, safety escalates
        persona_ok, _ = PersonaInvariantChecker.check_persona_id_stability("p1", "p1")
        safety_ok, _ = SafetyInvariantChecker.check_safety_level_monotonicity(1, 2)
        
        assert persona_ok and safety_ok
    
    def test_memory_privacy_integrity(self):
        private = [{"item_id": "m1", "visibility": 0}]
        public = [{"item_id": "m2", "visibility": 3}]
        
        isolation_ok, _ = MemoryInvariantChecker.check_persona_private_isolation(private, public)
        assert isolation_ok is True
    
    def test_tool_query_consistency(self):
        # Tool intent matches + query hash correct
        tool_ok, _ = ToolInvariantChecker.check_tool_intent_matching("read", "read")
        
        import hashlib
        query = "SELECT * FROM table"
        hash_val = hashlib.sha256(query.encode('utf-8')).hexdigest()
        query_ok, _ = QueryInvariantChecker.check_query_hash_correctness(query, hash_val)
        
        assert tool_ok and query_ok
    
    def test_provider_replay_determinism(self):
        # Provider error valid + replay deterministic
        error_ok, _ = ProviderInvariantChecker.check_provider_error_envelope_compliance({
            "error_code": "E1",
            "error_type": "transient",
            "provider_name": "openai",
            "timestamp": "2026-07-13T00:00:00Z"
        })
        
        replay_ok, _ = ReplayInvariantChecker.check_deterministic_replay_byte_equality(
            "a" * 64, "a" * 64
        )
        
        assert error_ok and replay_ok
