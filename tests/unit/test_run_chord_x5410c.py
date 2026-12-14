"""Tests for X.5.4.10.C — Public Bootstrap Entry Point."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from chord.bootstrap.run_chord import run_chord_file, run_chord_source
from chord.errors import (
    ChordCanonicalisationError,
    ChordExpansionError,
    ChordIRError,
    ChordParseError,
    ChordRuntimeError,
    ChordScenaValidationError,
)
from chorais.scena.canonical import (
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
    CanonicalVersion,
)


_PREAMBLE = """\
profile chorais@1.0 {
    posture: "chorais@1.0.0"
    compatibility: { postures ["chorais@1.0.0"] }
}

assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}
"""


def _one_stage_source() -> str:
    return _PREAMBLE + """\
scena > OneStage@1.0.0 {
  stage Start {
    tool bootstrap(mode: "safe")
  }

  run {
    chorus: Suite@1.0
  }
}
"""


def _multi_stage_source() -> str:
    return _PREAMBLE + """\
scena > Multi@1.0.0 {
    stage Init {
        tool setup(env: "prod")
        goto Process
    }
    stage Process {
        tool execute(workers: 4)
        when is_done -> Done
    }
  stage Done {}

  run {
    chorus: Suite@1.0
  }
}
"""


def _host_style_source() -> str:
    return _PREAMBLE + """\
scena > HostStyle@1.0.0 {
  run {
    chorus: Suite@1.0
  }
}
"""


def _source_with_tool_and_memory() -> str:
    return _PREAMBLE + """\
scena > ToolMemory@1.0.0 {
  stage Work {
    tool call_api(url: "https://example.com")
    memory recall(scope: "short_term")
  }

  run {
    chorus: Suite@1.0
  }
}
"""


def _canonical_with_governance() -> CanonicalScena:
    return CanonicalScena(
        name="Gov",
        scena_id="scena_Gov",
        version=CanonicalVersion(1, 0, 0),
        stages=(
            CanonicalStage(
                id="stage_Start",
                name="Start",
                type="custom",
                config={},
                index=0,
                origin=CanonicalOrigin("ast"),
            ),
        ),
        transitions=(),
        metadata=CanonicalMetadata(
            values={
                "governance": {
                    "profile_id": "strict",
                    "max_stages_executed": 10,
                }
            }
        ),
    )


class TestRunChordHappyPaths(unittest.TestCase):

    # C-category governance-hardened rewrite: explicit profile/posture required.

    def test_run_chord_source_one_stage(self) -> None:
        result = run_chord_source(_one_stage_source())
        self.assertIn(result.status, {"terminated", "success"})
        self.assertIsNotNone(result.termination_reason)

    def test_run_chord_source_multi_stage(self) -> None:
        # WS-1 EBC-1 loudness (recorded expectation break, batch I-13):
        # Init/Process declare executable invocations that the bootstrap
        # loop does not live-execute, so the run must fail loudly
        # (runtime.stage.invocations_unexecuted) rather than silently
        # succeed.  Structural coverage is preserved: the multi-stage
        # composition reaches the runtime and executes >= 1 stage.
        result = run_chord_source(_multi_stage_source())
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "unhandled_error")
        codes = {
            (getattr(e, "code", None) or e.get("code"))
            for e in result.canonical_errors
        }
        self.assertEqual(codes, {"runtime.stage.invocations_unexecuted"})
        self.assertGreaterEqual(result.observability_report.total_stages_executed, 1)

    def test_run_chord_source_tool_memory_invocations(self) -> None:
        result = run_chord_source(_source_with_tool_and_memory())
        self.assertIn(result.status, {"terminated", "success"})

    def test_run_chord_source_with_governance_metadata(self) -> None:
        with patch("chord.bootstrap.run_chord.chord_to_scena", return_value=_canonical_with_governance()):
            result = run_chord_source("scena > ignored@1.0.0 { run { chorus: Suite@1.0 } }")
        self.assertIn(result.status, {"terminated", "success"})

    def test_run_chord_file_reads_and_executes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            file_path = Path(td) / "sample.chord"
            file_path.write_text(_one_stage_source(), encoding="utf-8")
            result = run_chord_file(str(file_path))
        self.assertIn(result.status, {"terminated", "success"})


class TestRunChordDeterminism(unittest.TestCase):

    def test_same_source_produces_same_result_shape(self) -> None:
        source = _multi_stage_source()
        a = run_chord_source(source)
        b = run_chord_source(source)

        self.assertEqual(a.status, b.status)
        self.assertEqual(a.final_stage_id, b.final_stage_id)
        self.assertEqual(a.termination_reason, b.termination_reason)
        self.assertEqual(a.accumulated_outputs, b.accumulated_outputs)
        self.assertEqual(a.memory_deltas, b.memory_deltas)
        self.assertEqual(len(a.trace), len(b.trace))

    def test_same_file_produces_same_result_shape(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            file_path = Path(td) / "deterministic.chord"
            file_path.write_text(_multi_stage_source(), encoding="utf-8")
            a = run_chord_file(str(file_path))
            b = run_chord_file(str(file_path))

        self.assertEqual(a.status, b.status)
        self.assertEqual(a.final_stage_id, b.final_stage_id)
        self.assertEqual(a.termination_reason, b.termination_reason)


class TestRunChordBackwardCompatibility(unittest.TestCase):

    def test_host_style_scena_executes_with_default_stages(self) -> None:
        """Host-style scenas (no explicit stages) now synthesize default stages.
        
        Previously returned 'host_style_no_stages' trivial result.
        Now synthesizes Start -> End stages and executes normally.
        """
        result = run_chord_source(_host_style_source())
        self.assertEqual(result.status, "terminated")
        # Synthesized default stages now execute instead of returning trivial result
        self.assertIn(result.termination_reason, ("normal_no_transitions", "completed"))
        # Execution should be non-trivial (at least Stage Start attempted)
        self.assertIsNotNone(result.observability_report)


class TestRunChordErrorPropagation(unittest.TestCase):

    def test_parse_error_surfaces_as_canonical(self) -> None:
        with patch(
            "chord.bootstrap.run_chord.chord_to_scena",
            side_effect=ChordParseError("bad parse"),
        ):
            with self.assertRaises(ChordParseError):
                run_chord_source("broken")

    def test_ir_error_surfaces_as_canonical(self) -> None:
        with patch(
            "chord.bootstrap.run_chord.chord_to_scena",
            side_effect=ChordIRError("ir fail"),
        ):
            with self.assertRaises(ChordIRError):
                run_chord_source("broken")

    def test_validation_error_surfaces_as_canonical(self) -> None:
        with patch(
            "chord.bootstrap.run_chord.chord_to_scena",
            side_effect=ChordScenaValidationError("validation fail"),
        ):
            with self.assertRaises(ChordScenaValidationError):
                run_chord_source("broken")

    def test_expansion_error_surfaces_as_canonical(self) -> None:
        with patch(
            "chord.bootstrap.run_chord.chord_to_scena",
            side_effect=ChordExpansionError("expansion fail"),
        ):
            with self.assertRaises(ChordExpansionError):
                run_chord_source("broken")

    def test_canonicalisation_error_surfaces_as_canonical(self) -> None:
        with patch(
            "chord.bootstrap.run_chord.chord_to_scena",
            side_effect=ChordCanonicalisationError("canonical fail"),
        ):
            with self.assertRaises(ChordCanonicalisationError):
                run_chord_source("broken")

    def test_runtime_error_wrapped_as_chord_runtime_error(self) -> None:
        with patch(
            "chord.bootstrap.run_chord.DefaultRuntimeLoop.run",
            side_effect=RuntimeError("runtime exploded"),
        ):
            with self.assertRaises(ChordRuntimeError) as ctx:
                run_chord_source(_one_stage_source(), filename="x.chord")

        self.assertEqual(ctx.exception.code, "chord.runtime_error")
        self.assertIn("runtime exploded", ctx.exception.message)
        self.assertEqual(ctx.exception.filename, "x.chord")
        self.assertIsInstance(ctx.exception.underlying, RuntimeError)


if __name__ == "__main__":
    unittest.main()
