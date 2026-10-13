"""P4.5 — HITL-3 Chord Reference Corpus (Batch P).

Corpus regression suite for the tranche-representative Chord fixtures created
under Batch P P4.5 (ruling P-R8): one or more fixtures per Batch (L, M, N, O, P)
under tests/fixtures/hitl_3/reference_corpus/, each a representative working
example carrying a provenance note (tranche represented; capability
represented; expected parser/IR invariants).

For every fixture this suite runs the certified pipeline — parse -> file IR ->
IR validate -> effective IR build — mirroring
tests/unit/test_stdlib_regression_suite.py, then asserts the fixture's
provenance-declared invariants (the language-evolution sentinel discipline).

Bounds (P-R8): regression corpus assets only — no grammar changes and no
capability changes; the suite exercises the public parse/IR pipeline only.
"""

from __future__ import annotations

import copy
import re
import unittest
from pathlib import Path

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_file
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles

REPO_ROOT = Path(__file__).resolve().parents[1]
CORPUS_ROOT = REPO_ROOT / "tests" / "fixtures" / "hitl_3" / "reference_corpus"

BATCH_DIRS = ("batch_l", "batch_m", "batch_n", "batch_o", "batch_p")

INVARIANT_KEYS = (
    "personas",
    "clusters",
    "assemblies",
    "profiles",
    "postures",
    "expansions",
    "choruses",
    "scenas",
)

_INVARIANT_LINE = re.compile(r"//\s*invariant:\s*(.+)")
_INVARIANT_TOKEN = re.compile(
    r"\b(personas|clusters|assemblies|profiles|postures|expansions|choruses|scenas)=(\d+)\b"
)

# Representative working examples, not synthetic minimal snippets (P-R8).
_MIN_FIXTURE_LINES = 40

_PROVENANCE_REQUIRED_MARKERS = (
    "Tranche represented:",
    "Capability represented:",
    "Expected parser/IR invariants:",
)


def _batch_display_name(batch_dir: str) -> str:
    return f"Batch {batch_dir.removeprefix('batch_').upper()}"


def _declared_invariants(text: str) -> dict[str, int]:
    declared: dict[str, int] = {}
    for line_match in _INVARIANT_LINE.finditer(text):
        for token_match in _INVARIANT_TOKEN.finditer(line_match.group(1)):
            key, value = token_match.group(1), int(token_match.group(2))
            if key in declared and declared[key] != value:
                raise ValueError(
                    f"Contradictory invariant declaration for {key}: "
                    f"{declared[key]} vs {value}"
                )
            declared[key] = value
    missing = [key for key in INVARIANT_KEYS if key not in declared]
    if missing:
        raise ValueError(f"Missing invariant declarations: {missing}")
    return declared


class TestHitl3BatchP45ChordReferenceCorpus(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.corpus_root = CORPUS_ROOT
        cls.fixtures = sorted(cls.corpus_root.rglob("*.chord"))
        cls.fixture_text = {
            fixture: fixture.read_text(encoding="utf-8") for fixture in cls.fixtures
        }

    def test_corpus_layout_covers_every_directed_batch(self):
        present = sorted(
            p.name for p in self.corpus_root.iterdir() if p.is_dir()
        )
        self.assertEqual(
            present,
            sorted(BATCH_DIRS),
            "Reference corpus must contain exactly the directed Batch directories",
        )

        for batch_dir in BATCH_DIRS:
            batch_fixtures = [
                f for f in self.fixtures if f.parent.name == batch_dir
            ]
            with self.subTest(batch=batch_dir):
                self.assertGreaterEqual(
                    len(batch_fixtures),
                    1,
                    f"Directed Batch {batch_dir} has no chord fixture",
                )

    def test_every_fixture_is_a_representative_working_example(self):
        self.assertGreater(len(self.fixtures), 0, "No corpus fixtures discovered")

        for fixture in self.fixtures:
            with self.subTest(file=str(fixture.relative_to(REPO_ROOT))):
                line_count = len(self.fixture_text[fixture].splitlines())
                self.assertGreaterEqual(
                    line_count,
                    _MIN_FIXTURE_LINES,
                    f"Fixture {fixture.name} is a minimal snippet, not a "
                    f"representative working example ({line_count} lines)",
                )

    def test_every_fixture_carries_the_required_provenance_note(self):
        for fixture in self.fixtures:
            text = self.fixture_text[fixture]
            batch_dir = fixture.parent.name
            with self.subTest(file=str(fixture.relative_to(REPO_ROOT))):
                for marker in _PROVENANCE_REQUIRED_MARKERS:
                    self.assertIn(
                        marker,
                        text,
                        f"Fixture {fixture.name} provenance note is missing "
                        f"'{marker}'",
                    )

                tranche_section = text.split("Tranche represented:", 1)[1]
                tranche_section = tranche_section.split(
                    "Capability represented:", 1
                )[0]
                self.assertIn(
                    _batch_display_name(batch_dir),
                    tranche_section,
                    f"Fixture {fixture.name} sits under {batch_dir}/ but its "
                    f"provenance note does not declare "
                    f"'{_batch_display_name(batch_dir)}'",
                )

    def test_parse_ir_validate_effective_pipeline_for_every_fixture(self):
        for fixture in self.fixtures:
            rel_path = fixture.relative_to(REPO_ROOT)
            with self.subTest(file=str(rel_path)):
                try:
                    ast = parse_chord_file(str(fixture))
                except Exception as exc:
                    self.fail(f"Parse failed for {rel_path}: {exc}")
                self.assertEqual(
                    ast.get("type"),
                    "chord_file",
                    f"Parse did not yield a chord_file for {rel_path}",
                )

                try:
                    file_ir = IRBuilder().build_file_ir(ast)
                except Exception as exc:
                    self.fail(f"IR build failed for {rel_path}: {exc}")

                try:
                    IRValidator().validate_file(file_ir)
                except Exception as exc:
                    self.fail(f"IR validate failed for {rel_path}: {exc}")

                declared_count = len(file_ir.personas) + len(file_ir.clusters)
                self.assertGreater(
                    declared_count,
                    0,
                    f"No persona/cluster declarations found in {rel_path}",
                )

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
                        effective = effective_builder.build_effective_persona(
                            persona_ir
                        )
                        self.assertIsInstance(
                            effective.fields,
                            dict,
                            f"Effective persona fields must be dict for {rel_path}",
                        )
                    for cluster_ir in effective_ir.clusters.values():
                        effective = effective_builder.build_effective_cluster(
                            cluster_ir
                        )
                        self.assertIsInstance(
                            effective.fields,
                            dict,
                            f"Effective cluster fields must be dict for {rel_path}",
                        )
                except Exception as exc:
                    self.fail(f"Effective IR build failed for {rel_path}: {exc}")

    def test_provenance_declared_invariants_hold(self):
        entity_accessors = {
            "personas": lambda ir: ir.personas,
            "clusters": lambda ir: ir.clusters,
            "assemblies": lambda ir: ir.assemblies,
            "profiles": lambda ir: ir.profiles,
            "postures": lambda ir: ir.postures,
            "expansions": lambda ir: ir.expansions,
            "choruses": lambda ir: ir.choruses,
            "scenas": lambda ir: ir.scenas,
        }

        for fixture in self.fixtures:
            rel_path = fixture.relative_to(REPO_ROOT)
            with self.subTest(file=str(rel_path)):
                try:
                    declared = _declared_invariants(self.fixture_text[fixture])
                except ValueError as exc:
                    self.fail(f"Provenance invariants malformed for {rel_path}: {exc}")

                ast = parse_chord_file(str(fixture))
                file_ir = IRBuilder().build_file_ir(ast)

                for key in INVARIANT_KEYS:
                    actual = len(entity_accessors[key](file_ir))
                    self.assertEqual(
                        actual,
                        declared[key],
                        f"Invariant mismatch for {rel_path}: {key} "
                        f"declared={declared[key]} actual={actual}",
                    )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()