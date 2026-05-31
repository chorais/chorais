"""Ticket 8.8 - Standard Library loader integration tests.

End-to-end assertions over the real standard library tree:
- load all personas/clusters
- validate registry population
- build effective IR for every loaded item
- verify effective IR reproducibility
"""

from __future__ import annotations

import unittest
from pathlib import Path

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ChordFileIR, ClusterIR, PersonaIR
from chord.parser.ast import parse_chord_file
from chord.ir.builder import IRBuilder
from chord.stdlib.loader import StandardLibrary, StdlibRegistry, discover_standard_library


class TestStdlibLoaderIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.repo_root = Path(__file__).resolve().parents[2]
        cls.stdlib_root = cls.repo_root / "standard_library"

    def _effective_for_persona(self, persona: PersonaIR, registry: StdlibRegistry):
        file_ir = ChordFileIR(
            personas={f"{persona.name}@{persona.version}": persona},
            clusters={},
            assemblies={},
            profiles=dict(registry.profiles),
            postures=dict(registry.postures),
        )
        return EffectiveIRBuilder(file_ir).build_effective_persona(persona)

    def _effective_for_cluster(self, cluster: ClusterIR, registry: StdlibRegistry):
        file_ir = ChordFileIR(
            personas={},
            clusters={f"{cluster.name}@{cluster.version}": cluster},
            assemblies={},
            profiles=dict(registry.profiles),
            postures=dict(registry.postures),
        )
        return EffectiveIRBuilder(file_ir).build_effective_cluster(cluster)

    def test_full_standard_library_loads_without_error(self):
        registry = StdlibRegistry()
        StandardLibrary.load_all(registry, base_path=self.stdlib_root)

        discovered = discover_standard_library(self.stdlib_root)
        discovered_personas = [d for d in discovered if d[0] == "persona"]
        discovered_clusters = [d for d in discovered if d[0] == "cluster"]

        self.assertGreater(len(discovered_personas), 0)
        self.assertGreater(len(discovered_clusters), 0)
        self.assertEqual(len(registry.personas), len(discovered_personas))
        self.assertEqual(len(registry.clusters), len(discovered_clusters))

    def test_build_effective_ir_for_each_loaded_item(self):
        registry = StdlibRegistry()
        StandardLibrary.load_all(registry, base_path=self.stdlib_root)

        for key, persona in registry.personas.items():
            with self.subTest(persona=key):
                effective = self._effective_for_persona(persona, registry)
                self.assertEqual(effective.name, persona.name)
                self.assertEqual(effective.version, persona.version)
                self.assertIsInstance(effective.fields, dict)
                self.assertGreaterEqual(len(effective.governance_envelope.profiles), 1)

        for key, cluster in registry.clusters.items():
            with self.subTest(cluster=key):
                effective = self._effective_for_cluster(cluster, registry)
                self.assertEqual(effective.name, cluster.name)
                self.assertEqual(effective.version, cluster.version)
                self.assertIsInstance(effective.fields, dict)
                self.assertGreaterEqual(len(effective.governance_envelope.profiles), 1)

    def test_effective_irs_are_stable_and_reproducible(self):
        registry = StdlibRegistry()
        StandardLibrary.load_all(registry, base_path=self.stdlib_root)

        for key, persona in registry.personas.items():
            with self.subTest(persona=key):
                first = self._effective_for_persona(persona, registry)
                second = self._effective_for_persona(persona, registry)
                self.assertEqual(first.fields, second.fields)
                self.assertEqual(first.name, second.name)
                self.assertEqual(first.version, second.version)

    def test_cluster_cognition_fields_survive_parse_to_ir(self):
        arbiter_path = (
            self.stdlib_root
            / "clusters"
            / "arbiter"
            / "1.0.0"
            / "arbiter.chord"
        )
        ast = parse_chord_file(str(arbiter_path))
        file_ir = IRBuilder().build_file_ir(ast)
        cluster = file_ir.clusters.get("Arbiter@1.0")

        self.assertIsNotNone(cluster)
        assert cluster is not None

        expected_keys = {
            "reasoning_modality",
            "cognitive_priorities",
            "weighting_preferences",
            "temperament",
            "signature_hierarchy",
            "composability",
            "inheritance_rules",
            "governance_boundaries",
            "interaction_rights",
        }
        self.assertTrue(
            expected_keys.issubset(set(cluster.cognition.keys())),
            f"Missing cognition keys in ClusterIR: {sorted(expected_keys - set(cluster.cognition.keys()))}",
        )

    def test_cluster_cognition_fields_survive_to_effective_ir(self):
        registry = StdlibRegistry()
        StandardLibrary.load_all(registry, base_path=self.stdlib_root)
        cluster = registry.get_cluster("Arbiter@1.0")

        self.assertIsNotNone(cluster)
        assert cluster is not None

        effective = self._effective_for_cluster(cluster, registry)
        expected_keys = {
            "reasoning_modality",
            "cognitive_priorities",
            "weighting_preferences",
            "temperament",
            "signature_hierarchy",
            "composability",
            "inheritance_rules",
            "governance_boundaries",
            "interaction_rights",
        }
        self.assertTrue(
            expected_keys.issubset(set(effective.fields.keys())),
            f"Missing cognition keys in EffectiveIR: {sorted(expected_keys - set(effective.fields.keys()))}",
        )

        for key, cluster in registry.clusters.items():
            with self.subTest(cluster=key):
                first = self._effective_for_cluster(cluster, registry)
                second = self._effective_for_cluster(cluster, registry)
                self.assertEqual(first.fields, second.fields)
                self.assertEqual(first.name, second.name)
                self.assertEqual(first.version, second.version)
