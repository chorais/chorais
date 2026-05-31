import unittest

from chord.ir.normalizer import (
    DegenerateGraphError,
    GraphCycleError,
    GraphNormalizer,
    InvalidEventRouteNameError,
    IsolatedGraphNodeError,
    UnreachableGraphNodeError,
    UnknownErrorRouteTargetError,
    UnknownEventRouteTargetError,
    UnknownGraphNodeError,
)
from chord.ir.types import (
    EdgeIR,
    EffectiveAssemblyIR,
    ErrorRouteIR,
    EventRouteIR,
    GraphIR,
    NameVersionRef,
    NodeIR,
)


def _node(node_id: str) -> NodeIR:
    return NodeIR(
        id=node_id,
        using=NameVersionRef(name="Analyst", version="1.0"),
        args={},
        routing={},
        providers={},
        models={},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


def _effective_assembly() -> EffectiveAssemblyIR:
    nodes = {
        "n1": _node("n1"),
        "n2": _node("n2"),
        "n3": _node("n3"),
    }
    graph = GraphIR(
        nodes=nodes,
        edges=[EdgeIR(source="n1", target="n2"), EdgeIR(source="n2", target="n3")],
        directives=[],
        event_routes=[EventRouteIR(event="start", target="n1")],
        error_routes=[ErrorRouteIR(source="any", target="n3")],
    )
    return EffectiveAssemblyIR(
        name="Main",
        version="1.0",
        description=None,
        metadata={},
        inputs={},
        outputs={},
        uses={"analyst": NameVersionRef(name="Analyst", version="1.0")},
        nodes=nodes,
        graph=graph,
        memory={},
        hooks={},
        signals={},
        overrides_applied=True,
    )


class TestGraphNormalizerSkeleton(unittest.TestCase):
    def test_init_stores_effective_ir(self):
        effective_ir = _effective_assembly()
        normalizer = GraphNormalizer(effective_ir)
        self.assertIs(normalizer.effective_ir, effective_ir)

    def test_normalize_returns_normalized_graph(self):
        effective_ir = _effective_assembly()
        normalizer = GraphNormalizer(effective_ir)

        normalized = normalizer.normalize()

        self.assertEqual(normalized.nodes, ["n1", "n2", "n3"])
        self.assertEqual(len(normalized.edges), 2)
        self.assertEqual(len(normalized.event_routes), 1)
        self.assertEqual(len(normalized.error_routes), 1)
        self.assertEqual(normalized.adjacency["n1"], ["n2"])
        self.assertEqual(normalized.adjacency["n2"], ["n3"])
        self.assertEqual(normalized.adjacency["n3"], [])
        self.assertEqual(normalized.reverse_adjacency["n1"], [])
        self.assertEqual(normalized.reverse_adjacency["n2"], ["n1"])
        self.assertEqual(normalized.reverse_adjacency["n3"], ["n2"])

    def test_raises_for_unknown_edge_source(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [EdgeIR(source="missing", target="n2")]

        with self.assertRaises(UnknownGraphNodeError):
            GraphNormalizer(effective_ir).normalize()

    def test_raises_for_unknown_edge_target(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [EdgeIR(source="n1", target="missing")]

        with self.assertRaises(UnknownGraphNodeError):
            GraphNormalizer(effective_ir).normalize()

    def test_raises_for_unknown_event_route_target(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.event_routes = [EventRouteIR(event="start", target="missing")]

        with self.assertRaises(UnknownEventRouteTargetError):
            GraphNormalizer(effective_ir).normalize()

    def test_raises_for_unknown_error_route_target(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.error_routes = [ErrorRouteIR(source="any", target="missing")]

        with self.assertRaises(UnknownErrorRouteTargetError):
            GraphNormalizer(effective_ir).normalize()

    def test_raises_for_unknown_error_route_source_when_not_any(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.error_routes = [ErrorRouteIR(source="missing", target="n1")]

        with self.assertRaises(UnknownGraphNodeError):
            GraphNormalizer(effective_ir).normalize()

    def test_allows_any_error_route_source(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.error_routes = [ErrorRouteIR(source="any", target="n1")]

        normalized = GraphNormalizer(effective_ir).normalize()

        self.assertEqual(len(normalized.error_routes), 1)

    def test_build_adjacency_includes_isolated_nodes(self):
        effective_ir = _effective_assembly()
        effective_ir.nodes["n4"] = _node("n4")
        normalizer = GraphNormalizer(effective_ir)

        adjacency, reverse_adjacency = normalizer.build_adjacency()

        self.assertIn("n4", adjacency)
        self.assertIn("n4", reverse_adjacency)
        self.assertEqual(adjacency["n4"], [])
        self.assertEqual(reverse_adjacency["n4"], [])

    def test_build_adjacency_is_directional(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [EdgeIR(source="n2", target="n1")]
        normalizer = GraphNormalizer(effective_ir)

        adjacency, reverse_adjacency = normalizer.build_adjacency()

        self.assertEqual(adjacency["n2"], ["n1"])
        self.assertEqual(adjacency["n1"], [])
        self.assertEqual(reverse_adjacency["n1"], ["n2"])
        self.assertEqual(reverse_adjacency["n2"], [])

    def test_build_adjacency_ignores_event_and_error_routes(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [EdgeIR(source="n1", target="n2")]
        effective_ir.graph.event_routes = [EventRouteIR(event="start", target="n3")]
        effective_ir.graph.error_routes = [ErrorRouteIR(source="n2", target="n1")]
        normalizer = GraphNormalizer(effective_ir)

        adjacency, reverse_adjacency = normalizer.build_adjacency()

        self.assertEqual(adjacency["n1"], ["n2"])
        self.assertEqual(adjacency["n2"], [])
        self.assertEqual(adjacency["n3"], [])
        self.assertEqual(reverse_adjacency["n2"], ["n1"])
        self.assertEqual(reverse_adjacency["n1"], [])
        self.assertEqual(reverse_adjacency["n3"], [])

    def test_detect_cycles_returns_empty_for_acyclic_graph(self):
        effective_ir = _effective_assembly()
        normalizer = GraphNormalizer(effective_ir)
        adjacency, _ = normalizer.build_adjacency()

        cycles = normalizer.detect_cycles(adjacency)

        self.assertEqual(cycles, [])

    def test_detect_cycles_finds_single_cycle_path(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [
            EdgeIR(source="n1", target="n2"),
            EdgeIR(source="n2", target="n3"),
            EdgeIR(source="n3", target="n1"),
        ]
        normalizer = GraphNormalizer(effective_ir)
        adjacency, _ = normalizer.build_adjacency()

        cycles = normalizer.detect_cycles(adjacency)

        self.assertEqual(cycles, [["n1", "n2", "n3", "n1"]])

    def test_detect_cycles_finds_multiple_cycles(self):
        effective_ir = _effective_assembly()
        effective_ir.nodes["n4"] = _node("n4")
        effective_ir.nodes["n5"] = _node("n5")
        effective_ir.graph.edges = [
            EdgeIR(source="n1", target="n2"),
            EdgeIR(source="n2", target="n1"),
            EdgeIR(source="n3", target="n4"),
            EdgeIR(source="n4", target="n5"),
            EdgeIR(source="n5", target="n3"),
        ]
        normalizer = GraphNormalizer(effective_ir)
        adjacency, _ = normalizer.build_adjacency()

        cycles = normalizer.detect_cycles(adjacency)

        self.assertEqual(
            cycles,
            [["n1", "n2", "n1"], ["n3", "n4", "n5", "n3"]],
        )

    def test_normalize_raises_graph_cycle_error_with_cycle_paths(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [
            EdgeIR(source="n1", target="n2"),
            EdgeIR(source="n2", target="n1"),
        ]

        with self.assertRaises(GraphCycleError) as ctx:
            GraphNormalizer(effective_ir).normalize()

        self.assertEqual(ctx.exception.cycles, [["n1", "n2", "n1"]])

    def test_compute_execution_order_kahn_lexicographic_tie_break(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [
            EdgeIR(source="n2", target="n3"),
            EdgeIR(source="n1", target="n3"),
        ]
        normalizer = GraphNormalizer(effective_ir)
        adjacency, _ = normalizer.build_adjacency()

        order = normalizer.compute_execution_order(adjacency)

        self.assertEqual(order, ["n1", "n2", "n3"])

    def test_compute_execution_order_includes_all_nodes_exactly_once(self):
        effective_ir = _effective_assembly()
        effective_ir.nodes["n4"] = _node("n4")
        effective_ir.graph.edges = [EdgeIR(source="n1", target="n2")]
        normalizer = GraphNormalizer(effective_ir)
        adjacency, _ = normalizer.build_adjacency()

        order = normalizer.compute_execution_order(adjacency)

        self.assertEqual(len(order), 4)
        self.assertEqual(set(order), {"n1", "n2", "n3", "n4"})

    def test_compute_execution_order_is_stable_for_identical_input(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [
            EdgeIR(source="n1", target="n3"),
            EdgeIR(source="n2", target="n3"),
        ]
        normalizer = GraphNormalizer(effective_ir)
        adjacency, _ = normalizer.build_adjacency()

        first = normalizer.compute_execution_order(adjacency)
        second = normalizer.compute_execution_order(adjacency)

        self.assertEqual(first, second)
        self.assertEqual(first, ["n1", "n2", "n3"])

    def test_compute_execution_order_raises_graph_cycle_error(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [
            EdgeIR(source="n1", target="n2"),
            EdgeIR(source="n2", target="n1"),
        ]
        normalizer = GraphNormalizer(effective_ir)
        adjacency, _ = normalizer.build_adjacency()

        with self.assertRaises(GraphCycleError) as ctx:
            normalizer.compute_execution_order(adjacency)

        self.assertEqual(ctx.exception.cycles, [["n1", "n2", "n1"]])

    def test_normalize_uses_execution_order_for_nodes(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [
            EdgeIR(source="n2", target="n3"),
            EdgeIR(source="n1", target="n3"),
        ]

        normalized = GraphNormalizer(effective_ir).normalize()

        self.assertEqual(normalized.nodes, ["n1", "n2", "n3"])

    def test_normalize_event_routes_canonicalizes_deduplicates_and_sorts(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.event_routes = [
            EventRouteIR(event="Start", target="n2", source="n1"),
            EventRouteIR(event="start", target="n2", source="n1"),
            EventRouteIR(event="Alpha.Ready", target="n1", source="any"),
            EventRouteIR(event="alpha.ready", target="n3", source="any"),
        ]

        routes = GraphNormalizer(effective_ir).normalize_event_routes()

        self.assertEqual(
            [(route.source, route.event, route.target) for route in routes],
            [
                ("any", "alpha.ready", "n1"),
                ("any", "alpha.ready", "n3"),
                ("n1", "start", "n2"),
            ],
        )

    def test_normalize_event_routes_raises_on_unknown_source(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.event_routes = [EventRouteIR(event="start", target="n1", source="missing")]

        with self.assertRaises(UnknownGraphNodeError):
            GraphNormalizer(effective_ir).normalize_event_routes()

    def test_normalize_event_routes_raises_on_invalid_name(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.event_routes = [EventRouteIR(event=" ", target="n1")]

        with self.assertRaises(InvalidEventRouteNameError):
            GraphNormalizer(effective_ir).normalize_event_routes()

    def test_normalize_event_routes_raises_on_invalid_name_segment(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.event_routes = [EventRouteIR(event="9bad.segment", target="n1")]

        with self.assertRaises(InvalidEventRouteNameError):
            GraphNormalizer(effective_ir).normalize_event_routes()

    def test_normalize_event_routes_raises_on_unknown_target(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.event_routes = [EventRouteIR(event="start", target="missing")]

        with self.assertRaises(UnknownEventRouteTargetError):
            GraphNormalizer(effective_ir).normalize_event_routes()

    def test_normalize_uses_normalized_event_routes(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.event_routes = [
            EventRouteIR(event="Start", target="n2", source="n1"),
            EventRouteIR(event="start", target="n2", source="n1"),
            EventRouteIR(event="alpha.ready", target="n1", source="any"),
        ]

        normalized = GraphNormalizer(effective_ir).normalize()

        self.assertEqual(
            [(route.source, route.event, route.target) for route in normalized.event_routes],
            [("any", "alpha.ready", "n1"), ("n1", "start", "n2")],
        )

    def test_normalize_error_routes_deduplicates_and_sorts(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.error_routes = [
            ErrorRouteIR(source="n2", target="n1"),
            ErrorRouteIR(source="any", target="n3"),
            ErrorRouteIR(source="n2", target="n1"),
            ErrorRouteIR(source="any", target="n2"),
        ]

        routes = GraphNormalizer(effective_ir).normalize_error_routes()

        self.assertEqual(
            [(route.source, route.target) for route in routes],
            [("any", "n2"), ("any", "n3"), ("n2", "n1")],
        )

    def test_normalize_error_routes_raises_on_unknown_source(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.error_routes = [ErrorRouteIR(source="missing", target="n1")]

        with self.assertRaises(UnknownGraphNodeError):
            GraphNormalizer(effective_ir).normalize_error_routes()

    def test_normalize_error_routes_raises_on_unknown_target(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.error_routes = [ErrorRouteIR(source="any", target="missing")]

        with self.assertRaises(UnknownErrorRouteTargetError):
            GraphNormalizer(effective_ir).normalize_error_routes()

    def test_normalize_uses_normalized_error_routes(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.error_routes = [
            ErrorRouteIR(source="n2", target="n1"),
            ErrorRouteIR(source="any", target="n2"),
            ErrorRouteIR(source="n2", target="n1"),
        ]

        normalized = GraphNormalizer(effective_ir).normalize()

        self.assertEqual(
            [(route.source, route.target) for route in normalized.error_routes],
            [("any", "n2"), ("n2", "n1")],
        )

    def test_normalize_raises_degenerate_graph_error_for_empty_graph(self):
        effective_ir = _effective_assembly()
        effective_ir.nodes = {}
        effective_ir.graph.nodes = {}
        effective_ir.graph.edges = []
        effective_ir.graph.event_routes = []
        effective_ir.graph.error_routes = []

        with self.assertRaises(DegenerateGraphError):
            GraphNormalizer(effective_ir).normalize()

    def test_normalize_raises_isolated_graph_node_error(self):
        effective_ir = _effective_assembly()
        effective_ir.nodes["n4"] = _node("n4")

        with self.assertRaises(IsolatedGraphNodeError) as ctx:
            GraphNormalizer(effective_ir).normalize()

        self.assertEqual(ctx.exception.nodes, ["n4"])

    def test_validate_graph_connectivity_raises_unreachable_graph_node_error(self):
        effective_ir = _effective_assembly()
        normalizer = GraphNormalizer(effective_ir)
        adjacency = {"n1": ["n2"], "n2": [], "n3": []}
        reverse_adjacency = {"n1": [], "n2": ["n1"], "n3": ["n2"]}

        with self.assertRaises(UnreachableGraphNodeError) as ctx:
            normalizer.validate_graph_connectivity(
                adjacency,
                reverse_adjacency,
                event_routes=[],
            )

        self.assertEqual(ctx.exception.nodes, ["n3"])

    def test_validate_graph_connectivity_passes_for_connected_graph(self):
        effective_ir = _effective_assembly()
        normalizer = GraphNormalizer(effective_ir)
        adjacency, reverse_adjacency = normalizer.build_adjacency()
        event_routes = normalizer.normalize_event_routes()

        normalizer.validate_graph_connectivity(adjacency, reverse_adjacency, event_routes)

    def test_normalize_constructs_final_normalized_graph_output(self):
        effective_ir = _effective_assembly()
        effective_ir.graph.edges = [
            EdgeIR(source="n2", target="n3"),
            EdgeIR(source="n1", target="n3"),
        ]
        effective_ir.graph.event_routes = [
            EventRouteIR(event="Start", target="n2"),
            EventRouteIR(event="start", target="n2"),
            EventRouteIR(event="alpha.ready", target="n1"),
        ]
        effective_ir.graph.error_routes = [
            ErrorRouteIR(source="n2", target="n1"),
            ErrorRouteIR(source="any", target="n2"),
            ErrorRouteIR(source="n2", target="n1"),
        ]

        normalized = GraphNormalizer(effective_ir).normalize()

        self.assertEqual(normalized.nodes, ["n1", "n2", "n3"])
        self.assertEqual(
            [(route.event, route.target) for route in normalized.event_routes],
            [("alpha.ready", "n1"), ("start", "n2")],
        )
        self.assertEqual(
            [(route.source, route.target) for route in normalized.error_routes],
            [("any", "n2"), ("n2", "n1")],
        )
        self.assertEqual(normalized.adjacency["n1"], ["n3"])
        self.assertEqual(normalized.adjacency["n2"], ["n3"])
        self.assertEqual(normalized.adjacency["n3"], [])
        self.assertEqual(normalized.reverse_adjacency["n3"], ["n2", "n1"])


if __name__ == "__main__":
    unittest.main()
