"""
Unit tests for unified Chorais-Sutarti safety and verification (CEIT-2.7.0 Phase 5)
Tests: Determinism gates, envelope consistency, replay equivalence, governance
"""

import pytest


@pytest.mark.slow
class TestDeterminismGates:
    """Tests for determinism gate enforcement"""

    def test_determinism_gate_passes_on_valid_execution(self):
        """Determinism gate should pass on valid execution"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'data': 'test'},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.determinism_gates_passed is True

    def test_determinism_gate_detects_signature_mismatch(self):
        """Determinism gate should detect signature mismatch"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Verify with wrong signature
        verification = bridge.verify_distributed_execution(
            result,
            replay_reference={'expected_signature': 'wrongsignature' + 'x' * 50}
        )
        
        assert verification.determinism_gates_passed is False


@pytest.mark.slow
class TestEnvelopeConsistency:
    """Tests for envelope consistency verification"""

    def test_envelope_consistency_valid(self):
        """Valid envelope should pass consistency check"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.envelope_consistency_verified is True

    def test_envelope_chain_required(self):
        """Envelope chain should be required"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Should have valid envelope chain
        assert len(result.envelope_chain) > 0

    def test_envelope_partition_tracking(self):
        """Envelope should track partition information"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='partition-x',
            node_id='n1',
        )
        
        # Envelope should contain partition info
        assert any('partition' in str(env) for env in result.envelope_chain)


@pytest.mark.slow
class TestReplayEquivalence:
    """Tests for replay equivalence guarantees"""

    def test_replay_with_same_input(self):
        """Replay with same input should be equivalent"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        persona_ir = {'id': 'p1'}
        input_data = {'prompt': 'test'}
        
        # First execution
        result1 = bridge.execute_distributed_persona(
            persona_ir, input_data, partition_id='p1', node_id='n1'
        )
        
        # Replay
        result2 = bridge.execute_distributed_persona(
            persona_ir, input_data, partition_id='p1', node_id='n1'
        )
        
        # Should have same determinism signature
        assert result1.determinism_signature == result2.determinism_signature

    def test_replay_reference_validation(self):
        """Replay should validate against reference"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {'input': 'test'},
            partition_id='p1',
            node_id='n1',
        )
        
        # Verify with matching reference
        verification = bridge.verify_distributed_execution(
            result,
            replay_reference={'expected_signature': result.determinism_signature}
        )
        
        assert verification.verified is True


@pytest.mark.slow
class TestProvenanceValidation:
    """Tests for provenance validation"""

    def test_provenance_bundle_valid(self):
        """Provenance bundle should be valid"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='partition-a',
            node_id='node-b',
            trust_rank=4,
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.provenance_valid is True

    def test_provenance_tracking_source(self):
        """Provenance should track source correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='source-partition',
            node_id='source-node',
            trust_rank=6,
        )
        
        assert result.provenance_bundle['source_partition_id'] == 'source-partition'
        assert result.provenance_bundle['source_node_id'] == 'source-node'
        assert result.provenance_bundle['source_trust_rank'] == 6

    def test_provenance_lineage_tracking(self):
        """Provenance should track lineage"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Provenance should include execution tracking
        assert 'execution_id' in result.provenance_bundle


@pytest.mark.slow
class TestVerificationResults:
    """Tests for verification result interpretation"""

    def test_verification_success_case(self):
        """Verification should succeed for valid execution"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        
        assert verification.verified is True
        assert len(verification.violations) == 0

    def test_verification_metadata_included(self):
        """Verification result should include metadata"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.metadata is not None
        assert 'partition_id' in verification.metadata


@pytest.mark.slow
class TestGovernanceIntegration:
    """Tests for governance metadata integration"""

    def test_governance_metadata_preserved(self):
        """Governance metadata should be preserved during execution"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        persona_ir = {
            'id': 'p1',
            'governance': {'schema': '1.0', 'level': 'restricted'}
        }
        
        result = bridge.execute_distributed_persona(
            persona_ir,
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result is not None

    def test_governance_enforcement_gate(self):
        """Governance should be enforced via gates"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        # High governance requirement
        result = bridge.execute_distributed_persona(
            {'id': 'p1', 'governance_level': 'high'},
            {},
            partition_id='p1',
            node_id='n1',
            trust_rank=7,  # High trust to meet governance
        )
        
        assert result is not None


@pytest.mark.slow
class TestCrossPartitionVerification:
    """Tests for cross-partition verification"""

    def test_cross_partition_verification(self):
        """Verification should work across partitions"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        spec = {'id': 'p1'}
        ctx = {'data': 'test'}
        
        result1 = bridge.execute_distributed_persona(
            spec, ctx, partition_id='partition-1', node_id='node-1'
        )
        result2 = bridge.execute_distributed_persona(
            spec, ctx, partition_id='partition-2', node_id='node-2'
        )
        
        v1 = bridge.verify_distributed_execution(result1)
        v2 = bridge.verify_distributed_execution(result2)
        
        assert v1.verified is True
        assert v2.verified is True

    def test_partition_isolation_in_verification(self):
        """Different partitions should be verified independently"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=True)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result1 = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        result2 = bridge.execute_distributed_persona(
            {'id': 'p2'},
            {},
            partition_id='p2',
            node_id='n2',
        )
        
        # Each should verify independently
        v1 = bridge.verify_distributed_execution(result1)
        v2 = bridge.verify_distributed_execution(result2)
        
        assert v1.verified is True
        assert v2.verified is True
        assert v1.metadata['partition_id'] != v2.metadata['partition_id']


@pytest.mark.slow
class TestVerificationDisabling:
    """Tests for optional verification"""

    def test_verification_can_be_disabled(self):
        """Verification can be disabled"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=False)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        # Verification should pass even when disabled
        verification = bridge.verify_distributed_execution(result)
        assert verification.verified is True

    def test_disabled_verification_returns_success(self):
        """Disabled verification should always return success"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(distributed_verification_enabled=False)
        bridge._initialized = True
        bridge.persona_registry = {}
        
        result = bridge.execute_distributed_persona(
            {'id': 'p1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        verification = bridge.verify_distributed_execution(result)
        assert verification.verified is True
        assert len(verification.violations) == 0
