import unittest

from chord.parser.ast import (
    AllowAST,
    ArtifactPatternAST,
    DenyAST,
    IngressAST,
    IngressEntryAST,
    RegistryOverlayAST,
    ResourceCategoryAST,
    ResourcesAST,
    RunChorusAST,
    ScalarAST,
    parse_chord_text,
)


class TestChordAstParser(unittest.TestCase):
    def test_typed_scena_ast_nodes_serialize_to_existing_shape(self):
        resources = ResourcesAST(
            categories={
                'compute': ResourceCategoryAST(
                    name='compute',
                    entries={
                        'cores': ScalarAST(4),
                        'threads': ScalarAST(8),
                    },
                )
            }
        )
        ingress = IngressAST(
            entries={
                'api': IngressEntryAST(
                    name='api',
                    fields={'port': ScalarAST(8080)},
                )
            }
        )
        allow = AllowAST(
            patterns={
                'personas': ArtifactPatternAST(kind='personas', pattern='Researcher@1.0')
            }
        )
        deny = DenyAST(
            patterns={
                'personas': [ArtifactPatternAST(kind='personas', pattern='Researcher@1.0')]
            }
        )
        registry = RegistryOverlayAST(entries={'overlay': ScalarAST('team-alpha')})
        run = RunChorusAST(name='MainSuite', version='1.0')

        self.assertEqual(resources.to_dict(), {'compute': {'cores': 4, 'threads': 8}})
        self.assertEqual(ingress.to_dict(), {'api': {'port': 8080}})
        self.assertEqual(allow.to_dict(), {'personas': 'Researcher@1.0'})
        self.assertEqual(deny.to_dict(), {'personas': ['Researcher@1.0']})
        self.assertEqual(registry.to_dict(), {'overlay': 'team-alpha'})
        self.assertEqual(run.to_dict(), {'chorus': 'MainSuite@1.0'})

    def test_minimal_scena_declaration_parses(self):
        text = """
scena > HostContainer@1.0 {
    resources {
        compute {
            cores: 2
            threads: 4
        }
        memory {
            limit: "8GB"
        }
        custom.distributed_engine {
            shard_count: 4
        }
    }
    providers {
        llm: { vendor "openai" }
    }
    memory {
        backend: { kind "redis" }
    }
    safety {
        policy: { mode "strict" }
    }
    ingress {
        api {
            port: 8080
        }
    }
    allow {
        personas: ["Researcher@1.0"]
    }
    deny {
        personas: ["Unsafe@1.0"]
    }
    registry {
        overlay: "team-alpha"
    }
    run {
        chorus: MainSuite@1.0
    }
    uses {
        persona Researcher@1.0 as researcher
    }
    metadata: { owner "platform" }
}
"""

        ast = parse_chord_text(text)
        decls = ast.get('declarations')
        self.assertEqual(len(decls), 1)

        scena = decls[0]
        self.assertEqual(scena.get('type'), 'scena')
        self.assertEqual(scena.get('name'), {'name': 'HostContainer', 'version': '1.0'})

        body = scena.get('body')
        self.assertEqual(
            body[0],
            {
                'resources': {
                    'compute': {'cores': 2, 'threads': 4},
                    'memory': {'limit': '8GB'},
                    'custom.distributed_engine': {'shard_count': 4},
                }
            },
        )
        self.assertEqual(body[1], {'providers': {'llm': {'vendor': 'openai'}}})
        self.assertEqual(body[2], {'memory': {'backend': {'kind': 'redis'}}})
        self.assertEqual(body[3], {'safety': {'policy': {'mode': 'strict'}}})
        self.assertEqual(body[4], {'ingress': {'api': {'port': 8080}}})
        self.assertEqual(body[5], {'allow': {'personas': ['Researcher@1.0']}})
        self.assertEqual(body[6], {'deny': {'personas': ['Unsafe@1.0']}})
        self.assertEqual(body[7], {'registry': {'overlay': 'team-alpha'}})
        self.assertEqual(body[8], {'run': {'chorus': 'MainSuite@1.0'}})
        self.assertEqual(
            body[9],
            {
                'uses': [
                    {
                        'type': 'persona',
                        'name': {'name': 'Researcher', 'version': '1.0'},
                        'as': 'researcher',
                    }
                ]
            },
        )
        self.assertEqual(body[10], {'metadata': {'owner': 'platform'}})

    def test_minimal_chorus_declaration_parses(self):
        text = """
chorus > MinimalSystem@1.0 {
    assemblies: {
        main CoreAssembly@1.0
    }
}
"""

        ast = parse_chord_text(text)
        decls = ast.get('declarations')
        self.assertEqual(len(decls), 1)

        chorus = decls[0]
        self.assertEqual(chorus.get('type'), 'chorus')
        self.assertEqual(chorus.get('name'), {'name': 'MinimalSystem', 'version': '1.0'})
        self.assertEqual(
            chorus.get('body'),
            [
                {
                    'assemblies': [
                        {'as': 'main', 'name': {'name': 'CoreAssembly', 'version': '1.0'}},
                    ]
                }
            ],
        )

    def test_full_chorus_declaration_parses(self):
        text = """
chorus > SystemAtlas@1.0 {
    assemblies: { main CoreAssembly@1.0 fallback RecoveryAssembly@1.0 }
    routing: { default main fallback fallback }
    providers: { primary "openai" }
    memory: { backend "local" }
    safety: { mode "strict" }
    execution: { timeout 30 }
    uses {
        persona Researcher@1.0 as analyst
        cluster Mediator@1.0 as router
    }
    metadata: { owner "platform" }
}
"""

        ast = parse_chord_text(text)
        decls = ast.get('declarations')
        self.assertEqual(len(decls), 1)

        chorus = decls[0]
        self.assertEqual(chorus.get('type'), 'chorus')
        self.assertEqual(chorus.get('name'), {'name': 'SystemAtlas', 'version': '1.0'})

        body = chorus.get('body')
        self.assertEqual(
            body[0],
            {
                'assemblies': [
                    {'as': 'main', 'name': {'name': 'CoreAssembly', 'version': '1.0'}},
                    {'as': 'fallback', 'name': {'name': 'RecoveryAssembly', 'version': '1.0'}},
                ]
            },
        )
        self.assertEqual(body[1], {'routing': {'default': 'main', 'fallback': 'fallback'}})
        self.assertEqual(body[2], {'providers': {'primary': 'openai'}})
        self.assertEqual(body[3], {'memory': {'backend': 'local'}})
        self.assertEqual(body[4], {'safety': {'mode': 'strict'}})
        self.assertEqual(body[5], {'execution': {'timeout': 30}})
        self.assertEqual(
            body[6],
            {
                'uses': [
                    {'type': 'persona', 'name': {'name': 'Researcher', 'version': '1.0'}, 'as': 'analyst'},
                    {'type': 'cluster', 'name': {'name': 'Mediator', 'version': '1.0'}, 'as': 'router'},
                ]
            },
        )
        self.assertEqual(body[7], {'metadata': {'owner': 'platform'}})

    def test_expansion_declaration_parses_with_uses(self):
        text = """
expansion > general TextTools@1.0 {
    description: "helpers"
    uses {
        general BaseTools@1.0 as base
    }
}
"""

        ast = parse_chord_text(text)
        decls = ast.get('declarations')
        self.assertEqual(len(decls), 1)

        expansion = decls[0]
        self.assertEqual(expansion.get('type'), 'expansion')
        self.assertEqual(expansion.get('category'), 'general')
        self.assertEqual(expansion.get('name'), {'name': 'TextTools', 'version': '1.0'})

        body = expansion.get('body')
        desc_items = [f for f in body if f.get('key') == 'description']
        self.assertEqual(len(desc_items), 1)
        self.assertEqual(desc_items[0]['value'], 'helpers')

        uses_items = [f for f in body if 'uses' in f]
        self.assertEqual(len(uses_items), 1)
        self.assertEqual(len(uses_items[0]['uses']), 1)
        self.assertEqual(
            uses_items[0]['uses'][0],
            {'category': 'general', 'name': 'BaseTools', 'version': '1.0', 'as': 'base'},
        )

    def test_profile_field_parses_across_top_level_declarations(self):
        text = """
persona > cognition Researcher@1.0 {
    profile: \"minor\"
    description: \"p\"
}

cluster > cognition Mediator@1.0 {
    profile: \"minor\"
    description: \"c\"
}

assembly Lite@1.0 {
    profile: \"minor\"
    description: \"a\"
}
"""

        ast = parse_chord_text(text)
        decls = ast.get('declarations')
        self.assertEqual(len(decls), 3)

        persona = next(d for d in decls if d.get('type') == 'persona_cognition')
        cluster = next(d for d in decls if d.get('type') == 'cluster_cognition')
        assembly = next(d for d in decls if d.get('type') == 'assembly')

        self.assertEqual([f.get('profile') for f in persona.get('body') if 'profile' in f], ['minor'])
        self.assertEqual([f.get('profile') for f in cluster.get('body') if 'profile' in f], ['minor'])
        self.assertEqual([f.get('profile') for f in assembly.get('body') if 'profile' in f], ['minor'])

    def test_heredoc_emits_structured_ast_node(self):
        text = """
assembly Demo@1.0 {
    description: <<EOF
Hello ${persona.name}
Value: {{cluster.mode}}
EOF
}
"""

        ast = parse_chord_text(text)
        decls = ast.get('declarations')
        self.assertEqual(len(decls), 1)
        body = decls[0].get('body')

        desc_items = [f for f in body if 'description' in f]
        self.assertEqual(len(desc_items), 1)

        heredoc = desc_items[0]['description']
        self.assertIsInstance(heredoc, dict)
        self.assertEqual(heredoc.get('type'), 'heredoc')
        self.assertIn('tag', heredoc)
        self.assertIn('raw', heredoc)
        self.assertIn('terminator', heredoc)
        self.assertIn('content', heredoc)
        self.assertIn('interpolations', heredoc)
        self.assertEqual(heredoc['terminator'], 'EOF')
        self.assertIsInstance(heredoc['interpolations'], list)
        self.assertEqual(len(heredoc['interpolations']), 2)
        self.assertEqual(heredoc['interpolations'][0]['path'], ['persona', 'name'])
        self.assertEqual(heredoc['interpolations'][1]['path'], ['cluster', 'mode'])

    def test_assembly_overrides_emit_structured_nodes(self):
        text = """
assembly Demo@1.0 {
    overrides: {
        Writer@1.2: { temperature 0.1 }
        persona editor { tone \"formal\" }
        cluster debate { mode \"strict\" }
    }
}
"""

        ast = parse_chord_text(text)
        self.assertIsInstance(ast, dict)

        decls = ast.get('declarations')
        self.assertEqual(len(decls), 1)
        assembly = decls[0]
        body = assembly.get('body')

        overrides_items = [f for f in body if 'overrides' in f]
        self.assertEqual(len(overrides_items), 1)

        overrides = overrides_items[0]['overrides']
        self.assertIsInstance(overrides, list)
        self.assertEqual(len(overrides), 3)

        nv_override = overrides[0]
        self.assertEqual(nv_override['target_kind'], None)
        self.assertEqual(nv_override['target_name'], 'Writer')
        self.assertEqual(nv_override['target_version'], '1.2')
        self.assertIn('temperature', nv_override['fields'])

        persona_override = overrides[1]
        self.assertEqual(persona_override['target_kind'], 'persona')
        self.assertEqual(persona_override['target_name'], 'editor')
        self.assertEqual(persona_override['target_version'], None)
        self.assertIn('tone', persona_override['fields'])

        cluster_override = overrides[2]
        self.assertEqual(cluster_override['target_kind'], 'cluster')
        self.assertEqual(cluster_override['target_name'], 'debate')
        self.assertEqual(cluster_override['target_version'], None)
        self.assertIn('mode', cluster_override['fields'])

    def test_assembly_graph_node_parses(self):
        with open('tests/testdata/assembly_demo.chord', 'r', encoding='utf-8') as f:
            text = f.read()

        ast = parse_chord_text(text)

        self.assertIsInstance(ast, dict)
        self.assertEqual(ast.get('type'), 'chord_file')

        decls = ast.get('declarations')
        self.assertIsInstance(decls, list)
        self.assertEqual(len(decls), 1)

        assembly = decls[0]
        self.assertEqual(assembly.get('type'), 'assembly')
        self.assertEqual(assembly.get('name'), {'name': 'Demo', 'version': '1.0'})

        body = assembly.get('body')
        self.assertIsInstance(body, list)

        graph_entries = [f for f in body if 'graph' in f]
        self.assertEqual(len(graph_entries), 1)

        graph = graph_entries[0]['graph']
        self.assertIsInstance(graph, list)
        self.assertEqual(len(graph), 1)

        node = graph[0]
        self.assertEqual(node['type'], 'node')
        self.assertEqual(node['id'], 'a')
        self.assertEqual(node['uses'], {'name': 'Researcher', 'version': '1.0'})
        self.assertEqual(node['body'], [{'args': {'prompt': 'Hello'}}])

    def test_assembly_full_test_file_parses(self):
        with open('tests/testdata/assembly_full_test.chord', 'r', encoding='utf-8') as f:
            text = f.read()

        ast = parse_chord_text(text)

        self.assertIsInstance(ast, dict)
        self.assertEqual(ast.get('type'), 'chord_file')

        decls = ast.get('declarations')
        self.assertIsInstance(decls, list)
        self.assertEqual(len(decls), 1)

        assembly = decls[0]
        self.assertEqual(assembly.get('type'), 'assembly')
        self.assertEqual(assembly.get('name'), {'name': 'FullSpectrumTest', 'version': '1.0'})

        body = assembly.get('body')
        self.assertIsInstance(body, list)

        metadata_items = [f for f in body if 'metadata' in f]
        self.assertEqual(len(metadata_items), 1)

        graph_items = [f for f in body if 'graph' in f]
        self.assertEqual(len(graph_items), 1)

    def test_analyst_persona_parses(self):
        with open('tests/testdata/analyst.chord', 'r', encoding='utf-8') as f:
            text = f.read()

        ast = parse_chord_text(text)

        self.assertIsInstance(ast, dict)
        self.assertEqual(ast.get('type'), 'chord_file')

        decls = ast.get('declarations')
        self.assertIsInstance(decls, list)
        self.assertEqual(len(decls), 2)

        persona = next(d for d in decls if d.get('type') == 'persona_cognition')
        self.assertEqual(persona.get('type'), 'persona_cognition')
        self.assertEqual(persona.get('name'), {'name': 'Analyst', 'version': '1.0'})

        body = persona.get('body')
        self.assertIsInstance(body, list)

        # Check for key persona cognition fields
        description_items = [f for f in body if 'description' in f]
        self.assertEqual(len(description_items), 1)

        reasoning_modality_items = [f for f in body if 'reasoning_modality' in f]
        self.assertEqual(len(reasoning_modality_items), 1)

        cognitive_priorities_items = [f for f in body if 'cognitive_priorities' in f]
        self.assertEqual(len(cognitive_priorities_items), 1)

    def test_divergent_explorer_persona_parses(self):
        with open('tests/testdata/divergent-explorer.chord', 'r', encoding='utf-8') as f:
            text = f.read()

        ast = parse_chord_text(text)

        self.assertIsInstance(ast, dict)
        self.assertEqual(ast.get('type'), 'chord_file')

        decls = ast.get('declarations')
        self.assertIsInstance(decls, list)
        self.assertEqual(len(decls), 2)

        persona = next(d for d in decls if d.get('type') == 'persona_cognition')
        self.assertEqual(persona.get('type'), 'persona_cognition')
        self.assertEqual(persona.get('name'), {'name': 'DivergentExplorer', 'version': '1.0'})

        body = persona.get('body')
        self.assertIsInstance(body, list)

        # Check for key persona cognition fields
        description_items = [f for f in body if 'description' in f]
        self.assertEqual(len(description_items), 1)

        reasoning_modality_items = [f for f in body if 'reasoning_modality' in f]
        self.assertEqual(len(reasoning_modality_items), 1)

        cognitive_priorities_items = [f for f in body if 'cognitive_priorities' in f]
        self.assertEqual(len(cognitive_priorities_items), 1)


if __name__ == '__main__':
    unittest.main()
