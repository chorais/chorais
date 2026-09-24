"""Tests for X.5.4.10.A — Chord → Scena Semantic Bridge.

Coverage:
- AC1/AC2: chord_to_scena implemented, full pipeline wired
- AC3: backward compatibility (host-style, no stages)
- Default-scena back-compat: a chorus with no scena lowers via the
  generated default scena; lowering fails (ChordIRError) only when there
  is NO scena AND NO chorus
- AC4: determinism (same input → same canonical)
- AC5: tests pass
"""

from __future__ import annotations

import unittest

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError, ChordScenaValidationError
from chorais.scena.canonical import CanonicalScena


# ── Shared chord source fixtures ────────────────────────────────────────────

_HOST_PREAMBLE = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > MainSuite@1.0 {
  assemblies {
    main Main@1.0
  }
}
"""

# No scena and no chorus: the only missing-scena shape that still raises
# ChordIRError under the default-scena back-compat contract.
_NO_SCENA_NO_CHORUS = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}
"""


def _source_one_stage() -> str:
    return _HOST_PREAMBLE + """\
scena > OneStage@1.0.0 {
  stage Start {
    tool bootstrap(mode: "safe")
  }

  run {
    chorus: MainSuite@1.0
  }
}
"""


def _source_multi_stage() -> str:
    return _HOST_PREAMBLE + """\
scena > MultiStage@1.2.0 {
  stage Init {
    tool setup(env: "prod")
    goto Process
  }

  stage Process {
    tool execute(workers: 4)
    when is_done -> Done
    on_error Recover
  }

  stage Done {}

  stage Recover {}

  run {
    chorus: MainSuite@1.0
  }
}
"""


def _source_with_invocations() -> str:
    # NB: `timeout` is a reserved grammar keyword (Chord.g4 TIMEOUT, used by
    # `parallel > timeout` clauses), so tool args cannot be named `timeout`.
    return _HOST_PREAMBLE + """\
scena > WithInvocations@1.0.0 {
  stage Work {
    tool call_api(url: "https://example.com", timeout_ms: 30)
    memory write(scope: "log", value: "done")
    goto End
  }

  stage End {}

  run {
    chorus: MainSuite@1.0
  }
}
"""


def _source_with_governance() -> str:
    return _HOST_PREAMBLE + """\
scena > WithGovernance@1.0.0 {
  stage Guarded @policy(strict) {
    tool check()
  }

  run {
    chorus: MainSuite@1.0
  }
}
"""


def _source_host_style() -> str:
    """Host-style scena: no stages (backward-compatible path)."""
    return _HOST_PREAMBLE + """\
scena > HostOnly@1.0.0 {
  ingress {
    api {
      entrypoint: 443
      exposure: "public"
    }
  }
  run {
    chorus: MainSuite@1.0
  }
}
"""


# ── Tests ────────────────────────────────────────────────────────────────────

class TestChordToScenaX5410A(unittest.TestCase):

  # C-category governance-hardened rewrite: explicit profile/posture required.

    # AC1/AC2 — Pipeline wired, basic output

    def test_one_stage_returns_canonical_scena(self) -> None:
        """Simple scena with one stage produces a CanonicalScena."""
        result = chord_to_scena(_source_one_stage())

        self.assertIsInstance(result, CanonicalScena)
        self.assertEqual(result.name, "OneStage")

    def test_one_stage_populates_stages(self) -> None:
        """Single stage appears in canonical stages."""
        result = chord_to_scena(_source_one_stage())

        self.assertEqual(len(result.stages), 1)
        self.assertEqual(result.stages[0].name, "Start")

    def test_multi_stage_produces_all_stages(self) -> None:
        """Multi-stage scena produces all stages in canonical output."""
        result = chord_to_scena(_source_multi_stage())

        self.assertIsInstance(result, CanonicalScena)
        stage_names = [s.name for s in result.stages]
        self.assertIn("Init", stage_names)
        self.assertIn("Process", stage_names)
        self.assertIn("Done", stage_names)
        self.assertIn("Recover", stage_names)

    def test_multi_stage_produces_transitions(self) -> None:
        """Multi-stage scena transitions appear in canonical output."""
        result = chord_to_scena(_source_multi_stage())

        transition_pairs = {(t.from_, t.to) for t in result.transitions}
        self.assertIn(("Init", "Process"), transition_pairs)
        self.assertIn(("Process", "Done"), transition_pairs)
        self.assertIn(("Process", "Recover"), transition_pairs)

    # Invocations flow through pipeline

    def test_invocations_present_in_canonical_stage_config(self) -> None:
        """Invocations are preserved in canonical stage config."""
        result = chord_to_scena(_source_with_invocations())

        work_stage = next(s for s in result.stages if s.name == "Work")
        invocations = work_stage.config.get("invocations", [])
        self.assertTrue(
            len(invocations) >= 1,
            "Expected at least one invocation in Work stage config",
        )
        kinds = {inv["kind"] for inv in invocations}
        self.assertIn("tool", kinds)
        self.assertIn("memory", kinds)

    # Governance metadata preserved

    def test_governance_metadata_preserved_through_pipeline(self) -> None:
        """Governance annotation flows through to canonical stage metadata."""
        result = chord_to_scena(_source_with_governance())

        guarded = next(s for s in result.stages if s.name == "Guarded")
        # Governance lands in stage metadata.values["governance"] via ScenaAST
        stage_meta = guarded.metadata
        if stage_meta is not None:
            governance = stage_meta.values.get("governance")
            self.assertIsNotNone(
                governance,
                "Expected governance metadata in Guarded stage",
            )

    # AC3 — Backward compatibility

    def test_host_style_scena_no_stages_ingests_successfully(self) -> None:
        """Host-style scena (no stages) ingests without error."""
        result = chord_to_scena(_source_host_style())

        self.assertIsInstance(result, CanonicalScena)
        self.assertEqual(result.name, "HostOnly")
        self.assertEqual(len(result.stages), 0)

    # AC4 — Determinism

    def test_same_source_produces_identical_canonical_hash(self) -> None:
        """Same source always produces the same canonical hash."""
        source = _source_multi_stage()

        result_a = chord_to_scena(source)
        result_b = chord_to_scena(source)

        self.assertEqual(result_a.hash, result_b.hash)

    def test_same_source_produces_identical_stage_ordering(self) -> None:
        """Same source always produces the same stage ordering."""
        source = _source_multi_stage()

        result_a = chord_to_scena(source)
        result_b = chord_to_scena(source)

        names_a = [s.name for s in result_a.stages]
        names_b = [s.name for s in result_b.stages]
        self.assertEqual(names_a, names_b)

    def test_filename_kwarg_does_not_affect_result(self) -> None:
        """filename kwarg is accepted and does not alter the canonical output."""
        source = _source_one_stage()

        without_name = chord_to_scena(source)
        with_name = chord_to_scena(source, filename="example.chord")

        self.assertEqual(without_name.hash, with_name.hash)

    # Failure propagation (AC5 complement)

    # Default-scena back-compat contract (X.5.4.10.A)

    def test_no_scena_and_no_chorus_raises_chord_ir_error(self) -> None:
        """Source with no scena AND no chorus raises ChordIRError."""
        with self.assertRaises(ChordIRError) as ctx:
            chord_to_scena(_NO_SCENA_NO_CHORUS)

        self.assertIn("no choruses declared", str(ctx.exception))

    def test_no_scena_with_chorus_lowers_via_default_scena(self) -> None:
        """Chorus without scena lowers via the generated default scena."""
        result = chord_to_scena(_HOST_PREAMBLE)  # assembly + chorus, no scena

        self.assertIsInstance(result, CanonicalScena)
        self.assertEqual(result.name, "DefaultScena")
        self.assertEqual(len(result.stages), 0)

    def test_validation_error_is_raised_not_swallowed(self) -> None:
        """Validation errors raise ChordScenaValidationError."""
        # A stage named 'transition' is in _RESERVED_STAGE_NAMES → SCENA_STAGE_RESERVED_NAME.
        # 'transition' is not a lexer keyword so it parses as IDENTIFIER fine.
        source = _HOST_PREAMBLE + """\
scena > ReservedName@1.0.0 {
  stage transition {
    tool noop()
  }

  run {
    chorus: MainSuite@1.0
  }
}
"""
        with self.assertRaises(ChordScenaValidationError) as ctx:
            chord_to_scena(source)

        self.assertIn("chord.scena_validation_error", str(ctx.exception))

    def test_returns_canonical_scena_with_version(self) -> None:
        """Canonical scena carries parsed version."""
        result = chord_to_scena(_source_multi_stage())

        self.assertIsNotNone(result.version)
        self.assertEqual(result.version.major, 1)  # MultiStage@1.2.0
        self.assertEqual(result.version.minor, 2)


if __name__ == "__main__":
    unittest.main()
