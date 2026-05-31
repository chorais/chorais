from __future__ import annotations

import unittest
from dataclasses import dataclass
from pathlib import Path

from chord.expansion.engine import apply_expansions
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder, EffectiveIRBuilderError
from chord.ir.types import ExpansionIR, MapIR, NumberIR, ScenaEffectiveIR, StringIR
from chord.parser.ast import parse_chord_file
from chord.stdlib.loader import StdlibRegistry


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


def _load_file_ir(name: str):
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


def _first_scena(file_ir):
    return next(iter(file_ir.scenas.values()))


@dataclass
class _ScenaRegistry:
    choruses: dict[str, object]
    registry_entries: dict[str, object] | None = None

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return dict(self.registry_entries or {})


class TestScenaEffectiveIR(unittest.TestCase):
    def test_minimal_fixture_builds_scena_effective_ir(self):
        file_ir = _load_file_ir("minimal.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIsInstance(effective, ScenaEffectiveIR)
        self.assertEqual(effective.name, "MinimalHost")
        self.assertEqual(effective.run.name, "MainSuite")
        self.assertEqual(effective.run.version, "1.0")

    def test_full_fixture_builds_all_effective_blocks(self):
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertIn("compute", effective.resources.categories)
        self.assertIn("llm", effective.providers.values)
        self.assertIn("backend", effective.memory.values)
        self.assertIn("policy", effective.safety.values)
        self.assertIn("api", effective.ingress.entries)
        self.assertIn("personas", effective.allow.patterns)
        self.assertIn("personas", effective.deny.patterns)
        self.assertIn("overlay_path", effective.registry.entries)
        self.assertIn("owner", effective.metadata)

    def test_effective_builder_does_not_mutate_source_scena(self):
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)
        effective.resources.categories["compute"].entries["cores"] = NumberIR(999)

        self.assertEqual(scena.resources.categories["compute"].entries["cores"], NumberIR(4))

    def test_effective_builder_is_deterministic_for_same_input(self):
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        registry = _ScenaRegistry(choruses=file_ir.choruses)

        first = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)
        second = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, registry)

        self.assertEqual(first, second)
        self.assertEqual(
            list(first.resources.categories.keys()),
            ["compute", "memory", "custom.accel"],
        )
        self.assertEqual(list(first.ingress.entries.keys()), ["api"])

    def test_expansions_apply_to_scena_effective_blocks(self):
        file_ir = _load_file_ir("full.chord")
        scena = _first_scena(file_ir)
        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena,
            _ScenaRegistry(choruses=file_ir.choruses),
        )

        registry = StdlibRegistry()
        registry.register_expansion(
            "expansions.general.scena-base@1.0",
            ExpansionIR(
                name="ScenaBase",
                version="1.0",
                category="general",
                fields={
                    "registry": MapIR(entries={"overlay_path": StringIR("overlays/base")}),
                    "resources": MapIR(
                        entries={"compute": MapIR(entries={"threads": NumberIR(16)})}
                    ),
                },
                uses=[],
            ),
            Path("/repo/standard_library/expansions/general/scena-base/1.0/scena-base.chord"),
        )
        registry.register_expansion(
            "expansions.providers.scena-provider@1.0",
            ExpansionIR(
                name="ScenaProvider",
                version="1.0",
                category="providers",
                fields={
                    "providers": MapIR(
                        entries={"llm": MapIR(entries={"model": StringIR("gpt-4.1")})}
                    ),
                },
                uses=[],
            ),
            Path("/repo/workspace/expansions/providers/scena-provider/1.0/scena-provider.chord"),
        )

        expanded = apply_expansions(effective, registry)

        self.assertEqual(expanded.registry.entries["overlay_path"], StringIR("overlays/team-alpha"))
        self.assertEqual(
            expanded.resources.categories["compute"].entries["threads"],
            NumberIR(16),
        )
        llm_map = expanded.providers.values["llm"]
        self.assertIsInstance(llm_map, MapIR)
        self.assertEqual(llm_map.entries["model"], StringIR("gpt-4.1"))

    def test_registry_overlays_merge_without_dropping_existing_entries(self):
        file_ir = _load_file_ir("registry.chord")
        scena = _first_scena(file_ir)
        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena,
            _ScenaRegistry(choruses=file_ir.choruses),
        )

        registry = StdlibRegistry()
        registry.register_expansion(
            "expansions.general.overlay-merge@1.0",
            ExpansionIR(
                name="OverlayMerge",
                version="1.0",
                category="general",
                fields={
                    "registry": MapIR(entries={"cache_root": StringIR("cache/scena")}),
                },
                uses=[],
            ),
            Path("/repo/workspace/expansions/general/overlay-merge/1.0/overlay-merge.chord"),
        )

        expanded = apply_expansions(effective, registry)

        self.assertEqual(expanded.registry.entries["overlay_path"], StringIR("overlays/team-alpha"))
        self.assertEqual(expanded.registry.entries["plugin_root"], StringIR("plugins/common"))
        self.assertEqual(expanded.registry.entries["cache_root"], StringIR("cache/scena"))

    def test_unknown_run_chorus_raises_effective_builder_error(self):
        file_ir = _load_file_ir("minimal.chord")
        scena = _first_scena(file_ir)

        with self.assertRaises(EffectiveIRBuilderError):
            EffectiveIRBuilder(file_ir).build_scena_effective_ir(
                scena,
                _ScenaRegistry(choruses={}),
            )

    def test_registry_layer_entries_are_visible_to_effective_builder(self):
        file_ir = _load_file_ir("registry.chord")
        scena = _first_scena(file_ir)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena,
            _ScenaRegistry(
                choruses=file_ir.choruses,
                registry_entries={
                    "overlay_path": StringIR("overlays/lower"),
                    "cache_root": StringIR("cache/global"),
                },
            ),
        )

        self.assertEqual(effective.registry.entries["overlay_path"], StringIR("overlays/team-alpha"))
        self.assertEqual(effective.registry.entries["cache_root"], StringIR("cache/global"))


if __name__ == "__main__":
    unittest.main()
