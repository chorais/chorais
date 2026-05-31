"""
Unit tests for IRBuilder.build_graph_ir and related functionality.
Tests GraphIR conversion from AST graph blocks.
"""

import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import (
    EdgeIR,
    ErrorRouteIR,
    EventRouteIR,
    GraphDirectiveIR,
    GraphIR,
    ReferenceIR,
)


class TestBuildGraphIR(unittest.TestCase):
    """Test graph IR building."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_build_empty_graph(self):
        """Test building an empty graph."""
        result = self.builder.build_graph_ir(None)
        
        self.assertIsInstance(result, GraphIR)
        self.assertEqual(result.nodes, {})
        self.assertEqual(result.edges, [])
        self.assertEqual(result.directives, [])
        self.assertEqual(result.event_routes, [])
        self.assertEqual(result.error_routes, [])

    def test_build_empty_list_graph(self):
        """Test building a graph from empty list."""
        result = self.builder.build_graph_ir([])
        
        self.assertIsInstance(result, GraphIR)
        self.assertEqual(len(result.edges), 0)
        self.assertEqual(len(result.directives), 0)

    def test_build_graph_with_edges(self):
        """Test building a graph with edges."""
        ast_graph = [
            {'from': 'node1', 'to': 'node2'},
            {'from': 'node2', 'to': 'node3'},
            {'from': 'node1', 'to': 'node3'}
        ]
        result = self.builder.build_graph_ir(ast_graph)
        
        self.assertEqual(len(result.edges), 3)
        self.assertEqual(result.edges[0].source, 'node1')
        self.assertEqual(result.edges[0].target, 'node2')
        self.assertEqual(result.edges[1].source, 'node2')
        self.assertEqual(result.edges[1].target, 'node3')

    def test_build_graph_with_nodes(self):
        """Test building a graph with nodes."""
        ast_graph = [
            {
                'type': 'node',
                'id': 'processor1',
                'uses': 'Processor',
                'body': []
            },
            {
                'type': 'node',
                'id': 'processor2',
                'uses': 'OtherProcessor',
                'body': []
            }
        ]
        result = self.builder.build_graph_ir(ast_graph)
        
        self.assertEqual(len(result.nodes), 2)
        self.assertIn('processor1', result.nodes)
        self.assertIn('processor2', result.nodes)

    def test_build_graph_with_directives(self):
        """Test building a graph with generic directives."""
        ast_graph = [
            {'cache': {'backend': 'redis', 'ttl': 3600}},
            {'logging': {'level': 'debug', 'format': 'json'}}
        ]
        result = self.builder.build_graph_ir(ast_graph)
        
        self.assertEqual(len(result.directives), 2)
        
        # Find directives by name
        cache_dir = next((d for d in result.directives if d.name == 'cache'), None)
        logging_dir = next((d for d in result.directives if d.name == 'logging'), None)
        
        self.assertIsNotNone(cache_dir)
        self.assertIsNotNone(logging_dir)
        self.assertIn('backend', cache_dir.params)
        self.assertIn('ttl', cache_dir.params)

    def test_build_graph_with_directive_reference(self):
        """Test building a graph with directive that includes reference."""
        ast_graph = [
            {'cache redis': {'ttl': 3600}}
        ]
        result = self.builder.build_graph_ir(ast_graph)
        
        self.assertEqual(len(result.directives), 1)
        directive = result.directives[0]
        
        self.assertEqual(directive.name, 'cache')
        self.assertIsNotNone(directive.reference)
        self.assertIsInstance(directive.reference, ReferenceIR)
        self.assertEqual(directive.reference.path, ['redis'])

    def test_build_graph_with_event_routes(self):
        """Test building a graph with event route directives."""
        ast_graph = [
            {'on event.ready': {'source': 'producer', 'target': 'next_node'}},
            {'on event.error': {'target': 'error_handler'}}
        ]
        result = self.builder.build_graph_ir(ast_graph)
        
        self.assertEqual(len(result.event_routes), 2)
        
        ready_route = next((r for r in result.event_routes if r.event == 'ready'), None)
        error_route = next((r for r in result.event_routes if r.event == 'error'), None)
        
        self.assertIsNotNone(ready_route)
        self.assertIsNotNone(error_route)
        self.assertEqual(ready_route.source, 'producer')
        self.assertEqual(error_route.source, 'any')
        self.assertEqual(ready_route.target, 'next_node')
        self.assertEqual(error_route.target, 'error_handler')

    def test_build_graph_with_error_routes(self):
        """Test building a graph with error route directives."""
        ast_graph = [
            {'on_error': {'source': 'processor', 'target': 'error_handler'}}
        ]
        result = self.builder.build_graph_ir(ast_graph)
        
        self.assertEqual(len(result.error_routes), 1)
        error_route = result.error_routes[0]
        
        self.assertIsInstance(error_route, ErrorRouteIR)
        self.assertEqual(error_route.source, 'processor')
        self.assertEqual(error_route.target, 'error_handler')

    def test_build_graph_mixed(self):
        """Test building a graph with multiple types of items."""
        ast_graph = [
            {'from': 'start', 'to': 'processor'},
            {
                'type': 'node',
                'id': 'processor',
                'uses': 'DataProcessor',
                'body': []
            },
            {'from': 'processor', 'to': 'end'},
            {'cache': {'backend': 'memory'}},
            {'on event.done': {'target': 'cleanup'}},
            {'on_error': {'source': 'processor', 'target': 'failover'}}
        ]
        result = self.builder.build_graph_ir(ast_graph)
        
        # Verify all components
        self.assertEqual(len(result.edges), 2)
        self.assertEqual(len(result.nodes), 1)
        self.assertEqual(len(result.directives), 1)
        self.assertEqual(len(result.event_routes), 1)
        self.assertEqual(len(result.error_routes), 1)


class TestBuildEdgeIR(unittest.TestCase):
    """Test edge IR building."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_build_edge_basic(self):
        """Test building a basic edge."""
        ast_edge = {'from': 'node1', 'to': 'node2'}
        result = self.builder.build_edge_ir(ast_edge)
        
        self.assertIsInstance(result, EdgeIR)
        self.assertEqual(result.source, 'node1')
        self.assertEqual(result.target, 'node2')

    def test_build_edge_missing_from(self):
        """Test edge with missing 'from' returns None."""
        ast_edge = {'to': 'node2'}
        result = self.builder.build_edge_ir(ast_edge)
        
        self.assertIsNone(result)

    def test_build_edge_missing_to(self):
        """Test edge with missing 'to' returns None."""
        ast_edge = {'from': 'node1'}
        result = self.builder.build_edge_ir(ast_edge)
        
        self.assertIsNone(result)

    def test_build_edge_invalid_input(self):
        """Test edge with invalid input."""
        result = self.builder.build_edge_ir("not a dict")
        
        self.assertIsNone(result)


class TestBuildGraphDirectiveIR(unittest.TestCase):
    """Test graph directive IR building."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_build_directive_simple(self):
        """Test building a simple directive."""
        result = self.builder.build_graph_directive_ir('cache', {'backend': 'redis'})
        
        self.assertIsInstance(result, GraphDirectiveIR)
        self.assertEqual(result.name, 'cache')
        self.assertIsNone(result.reference)
        self.assertIn('backend', result.params)

    def test_build_directive_with_reference(self):
        """Test building a directive with reference."""
        result = self.builder.build_graph_directive_ir('cache redis', {'ttl': 3600})
        
        self.assertIsInstance(result, GraphDirectiveIR)
        self.assertEqual(result.name, 'cache')
        self.assertIsNotNone(result.reference)
        self.assertEqual(result.reference.path, ['redis'])

    def test_build_directive_with_dotted_reference(self):
        """Test building a directive with dotted reference."""
        result = self.builder.build_graph_directive_ir('service app.cache', {})
        
        self.assertIsInstance(result, GraphDirectiveIR)
        self.assertEqual(result.name, 'service')
        self.assertEqual(result.reference.path, ['app', 'cache'])

    def test_build_directive_none_params(self):
        """Test building a directive with None params."""
        result = self.builder.build_graph_directive_ir('noop', None)
        
        self.assertIsInstance(result, GraphDirectiveIR)
        self.assertEqual(result.name, 'noop')
        self.assertEqual(result.params, {})


class TestBuildEventRouteIR(unittest.TestCase):
    """Test event route IR building."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_build_event_route_basic(self):
        """Test building a basic event route."""
        result = self.builder.build_event_route_ir('on event.ready', {'target': 'next'})
        
        self.assertIsInstance(result, EventRouteIR)
        self.assertEqual(result.event, 'ready')
        self.assertEqual(result.target, 'next')

    def test_build_event_route_various_targets(self):
        """Test event routes with various target keys."""
        # With 'target'
        r1 = self.builder.build_event_route_ir('on event.start', {'target': 'n1'})
        self.assertEqual(r1.target, 'n1')
        
        # With 'node'
        r2 = self.builder.build_event_route_ir('on event.finish', {'node': 'n2'})
        self.assertEqual(r2.target, 'n2')
        
        # With 'to'
        r3 = self.builder.build_event_route_ir('on event.end', {'to': 'n3'})
        self.assertEqual(r3.target, 'n3')

    def test_build_event_route_no_target(self):
        """Test event route without target returns None."""
        result = self.builder.build_event_route_ir('on event.missing', {})
        
        self.assertIsNone(result)

    def test_build_event_route_complex_event_name(self):
        """Test event route with complex event name."""
        result = self.builder.build_event_route_ir('on event.process.complete', {'target': 'final'})
        
        self.assertIsInstance(result, EventRouteIR)
        # Event name should be everything after "on event."
        self.assertEqual(result.event, 'process.complete')

    def test_build_event_route_with_explicit_source(self):
        result = self.builder.build_event_route_ir('on event.ready', {'source': 'producer', 'target': 'consumer'})

        self.assertIsInstance(result, EventRouteIR)
        self.assertEqual(result.source, 'producer')
        self.assertEqual(result.target, 'consumer')


class TestBuildErrorRouteIR(unittest.TestCase):
    """Test error route IR building."""

    def setUp(self):
        self.builder = IRBuilder()

    def test_build_error_route_basic(self):
        """Test building a basic error route."""
        result = self.builder.build_error_route_ir('on_error', {'source': 'processor', 'target': 'handler'})
        
        self.assertIsInstance(result, ErrorRouteIR)
        self.assertEqual(result.source, 'processor')
        self.assertEqual(result.target, 'handler')

    def test_build_error_route_various_keys(self):
        """Test error routes with various source/target keys."""
        # With source/target
        r1 = self.builder.build_error_route_ir('on_error', {'source': 's1', 'target': 't1'})
        self.assertEqual(r1.source, 's1')
        self.assertEqual(r1.target, 't1')
        
        # With from/to
        r2 = self.builder.build_error_route_ir('on_error', {'from': 's2', 'to': 't2'})
        self.assertEqual(r2.source, 's2')
        self.assertEqual(r2.target, 't2')
        
        # With node/handler
        r3 = self.builder.build_error_route_ir('on_error', {'node': 's3', 'handler': 't3'})
        self.assertEqual(r3.source, 's3')
        self.assertEqual(r3.target, 't3')

    def test_build_error_route_missing_source(self):
        """Test error route without source returns None."""
        result = self.builder.build_error_route_ir('on_error', {'target': 'handler'})
        
        self.assertIsNone(result)

    def test_build_error_route_missing_target(self):
        """Test error route without target returns None."""
        result = self.builder.build_error_route_ir('on_error', {'source': 'processor'})
        
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
