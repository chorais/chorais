"""Test suite for X.5.0.6 — Scena Error Model — Unified error definitions."""

import unittest
from dataclasses import FrozenInstanceError

from chorais.scena.errors import (
    ErrorOrigin,
    ScenaError,
    ScenaValidationError,
    ScenaExpansionError,
    ScenaCanonicalisationError,
    ScenaCompilationError,
    ScenaVersionError,
)


class TestErrorOriginStructure(unittest.TestCase):
    """Test that ErrorOrigin has all required fields."""

    def test_error_origin_has_all_required_fields(self) -> None:
        """ErrorOrigin must have all required fields."""
        origin = ErrorOrigin(
            source_type="ast",
            source_name="test",
            path="stages.test",
        )
        self.assertEqual(origin.source_type, "ast")
        self.assertEqual(origin.source_name, "test")
        self.assertEqual(origin.path, "stages.test")

    def test_error_origin_with_minimal_fields(self) -> None:
        """ErrorOrigin must work with just source_type."""
        origin = ErrorOrigin(source_type="canonical")
        self.assertEqual(origin.source_type, "canonical")
        self.assertIsNone(origin.source_name)
        self.assertIsNone(origin.path)

    def test_error_origin_to_dict(self) -> None:
        """ErrorOrigin.to_dict() should return complete dictionary."""
        origin = ErrorOrigin(
            source_type="expanded",
            source_name="overlay",
            path="overlays.0",
        )
        d = origin.to_dict()
        self.assertEqual(d["source_type"], "expanded")
        self.assertEqual(d["source_name"], "overlay")
        self.assertEqual(d["path"], "overlays.0")


class TestScenaErrorStructure(unittest.TestCase):
    """Test that ScenaError has all required fields."""

    def test_scena_error_has_all_required_fields(self) -> None:
        """ScenaError must have all required fields."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test error",
            severity="error",
            ast_path=("scena", "stages", "0"),
            semantic_path="scena.stages[0]",
            origin=ErrorOrigin("ast"),
            suggested_fix="Fix the issue",
        )
        self.assertEqual(error.code, "X5-ERR-001")
        self.assertEqual(error.message, "Test error")
        self.assertEqual(error.severity, "error")
        self.assertEqual(error.ast_path, ("scena", "stages", "0"))
        self.assertEqual(error.semantic_path, "scena.stages[0]")
        self.assertIsNotNone(error.origin)
        self.assertEqual(error.suggested_fix, "Fix the issue")

    def test_scena_error_with_minimal_fields(self) -> None:
        """ScenaError must work with minimal required fields."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test error",
        )
        self.assertEqual(error.code, "X5-ERR-001")
        self.assertEqual(error.message, "Test error")
        self.assertEqual(error.severity, "error")
        self.assertEqual(error.ast_path, ())
        self.assertIsNone(error.semantic_path)
        self.assertIsNone(error.origin)
        self.assertIsNone(error.suggested_fix)

    def test_scena_error_default_severity_is_error(self) -> None:
        """ScenaError default severity must be 'error'."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        self.assertEqual(error.severity, "error")

    def test_scena_error_severity_can_be_warning(self) -> None:
        """ScenaError severity can be 'warning'."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            severity="warning",
        )
        self.assertEqual(error.severity, "warning")

    def test_scena_error_severity_can_be_info(self) -> None:
        """ScenaError severity can be 'info'."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            severity="info",
        )
        self.assertEqual(error.severity, "info")


class TestScenaErrorImmutability(unittest.TestCase):
    """Test that all error classes are immutable."""

    def test_scena_error_is_frozen(self) -> None:
        """ScenaError must be immutable."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        with self.assertRaises(FrozenInstanceError):
            error.code = "X5-ERR-002"  # type: ignore

    def test_scena_validation_error_is_frozen(self) -> None:
        """ScenaValidationError must be immutable."""
        error = ScenaValidationError(code="X5-VAL-001", message="Test")
        with self.assertRaises(FrozenInstanceError):
            error.message = "Modified"  # type: ignore

    def test_scena_expansion_error_is_frozen(self) -> None:
        """ScenaExpansionError must be immutable."""
        error = ScenaExpansionError(code="X5-EXP-001", message="Test")
        with self.assertRaises(FrozenInstanceError):
            error.cycle_trace = ["a", "b"]  # type: ignore

    def test_scena_canonicalisation_error_is_frozen(self) -> None:
        """ScenaCanonicalisationError must be immutable."""
        error = ScenaCanonicalisationError(code="X5-CAN-001", message="Test")
        with self.assertRaises(FrozenInstanceError):
            error.severity = "warning"  # type: ignore

    def test_scena_compilation_error_is_frozen(self) -> None:
        """ScenaCompilationError must be immutable."""
        error = ScenaCompilationError(code="X5-CMP-001", message="Test")
        with self.assertRaises(FrozenInstanceError):
            error.runtime_context = {"key": "value"}  # type: ignore

    def test_scena_version_error_is_frozen(self) -> None:
        """ScenaVersionError must be immutable."""
        error = ScenaVersionError(code="X5-VER-001", message="Test")
        with self.assertRaises(FrozenInstanceError):
            error.code = "X5-VER-002"  # type: ignore

    def test_error_origin_is_frozen(self) -> None:
        """ErrorOrigin must be immutable."""
        origin = ErrorOrigin(source_type="ast")
        with self.assertRaises(FrozenInstanceError):
            origin.source_type = "canonical"  # type: ignore


class TestErrorDictionarySerialization(unittest.TestCase):
    """Test error serialization to dictionaries."""

    def test_scena_error_to_dict(self) -> None:
        """ScenaError.to_dict() should return complete dictionary."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test error",
            severity="warning",
            ast_path=("scena", "stages"),
            semantic_path="scena.stages",
            origin=ErrorOrigin("ast", "test", "stages"),
            suggested_fix="Fix it",
        )
        d = error.to_dict()
        self.assertEqual(d["code"], "X5-ERR-001")
        self.assertEqual(d["message"], "Test error")
        self.assertEqual(d["severity"], "warning")
        self.assertEqual(d["ast_path"], ["scena", "stages"])
        self.assertEqual(d["semantic_path"], "scena.stages")
        self.assertIsNotNone(d["origin"])
        self.assertEqual(d["suggested_fix"], "Fix it")

    def test_scena_expansion_error_to_dict_with_cycle(self) -> None:
        """ScenaExpansionError.to_dict() should include cycle trace."""
        error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Cycle detected",
            cycle_trace=["stage_a", "stage_b", "stage_a"],
        )
        d = error.to_dict()
        self.assertEqual(d["code"], "X5-EXP-001")
        self.assertEqual(d["cycle_trace"], ["stage_a", "stage_b", "stage_a"])

    def test_scena_compilation_error_to_dict_with_context(self) -> None:
        """ScenaCompilationError.to_dict() should include runtime context."""
        error = ScenaCompilationError(
            code="X5-CMP-001",
            message="Compilation failed",
            runtime_context={"provider": "http", "persona": "test"},
        )
        d = error.to_dict()
        self.assertEqual(d["code"], "X5-CMP-001")
        self.assertEqual(d["runtime_context"]["provider"], "http")


class TestErrorPrettyFormatting(unittest.TestCase):
    """Test developer-friendly error formatting."""

    def test_scena_error_pretty_minimal(self) -> None:
        """ScenaError.pretty() should format minimal errors."""
        error = ScenaError(code="X5-ERR-001", message="Test error")
        pretty = error.pretty()
        self.assertIn("X5-ERR-001", pretty)
        self.assertIn("error", pretty)
        self.assertIn("Test error", pretty)

    def test_scena_error_pretty_with_path(self) -> None:
        """ScenaError.pretty() should include AST path."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test error",
            ast_path=("scena", "stages", "0"),
        )
        pretty = error.pretty()
        self.assertIn("scena.stages.0", pretty)
        self.assertIn("Location (AST)", pretty)

    def test_scena_error_pretty_with_semantic_path(self) -> None:
        """ScenaError.pretty() should include semantic path."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test error",
            semantic_path="scena.stages[0]",
        )
        pretty = error.pretty()
        self.assertIn("scena.stages[0]", pretty)
        self.assertIn("Location (semantic)", pretty)

    def test_scena_error_pretty_with_origin(self) -> None:
        """ScenaError.pretty() should include origin info."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test error",
            origin=ErrorOrigin("ast", "overlay"),
        )
        pretty = error.pretty()
        self.assertIn("Origin", pretty)
        self.assertIn("ast", pretty)
        self.assertIn("overlay", pretty)

    def test_scena_error_pretty_with_fix(self) -> None:
        """ScenaError.pretty() should include suggested fix."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test error",
            suggested_fix="Add required field",
        )
        pretty = error.pretty()
        self.assertIn("Suggested fix", pretty)
        self.assertIn("Add required field", pretty)

    def test_scena_expansion_error_pretty_with_cycle(self) -> None:
        """ScenaExpansionError.pretty() should include cycle."""
        error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Cycle detected",
            cycle_trace=["a", "b", "a"],
        )
        pretty = error.pretty()
        self.assertIn("Cycle", pretty)
        self.assertIn("a → b → a", pretty)

    def test_scena_compilation_error_pretty_with_context(self) -> None:
        """ScenaCompilationError.pretty() should include context."""
        error = ScenaCompilationError(
            code="X5-CMP-001",
            message="Compilation failed",
            runtime_context={"stage": "s1"},
        )
        pretty = error.pretty()
        self.assertIn("Context", pretty)
        self.assertIn("stage", pretty)


class TestErrorEnrichment(unittest.TestCase):
    """Test error enrichment with path and fix."""

    def test_with_path_updates_ast_path(self) -> None:
        """with_path() should create new immutable error with updated path."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        enriched = error.with_path(("scena", "stages", "0"))
        self.assertEqual(enriched.ast_path, ("scena", "stages", "0"))
        self.assertEqual(error.ast_path, ())  # Original unchanged

    def test_with_path_accepts_string(self) -> None:
        """with_path() should convert dot-separated string to tuple."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        enriched = error.with_path("scena.stages.0")
        self.assertEqual(enriched.ast_path, ("scena", "stages", "0"))

    def test_with_path_preserves_other_fields(self) -> None:
        """with_path() should preserve all other fields."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            severity="warning",
            suggested_fix="Fix it",
        )
        enriched = error.with_path(("scena",))
        self.assertEqual(enriched.code, "X5-ERR-001")
        self.assertEqual(enriched.severity, "warning")
        self.assertEqual(enriched.suggested_fix, "Fix it")

    def test_with_fix_updates_suggested_fix(self) -> None:
        """with_fix() should create new immutable error with updated fix."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        enriched = error.with_fix("Add the missing field")
        self.assertEqual(enriched.suggested_fix, "Add the missing field")
        self.assertIsNone(error.suggested_fix)  # Original unchanged

    def test_with_fix_preserves_other_fields(self) -> None:
        """with_fix() should preserve all other fields."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            severity="error",
            ast_path=("scena",),
        )
        enriched = error.with_fix("Fix it")
        self.assertEqual(enriched.code, "X5-ERR-001")
        self.assertEqual(enriched.severity, "error")
        self.assertEqual(enriched.ast_path, ("scena",))

    def test_enrichment_chain(self) -> None:
        """Can chain enrichment operations."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        enriched = (
            error.with_path(("scena", "stages"))
            .with_fix("Add field")
        )
        self.assertEqual(enriched.ast_path, ("scena", "stages"))
        self.assertEqual(enriched.suggested_fix, "Add field")

    def test_expansion_error_with_path_preserves_cycle(self) -> None:
        """ScenaExpansionError.with_path() should preserve cycle_trace."""
        error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Cycle",
            cycle_trace=["a", "b"],
        )
        enriched = error.with_path(("overlays",))
        self.assertEqual(enriched.cycle_trace, ["a", "b"])

    def test_compilation_error_with_fix_preserves_context(self) -> None:
        """ScenaCompilationError.with_fix() should preserve runtime_context."""
        error = ScenaCompilationError(
            code="X5-CMP-001",
            message="Test",
            runtime_context={"key": "value"},
        )
        enriched = error.with_fix("Fix the issue")
        self.assertEqual(enriched.runtime_context, {"key": "value"})


class TestErrorSubclassesExist(unittest.TestCase):
    """Test that all required error subclasses exist."""

    def test_scena_validation_error_exists(self) -> None:
        """ScenaValidationError must exist and be constructible."""
        error = ScenaValidationError(
            code="X5-VAL-001",
            message="Validation failed",
        )
        self.assertIsInstance(error, ScenaError)
        self.assertEqual(error.code, "X5-VAL-001")

    def test_scena_expansion_error_exists(self) -> None:
        """ScenaExpansionError must exist and be constructible."""
        error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Expansion failed",
        )
        self.assertIsInstance(error, ScenaError)
        self.assertEqual(error.code, "X5-EXP-001")

    def test_scena_canonicalisation_error_exists(self) -> None:
        """ScenaCanonicalisationError must exist and be constructible."""
        error = ScenaCanonicalisationError(
            code="X5-CAN-001",
            message="Canonicalisation failed",
        )
        self.assertIsInstance(error, ScenaError)
        self.assertEqual(error.code, "X5-CAN-001")

    def test_scena_compilation_error_exists(self) -> None:
        """ScenaCompilationError must exist and be constructible."""
        error = ScenaCompilationError(
            code="X5-CMP-001",
            message="Compilation failed",
        )
        self.assertIsInstance(error, ScenaError)
        self.assertEqual(error.code, "X5-CMP-001")

    def test_scena_version_error_exists(self) -> None:
        """ScenaVersionError must exist and be constructible."""
        error = ScenaVersionError(
            code="X5-VER-001",
            message="Version failed",
        )
        self.assertIsInstance(error, ScenaError)
        self.assertEqual(error.code, "X5-VER-001")


class TestExpansionErrorCycleTrace(unittest.TestCase):
    """Test ScenaExpansionError specific features."""

    def test_expansion_error_with_cycle_trace(self) -> None:
        """ScenaExpansionError can include cycle trace."""
        error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Cycle detected",
            cycle_trace=["stage_init", "stage_expand", "stage_init"],
        )
        self.assertEqual(len(error.cycle_trace), 3)
        self.assertEqual(error.cycle_trace[0], "stage_init")

    def test_expansion_error_without_cycle_trace(self) -> None:
        """ScenaExpansionError works without cycle trace."""
        error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Other expansion error",
        )
        self.assertIsNone(error.cycle_trace)

    def test_expansion_error_with_empty_cycle_trace(self) -> None:
        """ScenaExpansionError can have empty cycle trace."""
        error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Test",
            cycle_trace=[],
        )
        self.assertEqual(error.cycle_trace, [])


class TestCompilationErrorRuntimeContext(unittest.TestCase):
    """Test ScenaCompilationError specific features."""

    def test_compilation_error_with_context(self) -> None:
        """ScenaCompilationError can include runtime context."""
        context = {
            "provider": "http",
            "persona": "executor",
            "cluster": "default",
        }
        error = ScenaCompilationError(
            code="X5-CMP-001",
            message="Compilation failed",
            runtime_context=context,
        )
        self.assertEqual(error.runtime_context["provider"], "http")

    def test_compilation_error_without_context(self) -> None:
        """ScenaCompilationError works without context."""
        error = ScenaCompilationError(
            code="X5-CMP-001",
            message="Compilation failed",
        )
        self.assertIsNone(error.runtime_context)


class TestErrorExceptionBehavior(unittest.TestCase):
    """Test that errors behave as exceptions."""

    def test_scena_error_is_exception(self) -> None:
        """ScenaError should inherit from Exception."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        self.assertIsInstance(error, Exception)

    def test_scena_error_can_be_raised(self) -> None:
        """ScenaError should be raisable."""
        with self.assertRaises(ScenaError):
            raise ScenaError(code="X5-ERR-001", message="Test")

    def test_scena_error_has_message_in_str(self) -> None:
        """ScenaError str() should include message."""
        error = ScenaError(code="X5-ERR-001", message="Test message")
        error_str = str(error)
        self.assertIn("Test message", error_str)

    def test_validation_error_can_be_raised(self) -> None:
        """ScenaValidationError should be raisable."""
        with self.assertRaises(ScenaValidationError):
            raise ScenaValidationError(code="X5-VAL-001", message="Validation failed")

    def test_expansion_error_can_be_raised(self) -> None:
        """ScenaExpansionError should be raisable."""
        with self.assertRaises(ScenaExpansionError):
            raise ScenaExpansionError(code="X5-EXP-001", message="Expansion failed")

    def test_can_catch_as_base_exception(self) -> None:
        """Can catch specific error types as ScenaError."""
        try:
            raise ScenaValidationError(code="X5-VAL-001", message="Test")
        except ScenaError:
            pass  # Expected


class TestAcceptanceCriteria(unittest.TestCase):
    """Test that all X.5.0.6 acceptance criteria are met."""

    def test_error_model_is_unified(self) -> None:
        """Error model must be unified across all passes."""
        val_error = ScenaValidationError(code="X5-VAL-001", message="Test")
        exp_error = ScenaExpansionError(code="X5-EXP-001", message="Test")
        can_error = ScenaCanonicalisationError(code="X5-CAN-001", message="Test")
        cmp_error = ScenaCompilationError(code="X5-CMP-001", message="Test")
        ver_error = ScenaVersionError(code="X5-VER-001", message="Test")
        # All should inherit from ScenaError
        for error in [val_error, exp_error, can_error, cmp_error, ver_error]:
            self.assertIsInstance(error, ScenaError)

    def test_error_classes_are_typed(self) -> None:
        """Error classes must be typed."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            severity="error",
            ast_path=("scena",),
        )
        self.assertIsInstance(error.code, str)
        self.assertIsInstance(error.message, str)
        self.assertIsInstance(error.severity, str)
        self.assertIsInstance(error.ast_path, tuple)

    def test_error_classes_are_immutable(self) -> None:
        """Error classes must be immutable (frozen)."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        with self.assertRaises(FrozenInstanceError):
            error.code = "X5-ERR-002"  # type: ignore

    def test_error_classes_are_serializable(self) -> None:
        """Error classes must be serializable to dict."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            severity="warning",
        )
        d = error.to_dict()
        self.assertIsInstance(d, dict)
        self.assertEqual(d["code"], "X5-ERR-001")
        self.assertEqual(d["severity"], "warning")

    def test_error_model_is_deterministic(self) -> None:
        """Error model must be deterministic."""
        error1 = ScenaError(code="X5-ERR-001", message="Test")
        error2 = ScenaError(code="X5-ERR-001", message="Test")
        # Same to_dict() output
        self.assertEqual(error1.to_dict(), error2.to_dict())

    def test_error_origin_supported(self) -> None:
        """Error origin metadata must be supported."""
        origin = ErrorOrigin(source_type="ast", source_name="test")
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            origin=origin,
        )
        self.assertIsNotNone(error.origin)
        self.assertEqual(error.origin.source_type, "ast")

    def test_severity_supported(self) -> None:
        """Severity levels must be supported."""
        for severity in ["error", "warning", "info"]:
            error = ScenaError(
                code="X5-ERR-001",
                message="Test",
                severity=severity,  # type: ignore
            )
            self.assertEqual(error.severity, severity)

    def test_suggested_fix_supported(self) -> None:
        """Suggested fixes must be supported."""
        error = ScenaError(
            code="X5-ERR-001",
            message="Test",
            suggested_fix="Add required field",
        )
        self.assertEqual(error.suggested_fix, "Add required field")

    def test_utility_helpers_available(self) -> None:
        """Utility helpers (pretty, with_path, with_fix) must be available."""
        error = ScenaError(code="X5-ERR-001", message="Test")
        # Check methods exist and are callable
        self.assertTrue(hasattr(error, "pretty"))
        self.assertTrue(hasattr(error, "with_path"))
        self.assertTrue(hasattr(error, "with_fix"))
        self.assertTrue(callable(error.pretty))
        self.assertTrue(callable(error.with_path))
        self.assertTrue(callable(error.with_fix))

    def test_error_ready_for_x51_onwards(self) -> None:
        """Error model must be ready for X.5.1 (validation) and beyond."""
        # X.5.1 validation error
        val_error = ScenaValidationError(
            code="X5-VAL-001",
            message="Missing field",
            severity="error",
            suggested_fix="Add field",
        )
        self.assertEqual(val_error.code, "X5-VAL-001")

        # X.5.2 expansion error with cycle trace
        exp_error = ScenaExpansionError(
            code="X5-EXP-001",
            message="Cycle",
            cycle_trace=["a", "b"],
        )
        self.assertEqual(len(exp_error.cycle_trace), 2)

        # X.5.4 compilation error with runtime context
        cmp_error = ScenaCompilationError(
            code="X5-CMP-001",
            message="Provider mismatch",
            runtime_context={"provider": "http"},
        )
        self.assertEqual(cmp_error.runtime_context["provider"], "http")


if __name__ == "__main__":
    unittest.main()
