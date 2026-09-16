"""Tests for X.5.1.5 Version Validation Rules."""

from __future__ import annotations

import unittest

from chorais.scena.ast import MetadataAST, ScenaAST, VersionAST
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import VersionValidationPass


def _version(
    raw: str = "1.0.0",
    *,
    major: int = 1,
    minor: int = 0,
    patch: int = 0,
) -> VersionAST:
    return VersionAST(raw=raw, major=major, minor=minor, patch=patch)


def _ast(
    version: VersionAST | None = None,
    *,
    metadata: dict | None = None,
) -> ScenaAST:
    return ScenaAST(
        name="demo",
        version=version or _version(),
        metadata=MetadataAST(values=metadata or {}),
    )


class TestX5105PassBasics(unittest.TestCase):
    def test_pass_importable(self) -> None:
        self.assertIsNotNone(VersionValidationPass)

    def test_default_engine_registers_version_pass(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(engine.pass_names()[4], "version_validation")
        self.assertIsInstance(engine.passes[4], VersionValidationPass)


class TestX5105VersionParsing(unittest.TestCase):
    def test_valid_semver_string_passes(self) -> None:
        ast = _ast(_version("1.2.3", major=1, minor=2, patch=3))
        result = ValidationEngine.default_engine().run(ast)
        self.assertNotIn("SCENA_VERSION_INVALID_FORMAT", [e.code for e in result.errors])

    def test_2_part_semver_string_passes(self) -> None:
        """2-part versions (e.g., 1.2) are now valid and expand to 1.2.0."""
        ast = _ast(_version("1.2", major=1, minor=2, patch=0))
        result = ValidationEngine.default_engine().run(ast)
        # 2-part versions are now valid, so this should not have INVALID_FORMAT error
        self.assertNotIn("SCENA_VERSION_INVALID_FORMAT", [e.code for e in result.errors])

    def test_invalid_semver_string_fails(self) -> None:
        """Non-numeric version strings should fail."""
        ast = _ast(_version("abc", major=1, minor=2, patch=3))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_INVALID_FORMAT", [e.code for e in result.errors])

    def test_prerelease_and_build_metadata_preserved(self) -> None:
        ast = _ast(
            _version("1.2.3-rc.1+build.9", major=1, minor=2, patch=3),
            metadata={"engine_version": "1.2.3"},
        )
        result = ValidationEngine.default_engine().run(ast)
        version_meta = result.metadata.values["_version"]
        self.assertEqual(version_meta["scena_version"], "1.2.3-rc.1+build.9")

    def test_component_mismatch_emits_invalid_component(self) -> None:
        ast = _ast(_version("1.2.3", major=9, minor=2, patch=3))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_INVALID_COMPONENT", [e.code for e in result.errors])

    def test_leading_zero_version_fails_strict_semver(self) -> None:
        ast = _ast(_version("01.2.3", major=1, minor=2, patch=3))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_INVALID_FORMAT", [e.code for e in result.errors])


class TestX5105CompatibilityChecks(unittest.TestCase):
    def test_major_mismatch_is_incompatible(self) -> None:
        ast = _ast(_version("1.0.0"), metadata={"engine_version": "2.0.0"})
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_INCOMPATIBLE", [e.code for e in result.errors])

    def test_minor_mismatch_is_warning(self) -> None:
        ast = _ast(_version("1.0.0"), metadata={"engine_version": "1.2.0"})
        result = ValidationEngine.default_engine().run(ast)
        warnings = [e for e in result.errors if e.code == "SCENA_VERSION_MINOR_MISMATCH"]
        self.assertEqual(len(warnings), 1)
        self.assertEqual(warnings[0].severity, "info")

    def test_patch_mismatch_allowed(self) -> None:
        ast = _ast(_version("1.0.5", patch=5), metadata={"engine_version": "1.0.0"})
        result = ValidationEngine.default_engine().run(ast)
        version_codes = {e.code for e in result.errors if e.code.startswith("SCENA_VERSION_")}
        self.assertNotIn("SCENA_VERSION_INCOMPATIBLE", version_codes)
        self.assertNotIn("SCENA_VERSION_MINOR_MISMATCH", version_codes)

    def test_deprecated_version_flagged(self) -> None:
        ast = _ast(_version("1.0.0"))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_DEPRECATED", [e.code for e in result.errors])


class TestX5105ConstraintValidation(unittest.TestCase):
    def test_valid_constraints_satisfied(self) -> None:
        ast = _ast(
            _version("1.4.2", major=1, minor=4, patch=2),
            metadata={"requires": [">= 1.0.0", "<= 2.0.0", "^1.2.0", "~1.4.0"]},
        )
        result = ValidationEngine.default_engine().run(ast)
        codes = [e.code for e in result.errors]
        self.assertNotIn("SCENA_VERSION_CONSTRAINT_INVALID", codes)
        self.assertNotIn("SCENA_VERSION_CONSTRAINT_UNSATISFIED", codes)
        statuses = [entry["status"] for entry in result.metadata.values["_version"]["constraints"]]
        self.assertEqual(statuses, ["satisfied", "satisfied", "satisfied", "satisfied"])

    def test_invalid_constraint_reported(self) -> None:
        ast = _ast(_version("1.2.0", major=1, minor=2, patch=0), metadata={"requires": ["^bad"]})
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_CONSTRAINT_INVALID", [e.code for e in result.errors])

    def test_unsatisfied_constraint_reported(self) -> None:
        ast = _ast(_version("1.2.0", major=1, minor=2, patch=0), metadata={"requires": [">= 2.0.0"]})
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_CONSTRAINT_UNSATISFIED", [e.code for e in result.errors])

    def test_prerelease_does_not_satisfy_release_floor(self) -> None:
        ast = _ast(
            _version("1.2.3-rc.1", major=1, minor=2, patch=3),
            metadata={"requires": [">= 1.2.3"]},
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_CONSTRAINT_UNSATISFIED", [e.code for e in result.errors])

    def test_build_metadata_does_not_break_equality_constraint(self) -> None:
        ast = _ast(
            _version("1.2.3+build.5", major=1, minor=2, patch=3),
            metadata={"requires": ["== 1.2.3"]},
        )
        result = ValidationEngine.default_engine().run(ast)
        codes = [e.code for e in result.errors]
        self.assertNotIn("SCENA_VERSION_CONSTRAINT_INVALID", codes)
        self.assertNotIn("SCENA_VERSION_CONSTRAINT_UNSATISFIED", codes)

    def test_comma_separated_string_constraints_are_split(self) -> None:
        ast = _ast(
            _version("1.4.2", major=1, minor=4, patch=2),
            metadata={"requires": ">= 1.0.0, ~1.4.0"},
        )
        result = ValidationEngine.default_engine().run(ast)
        statuses = [entry["status"] for entry in result.metadata.values["_version"]["constraints"]]
        self.assertEqual(statuses, ["satisfied", "satisfied"])


class TestX5105DeprecationChecks(unittest.TestCase):
    def test_deprecated_feature_warns(self) -> None:
        ast = _ast(
            _version("1.2.0", major=1, minor=2, patch=0),
            metadata={
                "features": ["legacy_router"],
                "feature_deprecations": {
                    "legacy_router": {"deprecated_in": "1.1.0", "removed_in": "2.0.0"}
                },
            },
        )
        result = ValidationEngine.default_engine().run(ast)
        warnings = [e for e in result.errors if e.code == "SCENA_VERSION_FEATURE_DEPRECATED"]
        self.assertEqual(len(warnings), 1)
        self.assertEqual(warnings[0].severity, "warning")

    def test_removed_feature_errors(self) -> None:
        ast = _ast(
            _version("2.0.0", major=2, minor=0, patch=0),
            metadata={
                "features": ["legacy_router"],
                "feature_deprecations": {
                    "legacy_router": {"deprecated_in": "1.1.0", "removed_in": "2.0.0"}
                },
            },
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_VERSION_FEATURE_REMOVED", [e.code for e in result.errors])


class TestX5105ValidatedVersionConstruction(unittest.TestCase):
    def test_version_metadata_attached_to_validated_scena(self) -> None:
        ast = _ast(_version("1.2.3", major=1, minor=2, patch=3), metadata={"engine_version": "1.2.0"})
        result = ValidationEngine.default_engine().run(ast)
        self.assertEqual(result.version.raw, "1.2.3")
        self.assertIn("_version", result.metadata.values)
        self.assertEqual(result.metadata.values["_version"]["engine_version"], "1.2.0")

    def test_context_metadata_updated_by_pass(self) -> None:
        ast = _ast(
            _version("1.2.3", major=1, minor=2, patch=3),
            metadata={"requires": ">= 1.0.0"},
        )
        ctx = ValidationContext.for_ast(ast)
        engine = ValidationEngine.default_engine()
        for validation_pass in engine.passes[:5]:
            validation_pass.run(ctx)
        self.assertIn("_version", ctx.validated_metadata.values)

    def test_no_version_metadata_attached_without_version_directives(self) -> None:
        ast = _ast(_version("1.2.3", major=1, minor=2, patch=3), metadata={"owner": "team"})
        result = ValidationEngine.default_engine().run(ast)
        self.assertEqual(dict(result.metadata.values), {"owner": "team"})


class TestX5105Determinism(unittest.TestCase):
    def test_errors_stable_across_runs(self) -> None:
        ast = _ast(
            _version("1.0.0"),
            metadata={
                "engine_version": "2.0.0",
                "requires": [">= 3.0.0", "^bad"],
            },
        )
        r1 = ValidationEngine.default_engine().run(ast)
        r2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(
            [(e.code, e.message, e.ast_path, e.severity) for e in r1.errors],
            [(e.code, e.message, e.ast_path, e.severity) for e in r2.errors],
        )

    def test_validated_scena_stable_across_runs(self) -> None:
        ast = _ast(
            _version("1.2.3", major=1, minor=2, patch=3),
            metadata={"requires": [">= 1.0.0", "~1.2.0"]},
        )
        r1 = ValidationEngine.default_engine().run(ast)
        r2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(r1.to_dict(), r2.to_dict())


if __name__ == "__main__":
    unittest.main()