"""
Ticket 8.1 — Standard Library Loader

Acceptance criteria:
- All standard library definitions load without error.
- Personas are keyed by namespace.Name@version.
- Clusters are keyed by Name@version (no namespace at top level).
- Duplicate name@version registrations raise DuplicateStdlibError.
"""

import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest.mock import patch

from chord.stdlib.loader import (
    DeclaredIdentityMismatchError,
    DuplicateStdlibError,
    NamespaceCollisionError,
    ResolutionLayer,
    StandardLibrary,
    StdlibLoadError,
    StdlibRegistry,
    discover_standard_library,
    resolve_standard_library_namespaces,
)
from chord.ir.types import StringIR


class TestStdlibLoaderLoadAll(unittest.TestCase):
    """Integration: loads the real standard_library/ and checks registry contents."""

    @classmethod
    def setUpClass(cls):
        cls.registry = StdlibRegistry()
        StandardLibrary.load_all(cls.registry)

    # --- personas: core namespace ---

    def test_core_analyst_registered(self):
        self.assertIn("core.Analyst@1.0", self.registry.personas)

    def test_core_researcher_registered(self):
        self.assertIn("core.Researcher@1.0", self.registry.personas)

    def test_core_creative_registered(self):
        self.assertIn("core.Creative@1.0", self.registry.personas)

    def test_core_ethicist_registered(self):
        self.assertIn("core.Ethicist@1.0", self.registry.personas)

    def test_core_safety_officer_registered(self):
        self.assertIn("core.SafetyOfficer@1.0", self.registry.personas)

    def test_core_strategist_registered(self):
        self.assertIn("core.Strategist@1.0", self.registry.personas)

    # --- personas: specialists namespace ---

    def test_specialists_critic_registered(self):
        self.assertIn("specialists.Critic@1.0", self.registry.personas)

    def test_specialists_engineer_registered(self):
        self.assertIn("specialists.Engineer@1.0", self.registry.personas)

    def test_specialists_historian_registered(self):
        self.assertIn("specialists.Historian@1.0", self.registry.personas)

    def test_specialists_librarian_registered(self):
        self.assertIn("specialists.Librarian@1.0", self.registry.personas)

    def test_specialists_linguist_registered(self):
        self.assertIn("specialists.Linguist@1.0", self.registry.personas)

    def test_specialists_optimiser_registered(self):
        self.assertIn("specialists.Optimiser@1.0", self.registry.personas)

    # --- personas: adversarial namespace ---

    def test_adversarial_critic_registered(self):
        self.assertIn("adversarial.AdversarialCritic@1.0", self.registry.personas)

    def test_adversarial_chaos_monkey_registered(self):
        self.assertIn("adversarial.ChaosMonkey@1.0", self.registry.personas)

    def test_adversarial_devils_advocate_registered(self):
        self.assertIn("adversarial.DevilsAdvocate@1.0", self.registry.personas)

    def test_adversarial_red_team_operator_registered(self):
        self.assertIn("adversarial.RedTeamOperator@1.0", self.registry.personas)

    # --- clusters: no namespace ---

    def test_cluster_arbiter_registered(self):
        self.assertIn("Arbiter@1.0", self.registry.clusters)

    def test_cluster_divergent_explorer_registered(self):
        self.assertIn("DivergentExplorer@1.0", self.registry.clusters)

    def test_cluster_mediator_registered(self):
        self.assertIn("Mediator@1.0", self.registry.clusters)

    def test_cluster_outcome_reviewer_registered(self):
        self.assertIn("OutcomeReviewer@1.0", self.registry.clusters)

    def test_cluster_synthesiser_registered(self):
        self.assertIn("Synthesiser@1.0", self.registry.clusters)

    # --- totals ---

    def test_total_persona_count(self):
        self.assertEqual(len(self.registry.personas), 16)

    def test_total_cluster_count(self):
        self.assertEqual(len(self.registry.clusters), 5)

    # --- IR integrity spot checks ---

    def test_analyst_ir_has_cognition(self):
        persona = self.registry.get_persona("core.Analyst@1.0")
        self.assertIsNotNone(persona)
        self.assertIn("description", persona.cognition)

    def test_arbiter_ir_has_cognition(self):
        cluster = self.registry.get_cluster("Arbiter@1.0")
        self.assertIsNotNone(cluster)
        self.assertIn("description", cluster.cognition)

    def test_arbiter_ir_retains_reasoning_modality(self):
        cluster = self.registry.get_cluster("Arbiter@1.0")
        self.assertIsNotNone(cluster)
        self.assertIn("reasoning_modality", cluster.cognition)


class TestStdlibRegistryLookup(unittest.TestCase):
    """Unit: StdlibRegistry get/register behaviour."""

    def setUp(self):
        self.registry = StdlibRegistry()

    def test_get_persona_returns_none_for_unknown_key(self):
        self.assertIsNone(self.registry.get_persona("Unknown@0.0"))

    def test_get_cluster_returns_none_for_unknown_key(self):
        self.assertIsNone(self.registry.get_cluster("Unknown@0.0"))


class TestStdlibLoaderNamespace(unittest.TestCase):
    """Unit: namespace derivation from path."""

    def _ns(self, rel: str, root: str) -> str:
        return StandardLibrary._namespace_from_path(
            Path(root) / rel,
            Path(root),
        )

    def test_no_namespace_when_directly_under_name_version(self):
        ns = self._ns("arbiter/1.0.0/arbiter.chord", "/stdlib/clusters")
        self.assertEqual(ns, "")

    def test_single_namespace_segment(self):
        ns = self._ns("specialists/critic/1.0.0/critic.chord", "/stdlib/personas")
        self.assertEqual(ns, "specialists")

    def test_multi_segment_namespace(self):
        ns = self._ns("org/dept/fred/1.0.0/fred.chord", "/stdlib/personas")
        self.assertEqual(ns, "org.dept")

    def test_qualified_key_with_namespace(self):
        key = StandardLibrary._qualified_key("specialists", "Critic", "1.0")
        self.assertEqual(key, "specialists.Critic@1.0")

    def test_qualified_key_without_namespace(self):
        key = StandardLibrary._qualified_key("", "Arbiter", "1.0")
        self.assertEqual(key, "Arbiter@1.0")


class TestStdlibDuplicateDetection(unittest.TestCase):
    """Unit: duplicate registrations raise DuplicateStdlibError."""

    # Two chord files in the SAME namespace+name+version directory both declaring
    # the same Name@version will produce the same qualified key → duplicate error.

    def _write_chord(self, directory: Path, filename: str, keyword: str, name: str, version: str) -> Path:
        directory.mkdir(parents=True, exist_ok=True)
        content = textwrap.dedent(f"""\
            {keyword} > cognition {name}@{version} {{
              description: "test"
            }}
        """)
        path = directory / filename
        path.write_text(content)
        return path

    def test_duplicate_persona_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Workspace-prefixed layout: the A2 fail-closed namespace rider
            # (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §4) resolves namespaces
            # from declared carriers only, so fixture paths declare their
            # namespace via the path-layout part instead of relying on the
            # removed workspace fallback.
            artifact_dir = root / "workspace" / "personas" / "analyst" / "1.0.0"
            # Two different files in the same dir, both declaring Analyst@1.0
            self._write_chord(artifact_dir, "analyst.chord", "persona", "Analyst", "1.0")
            self._write_chord(artifact_dir, "analyst_alt.chord", "persona", "Analyst", "1.0")

            registry = StdlibRegistry()
            personas_root = root / "workspace" / "personas"
            paths = sorted(personas_root.rglob("*.chord"))

            with self.assertRaises(DuplicateStdlibError) as ctx:
                for p in paths:
                    StandardLibrary._load_persona_file(p, personas_root, registry)

            self.assertIn("Analyst", ctx.exception.key)
            self.assertEqual(ctx.exception.kind, "persona")

    def test_duplicate_cluster_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Workspace-prefixed layout: see the A2 fail-closed namespace
            # rider note in test_duplicate_persona_raises.
            artifact_dir = root / "workspace" / "clusters" / "arbiter" / "1.0.0"
            self._write_chord(artifact_dir, "arbiter.chord", "cluster", "Arbiter", "1.0")
            self._write_chord(artifact_dir, "arbiter_alt.chord", "cluster", "Arbiter", "1.0")

            registry = StdlibRegistry()
            clusters_root = root / "workspace" / "clusters"
            paths = sorted(clusters_root.rglob("*.chord"))

            with self.assertRaises(DuplicateStdlibError) as ctx:
                for p in paths:
                    StandardLibrary._load_cluster_file(p, clusters_root, registry)

            self.assertIn("Arbiter", ctx.exception.key)
            self.assertEqual(ctx.exception.kind, "cluster")


class TestStdlibDiscovery(unittest.TestCase):
    def test_discover_standard_library_finds_all_current_artifacts(self):
        root = Path(__file__).resolve().parents[2] / "standard_library"

        discovered = discover_standard_library(root)

        personas = [row for row in discovered if row[0] == "persona"]
        clusters = [row for row in discovered if row[0] == "cluster"]

        self.assertEqual(len(personas), 16)
        self.assertEqual(len(clusters), 5)

    def test_discovery_tuple_shape(self):
        root = Path(__file__).resolve().parents[2] / "standard_library"
        discovered = discover_standard_library(root)

        self.assertGreater(len(discovered), 0)
        kind, name, version, path = discovered[0]
        self.assertIn(kind, {"persona", "cluster", "expansion"})
        self.assertIsInstance(name, str)
        self.assertIsInstance(version, str)
        self.assertIsInstance(path, Path)
        self.assertTrue(path.suffix == ".chord")

    def test_malformed_directories_warn_not_crash(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            # valid
            good = root / "personas" / "core" / "good_name" / "1.0.0" / "good_name.chord"
            good.parent.mkdir(parents=True)
            good.write_text('persona > cognition GoodName@1.0 { description: "ok" }\n')

            # malformed: bad version
            bad_version = root / "personas" / "core" / "bad_name" / "v1" / "bad_name.chord"
            bad_version.parent.mkdir(parents=True)
            bad_version.write_text('persona > cognition BadName@1.0 { description: "bad" }\n')

            # malformed: filename stem mismatch
            bad_stem = root / "clusters" / "bad_cluster" / "1.0.0" / "wrong_name.chord"
            bad_stem.parent.mkdir(parents=True)
            bad_stem.write_text('cluster > cognition BadCluster@1.0 { description: "bad" }\n')

            with self.assertWarns(UserWarning):
                discovered = discover_standard_library(root)

            self.assertEqual(len(discovered), 1)
            self.assertEqual(discovered[0][0], "persona")
            self.assertEqual(discovered[0][1], "good_name")
            self.assertEqual(discovered[0][2], "1.0.0")

    def test_missing_root_warns_and_returns_empty(self):
        missing = Path("/tmp/definitely_missing_stdlib_root")
        with self.assertWarns(UserWarning):
            discovered = discover_standard_library(missing)
        self.assertEqual(discovered, [])


class TestStdlibNamespaceResolution(unittest.TestCase):
    def test_resolves_expected_namespace_examples(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            p1 = root / "personas" / "core" / "researcher" / "1.0" / "researcher.chord"
            p1.parent.mkdir(parents=True)
            p1.write_text('persona > cognition Researcher@1.0 { description: "ok" }\n')

            p2 = root / "personas" / "specialists" / "linguist" / "1.0" / "linguist.chord"
            p2.parent.mkdir(parents=True)
            p2.write_text('persona > cognition Linguist@1.0 { description: "ok" }\n')

            resolved = resolve_standard_library_namespaces(root)
            persona_keys = {key for kind, key, _ in resolved if kind == "persona"}

            self.assertIn("core.researcher@1.0", persona_keys)
            self.assertIn("specialists.linguist@1.0", persona_keys)

    def test_all_current_tree_items_resolve(self):
        root = Path(__file__).resolve().parents[2] / "standard_library"
        resolved = resolve_standard_library_namespaces(root)

        personas = [row for row in resolved if row[0] == "persona"]
        clusters = [row for row in resolved if row[0] == "cluster"]

        self.assertEqual(len(personas), 16)
        self.assertEqual(len(clusters), 5)

    def test_expansion_namespaces_resolve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            expansion = root / "expansions" / "general" / "text_tools" / "1.0" / "text_tools.chord"
            expansion.parent.mkdir(parents=True)
            expansion.write_text(
                'expansion > general TextTools@1.0 { description: "tools" }\n'
            )

            resolved = resolve_standard_library_namespaces(root)
            expansion_keys = {key for kind, key, _ in resolved if kind == "expansion"}

            self.assertIn("expansions.general.text_tools@1.0", expansion_keys)

    def test_namespace_collision_produces_clear_error(self):
        fake_records = [
            ("persona", "researcher", "1.0", Path("/tmp/personas/core/researcher/1.0/researcher.chord")),
            ("persona", "researcher", "1.0", Path("/tmp/personas/core/researcher/1.0/researcher_copy.chord")),
        ]

        with patch("chord.stdlib.loader.discover_standard_library", return_value=fake_records):
            with self.assertRaises(NamespaceCollisionError) as ctx:
                resolve_standard_library_namespaces(Path("/tmp"))

        self.assertEqual(ctx.exception.kind, "persona")
        self.assertIn("core.researcher@1.0", ctx.exception.key)


class TestStdlibDeclaredIdentityEnforcement(unittest.TestCase):
    def _write(self, path: Path, content: str) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).strip() + "\n")

    def test_snake_case_path_requires_pascal_case_declaration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            personas_root = root / "personas"
            chord_path = personas_root / "core" / "safety_officer" / "1.0.0" / "safety_officer.chord"
            self._write(
                chord_path,
                """
                persona > cognition Creative@1.0 {
                  description: "bad declared name"
                }
                """,
            )

            registry = StdlibRegistry()
            with self.assertRaises(DeclaredIdentityMismatchError) as ctx:
                StandardLibrary._load_persona_file(chord_path, personas_root, registry)

            self.assertEqual(ctx.exception.expected_name, "SafetyOfficer")
            self.assertEqual(ctx.exception.expected_version, "1.0")
            self.assertEqual(ctx.exception.found_name, "Creative")
            self.assertEqual(ctx.exception.found_version, "1.0")

    def test_patch_directory_version_maps_to_minor_declaration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Workspace-prefixed layout: the A2 fail-closed namespace rider
            # (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §4) resolves namespaces
            # from declared carriers only.
            personas_root = root / "workspace" / "personas"
            chord_path = personas_root / "core" / "safety_officer" / "1.0.0" / "safety_officer.chord"
            self._write(
                chord_path,
                """
                persona > cognition SafetyOfficer@1.0 {
                  description: "ok"
                }
                """,
            )

            registry = StdlibRegistry()
            StandardLibrary._load_persona_file(chord_path, personas_root, registry)
            self.assertIn("core.SafetyOfficer@1.0", registry.personas)

    def test_cluster_declared_version_must_match_directory_major_minor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            clusters_root = root / "clusters"
            chord_path = clusters_root / "safety_hub" / "1.0.0" / "safety_hub.chord"
            self._write(
                chord_path,
                """
                cluster > cognition SafetyHub@1.1 {
                  description: "bad declared version"
                }
                """,
            )

            registry = StdlibRegistry()
            with self.assertRaises(DeclaredIdentityMismatchError) as ctx:
                StandardLibrary._load_cluster_file(chord_path, clusters_root, registry)

            self.assertEqual(ctx.exception.expected_name, "SafetyHub")
            self.assertEqual(ctx.exception.expected_version, "1.0")
            self.assertEqual(ctx.exception.found_name, "SafetyHub")
            self.assertEqual(ctx.exception.found_version, "1.1")


class TestResolutionHierarchyScenaPlaceholder(unittest.TestCase):
    def test_resolution_layers_include_scena_enabled(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib = root / "standard_library"
            plugins = root / "plugins"
            workspace = root / "workspace"
            scena = root / "scena"

            stdlib.mkdir(parents=True, exist_ok=True)
            plugins.mkdir(parents=True, exist_ok=True)
            workspace.mkdir(parents=True, exist_ok=True)
            scena.mkdir(parents=True, exist_ok=True)

            layers = StandardLibrary.resolution_layers(
                stdlib_path=stdlib,
                plugins_path=plugins,
                workspace_path=workspace,
                scena_path=scena,
            )

            self.assertEqual([layer.name for layer in layers], ["standard_library", "plugins", "workspace", "scena"])
            self.assertTrue(all(isinstance(layer, ResolutionLayer) for layer in layers))

            scena_layer = layers[-1]
            self.assertEqual(scena_layer.name, "scena")
            self.assertTrue(scena_layer.enabled)
            self.assertTrue(scena_layer.present)

    def test_scena_scan_recognizes_folder_without_loading_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            scena_root = root / "scena"
            scena_root.mkdir(parents=True, exist_ok=True)

            # Invalid content on purpose: scena scan in X.1.4 must not parse/validate.
            bad = scena_root / "personas" / "bad" / "1.0.0" / "bad.chord"
            bad.parent.mkdir(parents=True, exist_ok=True)
            bad.write_text("this is not valid chord content\n")

            detected = StandardLibrary.scan_scena_root(scena_path=scena_root)
            self.assertEqual(detected, scena_root)

        def test_load_scena_registry_merges_highest_precedence_layer(self):
                with tempfile.TemporaryDirectory() as tmp:
                        root = Path(tmp)
                        scena_root = root / "scena"
                        scena_file = scena_root / "host_env.chord"
                        scena_root.mkdir(parents=True, exist_ok=True)
                        scena_file.write_text(
                                textwrap.dedent(
                                        """
                                        scena > HostEnv@1.0 {
                                            registry {
                                                overlay_path: "overlays/scena"
                                                artifact_root: "artifacts/scena"
                                            }
                                            run {
                                                chorus: MainSuite@1.0
                                            }
                                        }
                                        """
                                ).strip()
                                + "\n"
                        )

                        registry = StdlibRegistry()
                        registry.replace_registry_overlay("standard_library", {"overlay_path": StringIR("overlays/stdlib")})
                        registry.replace_registry_overlay("plugins", {"overlay_path": StringIR("overlays/plugins")})
                        registry.replace_registry_overlay("workspace", {"overlay_path": StringIR("overlays/workspace")})

                        StandardLibrary.load_scena_registry(registry, scena_path=scena_root)

                        scena_layer = registry.get_registry_overlay("scena")
                        self.assertEqual(scena_layer["overlay_path"], StringIR("overlays/scena"))
                        self.assertEqual(scena_layer["artifact_root"], StringIR("artifacts/scena"))

                        merged = registry.merged_registry_entries()
                        self.assertEqual(
                            merged["overlay_path"].adapter_config["adapter"],
                            StringIR("overlays/scena"),
                        )
                        self.assertEqual(
                            merged["artifact_root"].adapter_config["adapter"],
                            StringIR("artifacts/scena"),
                        )

        def test_load_scena_registry_rejects_invalid_registry_paths(self):
                with tempfile.TemporaryDirectory() as tmp:
                        root = Path(tmp)
                        scena_root = root / "scena"
                        scena_file = scena_root / "invalid_env.chord"
                        scena_root.mkdir(parents=True, exist_ok=True)
                        scena_file.write_text(
                                textwrap.dedent(
                                        """
                                        scena > InvalidEnv@1.0 {
                                            registry {
                                                overlay_path: "../outside"
                                            }
                                            run {
                                                chorus: MainSuite@1.0
                                            }
                                        }
                                        """
                                ).strip()
                                + "\n"
                        )

                        registry = StdlibRegistry()

                        with self.assertRaises(StdlibLoadError):
                                StandardLibrary.load_scena_registry(registry, scena_path=scena_root)
