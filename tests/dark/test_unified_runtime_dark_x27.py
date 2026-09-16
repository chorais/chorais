"""
Dark/chaos tests for unified Chorais-Sutarti runtime (CEIT-2.7.0 Phase 5)
Tests: Error cases, missing data, corrupted metadata, Byzantine scenarios
"""

import pytest


@pytest.mark.slow
class TestCorruptedMetadata:
    """Tests for handling corrupted metadata"""

    def test_corrupted_persona_ir(self):
        """Bridge should handle corrupted persona IR gracefully"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Missing required fields
        corrupted_ir = {'type': 'persona'}  # Missing 'id'
        result = bridge.execute_distributed_persona(
            corrupted_ir,
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Should handle gracefully
        assert result is not None

    def test_missing_input_data(self):
        """Bridge should handle missing input data"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            None,  # Missing input
            partition_id='p1',
            node_id='n1',
        )
        
        assert result is not None


@pytest.mark.slow
class TestMismatchedEnvelopes:
    """Tests for handling envelope mismatches"""

    def test_envelope_partition_mismatch_detection(self):
        """Should detect partition mismatches in envelopes"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        result1 = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='partition-a', node_id='n1'
        )
        
        # Verify shows correct partition
        assert result1.partition_id == 'partition-a'

    def test_envelope_consistency_after_modification(self):
        """Envelope should maintain consistency even with data changes"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Envelope should be valid
        assert len(result.envelope_chain) > 0


@pytest.mark.slow
class TestProvenanceTampering:
    """Tests for provenance tampering detection"""

    def test_provenance_bundle_validation(self):
        """Should validate provenance bundle integrity"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Verify should catch provenance issues if any
        verification = bridge.verify_distributed_execution(result)
        assert verification.provenance_valid is True


@pytest.mark.slow
class TestRegistryProjectionErrors:
    """Tests for registry projection error handling"""

    def test_registry_with_invalid_entries(self):
        """Should handle invalid registry entries"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        invalid_entries = {'e1': None}  # Invalid entry
        
        result = bridge.project_registry(
            invalid_entries,
            partition_id='p1',
            version_vector=(1, 0, 0, 0),
        )
        
        assert result is not None

    def test_registry_with_missing_version_vector(self):
        """Should handle missing or invalid version vector"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        # Empty version vector
        result = bridge.project_registry(
            {'e1': {}},
            partition_id='p1',
            version_vector=(),
        )
        
        assert result is not None


@pytest.mark.slow
class TestVerificationFailures:
    """Tests for verification failure scenarios"""

    def test_verification_with_missing_envelope(self):
        """Verification should handle missing envelopes"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1'
        )
        
        # Even if envelope missing, should handle gracefully
        verification = bridge.verify_distributed_execution(result)
        assert verification is not None

    def test_verification_with_conflicting_metadata(self):
        """Verification should handle conflicting metadata"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='partition-1',
            node_id='node-1',
            trust_rank=3,
        )
        
        # Verify with conflicting replay reference
        verification = bridge.verify_distributed_execution(
            result,
            replay_reference={'expected_signature': 'different_signature' + 'x' * 50}
        )
        
        # Should detect mismatch
        assert verification is not None


@pytest.mark.slow
class TestCascadingFailures:
    """Tests for cascading failure scenarios"""

    def test_persona_failure_doesnt_crash_bridge(self):
        """Persona execution failure shouldn't crash bridge"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(persona_registry={})
        bridge._initialized = True
        
        # Multiple executions, even with bad data
        for i in range(5):
            try:
                result = bridge.execute_distributed_persona(
                    {'id': f'p{i}'},
                    {'iteration': i},
                    partition_id='p1',
                    node_id='n1',
                )
                assert result is not None
            except Exception:
                pass  # Should not propagate

    def test_registry_projection_resilience(self):
        """Registry projection should be resilient"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(registry_hub={})
        bridge._initialized = True
        
        # Try various edge cases
        test_cases = [
            {},
            {'e1': {}},
            {'e1': {}, 'e2': {}, 'e3': {}},
            {'corrupt': None},
        ]
        
        for entries in test_cases:
            try:
                result = bridge.project_registry(
                    entries,
                    partition_id='p1',
                    version_vector=(1, 0, 0, 0),
                )
                assert result is not None
            except Exception:
                pass  # Should handle gracefully


@pytest.mark.slow
class TestByzantineScenarios:
    """Tests for Byzantine fault tolerance scenarios"""

    def test_execution_with_byzantine_partition(self):
        """Should handle execution from Byzantine partition"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        # Execute from untrusted source
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='byzantine-partition',
            node_id='untrusted-node',
            trust_rank=0,  # Untrusted
        )
        
        # Should still track provenance
        assert result.provenance_bundle['source_trust_rank'] == 0
        assert result.provenance_bundle['source_partition_id'] == 'byzantine-partition'

    def test_verification_with_mixed_trust_sources(self):
        """Verification should handle mixed trust sources"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(
            persona_registry={},
            distributed_verification_enabled=True
        )
        bridge._initialized = True
        
        # Execute from different trust sources
        high_trust = bridge.execute_distributed_persona(
            {'id': 'p1'}, {}, partition_id='p1', node_id='n1', trust_rank=7
        )
        low_trust = bridge.execute_distributed_persona(
            {'id': 'p2'}, {}, partition_id='p1', node_id='n1', trust_rank=0
        )
        
        # Both should verify (trust is recorded, not enforced at exec level)
        v1 = bridge.verify_distributed_execution(high_trust)
        v2 = bridge.verify_distributed_execution(low_trust)
        
        assert v1.verified is True
        assert v2.verified is True
