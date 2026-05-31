import unittest

from chord.ir.normalizer import GraphNormalizer, NodeReadinessError
from tests.unit.normalized_graph_fixtures import (
    build_normalizer_happy_fixture,
    build_unready_node_fixture,
)


class TestGraphNormalizerE2E(unittest.TestCase):
    def test_e2e_happy_path_produces_normalized_graph(self):
        effective = build_normalizer_happy_fixture()

        normalized = GraphNormalizer(effective).normalize()

        self.assertEqual(normalized.nodes, ["n1", "n2", "n3"])
        self.assertEqual(normalized.adjacency["n1"], ["n3"])
        self.assertEqual(normalized.adjacency["n2"], ["n3"])
        self.assertEqual(normalized.adjacency["n3"], [])
        self.assertEqual(
            [(route.event, route.target) for route in normalized.event_routes],
            [("start", "n1")],
        )
        self.assertEqual(
            [(route.source, route.target) for route in normalized.error_routes],
            [("any", "n2")],
        )

    def test_e2e_unready_node_surfaces_node_readiness_error(self):
        effective = build_unready_node_fixture()

        with self.assertRaises(NodeReadinessError) as ctx:
            GraphNormalizer(effective).normalize()

        self.assertIn("n2", ctx.exception.failures)
        self.assertTrue(any("providers must be dict" in msg for msg in ctx.exception.failures["n2"]))


if __name__ == "__main__":
    unittest.main()
