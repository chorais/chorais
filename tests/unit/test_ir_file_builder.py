import unittest

from chord.ir.builder import IRBuilder
from chord.ir.types import ChordFileIR


class TestFileBuilder(unittest.TestCase):
    def setUp(self):
        self.builder = IRBuilder()

    def test_build_file_ir_collects_top_level_declarations(self):
        ast_file = {
            'type': 'chord_file',
            'declarations': [
                {
                    'type': 'persona_cognition',
                    'name': {'name': 'Analyst', 'version': '1.0'},
                    'body': [{'description': 'A'}],
                },
                {
                    'type': 'cluster_config',
                    'name': {'name': 'Debate', 'version': '2.0'},
                    'body': [{'max_nodes': 3}],
                },
                {
                    'type': 'assembly',
                    'name': {'name': 'Main', 'version': '1.0'},
                    'body': [],
                },
            ],
        }

        result = self.builder.build_file_ir(ast_file)
        self.assertIsInstance(result, ChordFileIR)
        self.assertIn('Analyst@1.0', result.personas)
        self.assertIn('Debate@2.0', result.clusters)
        self.assertIn('Main@1.0', result.assemblies)

    def test_build_file_ir_collates_persona_cognition_and_config(self):
        ast_file = {
            'type': 'chord_file',
            'declarations': [
                {
                    'type': 'persona_cognition',
                    'name': {'name': 'Analyst', 'version': '1.0'},
                    'body': [{'description': 'cog'}],
                },
                {
                    'type': 'persona_config',
                    'name': {'name': 'Analyst', 'version': '1.0'},
                    'body': [{'temperature': 0.2}],
                },
            ],
        }

        result = self.builder.build_file_ir(ast_file)
        persona = result.personas['Analyst@1.0']
        self.assertIn('description', persona.cognition)
        self.assertIn('temperature', persona.config)

    def test_build_file_ir_collates_cluster_cognition_and_config(self):
        ast_file = {
            'type': 'chord_file',
            'declarations': [
                {
                    'type': 'cluster_cognition',
                    'name': {'name': 'Debate', 'version': '2.0'},
                    'body': [{'consensus_behaviour': 'majority'}],
                },
                {
                    'type': 'cluster_config',
                    'name': {'name': 'Debate', 'version': '2.0'},
                    'body': [{'max_nodes': 5}],
                },
            ],
        }

        result = self.builder.build_file_ir(ast_file)
        cluster = result.clusters['Debate@2.0']
        self.assertIn('consensus_behaviour', cluster.cognition)
        self.assertIn('max_nodes', cluster.config)

    def test_build_file_ir_unknown_top_level_decl_raises(self):
        ast_file = {
            'type': 'chord_file',
            'declarations': [
                {'type': 'unknown_decl', 'name': {'name': 'X', 'version': '1.0'}, 'body': []},
            ],
        }

        with self.assertRaises(ValueError):
            self.builder.build_file_ir(ast_file)

    def test_build_file_ir_collects_profile_and_posture_declarations(self):
        ast_file = {
            'type': 'chord_file',
            'declarations': [
                {
                    'type': 'profile_decl',
                    'name': {'name': 'baseline', 'version': '1.0'},
                    'body': [
                        {'profile': 'chorais@1.0.0'},
                        {'identity': {'principal': 'team.alpha'}},
                        {'governance': {'mode': 'strict'}},
                        {'compatibility': {'postures': ['chorais@1.0.0']}},
                    ],
                },
                {
                    'type': 'posture_decl',
                    'name': {'name': 'raise-aligned', 'version': '1.0'},
                    'body': [
                        {'requires': {'governance': {'risk_class': 'high'}}},
                        {'forbids': {'governance': {'allow_unsafe': True}}},
                        {'defaults': {'governance.profile': 'strict'}},
                        {'compatibility': {'postures': ['chorais@1.0.0']}},
                    ],
                },
            ],
        }

        result = self.builder.build_file_ir(ast_file)

        self.assertIn('baseline@1.0', result.profiles)
        self.assertIn('raise-aligned@1.0', result.postures)
        self.assertEqual(result.profiles['baseline@1.0'].posture, 'chorais@1.0.0')
        self.assertIn('governance', result.postures['raise-aligned@1.0'].requires)
        self.assertIn('governance', result.postures['raise-aligned@1.0'].forbids)

    def test_build_file_ir_extracts_profile_refs_and_governance_surfaces(self):
        ast_file = {
            'type': 'chord_file',
            'declarations': [
                {
                    'type': 'persona_config',
                    'name': {'name': 'Analyst', 'version': '1.0'},
                    'body': [
                        {'use_profile': 'baseline@1.0'},
                        {'identity': {'principal': 'team.alpha'}},
                        {'governance': {'policy': 'strict'}},
                        {'compatibility': {'postures': ['chorais@1.0.0']}},
                    ],
                },
                {
                    'type': 'chorus',
                    'name': {'name': 'Main', 'version': '1.0'},
                    'body': [
                        {'use_profile': 'baseline@1.0'},
                        {'governance': {'posture': 'chorais@1.0.0'}},
                        {'compatibility': {'postures': ['chorais@1.0.0']}},
                    ],
                },
                {
                    'type': 'scena',
                    'name': {'name': 'Host', 'version': '1.0'},
                    'body': [
                        {'use_profile': 'baseline@1.0'},
                        {'governance': {'posture': 'chorais@1.0.0'}},
                        {'compatibility': {'postures': ['chorais@1.0.0']}},
                    ],
                },
            ],
        }

        result = self.builder.build_file_ir(ast_file)

        self.assertEqual(result.personas['Analyst@1.0'].profile_refs, ['baseline@1.0'])
        self.assertIn('principal', result.personas['Analyst@1.0'].identity)
        self.assertEqual(result.choruses['Main@1.0'].profile_refs, ['baseline@1.0'])
        self.assertIn('posture', result.choruses['Main@1.0'].governance)
        self.assertEqual(result.scenas['Host@1.0'].profile_refs, ['baseline@1.0'])
        self.assertIn('postures', result.scenas['Host@1.0'].compatibility)


if __name__ == '__main__':
    unittest.main()
