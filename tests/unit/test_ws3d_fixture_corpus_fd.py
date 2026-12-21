"""WS3-D fixture-corpus conformance (FD fixtures, FD-AC-01..08).

Implements the mandatory fixture gate of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
§16 and addendum WS3-D-OUTPUT-01 §11.

Fixtures: tests/fixtures/runtime/ws3d/fd0[1-9]_*.chord, fd1[0-7]_*.chord

fd15–fd17 are the integrated-journey fixtures (ADDENDUM WS3-D-H2): fd15 is
slot-paired (its 'note' output pairs with the declared memory slot, so
lowering synthesizes the governed memory-write binding); fd16/fd17 carry
memory. references through declared WS3-C chains ('upper' and 'default')
and are intentionally NOT slot-paired (retrieval must not write).

Coverage:
- FD-AC-01 every fixture parses.
- FD-AC-02 every outputs-bearing fixture lowers through the canonical
  bootstrap lowering (chord_to_scena) and carries the ws3-d/d5/scena-outputs
  scena_outputs metadata.
- FD-AC-03 authored output names survive lowering in authored declaration
  order (CLI presentation input, OB-06/OB-18).
- FD-AC-04 every fixture is discovered by the chord-sanity checker.
- FD-AC-05 no intended fixture is silently skipped (exact file-set assertion).
- FD-AC-06 runtime-negative scenarios map to executable tests (WS3-D suite).
- FD-AC-07 System Probe execution evidence remains linked (probe scripts).
- FD-AC-08 the four lowering-negative fixtures fail loudly at the
  chord_to_scena bootstrap-lowering boundary with attributable diagnostics.

Layer note (ratified L1 boundary): output lowering is a bootstrap-layer
concern, so the sanity checker's expect-marker mechanism (parse / IR /
validation layers) does not apply to fd11–fd14; those fixtures round-trip
positively under chord-sanity-all and their negative behaviour is enforced
HERE, at the chord_to_scena layer. fd10 is a RUNTIME negative: it parses and
lowers and must fail explicitly at execution (out_b10 executable test).
Memory fixtures fd07–fd09 declare no outputs; their scena_outputs metadata
must therefore be absent (no-outputs path unchanged, golden-digest pinned).
"""

from __future__ import annotations

import unittest
from collections.abc import Mapping
from pathlib import Path

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.ir.builder import IRBuilder
from chord.ir.types import InterpolatedStringIR, InterpolationIR, ReferenceIR
from chord.parser.ast import parse_chord_file
from chord.tools.chord_sanity import ChordSanityChecker

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_FIXTURE_DIR = _PROJECT_ROOT / "tests" / "fixtures" / "runtime" / "ws3d"
_PROBE_DIR = (
    _PROJECT_ROOT
    / ".fugue"
    / "work"
    / "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01"
    / "probes"
)
_WS3D_SUITE = _PROJECT_ROOT / "tests" / "unit" / "test_ws3d_scena_output_realisation.py"

_METADATA_KEY = "scena_outputs"
_LOWERING_SCHEMA = "ws3-d/d5/scena-outputs"

# FD-AC-03: authored output names in authored declaration order per fixture.
# fd07–fd09 declare no outputs and are intentionally absent here.
_EXPECTED_OUTPUT_NAMES: dict[str, tuple[str, ...]] = {
    "fd01_scena_output_literal.chord": ("status_line",),
    "fd02_scena_output_multiple.chord": ("echoed", "source_note", "query_echo"),
    "fd03_scena_output_structured.chord": ("items",),
    "fd04_scena_output_join_selected.chord": ("selected",),
    "fd05_scena_output_transformed.chord": ("shout",),
    "fd06_memory_write_output_pairing.chord": ("note",),
    "fd10_missing_output_reference.chord": ("broken",),
    "fd15_journey_write.chord": ("note",),
    "fd16_journey_read.chord": ("restored",),
    "fd17_journey_refusal.chord": ("leaked",),
}

# fd06 and fd15 are the slot-pairing fixtures: their declared outputs pair
# with the declared memory slot 'note', so lowering synthesizes a
# memory-write binding. fd16/fd17 read-only: no pairing, no write.
_SLOT_PAIRED = {
    "fd06_memory_write_output_pairing.chord",
    "fd15_journey_write.chord",
}

# FD-AC-02 complement: memory fixtures declare no outputs, so the
# scena_outputs metadata key must NOT appear.
_NO_OUTPUTS = (
    "fd07_memory_read_transformed.chord",
    "fd08_memory_default_missing.chord",
    "fd09_memory_exists_check.chord",
)

# FD-AC-08: lowering-negative diagnostics, enforced at the chord_to_scena
# bootstrap-lowering layer (see module docstring layer note).
_NEGATIVE_LOWERING_FRAGMENTS: dict[str, str] = {
    "fd11_negative_nested_marker_output.chord": "nested reference inside a collection",
    "fd12_negative_terminal_stage_collision.chord": "already exists; refusing to clobber",
    "fd13_negative_metadata_clobber.chord": "refusing to clobber authored metadata",
    "fd14_negative_cyclic_no_sink.chord": "no sink stage (cyclic stage graph)",
}

# Memory references that must survive lowering with their declared
# transformation chain (FD-07/08/09 authoring contracts).
_EXPECTED_MEMORY_REFERENCES: dict[str, tuple[str, ...]] = {
    "fd07_memory_read_transformed.chord": ("memory", "session", "note"),
    "fd08_memory_default_missing.chord": ("memory", "session", "absent_key"),
    "fd09_memory_exists_check.chord": ("memory", "session", "note"),
    "fd16_journey_read.chord": ("memory", "session", "note"),
    "fd17_journey_refusal.chord": ("memory", "private", "stored_secret"),
}

_EXPECTED_MEMORY_FILTERS: dict[str, tuple[str, ...]] = {
    "fd07_memory_read_transformed.chord": ("upper",),
    "fd08_memory_default_missing.chord": ("default",),
    "fd09_memory_exists_check.chord": ("exists",),
    "fd16_journey_read.chord": ("upper",),
    "fd17_journey_refusal.chord": ("default",),
}

_ALL_FIXTURES = tuple(
    sorted(
        list(_EXPECTED_OUTPUT_NAMES)
        + list(_NO_OUTPUTS)
        + list(_NEGATIVE_LOWERING_FRAGMENTS)
    )
)


def _references_in(obj) -> list[tuple[str, ...]]:
    """All ReferenceIR paths reachable in a FileIR or scena object."""
    found: list[tuple[str, ...]] = []

    def walk(node) -> None:
        if isinstance(node, ReferenceIR):
            found.append(tuple(node.path))
        elif isinstance(node, InterpolationIR):
            walk(node.reference)
        elif isinstance(node, InterpolatedStringIR):
            for part in node.parts:
                walk(part)
        elif isinstance(node, Mapping):
            for value in node.values():
                walk(value)
        elif isinstance(node, (list, tuple)):
            for item in node:
                walk(item)
        elif hasattr(node, "__dataclass_fields__"):
            for field in node.__dataclass_fields__:
                walk(getattr(node, field))

    walk(obj)
    return found


def _filters_in(obj) -> dict[tuple[str, ...], list[str]]:
    """Authored filter names keyed by the reference they transform."""
    found: dict[tuple[str, ...], list[str]] = {}

    def walk(node) -> None:
        if isinstance(node, InterpolationIR):
            ref = tuple(node.reference.path)
            found.setdefault(ref, []).extend(fc.name for fc in (node.filters or []))
            walk(node.reference)
        elif isinstance(node, InterpolatedStringIR):
            for part in node.parts:
                walk(part)
        elif isinstance(node, Mapping):
            for value in node.values():
                walk(value)
        elif isinstance(node, (list, tuple)):
            for item in node:
                walk(item)
        elif hasattr(node, "__dataclass_fields__"):
            for field in node.__dataclass_fields__:
                walk(getattr(node, field))

    walk(obj)
    return found


class WS3DFixtureCorpusFDTest(unittest.TestCase):
    """FD-AC-01..08 conformance for the WS3-D fixture corpus."""

    # ── helpers ───────────────────────────────────────────────────────────

    def _fixture_names(self) -> list[str]:
        return sorted(p.name for p in _FIXTURE_DIR.glob("*.chord"))

    def _lower_file_ir(self, name: str):
        ast = parse_chord_file(str(_FIXTURE_DIR / name))
        return ast, IRBuilder().build_file_ir(ast)

    def _lower_canonical(self, name: str):
        """Lower through the canonical bootstrap path (chord_to_scena)."""
        source = (_FIXTURE_DIR / name).read_text()
        return chord_to_scena(source)

    def _outputs_metadata(self, canonical) -> dict:
        if canonical.metadata is None:
            return {}
        return canonical.metadata.values.get(_METADATA_KEY) or {}

    # ── FD-AC-01 / FD-AC-02 / FD-AC-03 / FD-AC-05 ─────────────────────────

    def test_fd_ac_01_02_03_05_fixtures_parse_lower_and_preserve_output_names(self) -> None:
        names = self._fixture_names()
        # FD-AC-05: exact file set — no intended fixture silently skipped.
        self.assertEqual(names, sorted(_ALL_FIXTURES))
        for name in names:
            with self.subTest(fixture=name):
                # FD-AC-01: every fixture (positives AND lowering-negatives)
                # must parse.
                self.assertIsNotNone(parse_chord_file(str(_FIXTURE_DIR / name)))
                if name in _NEGATIVE_LOWERING_FRAGMENTS:
                    continue  # negative behaviour asserted by FD-AC-08
                # FD-AC-02: canonical bootstrap lowering + metadata carriage.
                canonical = self._lower_canonical(name)
                self.assertIsNotNone(canonical)
                metadata = self._outputs_metadata(canonical)
                if name in _NO_OUTPUTS:
                    # No-outputs path: no scena_outputs metadata injected.
                    self.assertNotIn(_METADATA_KEY, canonical.metadata.values)
                    continue
                self.assertIn(_METADATA_KEY, canonical.metadata.values)
                self.assertEqual(metadata.get("schema"), _LOWERING_SCHEMA)
                self.assertEqual(metadata.get("terminal_stage"), "stage_ScenaOutputs")
                # FD-AC-03: authored names in authored order (tuple post-freeze).
                self.assertEqual(
                    tuple(metadata.get("names", ())),
                    _EXPECTED_OUTPUT_NAMES[name],
                    f"{name}: authored output order must survive lowering",
                )
                # Slot-pairing evidence: only fd06 synthesizes a memory write.
                memory_writes = metadata.get("memory_writes") or []
                self.assertEqual(
                    bool(memory_writes),
                    name in _SLOT_PAIRED,
                    f"{name}: memory-write evidence must match slot pairing",
                )

    def test_fd_memory_references_and_filters_survive_lowering(self) -> None:
        # fd07–fd09: the declared memory. reference lowers to a structured
        # reference path and the authored WS3-C filter chain survives.
        for name, expected_ref in _EXPECTED_MEMORY_REFERENCES.items():
            with self.subTest(fixture=name):
                _, file_ir = self._lower_file_ir(name)
                refs = _references_in(file_ir)
                self.assertIn(expected_ref, refs, f"{name}: memory reference must survive lowering")
                chains = _filters_in(file_ir)
                self.assertIn(expected_ref, chains)
                self.assertEqual(
                    tuple(chains[expected_ref]),
                    _EXPECTED_MEMORY_FILTERS[name],
                    f"{name}: authored filter chain must survive lowering",
                )

    # ── FD-AC-04 ──────────────────────────────────────────────────────────

    def test_fd_ac_04_sanity_checker_discovers_every_fixture(self) -> None:
        checker = ChordSanityChecker()
        checker.check_directory(_FIXTURE_DIR)
        summary = checker.get_summary()
        self.assertEqual(summary.files_failed, 0, checker.format_human_readable())
        self.assertEqual(summary.files_passed, len(_ALL_FIXTURES))

    # ── FD-AC-06 / FD-AC-07 ───────────────────────────────────────────────

    def test_fd_ac_06_runtime_negatives_have_executable_tests(self) -> None:
        ws3d_suite = _WS3D_SUITE.read_text()
        required_tests = (
            # fd10: missing output reference fails at execution (OUT-08/OUT-B10).
            "test_out_b10_missing_reference_fails_loud_no_output_stage",
            # Governance refusal never becomes a successful output value
            # (WS3-D4 safety rule; no authored governance syntax exists —
            # RC-WS3A-2 — so the refusal path is executor-level).
            "test_governance_refusal_never_becomes_output",
            # OB-G5/OB-G6: CLI presentation preserves failure integrity and
            # the no-outputs byte-identity contract.
            "test_ob_15_no_declared_outputs_byte_identical",
            "test_failures_when_terminal_stage_missing",
        )
        for test_name in required_tests:
            self.assertIn(f"def {test_name}", ws3d_suite, f"runtime-negative test {test_name} must exist")

    def test_fd_ac_07_system_probe_evidence_remains_linked(self) -> None:
        # SP-D / SP-OB evidence scripts recorded under the WS3-D work item.
        for probe in ("ws3d_p1p2_probe.py", "ws3d_ob_cli_probe.py"):
            self.assertTrue(
                (_PROBE_DIR / probe).is_file(),
                f"System Probe evidence script {probe} must remain linked",
            )
        # Fixtures trace to the existing probe provider (no plugin change).
        corpus = "\n".join((_FIXTURE_DIR / n).read_text() for n in _ALL_FIXTURES)
        self.assertIn("probe@0.1.0", corpus)
        self.assertIn("greet", corpus)

    # ── FD-AC-08 ──────────────────────────────────────────────────────────

    def test_fd_ac_08_lowering_negatives_fail_loud_at_bootstrap_layer(self) -> None:
        from chord.errors import ChordIRError

        for name, fragment in _NEGATIVE_LOWERING_FRAGMENTS.items():
            with self.subTest(fixture=name):
                # Parse must succeed (the fixture is a syntax-positive).
                self.assertIsNotNone(parse_chord_file(str(_FIXTURE_DIR / name)))
                with self.assertRaises(ChordIRError) as ctx:
                    self._lower_canonical(name)
                self.assertIn(
                    fragment,
                    str(ctx.exception),
                    f"{name}: diagnostic must be attributable",
                )


    # ── FD-AC-09 ──────────────────────────────────────────────────

    def test_fd_ac_09_no_unauthorised_parser_change(self) -> None:
        # The generated parser is an XM8-pinned surface (interim ledger
        # Row 4); equality here asserts no NEW parser change since the
        # authorised WS3-D Option B baseline (WS3-D-OUTPUT-ARCHITECTURE-
        # DETERMINATION-01 §5, canonical rebuild 2026-12-15; prior WS3-A
        # baseline 9d5ba6c2…).
        # Baseline moved 2026-12-17 under AUTHORITY-CHORAIS-MVP-ER-01-WS6C-
        # CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 §4.1
        # (M1 authorised stage-member alias suffix; parser regenerated via
        # scripts/rebuild_chord_parser.sh). Prior WS3-D baseline was dbaaa60f….
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-
        # LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 §6
        # (D2-L1 authorised consolidated grammar regeneration: strategy map key,
        # predicate-filtered uses, let, typed expressions, if/else, literal
        # bracket indexing; regenerated via scripts/rebuild_chord_parser.sh).
        # Prior WS6-C baseline was 720f1177….
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-
        # INDEXING-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-01 §6
        # (LE-M1 authorised computed-index grammar: 3-source reconciliation
        # spec/chord.ebnf → generator grammar_text → Chord.g4, strict pinned-
        # ANTLR regeneration via scripts/rebuild_chord_parser.sh; literal
        # ordinal indexing preserved).
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-IMMUTABLE-
        # DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01 §9
        # (LE-M2 authorised define-publication grammar: 3-source reconciliation
        # spec/chord.ebnf → generator grammar_text → Chord.g4, strict pinned-
        # ANTLR regeneration via scripts/rebuild_chord_parser.sh; let
        # semantics preserved byte-identically).
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-
        # ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01 §19
        # (LE-M3 authorised for-each/with grammar: 3-source reconciliation
        # spec/chord.ebnf → generator grammar_text → Chord.g4, strict pinned-
        # ANTLR regeneration via scripts/rebuild_chord_parser.sh; let and
        # define semantics preserved byte-identically).
        # Baseline moved under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-
        # ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01 §21 (LE-M4
        # authorised authored ERROR-stage anchor grammar: 3-source
        # reconciliation spec/chord.ebnf -> generator grammar_text ->
        # Chord.g4, strict pinned-ANTLR regeneration via
        # scripts/rebuild_chord_parser.sh; let/define/for-each/with
        # semantics preserved byte-identically).
        import hashlib

        parser_path = _PROJECT_ROOT / "chord" / "parser" / "generated" / "ChordParser.py"
        digest = hashlib.sha256(parser_path.read_bytes()).hexdigest()
        self.assertEqual(
            digest,
            "8602cb31eb6f383f4f734b89f80a4a69ea44cb621c346ee90621509b6e374ae4",
            "the pinned generated parser must remain unchanged since the WS-LE LE-M4 authored-error-stage regeneration",
        )


if __name__ == "__main__":
    unittest.main()
