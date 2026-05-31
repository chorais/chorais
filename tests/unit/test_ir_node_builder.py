"""
Unit tests for IRBuilder.build_node_ir and related functionality.
Tests NodeIR conversion from AST nodes.
"""

import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import (
    HookIR,
    NameVersionRef,
    NodeIR,
    NumberIR,
    SignalIR,
    StringIR,
)


class TestBuildNodeIR(unittest.TestCase):
    """Test node IR building."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_build_node_basic(self):
        """Test building a basic node with minimal fields."""
        ast_node = {
            'type': 'node',
            'id': 'processor',
            'uses': 'SomeProcessor',
            'body': []
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertIsInstance(result, NodeIR)
        self.assertEqual(result.id, 'processor')
        self.assertEqual(result.using, 'SomeProcessor')
        self.assertEqual(result.args, {})
        self.assertEqual(result.routing, {})
        self.assertEqual(result.providers, {})
        self.assertEqual(result.models, {})
        self.assertEqual(result.execution, {})
        self.assertEqual(result.memory, {})
        self.assertEqual(result.generic_blocks, {})
        self.assertEqual(result.hooks, {})
        self.assertEqual(result.signals, {})

    def test_build_node_with_name_version(self):
        """Test node with NameWithVersion using."""
        ast_node = {
            'type': 'node',
            'id': 'analyzer',
            'uses': {'name': 'Analyzer', 'version': '1.0.0'},
            'body': []
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertIsInstance(result.using, NameVersionRef)
        self.assertEqual(result.using.name, 'Analyzer')
        self.assertEqual(result.using.version, '1.0.0')

    def test_build_node_with_args(self):
        """Test node with args block."""
        ast_node = {
            'type': 'node',
            'id': 'calc',
            'uses': 'Calculator',
            'body': [
                {'args': {'x': 10, 'y': 20, 'operation': 'add'}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.args), 3)
        self.assertIsInstance(result.args['x'], NumberIR)
        self.assertIsInstance(result.args['y'], NumberIR)
        self.assertIsInstance(result.args['operation'], StringIR)

    def test_build_node_with_routing(self):
        """Test node with routing block."""
        ast_node = {
            'type': 'node',
            'id': 'router',
            'uses': 'Router',
            'body': [
                {'routing': {'strategy': 'round_robin', 'timeout': 5000}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.routing), 2)
        self.assertIn('strategy', result.routing)
        self.assertIn('timeout', result.routing)

    def test_build_node_with_providers(self):
        """Test node with providers block."""
        ast_node = {
            'type': 'node',
            'id': 'app',
            'uses': 'Application',
            'body': [
                {'providers': {'db': 'postgres', 'cache': 'redis'}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.providers), 2)
        self.assertIn('db', result.providers)
        self.assertIn('cache', result.providers)

    def test_build_node_with_models(self):
        """Test node with models block."""
        ast_node = {
            'type': 'node',
            'id': 'ml',
            'uses': 'MLService',
            'body': [
                {'models': {'primary': 'gpt4', 'fallback': 'gpt3.5'}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.models), 2)
        self.assertIn('primary', result.models)
        self.assertIn('fallback', result.models)

    def test_build_node_with_execution(self):
        """Test node with execution block."""
        ast_node = {
            'type': 'node',
            'id': 'executor',
            'uses': 'Executor',
            'body': [
                {'execution': {'max_retries': 3, 'timeout': 30}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.execution), 2)

    def test_build_node_with_memory(self):
        """Test node with memory block."""
        ast_node = {
            'type': 'node',
            'id': 'storage',
            'uses': 'Storage',
            'body': [
                {'memory': {'cache_size': 1024, 'persist': True}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.memory), 2)

    def test_build_node_with_hooks(self):
        """Test node with hooks block."""
        ast_node = {
            'type': 'node',
            'id': 'hooked',
            'uses': 'HookedService',
            'body': [
                {'hooks': {
                    'on_start': {'script': 'init.sh'},
                    'on_error': {'notify': 'admin@example.com'}
                }}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.hooks), 2)
        self.assertIn('on_start', result.hooks)
        self.assertIn('on_error', result.hooks)
        
        # Check structure
        on_start = result.hooks['on_start']
        self.assertIsInstance(on_start, HookIR)
        self.assertEqual(on_start.name, 'on_start')
        self.assertIn('script', on_start.body)

    def test_build_node_with_signals(self):
        """Test node with signals block."""
        ast_node = {
            'type': 'node',
            'id': 'signaler',
            'uses': 'SignalService',
            'body': [
                {'signals': {
                    'ready': 'Node is ready to process',
                    'error': 'An error occurred'
                }}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.signals), 2)
        self.assertIn('ready', result.signals)
        self.assertIn('error', result.signals)
        
        # Check structure
        ready_signal = result.signals['ready']
        self.assertIsInstance(ready_signal, SignalIR)
        self.assertEqual(ready_signal.name, 'ready')
        self.assertEqual(ready_signal.description, 'Node is ready to process')

    def test_build_node_with_generic_blocks(self):
        """Test node with unknown generic blocks."""
        ast_node = {
            'type': 'node',
            'id': 'generic',
            'uses': 'CustomNode',
            'body': [
                {'custom_block': {'option1': 'value1', 'option2': 42}},
                {'another_block': {'setting': 'enabled'}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        self.assertEqual(len(result.generic_blocks), 2)
        self.assertIn('custom_block', result.generic_blocks)
        self.assertIn('another_block', result.generic_blocks)
        
        # Check that blocks were converted
        custom = result.generic_blocks['custom_block']
        self.assertIn('option1', custom)
        self.assertIn('option2', custom)

    def test_build_node_with_all_blocks(self):
        """Test node with all block types."""
        ast_node = {
            'type': 'node',
            'id': 'complete',
            'uses': 'CompleteNode',
            'body': [
                {'args': {'param': 'value'}},
                {'routing': {'path': 'direct'}},
                {'providers': {'service': 'http'}},
                {'models': {'model': 'v1'}},
                {'execution': {'parallel': True}},
                {'memory': {'size': 2048}},
                {'hooks': {'init': {'command': 'ls'}}},
                {'signals': {'done': 'Finished'}}
            ]
        }
        result = self.builder.build_node_ir(ast_node)
        
        # Verify all blocks are populated
        self.assertTrue(result.args)
        self.assertTrue(result.routing)
        self.assertTrue(result.providers)
        self.assertTrue(result.models)
        self.assertTrue(result.execution)
        self.assertTrue(result.memory)
        self.assertTrue(result.hooks)
        self.assertTrue(result.signals)


class TestNormalizeUsing(unittest.TestCase):
    """Test 'using' field normalization."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_normalize_string_alias(self):
        """Test string alias normalization."""
        result = self.builder._normalize_using("MyAlias")
        self.assertEqual(result, "MyAlias")

    def test_normalize_dict_name_version(self):
        """Test dict with name/version normalization."""
        result = self.builder._normalize_using({'name': 'Service', 'version': '1.0'})
        self.assertIsInstance(result, NameVersionRef)
        self.assertEqual(result.name, 'Service')
        self.assertEqual(result.version, '1.0')

    def test_normalize_none(self):
        """Test None normalization."""
        result = self.builder._normalize_using(None)
        self.assertEqual(result, "")

    def test_normalize_name_version_ref(self):
        """Test NameVersionRef passthrough."""
        ref = NameVersionRef(name='Service', version='2.0')
        result = self.builder._normalize_using(ref)
        self.assertIs(result, ref)


if __name__ == "__main__":
    unittest.main()
