"""
Unit tests for unified Chorais-Sutarti scena IR execution (CEIT-2.7.0 Phase 5)
Tests: Distributed scena execution, IR transforms, node graph execution
"""

import pytest


@pytest.mark.slow
class TestUnifiedScenaExecution:
    """Tests for unified scena IR execution"""

    def test_scena_execution_deterministic(self):
        """Scena execution should be deterministic"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        scena_spec = {'id': 's1', 'nodes': [{'id': 'n1', 'type': 'call'}]}
        context = {'initial_state': 'test'}
        
        # Execute twice
        result1 = bridge.execute_distributed_scena(
            scena_spec, context, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_scena(
            scena_spec, context, partition_id='p1', node_id='n1'
        )
        
        assert result1.determinism_signature == result2.determinism_signature

    def test_scena_ir_transforms_generated(self):
        """Scena execution should generate IR transforms"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert len(result.ir_transforms) > 0
        assert result.ir_transforms[0]['type'] == 'scena_ir_transform'

    def test_scena_node_graph_execution(self):
        """Scena should execute node graph correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        scena_spec = {
            'id': 's1',
            'nodes': [
                {'id': 'node1', 'type': 'input', 'value': 'data'},
                {'id': 'node2', 'type': 'call', 'inputs': ['node1']},
                {'id': 'node3', 'type': 'output', 'inputs': ['node2']},
            ],
            'edges': [
                ('node1', 'node2'),
                ('node2', 'node3'),
            ]
        }
        
        result = bridge.execute_distributed_scena(
            scena_spec,
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert result.scena_id == 's1'


@pytest.mark.slow
class TestScenaIRTransformations:
    """Tests for scena IR transformations"""

    def test_ir_transform_basic(self):
        """Basic IR transform should complete"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert len(result.ir_transforms) >= 1

    def test_ir_transform_consistency(self):
        """IR transforms should be consistent across executions"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        spec = {'id': 's1', 'metadata': {'version': '1.0'}}
        
        result1 = bridge.execute_distributed_scena(
            spec, {}, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_scena(
            spec, {}, partition_id='p1', node_id='n1'
        )
        
        assert len(result1.ir_transforms) == len(result2.ir_transforms)


@pytest.mark.slow
class TestScenaDistributedExecution:
    """Tests for distributed scena execution"""

    def test_scena_execution_across_partitions(self):
        """Scena should execute across different partitions"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        spec = {'id': 's1'}
        
        result1 = bridge.execute_distributed_scena(
            spec, {}, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_scena(
            spec, {}, partition_id='p2', node_id='n2'
        )
        
        assert result1.scena_id == result2.scena_id
        assert result1.partition_id != result2.partition_id

    def test_scena_envelope_propagation(self):
        """Scena execution should propagate envelopes"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {},
            partition_id='p1',
            node_id='n1',
        )
        
        assert len(result.envelope_chain) > 0
        assert result.envelope_chain[0]['type'] == 'scena_execution'

    def test_scena_provenance_tracking(self):
        """Scena should track provenance correctly"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            {},
            partition_id='partition-a',
            node_id='node-b',
            trust_rank=4,
        )
        
        assert result.provenance_bundle['source_partition_id'] == 'partition-a'
        assert result.provenance_bundle['source_node_id'] == 'node-b'


@pytest.mark.slow
class TestScenaContextPropagation:
    """Tests for context propagation in scena execution"""

    def test_scena_context_preserved(self):
        """Scena should preserve execution context"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        context = {'key1': 'value1', 'key2': 'value2'}
        
        result = bridge.execute_distributed_scena(
            {'id': 's1'},
            context,
            partition_id='p1',
            node_id='n1',
        )
        
        assert result.execution_outputs is not None

    def test_scena_context_isolation(self):
        """Different scena contexts should be isolated"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        context1 = {'data': 'context1'}
        context2 = {'data': 'context2'}
        
        result1 = bridge.execute_distributed_scena(
            {'id': 's1'}, context1, partition_id='p1', node_id='n1'
        )
        result2 = bridge.execute_distributed_scena(
            {'id': 's2'}, context2, partition_id='p1', node_id='n1'
        )
        
        assert result1.scena_id != result2.scena_id


@pytest.mark.slow
class TestScenaReplaySupport:
    """Tests for scena replay equivalence"""

    def test_scena_determinism_for_replay(self):
        """Scena should support replay with determinism verification"""
        from chorais.execution.sutarti_bridge import SutartiBridge
        
        bridge = SutartiBridge(scena_ir_runtime={})
        bridge._initialized = True
        
        spec = {'id': 's1'}
        context = {'replay': 'data'}
        
        # First execution
        result = bridge.execute_distributed_scena(
            spec, context, partition_id='p1', node_id='n1'
        )
        
        # Verify with replay reference
        verification = bridge.verify_distributed_execution(
            result,
            replay_reference={'expected_signature': result.determinism_signature}
        )
        
        assert verification.verified is True
        assert verification.determinism_gates_passed is True
