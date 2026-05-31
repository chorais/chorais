import tempfile
import unittest
from pathlib import Path

from chord.stdlib.loader import (
    CategoryEnforcementError,
    ExpansionCategoryEnforcementError,
    ExpansionNamespaceProtectedError,
    PluginLoadOrderError,
    PluginNamespaceProtectedError,
    PluginShadowingError,
    ReservedCategoryError,
    StandardLibraryOverrideError,
    StandardLibrary,
    StdlibRegistry,
    WorkspaceLoadOrderError,
    WorkspaceNamespaceProtectedError,
    WorkspaceShadowingError,
)


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


class TestStdlibPluginDirectorySupport(unittest.TestCase):
    def _write_min_stdlib(self, root: Path) -> None:
        _write(
            root / "personas" / "core" / "researcher" / "1.0" / "researcher.chord",
            """
persona > cognition Researcher@1.0 {
  description: "stdlib researcher"
}
""".strip()
            + "\n",
        )
        _write(
            root / "clusters" / "arbiter" / "1.0" / "arbiter.chord",
            """
cluster > cognition Arbiter@1.0 {
  description: "stdlib arbiter"
}
""".strip()
            + "\n",
        )
        _write(
            root / "expansions" / "general" / "base_defaults" / "1.0" / "base_defaults.chord",
            """
expansion > general BaseDefaults@1.0 {
  description: "stdlib defaults"
}
""".strip()
            + "\n",
        )

    def test_plugins_load_and_are_registry_addressable(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "personas" / "community" / "custom_writer" / "1.0" / "custom_writer.chord",
                """
persona > cognition CustomWriter@1.0 {
  description: "plugin writer"
}
""".strip()
                + "\n",
            )
            _write(
                plugins_root / "clusters" / "community" / "review_hub" / "1.0" / "review_hub.chord",
                """
cluster > cognition ReviewHub@1.0 {
  description: "plugin cluster"
}
""".strip()
                + "\n",
            )
            _write(
                plugins_root / "expansions" / "general" / "plugin_defaults" / "1.0" / "plugin_defaults.chord",
                """
expansion > general PluginDefaults@1.0 {
  uses {
    general BaseDefaults@1.0
  }
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)
            StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

            self.assertIsNotNone(registry.get_persona("community.CustomWriter@1.0"))
            self.assertIsNotNone(registry.get_cluster("community.ReviewHub@1.0"))
            self.assertIsNotNone(registry.get_expansion("expansions.general.PluginDefaults@1.0"))

    def test_workspace_expansions_load_and_are_registry_addressable(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            workspace_root = root / "workspace"

            self._write_min_stdlib(stdlib_root)

            _write(
                workspace_root / "expansions" / "general" / "workspace_defaults" / "1.0" / "workspace_defaults.chord",
                """
expansion > general WorkspaceDefaults@1.0 {
  uses {
    general BaseDefaults@1.0
  }
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)
            StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)

            self.assertIsNotNone(registry.get_expansion("expansions.general.WorkspaceDefaults@1.0"))

    def test_plugin_cannot_override_locked_stdlib_expansion_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)
            _write(
                plugins_root / "expansions" / "general" / "base_defaults" / "1.0" / "base_defaults.chord",
                """
expansion > general BaseDefaults@1.0 {
  description: "plugin override"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(PluginNamespaceProtectedError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_workspace_cannot_override_locked_stdlib_expansion_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            workspace_root = root / "workspace"

            self._write_min_stdlib(stdlib_root)
            _write(
                workspace_root / "expansions" / "general" / "base_defaults" / "1.0" / "base_defaults.chord",
                """
expansion > general BaseDefaults@1.0 {
  description: "workspace override"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(WorkspaceNamespaceProtectedError):
                StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)

    def test_plugin_cannot_use_protected_stdlib_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)

            _write(
                                plugins_root / "personas" / "core" / "researcher" / "1.0" / "researcher.chord",
                """
persona > cognition Researcher@1.0 {
  description: "should fail"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(PluginNamespaceProtectedError) as ctx:
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

            self.assertEqual(
                str(ctx.exception),
                "Namespace 'core.researcher' is reserved by the Standard Library.",
            )

    def test_plugin_cannot_shadow_standard_library_item(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)

            # Strict namespace lock triggers before key-level shadow check.
            _write(
                plugins_root / "clusters" / "arbiter" / "1.0" / "arbiter.chord",
                """
cluster > cognition Arbiter@1.0 {
  description: "plugin shadow attempt"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(PluginNamespaceProtectedError) as ctx:
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

            self.assertEqual(
                str(ctx.exception),
                "Namespace 'arbiter' is reserved by the Standard Library.",
            )

    def test_plugin_loading_requires_stdlib_loaded_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plugins_root = root / "plugins"

            _write(
                plugins_root / "personas" / "community" / "x" / "1.0" / "x.chord",
                'persona > cognition X@1.0 { description: "x" }\n',
            )

            registry = StdlibRegistry()
            with self.assertRaises(PluginLoadOrderError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=root / "standard_library")

    def test_plugin_duplicate_within_plugins_still_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "personas" / "community" / "helper" / "1.0" / "helper.chord",
                'persona > cognition Helper@1.0 { description: "h1" }\n',
            )
            _write(
                plugins_root / "personas" / "community" / "helper" / "1.0" / "helper_copy.chord",
                'persona > cognition Helper@1.0 { description: "h2" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            # Duplicate plugin key is blocked by plugin shadowing guard.
            with self.assertRaises(PluginShadowingError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_workspace_cannot_use_protected_stdlib_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            workspace_root = root / "workspace"

            self._write_min_stdlib(stdlib_root)

            _write(
                                workspace_root / "personas" / "core" / "researcher" / "1.0" / "researcher.chord",
                """
persona > cognition Researcher@1.0 {
  description: "should fail"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(WorkspaceNamespaceProtectedError) as ctx:
                StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)

            self.assertEqual(
                str(ctx.exception),
                "Namespace 'core.researcher' is reserved by the Standard Library.",
            )

    def test_plugin_same_name_different_version_in_locked_namespace_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "personas" / "core" / "researcher" / "2.0" / "researcher.chord",
                'persona > cognition Researcher@2.0 { description: "plugin v2" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(PluginNamespaceProtectedError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_plugin_same_name_same_version_override_reports_clear_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "personas" / "core" / "researcher" / "1.0" / "researcher.chord",
                'persona > cognition Researcher@1.0 { description: "plugin override" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            # Namespace lock catches this earlier and still blocks override.
            with self.assertRaises(PluginNamespaceProtectedError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_same_namespace_different_persona_in_locked_namespace_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "personas" / "core" / "researcher" / "1.0" / "alt_name.chord",
                'persona > cognition AltName@1.0 { description: "plugin alternate" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(PluginNamespaceProtectedError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_cannot_override_stdlib_persona_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            # Create stdlib persona without namespace so key is Researcher@1.0.
            _write(
                stdlib_root / "personas" / "researcher" / "1.0" / "researcher.chord",
                'persona > cognition Researcher@1.0 { description: "stdlib" }\n',
            )

            _write(
                plugins_root / "personas" / "researcher" / "1.0" / "researcher.chord",
                'persona > cognition Researcher@1.0 { description: "attempt override by declaration" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            # Explicitly trigger stdlib override detection via direct private call with crafted namespace.
            with self.assertRaises(StandardLibraryOverrideError) as ctx:
                StandardLibrary._load_plugin_persona_file(
                    path=plugins_root / "personas" / "researcher" / "1.0" / "researcher.chord",
                    collection_root=plugins_root / "personas",
                    registry=registry,
                    protected_namespace_ids=set(),
                    stdlib_root=stdlib_root,
                )

            self.assertEqual(str(ctx.exception), "Cannot override Standard Library persona.")

    def test_workspace_cannot_shadow_standard_library_item(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            workspace_root = root / "workspace"

            self._write_min_stdlib(stdlib_root)

            _write(
                workspace_root / "clusters" / "arbiter" / "1.0" / "arbiter.chord",
                """
cluster > cognition Arbiter@1.0 {
  description: "workspace shadow attempt"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(WorkspaceNamespaceProtectedError):
                StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)

    def test_workspace_loading_requires_stdlib_loaded_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            workspace_root = root / "workspace"

            _write(
                workspace_root / "personas" / "community" / "x" / "1.0" / "x.chord",
                'persona > cognition X@1.0 { description: "x" }\n',
            )

            registry = StdlibRegistry()
            with self.assertRaises(WorkspaceLoadOrderError):
                StandardLibrary.load_workspace(
                    registry,
                    workspace_path=workspace_root,
                    stdlib_path=root / "standard_library",
                )

    def test_plugin_top_level_reserved_category_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"
            self._write_min_stdlib(stdlib_root)

            # Reserved top-level plugin category.
            reserved = plugins_root / "tools"
            reserved.mkdir(parents=True)

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(ReservedCategoryError) as ctx:
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

            self.assertIn("reserved for future expansion", str(ctx.exception))
            self.assertIn("tools", str(ctx.exception))

    def test_plugin_namespace_using_reserved_category_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"
            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "personas" / "templates" / "customizer" / "1.0" / "customizer.chord",
                'persona > cognition Customizer@1.0 { description: "bad" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(ReservedCategoryError) as ctx:
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

            self.assertIn("templates", str(ctx.exception))

    def test_stdlib_category_enforcement_persona_under_clusters_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "standard_library"

            _write(
                root / "clusters" / "misplaced" / "1.0" / "misplaced.chord",
                'persona > cognition Misplaced@1.0 { description: "bad" }\n',
            )

            registry = StdlibRegistry()
            with self.assertRaises(CategoryEnforcementError) as ctx:
                StandardLibrary.load_all(registry, base_path=root)

            self.assertIn("expected only cluster declarations", str(ctx.exception))

    def test_stdlib_category_enforcement_cluster_under_personas_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "standard_library"

            _write(
                root / "personas" / "misplaced" / "1.0" / "misplaced.chord",
                'cluster > cognition Misplaced@1.0 { description: "bad" }\n',
            )

            registry = StdlibRegistry()
            with self.assertRaises(CategoryEnforcementError) as ctx:
                StandardLibrary.load_all(registry, base_path=root)

            self.assertIn("expected only persona declarations", str(ctx.exception))

    def test_plugin_category_enforcement_persona_under_clusters_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"
            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "clusters" / "misplaced" / "1.0" / "misplaced.chord",
                'persona > cognition Misplaced@1.0 { description: "bad" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(CategoryEnforcementError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_workspace_category_enforcement_cluster_under_personas_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            workspace_root = root / "workspace"
            self._write_min_stdlib(stdlib_root)

            _write(
                workspace_root / "personas" / "misplaced" / "1.0" / "misplaced.chord",
                'cluster > cognition Misplaced@1.0 { description: "bad" }\n',
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(CategoryEnforcementError):
                StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)

    def test_workspace_overrides_plugin_expansion_by_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"
            workspace_root = root / "workspace"

            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "expansions" / "general" / "plugin_defaults" / "1.0" / "plugin_defaults.chord",
                """
expansion > general PluginDefaults@1.0 {
  description: "plugin defaults"
}
""".strip()
                + "\n",
            )

            _write(
                workspace_root
                / "expansions"
                / "general"
                / "plugin_defaults"
                / "1.0"
                / "plugin_defaults.chord",
                """
expansion > general PluginDefaults@1.0 {
  description: "workspace override"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)
            StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)
            StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)

            resolved = registry.get_expansion("expansions.general.PluginDefaults@1.0")
            self.assertIsNotNone(resolved)
            self.assertEqual(resolved.fields["key"].value, "description")
            self.assertEqual(resolved.fields["value"].value, "workspace override")
    def test_workspace_cannot_override_plugin_locked_expansion_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"
            workspace_root = root / "workspace"

            self._write_min_stdlib(stdlib_root)

            _write(
                plugins_root / "expansions" / "general" / "team_defaults" / "1.0" / "team_defaults.chord",
                """
expansion > general TeamDefaults@1.0 {
  description: "plugin team defaults"
  namespace_locked: true
}
""".strip()
                + "\n",
            )
            _write(
                workspace_root / "expansions" / "general" / "team_defaults" / "1.0" / "team_defaults.chord",
                """
expansion > general TeamDefaults@1.0 {
  description: "workspace attempted override"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)
            StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

            with self.assertRaises(ExpansionNamespaceProtectedError) as ctx:
                StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)

            self.assertIn("layer 'plugins'", str(ctx.exception))

    def test_invalid_expansion_category_directory_raises_typed_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)
            _write(
                plugins_root / "expansions" / "invalid_cat" / "bad" / "1.0" / "bad.chord",
                """
expansion > general Bad@1.0 {
  description: "bad"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(ExpansionCategoryEnforcementError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_invalid_expansion_version_directory_raises_typed_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)
            _write(
                plugins_root / "expansions" / "general" / "bad_version" / "v1" / "bad_version.chord",
                """
expansion > general BadVersion@1.0 {
  description: "bad"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(ExpansionCategoryEnforcementError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)

    def test_invalid_expansion_namespace_segment_raises_typed_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"

            self._write_min_stdlib(stdlib_root)
            _write(
                plugins_root
                / "expansions"
                / "general"
                / "Team-Namespace"
                / "bad_name"
                / "1.0"
                / "bad_name.chord",
                """
expansion > general BadName@1.0 {
  description: "bad"
}
""".strip()
                + "\n",
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)

            with self.assertRaises(ExpansionCategoryEnforcementError):
                StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)
