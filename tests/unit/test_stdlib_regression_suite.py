"""Task 8.2 regression suite for standard library artifacts.

Covers the full pipeline for every standard-library persona/cluster file:
parse -> IR build -> IR validate -> effective IR build -> registry load.
"""

from __future__ import annotations

import copy
import unittest
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_file
from chord.stdlib.loader import StandardLibrary, StdlibRegistry
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


def _set_diff_message(expected: set[str], actual: set[str]) -> str:
    missing = sorted(expected - actual)
    unexpected = sorted(actual - expected)
    return (
        f"missing={missing}; "
        f"unexpected={unexpected}; "
        f"expected_count={len(expected)}; actual_count={len(actual)}"
    )


class TestStdlibRegressionSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.repo_root = Path(__file__).resolve().parents[2]
        cls.stdlib_root = cls.repo_root / "standard_library"
        cls.chord_files = sorted(cls.stdlib_root.rglob("*.chord"))

    def test_full_pipeline_for_every_stdlib_artifact(self):
        self.assertGreater(
            len(self.chord_files),
            0,
            "No stdlib chord files found under standard_library/",
        )

        registry = StdlibRegistry()
        expected_persona_keys: set[str] = set()
        expected_cluster_keys: set[str] = set()

        for chord_path in self.chord_files:
            rel_path = chord_path.relative_to(self.repo_root)
            with self.subTest(file=str(rel_path)):
                try:
                    ast = parse_chord_file(str(chord_path))
                except Exception as exc:
                    self.fail(f"Parse failed for {rel_path}: {exc}")

                try:
                    file_ir = IRBuilder().build_file_ir(ast)
                except Exception as exc:
                    self.fail(f"IR build failed for {rel_path}: {exc}")

                try:
                    IRValidator().validate_file(file_ir)
                except Exception as exc:
                    self.fail(f"IR validate failed for {rel_path}: {exc}")

                try:
                    effective_ir = copy.deepcopy(file_ir)
                    if not effective_ir.profiles:
                        effective_ir.profiles = canonical_profiles()
                    if not effective_ir.postures:
                        effective_ir.postures = canonical_postures()
                    for persona_ir in effective_ir.personas.values():
                        persona_ir.profile = "base@1.0"
                        persona_ir.profile_refs = ["base@1.0"]
                    for cluster_ir in effective_ir.clusters.values():
                        cluster_ir.profile = "base@1.0"
                        cluster_ir.profile_refs = ["base@1.0"]

                    effective_builder = EffectiveIRBuilder(effective_ir)
                    for persona_ir in effective_ir.personas.values():
                        effective = effective_builder.build_effective_persona(persona_ir)
                        self.assertIsInstance(
                            effective.fields,
                            dict,
                            f"Effective persona fields must be dict for {rel_path}",
                        )
                    for cluster_ir in effective_ir.clusters.values():
                        effective = effective_builder.build_effective_cluster(cluster_ir)
                        self.assertIsInstance(
                            effective.fields,
                            dict,
                            f"Effective cluster fields must be dict for {rel_path}",
                        )
                except Exception as exc:
                    self.fail(f"Effective IR build failed for {rel_path}: {exc}")

                kind = chord_path.relative_to(self.stdlib_root).parts[0]
                collection_root = self.stdlib_root / kind
                namespace = StandardLibrary._namespace_from_path(chord_path, collection_root)

                declared_count = len(file_ir.personas) + len(file_ir.clusters)
                self.assertGreater(
                    declared_count,
                    0,
                    f"No persona/cluster declarations found in {rel_path}",
                )

                try:
                    for persona_ir in file_ir.personas.values():
                        key = StandardLibrary._qualified_key(
                            namespace,
                            persona_ir.name,
                            persona_ir.version,
                        )
                        registry.register_persona(key, persona_ir, chord_path)
                        expected_persona_keys.add(key)

                    for cluster_ir in file_ir.clusters.values():
                        key = StandardLibrary._qualified_key(
                            namespace,
                            cluster_ir.name,
                            cluster_ir.version,
                        )
                        registry.register_cluster(key, cluster_ir, chord_path)
                        expected_cluster_keys.add(key)
                except Exception as exc:
                    self.fail(f"Registry load failed for {rel_path}: {exc}")

        actual_persona_keys = set(registry.personas.keys())
        actual_cluster_keys = set(registry.clusters.keys())

        self.assertSetEqual(
            expected_persona_keys,
            actual_persona_keys,
            "Persona registry key mismatch: "
            + _set_diff_message(expected_persona_keys, actual_persona_keys),
        )
        self.assertSetEqual(
            expected_cluster_keys,
            actual_cluster_keys,
            "Cluster registry key mismatch: "
            + _set_diff_message(expected_cluster_keys, actual_cluster_keys),
        )

    def test_loader_load_all_matches_pipeline_results(self):
        manual_registry = StdlibRegistry()
        expected_persona_keys: set[str] = set()
        expected_cluster_keys: set[str] = set()

        for chord_path in self.chord_files:
            ast = parse_chord_file(str(chord_path))
            file_ir = IRBuilder().build_file_ir(ast)

            kind = chord_path.relative_to(self.stdlib_root).parts[0]
            collection_root = self.stdlib_root / kind
            namespace = StandardLibrary._namespace_from_path(chord_path, collection_root)

            for persona_ir in file_ir.personas.values():
                key = StandardLibrary._qualified_key(namespace, persona_ir.name, persona_ir.version)
                manual_registry.register_persona(key, persona_ir, chord_path)
                expected_persona_keys.add(key)

            for cluster_ir in file_ir.clusters.values():
                key = StandardLibrary._qualified_key(namespace, cluster_ir.name, cluster_ir.version)
                manual_registry.register_cluster(key, cluster_ir, chord_path)
                expected_cluster_keys.add(key)

        loader_registry = StdlibRegistry()
        StandardLibrary.load_all(loader_registry, base_path=self.stdlib_root)

        self.assertSetEqual(
            expected_persona_keys,
            set(loader_registry.personas.keys()),
            "load_all persona key mismatch: "
            + _set_diff_message(expected_persona_keys, set(loader_registry.personas.keys())),
        )
        self.assertSetEqual(
            expected_cluster_keys,
            set(loader_registry.clusters.keys()),
            "load_all cluster key mismatch: "
            + _set_diff_message(expected_cluster_keys, set(loader_registry.clusters.keys())),
        )
