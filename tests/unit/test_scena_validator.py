from __future__ import annotations

import unittest
from pathlib import Path

from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.validator import (
    IRValidator,
    ScenaArtifactPatternError,
    ScenaIngressError,
    ScenaIRValidationError,
    ScenaRegistryError,
    ScenaResourceError,
)
from chord.parser.ast import parse_chord_file


FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "scena"


def _load_file_ir(path: Path):
    return IRBuilder().build_file_ir(parse_chord_file(str(path)))


class TestScenaValidatorFromFixtures(unittest.TestCase):
    def test_valid_fixtures_are_accepted(self):
        validator = IRValidator()
        for path in sorted(FIXTURES.glob("*.chord")):
            with self.subTest(path=path.name):
                file_ir = _load_file_ir(path)
                validator.validate_file(file_ir)

    def test_invalid_resource_fixture_rejected_with_typed_error(self):
        validator = IRValidator()
        for name in ["resources_compute_cores_zero.chord", "resources_memory_limit_invalid.chord"]:
            with self.subTest(name=name):
                file_ir = _load_file_ir(FIXTURES / "invalid" / name)
                with self.assertRaises(ScenaResourceError) as ctx:
                    validator.validate_file(file_ir)
                self.assertTrue(
                    any(issue.code.startswith("scena.resources.") for issue in ctx.exception.issues)
                )

    def test_invalid_ingress_fixtures_rejected_with_typed_error(self):
        validator = IRValidator()
        for name in [
            "ingress_missing_exposure.chord",
            "ingress_invalid_exposure.chord",
            "ingress_non_scalar_field.chord",
        ]:
            with self.subTest(name=name):
                file_ir = _load_file_ir(FIXTURES / "invalid" / name)
                with self.assertRaises(ScenaIngressError):
                    validator.validate_file(file_ir)

    def test_invalid_allow_deny_fixtures_rejected_with_typed_error(self):
        validator = IRValidator()
        for name in [
            "allow_deny_conflict.chord",
            "allow_deny_invalid_pattern.chord",
            "allow_duplicate_pattern.chord",
        ]:
            with self.subTest(name=name):
                file_ir = _load_file_ir(FIXTURES / "invalid" / name)
                with self.assertRaises(ScenaArtifactPatternError):
                    validator.validate_file(file_ir)

    def test_invalid_run_fixture_rejected_with_typed_error(self):
        validator = IRValidator()
        missing_chorus_ir = _load_file_ir(FIXTURES / "invalid" / "run_unknown_chorus.chord")
        with self.assertRaises(ScenaIRValidationError) as ctx:
            validator.validate_file(missing_chorus_ir)
        self.assertTrue(any(issue.code == "scena.run.unknown_chorus" for issue in ctx.exception.issues))

        with self.assertRaises((ScenaIRValidationError, ChordParseError)) as ctx:
            invalid_version_ir = _load_file_ir(FIXTURES / "invalid" / "run_invalid_version.chord")
            validator.validate_file(invalid_version_ir)
        if isinstance(ctx.exception, ScenaIRValidationError):
            self.assertTrue(any(issue.code == "scena.run.invalid_version" for issue in ctx.exception.issues))

    def test_invalid_registry_fixture_rejected_with_typed_error(self):
        validator = IRValidator()
        file_ir = _load_file_ir(FIXTURES / "invalid" / "registry_invalid_overlay_path.chord")

        with self.assertRaises(ScenaRegistryError):
            validator.validate_file(file_ir)


if __name__ == "__main__":
    unittest.main()
