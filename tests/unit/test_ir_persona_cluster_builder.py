import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import ClusterIR, NumberIR, PersonaIR, StringIR


class TestPersonaClusterBuilder(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_build_persona_cognition_ir(self):
        ast_persona = {
            "type": "persona_cognition",
            "name": {"name": "Analyst", "version": "1.0"},
            "body": [
                {"description": "Analytical persona"},
                {"weight": 0.8},
            ],
        }

        result = self.builder.build_persona_ir(ast_persona)

        self.assertIsInstance(result, PersonaIR)
        self.assertEqual(result.name, "Analyst")
        self.assertEqual(result.version, "1.0")
        self.assertIn("description", result.cognition)
        self.assertIn("weight", result.cognition)
        self.assertEqual(result.config, {})
        self.assertIsInstance(result.cognition["description"], StringIR)
        self.assertIsInstance(result.cognition["weight"], NumberIR)

    def test_build_persona_config_ir(self):
        ast_persona = {
            "type": "persona_config",
            "name": {"name": "Analyst", "version": "1.0"},
            "body": [
                {"temperature": 0.2},
                {"mode": "strict"},
            ],
        }

        result = self.builder.build_persona_ir(ast_persona)

        self.assertIsInstance(result, PersonaIR)
        self.assertEqual(result.cognition, {})
        self.assertIn("temperature", result.config)
        self.assertIn("mode", result.config)

    def test_build_cluster_cognition_ir(self):
        ast_cluster = {
            "type": "cluster_cognition",
            "name": {"name": "Debate", "version": "2.0"},
            "body": [
                {"consensus_behaviour": "majority"},
            ],
        }

        result = self.builder.build_cluster_ir(ast_cluster)

        self.assertIsInstance(result, ClusterIR)
        self.assertEqual(result.name, "Debate")
        self.assertEqual(result.version, "2.0")
        self.assertIn("consensus_behaviour", result.cognition)
        self.assertEqual(result.config, {})

    def test_build_cluster_config_ir(self):
        ast_cluster = {
            "type": "cluster_config",
            "name": {"name": "Debate", "version": "2.0"},
            "body": [
                {"max_nodes": 5},
            ],
        }

        result = self.builder.build_cluster_ir(ast_cluster)

        self.assertIsInstance(result, ClusterIR)
        self.assertEqual(result.cognition, {})
        self.assertIn("max_nodes", result.config)

    def test_build_persona_fields_helper(self):
        fields = self.builder.build_persona_fields([
            {"a": "x"},
            {"b": 1},
        ])
        self.assertIn("a", fields)
        self.assertIn("b", fields)

    def test_build_cluster_fields_helper(self):
        fields = self.builder.build_cluster_fields([
            {"x": "y"},
            {"z": 2},
        ])
        self.assertIn("x", fields)
        self.assertIn("z", fields)


if __name__ == "__main__":
    unittest.main()
