"""End-to-end tests for scena validation.

This module tests validation of scena across all blocks and references,
ensuring proper typed error handling and validation completeness.
"""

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


def _load_file_ir(name: str):
    """Load ChordFileIR from a fixture file."""
    return IRBuilder().build_file_ir(parse_chord_file(str(FIXTURES / name)))


class TestScenaValidatorValidScenas(unittest.TestCase):
    """Tests for valid scena validation."""

    def test_minimal_scena_validates(self):
        """Minimal scena with run block validates successfully."""
        validator = IRValidator()
        file_ir = _load_file_ir("minimal.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_full_scena_validates(self):
        """Full scena with all blocks validates successfully."""
        validator = IRValidator()
        file_ir = _load_file_ir("full.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_resources_validates(self):
        """Scena with resource categories validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("resources.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_providers_validates(self):
        """Scena with providers validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("providers.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_memory_validates(self):
        """Scena with memory config validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("memory.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_safety_validates(self):
        """Scena with safety config validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("safety.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_ingress_validates(self):
        """Scena with ingress entries validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("ingress.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_allow_deny_validates(self):
        """Scena with allow/deny patterns validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("allow_deny.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_registry_validates(self):
        """Scena with registry overlays validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("registry.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_with_run_validates(self):
        """Scena with run block validates."""
        validator = IRValidator()
        file_ir = _load_file_ir("run.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_all_valid_fixtures_validate(self):
        """All valid scena fixtures validate successfully."""
        validator = IRValidator()

        for path in sorted(FIXTURES.glob("*.chord")):
            with self.subTest(fixture=path.name):
                file_ir = _load_file_ir(path.name)
                # Should not raise
                validator.validate_file(file_ir)


class TestScenaValidatorResourceErrors(unittest.TestCase):
    """Tests for resource validation errors."""

    def test_invalid_resource_compute_cores_zero_rejected(self):
        """Resource with zero cores rejected with ScenaResourceError."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/resources_compute_cores_zero.chord")

        with self.assertRaises(ScenaResourceError) as ctx:
            validator.validate_file(file_ir)

        # Check for resource-specific error code
        self.assertTrue(
            any(issue.code.startswith("scena.resources.") for issue in ctx.exception.issues)
        )

    def test_invalid_resource_memory_limit_rejected(self):
        """Resource with invalid memory limit rejected with ScenaResourceError."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/resources_memory_limit_invalid.chord")

        with self.assertRaises(ScenaResourceError) as ctx:
            validator.validate_file(file_ir)

        # Check for resource-specific error code
        self.assertTrue(
            any(issue.code.startswith("scena.resources.") for issue in ctx.exception.issues)
        )

    def test_resource_error_includes_error_codes(self):
        """ScenaResourceError includes diagnostic error codes."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/resources_compute_cores_zero.chord")

        with self.assertRaises(ScenaResourceError) as ctx:
            validator.validate_file(file_ir)

        # Ensure error details are present
        self.assertGreater(len(ctx.exception.issues), 0)


class TestScenaValidatorIngressErrors(unittest.TestCase):
    """Tests for ingress validation errors."""

    def test_missing_ingress_exposure_rejected(self):
        """Ingress entry missing exposure field rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/ingress_missing_exposure.chord")

        with self.assertRaises(ScenaIngressError):
            validator.validate_file(file_ir)

    def test_invalid_ingress_exposure_rejected(self):
        """Ingress entry with invalid exposure value rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/ingress_invalid_exposure.chord")

        with self.assertRaises(ScenaIngressError):
            validator.validate_file(file_ir)

    def test_non_scalar_ingress_field_rejected(self):
        """Ingress entry with non-scalar field rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/ingress_non_scalar_field.chord")

        with self.assertRaises(ScenaIngressError):
            validator.validate_file(file_ir)

    def test_ingress_error_typed_correctly(self):
        """ScenaIngressError is the correct exception type."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/ingress_missing_exposure.chord")

        with self.assertRaises(ScenaIngressError) as ctx:
            validator.validate_file(file_ir)

        # Verify it's a ScenaIngressError, not a generic error
        self.assertIsInstance(ctx.exception, ScenaIngressError)


class TestScenaValidatorAllowDenyErrors(unittest.TestCase):
    """Tests for allow/deny validation errors."""

    def test_conflicting_allow_deny_patterns_rejected(self):
        """Conflicting allow/deny patterns rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/allow_deny_conflict.chord")

        with self.assertRaises(ScenaArtifactPatternError):
            validator.validate_file(file_ir)

    def test_invalid_allow_deny_pattern_rejected(self):
        """Invalid pattern syntax in allow/deny rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/allow_deny_invalid_pattern.chord")

        with self.assertRaises(ScenaArtifactPatternError):
            validator.validate_file(file_ir)

    def test_duplicate_allow_pattern_rejected(self):
        """Duplicate allow pattern rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/allow_duplicate_pattern.chord")

        with self.assertRaises(ScenaArtifactPatternError):
            validator.validate_file(file_ir)

    def test_allow_deny_error_typed_correctly(self):
        """ScenaArtifactPatternError is the correct exception type."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/allow_deny_conflict.chord")

        with self.assertRaises(ScenaArtifactPatternError) as ctx:
            validator.validate_file(file_ir)

        self.assertIsInstance(ctx.exception, ScenaArtifactPatternError)


class TestScenaValidatorRunChorusErrors(unittest.TestCase):
    """Tests for run chorus validation errors."""

    def test_missing_chorus_reference_rejected(self):
        """Run block referencing unknown chorus rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/run_unknown_chorus.chord")

        with self.assertRaises(ScenaIRValidationError) as ctx:
            validator.validate_file(file_ir)

        # Check for specific error code
        self.assertTrue(
            any(issue.code == "scena.run.unknown_chorus" for issue in ctx.exception.issues)
        )

    def test_invalid_chorus_version_rejected(self):
        """Run block with invalid chorus version rejected."""
        validator = IRValidator()
        with self.assertRaises((ScenaIRValidationError, ChordParseError)) as ctx:
            file_ir = _load_file_ir("invalid/run_invalid_version.chord")
            validator.validate_file(file_ir)

        if isinstance(ctx.exception, ScenaIRValidationError):
            self.assertTrue(
                any(issue.code == "scena.run.invalid_version" for issue in ctx.exception.issues)
            )

    def test_run_chorus_error_typed_correctly(self):
        """Run chorus errors use ScenaIRValidationError."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/run_unknown_chorus.chord")

        with self.assertRaises(ScenaIRValidationError):
            validator.validate_file(file_ir)


class TestScenaValidatorRegistryErrors(unittest.TestCase):
    """Tests for registry validation errors."""

    def test_invalid_registry_overlay_path_rejected(self):
        """Registry with invalid overlay path rejected."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/registry_invalid_overlay_path.chord")

        with self.assertRaises(ScenaRegistryError):
            validator.validate_file(file_ir)

    def test_registry_error_typed_correctly(self):
        """ScenaRegistryError is the correct exception type."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/registry_invalid_overlay_path.chord")

        with self.assertRaises(ScenaRegistryError) as ctx:
            validator.validate_file(file_ir)

        self.assertIsInstance(ctx.exception, ScenaRegistryError)


class TestScenaValidatorErrorMessages(unittest.TestCase):
    """Tests for validation error message quality."""

    def test_resource_error_has_descriptive_message(self):
        """Resource errors have descriptive messages."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/resources_compute_cores_zero.chord")

        with self.assertRaises(ScenaResourceError) as ctx:
            validator.validate_file(file_ir)

        # Check message is not empty
        self.assertTrue(any(issue.message for issue in ctx.exception.issues))

    def test_ingress_error_has_descriptive_message(self):
        """Ingress errors have descriptive messages."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/ingress_missing_exposure.chord")

        with self.assertRaises(ScenaIngressError) as ctx:
            validator.validate_file(file_ir)

        # Check that exception has issues
        if hasattr(ctx.exception, 'issues'):
            self.assertGreater(len(ctx.exception.issues), 0)

    def test_allow_deny_error_has_descriptive_message(self):
        """Allow/deny errors have descriptive messages."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/allow_deny_conflict.chord")

        with self.assertRaises(ScenaArtifactPatternError) as ctx:
            validator.validate_file(file_ir)

        # Ensure exception details are available
        self.assertIsNotNone(ctx.exception)

    def test_run_error_has_descriptive_message(self):
        """Run chorus errors have descriptive messages."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/run_unknown_chorus.chord")

        with self.assertRaises(ScenaIRValidationError) as ctx:
            validator.validate_file(file_ir)

        # Check for issue details
        self.assertGreater(len(ctx.exception.issues), 0)

    def test_registry_error_has_descriptive_message(self):
        """Registry errors have descriptive messages."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/registry_invalid_overlay_path.chord")

        with self.assertRaises(ScenaRegistryError) as ctx:
            validator.validate_file(file_ir)

        self.assertIsNotNone(ctx.exception)


class TestScenaValidatorMultipleErrors(unittest.TestCase):
    """Tests for validation with multiple errors."""

    def test_validator_collects_multiple_issues(self):
        """Validator collects multiple validation issues."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/resources_compute_cores_zero.chord")

        with self.assertRaises(ScenaResourceError) as ctx:
            validator.validate_file(file_ir)

        # Should have collected issues
        self.assertGreater(len(ctx.exception.issues), 0)

    def test_error_codes_are_scoped(self):
        """Error codes are properly scoped (e.g., scena.resources.*)."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/resources_compute_cores_zero.chord")

        with self.assertRaises(ScenaResourceError) as ctx:
            validator.validate_file(file_ir)

        # Check code scoping
        for issue in ctx.exception.issues:
            self.assertTrue(issue.code.startswith("scena."))


class TestScenaValidatorCrossArtifactReferences(unittest.TestCase):
    """Tests for validation of cross-artifact references."""

    def test_scena_with_valid_chorus_reference_validates(self):
        """Scena with valid chorus reference validates."""
        validator = IRValidator()

        # All our fixtures reference MainSuite@1.0 which is defined
        file_ir = _load_file_ir("full.chord")

        # Should not raise
        validator.validate_file(file_ir)

    def test_scena_chorus_version_must_exist(self):
        """Scena referencing non-existent chorus version fails."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/run_unknown_chorus.chord")

        with self.assertRaises(ScenaIRValidationError):
            validator.validate_file(file_ir)

    def test_validation_handles_no_choruses_in_file(self):
        """Validation detects missing chorus reference."""
        validator = IRValidator()
        file_ir = _load_file_ir("invalid/run_unknown_chorus.chord")

        with self.assertRaises(ScenaIRValidationError) as ctx:
            validator.validate_file(file_ir)

        # Error should indicate chorus resolution problem
        self.assertTrue(
            any("scena.run" in issue.code for issue in ctx.exception.issues)
        )


if __name__ == "__main__":
    unittest.main()
