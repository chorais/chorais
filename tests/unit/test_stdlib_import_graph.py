import tempfile
import unittest
from pathlib import Path

from chord.stdlib.import_graph import (
    ImportGraphValidationError,
    build_standard_library_import_graph,
    validate_standard_library_import_graph,
)


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


class TestStdlibImportGraphValidation(unittest.TestCase):
    def test_current_stdlib_validates_without_errors(self):
        root = Path(__file__).resolve().parents[2] / "standard_library"

        graph = validate_standard_library_import_graph(root)

        self.assertGreater(len(graph.nodes), 0)

    def test_unresolved_reference_produces_clear_diagnostic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "child" / "1.0" / "child.chord",
                """
persona > cognition Child@1.0 {
  description: \"child\"
  inheritance_rules {
    inherits: \"core.missing_parent@1.0\"
  }
}
""".strip()
                + "\n",
            )

            with self.assertRaises(ImportGraphValidationError) as ctx:
                validate_standard_library_import_graph(root)

            self.assertTrue(any(i.code == "stdlib.import_graph.unresolved_reference" for i in ctx.exception.issues))
            self.assertTrue(any("core.missing_parent@1.0" in i.message for i in ctx.exception.issues))

    def test_invalid_version_constraint_produces_clear_diagnostic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "parent" / "1.0" / "parent.chord",
                'persona > cognition Parent@1.0 { description: "parent" }\n',
            )
            _write(
                root / "personas" / "core" / "child" / "1.0" / "child.chord",
                """
persona > cognition Child@1.0 {
  description: \"child\"
  inheritance_rules {
    inherits: \"core.parent@latest\"
  }
}
""".strip()
                + "\n",
            )

            with self.assertRaises(ImportGraphValidationError) as ctx:
                validate_standard_library_import_graph(root)

            self.assertTrue(any(i.code == "stdlib.import_graph.invalid_reference_spec" for i in ctx.exception.issues))
            self.assertTrue(any("latest" in i.message for i in ctx.exception.issues))

    def test_cycle_detection_produces_clear_diagnostic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "a" / "1.0" / "a.chord",
                """
persona > cognition A@1.0 {
  description: \"A\"
  inheritance_rules {
    inherits: \"core.b@1.0\"
  }
}
""".strip()
                + "\n",
            )
            _write(
                root / "personas" / "core" / "b" / "1.0" / "b.chord",
                """
persona > cognition B@1.0 {
  description: \"B\"
  inheritance_rules {
    inherits: \"core.a@1.0\"
  }
}
""".strip()
                + "\n",
            )

            with self.assertRaises(ImportGraphValidationError) as ctx:
                validate_standard_library_import_graph(root)

            cycle_issues = [i for i in ctx.exception.issues if i.code == "stdlib.import_graph.cycle_detected"]
            self.assertGreaterEqual(len(cycle_issues), 1)
            self.assertIn("Circular dependency detected", cycle_issues[0].message)
            self.assertIn("persona:core.a@1.0", cycle_issues[0].message)
            self.assertIn("persona:core.b@1.0", cycle_issues[0].message)

    def test_version_constraint_resolves_highest_compatible(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "parent" / "1.0" / "parent.chord",
                'persona > cognition Parent@1.0 { description: "P1" }\n',
            )
            _write(
                root / "personas" / "core" / "parent" / "1.2" / "parent.chord",
                'persona > cognition Parent@1.2 { description: "P12" }\n',
            )
            _write(
                root / "personas" / "core" / "child" / "1.0" / "child.chord",
                """
persona > cognition Child@1.0 {
  description: \"child\"
  inheritance_rules {
    inherits: \"core.parent@^1.0\"
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertEqual(issues, [])
            edge_targets = [e.target for e in graph.edges if e.source == "persona:core.child@1.0"]
            self.assertEqual(edge_targets, ["persona:core.parent@1.2"])

    def test_relative_reference_resolves_against_source_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "researcher" / "1.0" / "researcher.chord",
                'persona > cognition Researcher@1.0 { description: "R" }\n',
            )
            _write(
                root / "personas" / "specialists" / "linguist" / "1.0" / "linguist.chord",
                """
persona > cognition Linguist@1.0 {
  description: \"L\"
  inheritance_rules {
    inherits: \"../core/researcher@1.0\"
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertEqual(issues, [])
            edge_targets = [e.target for e in graph.edges if e.source == "persona:specialists.linguist@1.0"]
            self.assertEqual(edge_targets, ["persona:core.researcher@1.0"])

    def test_absolute_reference_still_resolves(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "researcher" / "1.0" / "researcher.chord",
                'persona > cognition Researcher@1.0 { description: "R" }\n',
            )
            _write(
                root / "personas" / "specialists" / "linguist" / "1.0" / "linguist.chord",
                """
persona > cognition Linguist@1.0 {
  description: \"L\"
  inheritance_rules {
    inherits: \"core.researcher@1.0\"
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertEqual(issues, [])
            edge_targets = [e.target for e in graph.edges if e.source == "persona:specialists.linguist@1.0"]
            self.assertEqual(edge_targets, ["persona:core.researcher@1.0"])

    def test_expansion_nodes_are_discovered(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "expansions" / "general" / "text_tools" / "1.0" / "text_tools.chord",
                """
expansion > general TextTools@1.0 {
  description: "text helpers"
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertEqual(issues, [])
            self.assertIn("expansion:expansions.general.text_tools@1.0", graph.nodes)

    def test_expansion_uses_creates_expansion_edge(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "expansions" / "general" / "base_tools" / "1.0" / "base_tools.chord",
                """
expansion > general BaseTools@1.0 {
  description: "base tools"
}
""".strip()
                + "\n",
            )
            _write(
                root / "expansions" / "general" / "text_tools" / "1.0" / "text_tools.chord",
                """
expansion > general TextTools@1.0 {
  uses {
    general BaseTools@1.0
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertEqual(issues, [])
            edge_targets = [
                e.target for e in graph.edges if e.source == "expansion:expansions.general.text_tools@1.0"
            ]
            self.assertIn("expansion:expansions.general.base_tools@1.0", edge_targets)

    def test_expansion_cycle_detection_produces_clear_diagnostic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "expansions" / "general" / "base_tools" / "1.0" / "base_tools.chord",
                """
expansion > general BaseTools@1.0 {
  uses {
    general TextTools@1.0
  }
}
""".strip()
                + "\n",
            )
            _write(
                root / "expansions" / "general" / "text_tools" / "1.0" / "text_tools.chord",
                """
expansion > general TextTools@1.0 {
  uses {
    general BaseTools@1.0
  }
}
""".strip()
                + "\n",
            )

            with self.assertRaises(ImportGraphValidationError) as ctx:
                validate_standard_library_import_graph(root)

            cycle_issues = [i for i in ctx.exception.issues if i.code == "stdlib.import_graph.cycle_detected"]
            self.assertGreaterEqual(len(cycle_issues), 1)
            self.assertIn("expansion:expansions.general.base_tools@1.0", cycle_issues[0].message)
            self.assertIn("expansion:expansions.general.text_tools@1.0", cycle_issues[0].message)

    def test_scena_participates_in_dependency_graph_chain(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "expansions" / "general" / "base_tools" / "1.0" / "base_tools.chord",
                'expansion > general BaseTools@1.0 { description: "base" }\n',
            )
            _write(
                root / "personas" / "core" / "host" / "1.0" / "host.chord",
                """
persona > cognition Researcher@1.0 {
  description: "R"
}

cluster > cognition CoreCluster@1.0 {
  description: "C"
}

assembly Main@1.0 {
  uses {
    persona Researcher@1.0 as researcher
    cluster CoreCluster@1.0 as core_cluster
  }
}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > HostContainer@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  uses {
    persona Researcher@1.0 as researcher
    cluster CoreCluster@1.0 as core_cluster
  }
  registry {
    overlay_path: "overlays/team-a"
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertEqual(issues, [])
            self.assertIn("scena:core.host.host_container@1.0", graph.nodes)
            self.assertIn("chorus:core.host.main_suite@1.0", graph.nodes)
            self.assertIn("assembly:core.host.main@1.0", graph.nodes)

            edge_pairs = {(e.source, e.target) for e in graph.edges}
            self.assertIn(
                ("scena:core.host.host_container@1.0", "chorus:core.host.main_suite@1.0"),
                edge_pairs,
            )
            self.assertIn(
                ("chorus:core.host.main_suite@1.0", "assembly:core.host.main@1.0"),
                edge_pairs,
            )
            self.assertIn(
                ("assembly:core.host.main@1.0", "persona:core.host.researcher@1.0"),
                edge_pairs,
            )
            self.assertIn(
                ("assembly:core.host.main@1.0", "cluster:core.host.core_cluster@1.0"),
                edge_pairs,
            )
            self.assertIn(
                (
                    "scena:core.host.host_container@1.0",
                    "expansion:expansions.general.base_tools@1.0",
                ),
                edge_pairs,
            )
            self.assertIn(
                (
                    "scena:core.host.host_container@1.0",
                    "registry:core.host.host_container@1.0",
                ),
                edge_pairs,
            )

    def test_scena_missing_run_chorus_produces_unresolved_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "host" / "1.0" / "host.chord",
                """
persona > cognition Researcher@1.0 {
  description: "R"
}

scena > HostContainer@1.0 {
  run {
    chorus: MissingSuite@1.0
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertGreater(len(graph.nodes), 0)
            self.assertTrue(any(i.code == "stdlib.import_graph.unresolved_reference" for i in issues))
            self.assertTrue(any("MissingSuite@1.0" in i.message for i in issues))

    def test_scena_invalid_dependency_type_produces_diagnostic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "expansions" / "general" / "base_tools" / "1.0" / "base_tools.chord",
                """
persona > cognition Researcher@1.0 {
  description: "R"
}

assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > HostContainer@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  uses {
    assembly Main@1.0 as main
  }
}

expansion > general BaseTools@1.0 {
  description: "base"
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertGreater(len(graph.nodes), 0)
            self.assertTrue(any(i.code == "stdlib.import_graph.parse_error" for i in issues))

    # X.3.8.4 - Validate Scena Dependency Edges
    def test_x3_8_4_scena_chorus_edge_in_dependency_graph(self):
        """X.3.8.4: Ensure scena → chorus dependency edge exists in graph."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "host" / "1.0" / "host.chord",
                """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > HostContainer@1.0 {
  run {
    chorus: MainSuite@1.0
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertEqual(issues, [])
            edge_pairs = {(e.source, e.target) for e in graph.edges}
            self.assertIn(
                ("scena:core.host.host_container@1.0", "chorus:core.host.main_suite@1.0"),
                edge_pairs,
            )

    def test_x3_8_4_scena_missing_chorus_produces_unresolved_reference(self):
        """X.3.8.4: Ensure scena missing chorus is detected as unresolved."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "host" / "1.0" / "host.chord",
                """
scena > HostContainer@1.0 {
  run {
    chorus: MissingChorus@1.0
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            self.assertTrue(
                any(
                    i.code == "stdlib.import_graph.unresolved_reference"
                    and "MissingChorus@1.0" in i.message
                    for i in issues
                )
            )

    def test_x3_8_4_scena_expansion_edge_via_uses(self):
        """X.3.8.4: Ensure scena → expansion edge exists when scena uses expansion."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "host" / "1.0" / "host.chord",
                """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > HostContainer@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  uses {
    expansion BaseTools@1.0 as base_tools
  }
}
""".strip()
                + "\n",
            )
            _write(
                root / "expansions" / "general" / "base_tools" / "1.0" / "base_tools.chord",
                'expansion > general BaseTools@1.0 { description: "tools" }\n',
            )

            graph, issues = build_standard_library_import_graph(root)

            # Should have scena → expansion edge
            edge_pairs = {(e.source, e.target) for e in graph.edges}
            self.assertTrue(
                any(
                    "scena:core.host.host_container" in source and "expansion:" in target
                    for source, target in edge_pairs
                )
            )

    def test_x3_8_4_scena_registry_overlay_node_created(self):
        """X.3.8.4: Ensure scena registry overlay creates dependency node."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            _write(
                root / "personas" / "core" / "host" / "1.0" / "host.chord",
                """
assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}

scena > HostContainer@1.0 {
  run {
    chorus: MainSuite@1.0
  }
  registry {
    overlay_path: "overlays/team-a"
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            # Registry node should exist for scena
            self.assertTrue(
                any("registry:core.host.host_container" in node for node in graph.nodes),
                "Registry overlay node should exist for scena",
            )

    def test_x3_8_4_scena_cycle_detection_with_chorus_cycle(self):
        """X.3.8.4: Ensure scena participates in cycle detection."""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            # Create a scenario where assembly A uses assembly B and B uses A (cycle)
            _write(
                root / "personas" / "core" / "cycles" / "1.0" / "cycles.chord",
                """
assembly A@1.0 {
  uses {
    assembly B@1.0 as b
  }
}

assembly B@1.0 {
  uses {
    assembly A@1.0 as a
  }
}

chorus > CycleSuite@1.0 {
  assemblies {
    a A@1.0
    b B@1.0
  }
}

scena > CycleHost@1.0 {
  run {
    chorus: CycleSuite@1.0
  }
}
""".strip()
                + "\n",
            )

            graph, issues = build_standard_library_import_graph(root)

            # Cycle should be detected
            cycle_issues = [i for i in issues if i.code == "stdlib.import_graph.cycle_detected"]
            self.assertGreater(len(cycle_issues), 0, "Cycle should be detected in assembly uses")

