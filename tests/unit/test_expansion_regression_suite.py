from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from chord.emitter import emit_canonical, emit_developer
from chord.errors import ChordParseError
from chord.expansion.engine import ExpansionCycleError, ExpansionMergeError, apply_expansions
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import GovernanceValidationError
from chord.ir.types import (
    ChordFileIR,
    ExpansionDependencyIR,
    ExpansionIR,
    ListIR,
    MapIR,
    PersonaEffectiveIR,
    StringIR,
)
from chord.ir.validator import ExpansionCategoryValidationError, IRValidator
from chord.parser.ast import parse_chord_file, parse_chord_text
from chord.stdlib.import_graph import ImportGraphValidationError, validate_standard_library_import_graph
from chord.stdlib.loader import (
    ExpansionCategoryEnforcementError,
    PluginNamespaceProtectedError,
    StandardLibrary,
    StdlibRegistry,
    WorkspaceNamespaceProtectedError,
)
from chord.upgrade.minor_to_major import upgrade_minor_to_major


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"
EXPANSION_FIXTURES = FIXTURES / "expansions"
MINOR_FIXTURES = FIXTURES / "minor"


def _read(path: Path) -> str:
    return path.read_text()


def _persona_effective(fields: dict[str, object] | None = None) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(name="Analyst", version="1.0", fields=fields or {}, profile="major")


def _register_expansion(
    registry: StdlibRegistry,
    *,
    key: str,
    name: str,
    category: str,
    fields: dict[str, object],
    source: str,
    uses: list[ExpansionDependencyIR] | None = None,
) -> None:
    registry.register_expansion(
        key,
        ExpansionIR(name=name, version="1.0", category=category, fields=fields, uses=uses or []),
        Path(source),
    )


class TestExpansionRegressionSuite(unittest.TestCase):
    def test_valid_expansion_fixtures_cover_all_categories(self):
        categories: set[str] = set()
        for path in sorted((EXPANSION_FIXTURES / "valid").glob("*.chord")):
            file_ir = IRBuilder().build_file_ir(parse_chord_file(str(path)))
            IRValidator().validate_file(file_ir)
            self.assertEqual(len(file_ir.expansions), 1)
            categories.update(exp.category for exp in file_ir.expansions.values())

        self.assertEqual(
            categories,
            {"providers", "memory", "safety", "cognition", "persona", "cluster", "assembly", "composition", "general"},
        )

    def test_invalid_category_fixture_is_rejected(self):
        with self.assertRaises((ValueError, ChordParseError, ExpansionCategoryValidationError)):
            file_ir = IRBuilder().build_file_ir(parse_chord_file(str(EXPANSION_FIXTURES / "invalid" / "invalid_category.chord")))
            IRValidator().validate_file(file_ir)

    def test_invalid_name_fixture_is_rejected_by_loader_identity_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            target = stdlib_root / "expansions" / "general" / "invalid_name" / "1.0" / "invalid_name.chord"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(_read(EXPANSION_FIXTURES / "invalid" / "invalid_name.chord"))

            with self.assertRaises(Exception):
                StandardLibrary.load_all(StdlibRegistry(), base_path=stdlib_root)

    def test_invalid_version_fixture_is_rejected_by_loader_path_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            target = stdlib_root / "expansions" / "general" / "invalid_version" / "latest" / "invalid_version.chord"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(_read(EXPANSION_FIXTURES / "invalid" / "invalid_version.chord"))

            with self.assertRaises(ExpansionCategoryEnforcementError):
                StandardLibrary.load_all(StdlibRegistry(), base_path=stdlib_root)

    def test_legacy_uses_map_form_is_parsed_as_generic_field(self):
        file_ir = IRBuilder().build_file_ir(parse_chord_file(str(EXPANSION_FIXTURES / "invalid" / "invalid_block.chord")))
        expansion = next(iter(file_ir.expansions.values()))

        # Under the explicit map-key grammar, this legacy shape is treated as a plain map field,
        # not as a structured expansion dependency entry.
        self.assertEqual(expansion.uses, [])
        self.assertEqual(expansion.fields["key"], StringIR("uses"))
        self.assertEqual(expansion.fields["value"], MapIR(entries={"general": StringIR("MissingVersion")}))

    def test_expansion_ir_structure_and_uses_extraction(self):
        file_ir = IRBuilder().build_file_ir(parse_chord_file(str(EXPANSION_FIXTURES / "valid" / "general_defaults.chord")))
        expansion = next(iter(file_ir.expansions.values()))

        self.assertEqual(expansion.category, "general")
        self.assertEqual(expansion.name, "GeneralDefaults")
        self.assertEqual(expansion.version, "1.0")
        self.assertEqual(expansion.fields["key"], StringIR("provider"))
        self.assertEqual(expansion.fields["value"], StringIR("openai"))
        self.assertEqual(len(expansion.uses), 1)
        self.assertEqual(expansion.uses[0].category, "general")
        self.assertEqual(expansion.uses[0].name, "BaseDefaults")
        self.assertEqual(expansion.uses[0].alias, "base")

    def test_merge_semantics_scalar_map_list_remove_nested_and_conflict_detection(self):
        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.base@1.0",
            name="Base",
            category="general",
            fields={
                "style": StringIR("stdlib"),
                "memory": MapIR(entries={"scope": StringIR("team"), "cache": MapIR(entries={"enabled": StringIR("true")})}),
                "tags": ListIR([StringIR("beta")]),
            },
            source="/repo/standard_library/expansions/general/base/1.0/base.chord",
        )
        _register_expansion(
            registry,
            key="expansions.general.override@1.0",
            name="Override",
            category="general",
            fields={
                "style": StringIR("workspace"),
                "memory": MapIR(entries={"cache": MapIR(entries={"ttl": StringIR("5m")})}),
                "tags": MapIR(entries={"_remove": ListIR([StringIR("beta")]), "_extend": ListIR([StringIR("stable")])}),
            },
            source="/repo/workspace/expansions/general/override/1.0/override.chord",
        )
        merged = apply_expansions(_persona_effective({"tags": ListIR([StringIR("beta"), StringIR("alpha")])}), registry)

        self.assertEqual(merged.fields["style"], StringIR("workspace"))
        self.assertEqual(merged.fields["memory"].entries["scope"], StringIR("team"))
        self.assertEqual(merged.fields["memory"].entries["cache"].entries["ttl"], StringIR("5m"))
        self.assertEqual(merged.fields["tags"], ListIR([StringIR("alpha"), StringIR("stable")]))

        bad_registry = StdlibRegistry()
        _register_expansion(
            bad_registry,
            key="expansions.general.bad@1.0",
            name="Bad",
            category="general",
            fields={"memory": MapIR(entries={"_remove": MapIR(entries={"bad": StringIR("x")})})},
            source="/repo/plugins/expansions/general/bad/1.0/bad.chord",
        )
        with self.assertRaises(ExpansionMergeError):
            apply_expansions(_persona_effective({"memory": MapIR(entries={"scope": StringIR("x")})}), bad_registry)

    def test_precedence_and_namespace_locking_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            stdlib_root = root / "standard_library"
            plugins_root = root / "plugins"
            workspace_root = root / "workspace"

            (stdlib_root / "expansions" / "general" / "locked_defaults" / "1.0").mkdir(parents=True, exist_ok=True)
            (stdlib_root / "expansions" / "general" / "locked_defaults" / "1.0" / "locked_defaults.chord").write_text(
                'expansion > general LockedDefaults@1.0 { description: "stdlib" }\n'
            )
            (plugins_root / "expansions" / "general" / "plugin_only" / "1.0").mkdir(parents=True, exist_ok=True)
            (plugins_root / "expansions" / "general" / "plugin_only" / "1.0" / "plugin_only.chord").write_text(
                'expansion > general PluginOnly@1.0 { description: "plugin" }\n'
            )
            (workspace_root / "expansions" / "general" / "workspace_only" / "1.0").mkdir(parents=True, exist_ok=True)
            (workspace_root / "expansions" / "general" / "workspace_only" / "1.0" / "workspace_only.chord").write_text(
                'expansion > general WorkspaceOnly@1.0 { description: "workspace" }\n'
            )
            (workspace_root / "expansions" / "general" / "plugin_only" / "1.0").mkdir(parents=True, exist_ok=True)
            (workspace_root / "expansions" / "general" / "plugin_only" / "1.0" / "plugin_only.chord").write_text(
                'expansion > general PluginOnly@1.0 { description: "workspace override" }\n'
            )

            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=stdlib_root)
            self.assertIsNotNone(registry.get_expansion("expansions.general.LockedDefaults@1.0"))
            StandardLibrary.load_plugins(registry, plugins_path=plugins_root, stdlib_path=stdlib_root)
            self.assertIsNotNone(registry.get_expansion("expansions.general.PluginOnly@1.0"))
            StandardLibrary.load_workspace(registry, workspace_path=workspace_root, stdlib_path=stdlib_root)
            self.assertEqual(registry.get_expansion("expansions.general.PluginOnly@1.0").fields["key"].value, "description")
            self.assertEqual(registry.get_expansion("expansions.general.PluginOnly@1.0").fields["value"].value, "workspace override")

            bad_plugin_root = root / "plugins_bad"
            (bad_plugin_root / "expansions" / "general" / "locked_defaults" / "1.0").mkdir(parents=True, exist_ok=True)
            (bad_plugin_root / "expansions" / "general" / "locked_defaults" / "1.0" / "locked_defaults.chord").write_text(
                'expansion > general LockedDefaults@1.0 { description: "bad plugin" }\n'
            )
            locked_plugin_registry = StdlibRegistry()
            StandardLibrary.load_all(locked_plugin_registry, base_path=stdlib_root)
            with self.assertRaises(PluginNamespaceProtectedError):
                StandardLibrary.load_plugins(locked_plugin_registry, plugins_path=bad_plugin_root, stdlib_path=stdlib_root)

            bad_workspace_root = root / "workspace_bad"
            (bad_workspace_root / "expansions" / "general" / "locked_defaults" / "1.0").mkdir(parents=True, exist_ok=True)
            (bad_workspace_root / "expansions" / "general" / "locked_defaults" / "1.0" / "locked_defaults.chord").write_text(
                'expansion > general LockedDefaults@1.0 { description: "bad workspace" }\n'
            )
            locked_registry = StdlibRegistry()
            StandardLibrary.load_all(locked_registry, base_path=stdlib_root)
            with self.assertRaises(WorkspaceNamespaceProtectedError):
                StandardLibrary.load_workspace(locked_registry, workspace_path=bad_workspace_root, stdlib_path=stdlib_root)

    def test_composition_and_cycle_detection(self):
        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.base@1.0",
            name="Base",
            category="general",
            fields={"provider": StringIR("openai")},
            source="/repo/standard_library/expansions/general/base/1.0/base.chord",
        )
        _register_expansion(
            registry,
            key="expansions.general.mid@1.0",
            name="Mid",
            category="general",
            fields={"tone": StringIR("balanced")},
            source="/repo/plugins/expansions/general/mid/1.0/mid.chord",
            uses=[ExpansionDependencyIR(category="general", name="Base", version="1.0")],
        )
        _register_expansion(
            registry,
            key="expansions.general.top@1.0",
            name="Top",
            category="general",
            fields={"style": StringIR("precise")},
            source="/repo/workspace/expansions/general/top/1.0/top.chord",
            uses=[ExpansionDependencyIR(category="general", name="Mid", version="1.0")],
        )
        merged = apply_expansions(_persona_effective(), registry)
        self.assertEqual(merged.fields["provider"], StringIR("openai"))
        self.assertEqual(merged.fields["tone"], StringIR("balanced"))
        self.assertEqual(merged.fields["style"], StringIR("precise"))

        cycle_registry = StdlibRegistry()
        _register_expansion(
            cycle_registry,
            key="expansions.general.a@1.0",
            name="A",
            category="general",
            fields={"a": StringIR("a")},
            source="/repo/plugins/expansions/general/a/1.0/a.chord",
            uses=[ExpansionDependencyIR(category="general", name="B", version="1.0")],
        )
        _register_expansion(
            cycle_registry,
            key="expansions.general.b@1.0",
            name="B",
            category="general",
            fields={"b": StringIR("b")},
            source="/repo/plugins/expansions/general/b/1.0/b.chord",
            uses=[ExpansionDependencyIR(category="general", name="A", version="1.0")],
        )
        with self.assertRaises(ExpansionCycleError):
            apply_expansions(_persona_effective(), cycle_registry)

    def test_minor_to_major_upgrade_and_emitters_from_fixtures(self):
        persona_file_ir = IRBuilder().build_file_ir(parse_chord_file(str(MINOR_FIXTURES / "minimal_persona.chord")))
        persona_ir = next(iter(persona_file_ir.personas.values()))

        registry = StdlibRegistry()
        _register_expansion(
            registry,
            key="expansions.general.persona_defaults@1.0",
            name="PersonaDefaults",
            category="general",
            fields={
                "provider": StringIR("openai"),
                "memory": MapIR(entries={"scope": StringIR("session")}),
                "safety": MapIR(entries={"deny": ListIR([StringIR("violence")])}),
            },
            source="/repo/standard_library/expansions/general/persona_defaults/1.0/persona_defaults.chord",
        )

        with self.assertRaises(GovernanceValidationError):
            upgrade_minor_to_major(persona_ir, registry)

    def test_import_graph_behavior_detects_expansion_cycles(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            a = root / "expansions" / "general" / "a" / "1.0" / "a.chord"
            b = root / "expansions" / "general" / "b" / "1.0" / "b.chord"
            a.parent.mkdir(parents=True, exist_ok=True)
            b.parent.mkdir(parents=True, exist_ok=True)
            a.write_text('expansion > general A@1.0 { uses { general B@1.0 } }\n')
            b.write_text('expansion > general B@1.0 { uses { general A@1.0 } }\n')

            with self.assertRaises(ImportGraphValidationError):
                validate_standard_library_import_graph(root)
