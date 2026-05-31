import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import AssemblyIR, HookIR, OverrideIR, SignalIR, UseIR


class TestAssemblyBuilder(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_build_assembly_ir_basic(self):
        ast = {
            "type": "assembly",
            "name": {"name": "Demo", "version": "1.0"},
            "body": [],
        }

        result = self.builder.build_assembly_ir(ast)
        self.assertIsInstance(result, AssemblyIR)
        self.assertEqual(result.name, "Demo")
        self.assertEqual(result.version, "1.0")
        self.assertEqual(result.nodes, {})
        self.assertEqual(result.uses, [])
        self.assertEqual(result.overrides, [])

    def test_build_assembly_uses_preserves_order(self):
        ast = {
            "type": "assembly",
            "name": {"name": "Flow", "version": "1.0"},
            "body": [
                {
                    "uses": [
                        {
                            "type": "persona",
                            "name": {"name": "Writer", "version": "1.1"},
                            "as": "writer",
                        },
                        {
                            "type": "cluster",
                            "name": {"name": "Debate", "version": "2.0"},
                            "as": "debate",
                        },
                    ]
                }
            ],
        }

        result = self.builder.build_assembly_ir(ast)
        self.assertEqual(len(result.uses), 2)
        self.assertIsInstance(result.uses[0], UseIR)
        self.assertEqual(result.uses[0].kind, "persona")
        self.assertEqual(result.uses[0].alias, "writer")
        self.assertEqual(result.uses[1].kind, "cluster")
        self.assertEqual(result.uses[1].alias, "debate")

    def test_build_assembly_merges_graph_and_nodes_block(self):
        ast = {
            "type": "assembly",
            "name": {"name": "Merge", "version": "1.0"},
            "body": [
                {
                    "graph": [
                        {"type": "node", "id": "g1", "uses": "AgentA", "body": []},
                        {"from": "g1", "to": "n1"},
                    ]
                },
                {
                    "nodes": [
                        {"type": "node", "id": "n1", "uses": "AgentB", "body": []},
                    ]
                },
            ],
        }

        result = self.builder.build_assembly_ir(ast)
        self.assertEqual(set(result.nodes.keys()), {"g1", "n1"})
        self.assertEqual(set(result.graph.nodes.keys()), {"g1", "n1"})

    def test_build_assembly_duplicate_node_id_detected(self):
        ast = {
            "type": "assembly",
            "name": {"name": "Dup", "version": "1.0"},
            "body": [
                {"graph": [{"type": "node", "id": "x", "uses": "AgentA", "body": []}]},
                {"nodes": [{"type": "node", "id": "x", "uses": "AgentB", "body": []}]},
            ],
        }

        with self.assertRaises(ValueError):
            self.builder.build_assembly_ir(ast)

    def test_build_assembly_metadata_memory_hooks_signals(self):
        ast = {
            "type": "assembly",
            "name": {"name": "Meta", "version": "1.0"},
            "body": [
                {"metadata": {"owner": "team-x"}},
                {"memory": {"cache": True}},
                {"hooks": {"on_start": {"command": "init"}}},
                {"signals": {"ready": "ready signal"}},
            ],
        }

        result = self.builder.build_assembly_ir(ast)
        self.assertIn("owner", result.metadata)
        self.assertIn("cache", result.memory)
        self.assertIsInstance(result.hooks.get("on_start"), HookIR)
        self.assertIsInstance(result.signals.get("ready"), SignalIR)

    def test_build_assembly_overrides_parsed_not_applied(self):
        ast = {
            "type": "assembly",
            "name": {"name": "OverrideDemo", "version": "1.0"},
            "body": [
                {
                    "overrides": [
                        {
                            "target_kind": "persona",
                            "target_name": "Writer",
                            "target_version": "1.1",
                            "fields": {"temperature": 0.1},
                        }
                    ]
                }
            ],
        }

        result = self.builder.build_assembly_ir(ast)
        self.assertEqual(len(result.overrides), 1)
        self.assertIsInstance(result.overrides[0], OverrideIR)
        self.assertEqual(result.overrides[0].target_kind, "persona")
        self.assertEqual(result.overrides[0].target_name, "Writer")
        self.assertIn("temperature", result.overrides[0].fields)


if __name__ == "__main__":
    unittest.main()
