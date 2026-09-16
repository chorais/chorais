"""Tests for default scena generation (backward compatibility).

When a Chord file doesn't have an explicit scena declaration, the system
should auto-generate a minimal default scena that runs the first chorus.

This enables backward compatibility with existing Chord files without
requiring manual updates to add explicit scena blocks.
"""

import unittest

from chord.bootstrap.chord_to_scena import _generate_default_scena, chord_to_scena
from chord.cli_helpers.linting import lint_chord_source
from chord.cli_helpers.pipeline import build_pipeline_artifacts
from chord.ir.builder import IRBuilder
from chord.parser.ast import parse_chord_text
from chord.test_runner.effective_ir_adapter import build_effective_ir


class TestDefaultScenaGeneration(unittest.TestCase):
    """Tests for _generate_default_scena function."""

    MINIMAL_CHORD_SOURCE = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition Worker@1.0 {
  description: "worker"
}

assembly Main@1.0 {
  description: "main assembly"
}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}
"""

    MULTI_CHORUS_CHORD_SOURCE = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > FirstChorus@1.0 {
  assemblies {}
}

chorus > SecondChorus@1.0 {
  assemblies {}
}
"""

    def test_default_scena_generated_for_empty_scenas_dict(self):
        """Default scena is generated when file_ir has no scenas."""
        ast = parse_chord_text(self.MINIMAL_CHORD_SOURCE)
        file_ir = IRBuilder().build_file_ir(ast)
        
        # Verify no scenas declared
        self.assertFalse(file_ir.scenas)
        
        # Generate default scena
        default_scena = _generate_default_scena(file_ir)
        
        # Verify generated scena
        self.assertEqual(default_scena.name, "DefaultScena")
        self.assertEqual(default_scena.version, "1.0")
        self.assertIsNotNone(default_scena.run)
        self.assertEqual(default_scena.run.name, "Suite")
        self.assertEqual(default_scena.run.version, "1.0")

    def test_default_scena_runs_first_chorus(self):
        """Default scena runs the first chorus in declaration order."""
        ast = parse_chord_text(self.MULTI_CHORUS_CHORD_SOURCE)
        file_ir = IRBuilder().build_file_ir(ast)
        
        default_scena = _generate_default_scena(file_ir)
        
        # Should run first chorus
        self.assertEqual(default_scena.run.name, "FirstChorus")
        self.assertEqual(default_scena.run.version, "1.0")

    def test_default_scena_raises_without_choruses(self):
        """ValueError raised if no choruses present."""
        chord_source = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
"""
        ast = parse_chord_text(chord_source)
        file_ir = IRBuilder().build_file_ir(ast)
        
        with self.assertRaises(ValueError) as ctx:
            _generate_default_scena(file_ir)
        
        self.assertIn("no choruses", str(ctx.exception))


class TestChordToScenaWithDefault(unittest.TestCase):
    """Tests for chord_to_scena with default scena generation."""

    MINIMAL_CHORD_NO_SCENA = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > Suite@1.0 {
  assemblies {}
}
"""

    def test_chord_to_scena_generates_default_when_missing(self):
        """chord_to_scena calls default generator for files without scena."""
        # Should generate default scena instead of raising
        canonical_scena = chord_to_scena(self.MINIMAL_CHORD_NO_SCENA)
        
        self.assertIsNotNone(canonical_scena)
        # The canonical scena is generated from the default scena
        self.assertEqual(canonical_scena.name, "DefaultScena")


class TestLintingWithDefault(unittest.TestCase):
    """Tests for linting with default scena generation."""

    MINIMAL_CHORD_NO_SCENA = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > Suite@1.0 {
  assemblies {}
}
"""

    def test_linting_accepts_chord_without_explicit_scena(self):
        """Linting succeeds for chord files without explicit scena."""
        result = lint_chord_source(self.MINIMAL_CHORD_NO_SCENA, filename="test.chord")
        
        # Should not have IR errors (default scena generation succeeds)
        ir_errors = [d for d in result["diagnostics"] if d.get("stage") == "ir"]
        self.assertEqual(len(ir_errors), 0)


class TestPipelineWithDefault(unittest.TestCase):
    """Tests for pipeline artifact building with default scena."""

    MINIMAL_CHORD_NO_SCENA = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > Suite@1.0 {
  assemblies {}
}
"""

    def test_pipeline_builds_artifacts_without_explicit_scena(self):
        """Pipeline artifact building succeeds for chord files without scena."""
        artifacts = build_pipeline_artifacts(self.MINIMAL_CHORD_NO_SCENA)
        
        # Verify pipeline completed
        self.assertIsNotNone(artifacts.canonical_scena)
        self.assertIsNotNone(artifacts.file_ir)
        self.assertIsNotNone(artifacts.scena_ast)


class TestEffectiveIRWithDefault(unittest.TestCase):
    """Tests for effective IR builder with default scena."""

    MINIMAL_CHORD_NO_SCENA = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > Suite@1.0 {
  assemblies {}
}
"""

    def test_effective_ir_builds_for_chord_without_scena(self):
        """Effective IR building succeeds for chord files without scena."""
        ast = parse_chord_text(self.MINIMAL_CHORD_NO_SCENA)
        file_ir = IRBuilder().build_file_ir(ast)
        
        artifacts = build_effective_ir(file_ir)
        
        # Verify artifacts generated
        self.assertIsNotNone(artifacts.effective_ir)
        self.assertIsNotNone(artifacts.scena_key)


class TestBackwardCompatibilityWith2PartVersions(unittest.TestCase):
    """Tests combining default scena and 2-part versions."""

    CHORD_2PART_NO_SCENA = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

chorus > Suite@1.0 {
  assemblies {}
}
"""

    def test_default_scena_with_2_part_versions(self):
        """Default scena works with 2-part versions (backward compatibility)."""
        ast = parse_chord_text(self.CHORD_2PART_NO_SCENA)
        file_ir = IRBuilder().build_file_ir(ast)
        
        # Both features working together
        default_scena = _generate_default_scena(file_ir)
        
        # 2-part version preserved
        self.assertEqual(default_scena.run.version, "1.0")


if __name__ == "__main__":
    unittest.main()
