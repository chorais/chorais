"""Full end-to-end scena integration tests across all pipelines.

This suite validates the full scena pipeline:
parse -> AST -> IR -> Effective IR -> validator -> emitter -> dependency checks.
"""

from __future__ import annotations

import unittest
from dataclasses import dataclass
from pathlib import Path

from chord.emitter import emit_scena
from chord.expansion.engine import apply_expansions
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ExpansionIR, MapIR, NumberIR, StringIR
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_file, parse_chord_text
from chord.stdlib.loader import StdlibRegistry


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


@dataclass
class _ScenaRegistry:
    choruses: dict[str, object]
    registry_entries: dict[str, object] | None = None

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return dict(self.registry_entries or {})


def _load_ast(name: str) -> dict:
    return parse_chord_file(str(FIXTURES / name))


def _load_file_ir(name: str):
    return IRBuilder().build_file_ir(_load_ast(name))


def _first_scena(file_ir):
    return next(iter(file_ir.scenas.values()))


class TestScenaFullIntegration(unittest.TestCase):
    def test_full_scena_all_blocks_across_pipeline(self):
        # Parse -> AST
        ast = _load_ast("full.chord")
        scena_decl = next(d for d in ast["declarations"] if d.get("type") == "scena")
        self.assertEqual(scena_decl["name"]["name"], "FullHost")

        # AST -> IR
        file_ir = IRBuilder().build_file_ir(ast)
        scena_ir = _first_scena(file_ir)
        self.assertEqual(scena_ir.name, "FullHost")
        self.assertEqual(scena_ir.version, "1.0")

        # IR -> Effective IR
        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir,
            _ScenaRegistry(choruses=file_ir.choruses),
        )
        self.assertIn("compute", effective.resources.categories)
        self.assertIn("llm", effective.providers.values)
        self.assertIn("backend", effective.memory.values)
        self.assertIn("policy", effective.safety.values)
        self.assertIn("api", effective.ingress.entries)
        self.assertIn("personas", effective.allow.patterns)
        self.assertIn("personas", effective.deny.patterns)
        self.assertIn("overlay_path", effective.registry.entries)

        # Validate IR
        IRValidator().validate_file(file_ir)

        # Emit canonical
        emitted = emit_scena(scena_ir)
        self.assertIn("scena > FullHost@1.0", emitted)
        self.assertIn("run {", emitted)

        # Dependency checks (scena -> chorus -> assembly)
        chorus_key = f"{scena_ir.run.name}@{scena_ir.run.version}"
        self.assertIn(chorus_key, file_ir.choruses)
        self.assertGreater(len(file_ir.assemblies), 0)

    def test_scena_with_expansions_full_pipeline(self):
        file_ir = _load_file_ir("full.chord")
        scena_ir = _first_scena(file_ir)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir,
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
                    "resources": MapIR(entries={"compute": MapIR(entries={"threads": NumberIR(16)})}),
                    "registry": MapIR(entries={"overlay_path": StringIR("overlays/base")}),
                },
                uses=[],
            ),
            Path("/repo/standard_library/expansions/general/scena-base/1.0/scena-base.chord"),
        )

        expanded = apply_expansions(effective, registry)

        self.assertEqual(expanded.resources.categories["compute"].entries["threads"], NumberIR(16))
        # scena-local registry overlay should win over expansion default
        self.assertEqual(expanded.registry.entries["overlay_path"], StringIR("overlays/team-alpha"))

    def test_scena_with_registry_overlays_full_pipeline(self):
        file_ir = _load_file_ir("registry.chord")
        scena_ir = _first_scena(file_ir)

        IRValidator().validate_file(file_ir)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir,
            _ScenaRegistry(choruses=file_ir.choruses),
        )

        self.assertIn("overlay_path", effective.registry.entries)
        self.assertIn("plugin_root", effective.registry.entries)

        emitted = emit_scena(scena_ir)
        self.assertIn('overlay_path: "overlays/team-alpha"', emitted)

    def test_scena_with_allow_deny_filtering_full_pipeline(self):
        ast = _load_ast("allow_deny.chord")
        scena_decl = next(d for d in ast["declarations"] if d.get("type") == "scena")
        section_names = [next(iter(section)) for section in scena_decl["body"]]
        self.assertIn("allow", section_names)
        self.assertIn("deny", section_names)

        file_ir = IRBuilder().build_file_ir(ast)
        scena_ir = _first_scena(file_ir)
        IRValidator().validate_file(file_ir)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir,
            _ScenaRegistry(choruses=file_ir.choruses),
        )
        self.assertIn("personas", effective.allow.patterns)
        self.assertIn("personas", effective.deny.patterns)

    def test_scena_referencing_chorus_with_assemblies_full_pipeline(self):
        file_ir = _load_file_ir("minimal.chord")
        scena_ir = _first_scena(file_ir)

        chorus_key = f"{scena_ir.run.name}@{scena_ir.run.version}"
        self.assertIn(chorus_key, file_ir.choruses)

        chorus = file_ir.choruses[chorus_key]
        self.assertGreater(len(chorus.assemblies), 0)
        self.assertGreater(len(file_ir.assemblies), 0)

        IRValidator().validate_file(file_ir)

        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir,
            _ScenaRegistry(choruses=file_ir.choruses),
        )
        self.assertEqual(effective.run.name, "MainSuite")
        self.assertEqual(effective.run.version, "1.0")

    def test_scena_canonical_round_trip_stable(self):
        original_file_ir = _load_file_ir("full.chord")
        original_scena = _first_scena(original_file_ir)

        emitted = emit_scena(original_scena)
        reparsed_ast = parse_chord_text(emitted)
        reparsed_file_ir = IRBuilder().build_file_ir(reparsed_ast)
        reparsed_scena = _first_scena(reparsed_file_ir)

        self.assertEqual(original_scena, reparsed_scena)
        self.assertEqual(emit_scena(reparsed_scena), emitted)

    def test_scena_dependency_graph_validation(self):
        file_ir = _load_file_ir("full.chord")
        scena_ir = _first_scena(file_ir)

        # Validate catches unresolved dependencies and confirms valid dependency graph.
        IRValidator().validate_file(file_ir)

        chorus_key = f"{scena_ir.run.name}@{scena_ir.run.version}"
        self.assertIn(chorus_key, file_ir.choruses)

        # Dependency edge presence: scena -> run chorus
        self.assertEqual(scena_ir.run.name, "MainSuite")
        self.assertEqual(scena_ir.run.version, "1.0")

    def test_full_pipeline_is_deterministic(self):
        file_ir = _load_file_ir("full.chord")
        scena_ir = _first_scena(file_ir)

        builder = EffectiveIRBuilder(file_ir)
        first_effective = builder.build_scena_effective_ir(scena_ir, _ScenaRegistry(choruses=file_ir.choruses))
        second_effective = builder.build_scena_effective_ir(scena_ir, _ScenaRegistry(choruses=file_ir.choruses))

        self.assertEqual(first_effective, second_effective)
        self.assertEqual(emit_scena(scena_ir), emit_scena(scena_ir))


if __name__ == "__main__":
    unittest.main()
