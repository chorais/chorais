"""Comprehensive tests for Validation Framework Architecture & Entry Point (X.5.1.0)."""

import unittest
from typing import Any

from chorais.scena.ast import (
    MetadataAST,
    ScenaAST,
    StageAST,
    TransitionAST,
    VersionAST,
    OverlayAST,
    ExpansionAST,
)
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import ValidatedScena
from chorais.scena.validation.api import validate_scena
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import NoOpValidationPass, ValidationPass


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _make_version(major: int = 1, minor: int = 0, patch: int = 0) -> VersionAST:
    raw = f"{major}.{minor}.{patch}"
    return VersionAST(raw=raw, major=major, minor=minor, patch=patch)


def _make_ast(
    name: str = "test_scena",
    stages: tuple[StageAST, ...] = (),
    transitions: tuple[TransitionAST, ...] = (),
    overlays: tuple[OverlayAST, ...] = (),
    expansions: tuple[ExpansionAST, ...] = (),
) -> ScenaAST:
    return ScenaAST(
        name=name,
        version=_make_version(),
        stages=stages,
        transitions=transitions,
        overlays=overlays,
        expansions=expansions,
        metadata=MetadataAST(),
    )


def _make_stage(name: str = "stage_a", type_: str = "router") -> StageAST:
    return StageAST(name=name, type=type_)


def _make_transition(from_: str = "stage_a", to: str = "stage_b") -> TransitionAST:
    return TransitionAST(from_=from_, to=to)


def _make_error(
    code: str = "X5-VAL-001",
    message: str = "test error",
    severity: str = "error",
    ast_path: tuple[str, ...] = ("scena",),
) -> ScenaValidationError:
    return ScenaValidationError(
        code=code,
        message=message,
        severity=severity,
        ast_path=ast_path,
    )


class ErrorAccumulatingPass:
    """A test pass that adds a fixed error to the context."""

    name = "error_accumulating"

    def __init__(self, error: ScenaValidationError) -> None:
        self.error = error

    def run(self, ctx: ValidationContext) -> None:
        ctx.add_error(self.error)


class MultiErrorPass:
    """A test pass that adds multiple errors in a specific order."""

    name = "multi_error"

    def __init__(self, errors: list[ScenaValidationError]) -> None:
        self.errors = errors

    def run(self, ctx: ValidationContext) -> None:
        for error in self.errors:
            ctx.add_error(error)


class OrderRecordingPass:
    """Records the order in which it was called."""

    def __init__(self, name: str, call_log: list[str]) -> None:
        self.name = name
        self._call_log = call_log

    def run(self, ctx: ValidationContext) -> None:
        self._call_log.append(self.name)


# ===========================================================================
# Tests: Imports & module structure
# ===========================================================================

class TestValidationFrameworkImports(unittest.TestCase):
    """Verify all framework components are importable."""

    def test_validate_scena_importable(self):
        """validate_scena() must be importable from api module."""
        from chorais.scena.validation.api import validate_scena as vs
        self.assertIsNotNone(vs)
        self.assertTrue(callable(vs))

    def test_validation_engine_importable(self):
        """ValidationEngine must be importable from engine module."""
        from chorais.scena.validation.engine import ValidationEngine as VE
        self.assertIsNotNone(VE)

    def test_validation_context_importable(self):
        """ValidationContext must be importable from context module."""
        from chorais.scena.validation.context import ValidationContext as VC
        self.assertIsNotNone(VC)

    def test_validation_pass_importable(self):
        """ValidationPass must be importable from passes module."""
        from chorais.scena.validation.passes import ValidationPass as VP
        self.assertIsNotNone(VP)

    def test_package_exports(self):
        """Package __init__ should export all public names."""
        from chorais.scena.validation import (
            validate_scena,
            ValidationEngine,
            ValidationContext,
            ValidationPass,
            NoOpValidationPass,
        )
        self.assertTrue(callable(validate_scena))
        self.assertIsNotNone(ValidationEngine)
        self.assertIsNotNone(ValidationContext)
        self.assertIsNotNone(ValidationPass)
        self.assertIsNotNone(NoOpValidationPass)


# ===========================================================================
# Tests: ValidationContext
# ===========================================================================

class TestValidationContextStructure(unittest.TestCase):
    """Test ValidationContext field and initialization behavior."""

    def test_context_requires_ast(self):
        """ValidationContext must take an ast as its first argument."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertIs(ctx.ast, ast)

    def test_context_starts_with_empty_errors(self):
        """ValidationContext errors list must start empty."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertEqual(ctx.errors, [])

    def test_context_registry_defaults_none(self):
        """ValidationContext registry defaults to None."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertIsNone(ctx.registry)

    def test_context_builds_stage_index(self):
        """ValidationContext must build stage_index from AST."""
        stage_a = _make_stage("alpha", "router")
        stage_b = _make_stage("beta", "worker")
        ast = _make_ast(stages=(stage_a, stage_b))
        ctx = ValidationContext(ast=ast)
        self.assertIn("alpha", ctx.stage_index)
        self.assertIn("beta", ctx.stage_index)
        self.assertEqual(ctx.stage_index["alpha"], 0)
        self.assertEqual(ctx.stage_index["beta"], 1)

    def test_context_builds_transition_index(self):
        """ValidationContext must build transition_index from AST."""
        t = _make_transition("alpha", "beta")
        ast = _make_ast(transitions=(t,))
        ctx = ValidationContext(ast=ast)
        self.assertIn("alpha:beta", ctx.transition_index)

    def test_context_for_ast_convenience_constructor(self):
        """for_ast() classmethod must build a complete context."""
        ast = _make_ast()
        ctx = ValidationContext.for_ast(ast)
        self.assertIs(ctx.ast, ast)
        self.assertEqual(ctx.errors, [])

    def test_context_for_ast_accepts_registry(self):
        """for_ast() must accept and store a registry."""
        ast = _make_ast()
        dummy_registry = object()
        ctx = ValidationContext.for_ast(ast, registry=dummy_registry)
        self.assertIs(ctx.registry, dummy_registry)

    def test_context_for_ast_accepts_metadata_schemas(self):
        """for_ast() must accept and store metadata_schemas."""
        ast = _make_ast()
        schemas = {"my_type": {"required": ["name"]}}
        ctx = ValidationContext.for_ast(ast, metadata_schemas=schemas)
        self.assertEqual(ctx.metadata_schemas, schemas)

    def test_context_for_ast_accepts_config_defaults(self):
        """for_ast() must accept and store config_defaults."""
        ast = _make_ast()
        defaults = {"timeout": 30}
        ctx = ValidationContext.for_ast(ast, config_defaults=defaults)
        self.assertEqual(ctx.config_defaults, defaults)


class TestValidationContextHelpers(unittest.TestCase):
    """Test ValidationContext helper methods."""

    def test_add_error_accumulates(self):
        """add_error() must append errors to the errors list."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        err = _make_error()
        ctx.add_error(err)
        self.assertEqual(len(ctx.errors), 1)
        self.assertIs(ctx.errors[0], err)

    def test_add_error_multiple(self):
        """add_error() called multiple times must accumulate all."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        ctx.add_error(_make_error(code="X5-VAL-001"))
        ctx.add_error(_make_error(code="X5-VAL-002"))
        ctx.add_error(_make_error(code="X5-VAL-003"))
        self.assertEqual(len(ctx.errors), 3)

    def test_add_error_rejects_non_validation_error(self):
        """add_error() must reject non-ScenaValidationError types."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        with self.assertRaises(TypeError):
            ctx.add_error("not an error")  # type: ignore

    def test_resolve_stage_found(self):
        """resolve_stage() must return the correct StageAST when present."""
        stage = _make_stage("alpha", "router")
        ast = _make_ast(stages=(stage,))
        ctx = ValidationContext(ast=ast)
        resolved = ctx.resolve_stage("alpha")
        self.assertIs(resolved, stage)

    def test_resolve_stage_missing(self):
        """resolve_stage() must return None for unknown stage names."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertIsNone(ctx.resolve_stage("nonexistent"))

    def test_resolve_transition_found(self):
        """resolve_transition() must return the correct TransitionAST when present."""
        t = _make_transition("a", "b")
        ast = _make_ast(transitions=(t,))
        ctx = ValidationContext(ast=ast)
        resolved = ctx.resolve_transition("a", "b")
        self.assertIs(resolved, t)

    def test_resolve_transition_missing(self):
        """resolve_transition() must return None for unknown transitions."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertIsNone(ctx.resolve_transition("x", "y"))

    def test_resolve_schema_found(self):
        """resolve_schema() must return correct schema for known type names."""
        ast = _make_ast()
        schemas = {"router": {"required": ["name"]}}
        ctx = ValidationContext.for_ast(ast, metadata_schemas=schemas)
        result = ctx.resolve_schema("router")
        self.assertEqual(result, {"required": ["name"]})

    def test_resolve_schema_missing(self):
        """resolve_schema() must return None for unknown type names."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertIsNone(ctx.resolve_schema("unknown"))

    def test_has_errors_false_initially(self):
        """has_errors() returns False when no errors accumulated."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertFalse(ctx.has_errors())

    def test_has_errors_true_after_add(self):
        """has_errors() returns True after add_error() is called."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        ctx.add_error(_make_error())
        self.assertTrue(ctx.has_errors())

    def test_error_count(self):
        """error_count() returns the number of accumulated errors."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertEqual(ctx.error_count(), 0)
        ctx.add_error(_make_error(code="X5-VAL-001"))
        ctx.add_error(_make_error(code="X5-VAL-002"))
        self.assertEqual(ctx.error_count(), 2)


# ===========================================================================
# Tests: ValidationPass protocol
# ===========================================================================

class TestValidationPassProtocol(unittest.TestCase):
    """Test ValidationPass protocol conformance."""

    def test_noop_pass_satisfies_protocol(self):
        """NoOpValidationPass must satisfy the ValidationPass protocol."""
        noop = NoOpValidationPass()
        self.assertIsInstance(noop, ValidationPass)

    def test_noop_pass_run_does_nothing(self):
        """NoOpValidationPass.run() must not accumulate any errors."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        noop = NoOpValidationPass()
        noop.run(ctx)
        self.assertEqual(len(ctx.errors), 0)

    def test_custom_pass_satisfies_protocol(self):
        """A custom class with run() must satisfy the ValidationPass protocol."""
        err = _make_error()
        custom_pass = ErrorAccumulatingPass(err)
        self.assertIsInstance(custom_pass, ValidationPass)

    def test_custom_pass_accumulates_errors(self):
        """A pass that calls add_error() must produce errors in context."""
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        err = _make_error()
        custom_pass = ErrorAccumulatingPass(err)
        custom_pass.run(ctx)
        self.assertEqual(len(ctx.errors), 1)
        self.assertIs(ctx.errors[0], err)


# ===========================================================================
# Tests: ValidationEngine structure
# ===========================================================================

class TestValidationEngineStructure(unittest.TestCase):
    """Test ValidationEngine field and initialization behavior."""

    def test_engine_starts_with_no_passes(self):
        """Engine initialized without arguments must have empty passes list."""
        engine = ValidationEngine()
        self.assertEqual(engine.passes, [])

    def test_engine_accepts_initial_passes(self):
        """Engine can be initialized with a list of passes."""
        p1 = NoOpValidationPass()
        p2 = NoOpValidationPass()
        engine = ValidationEngine(passes=[p1, p2])
        self.assertEqual(len(engine.passes), 2)

    def test_register_pass_appends(self):
        """register_pass() must append to the pass list."""
        engine = ValidationEngine()
        p = NoOpValidationPass()
        engine.register_pass(p)
        self.assertEqual(len(engine.passes), 1)
        self.assertIs(engine.passes[0], p)

    def test_register_pass_rejects_non_pass(self):
        """register_pass() must reject objects that don't satisfy the protocol."""
        engine = ValidationEngine()
        with self.assertRaises(TypeError):
            engine.register_pass("not a pass")  # type: ignore

    def test_pass_names_returns_ordered_list(self):
        """pass_names() must return pass names in registration order."""
        engine = ValidationEngine()
        p1 = NoOpValidationPass()
        p1.name = "first"
        p2 = NoOpValidationPass()
        p2.name = "second"
        engine.register_pass(p1)
        engine.register_pass(p2)
        names = engine.pass_names()
        self.assertEqual(names, ["first", "second"])


# ===========================================================================
# Tests: ValidationEngine pass orchestration
# ===========================================================================

class TestValidationEngineOrchestration(unittest.TestCase):
    """Test pass execution order and error accumulation."""

    def test_passes_run_in_registration_order(self):
        """Passes must execute in the order they were registered."""
        call_log: list[str] = []
        engine = ValidationEngine(passes=[
            OrderRecordingPass("first", call_log),
            OrderRecordingPass("second", call_log),
            OrderRecordingPass("third", call_log),
        ])
        ast = _make_ast()
        engine.run(ast)
        self.assertEqual(call_log, ["first", "second", "third"])

    def test_errors_accumulate_across_passes(self):
        """Errors from multiple passes must all appear in the result."""
        err1 = _make_error(code="X5-VAL-001", message="stage missing")
        err2 = _make_error(code="X5-VAL-002", message="transition invalid")
        engine = ValidationEngine(passes=[
            ErrorAccumulatingPass(err1),
            ErrorAccumulatingPass(err2),
        ])
        ast = _make_ast()
        result = engine.run(ast)
        self.assertEqual(len(result.errors), 2)

    def test_no_passes_returns_valid_scena(self):
        """Engine with no passes must return a ValidatedScena with no errors."""
        engine = ValidationEngine()
        ast = _make_ast()
        result = engine.run(ast)
        self.assertIsInstance(result, ValidatedScena)
        self.assertFalse(result.has_errors)

    def test_engine_isolates_contexts_across_runs(self):
        """Each call to run() must use a fresh context (no cross-run pollution)."""
        err = _make_error()
        engine = ValidationEngine(passes=[ErrorAccumulatingPass(err)])
        ast = _make_ast()
        r1 = engine.run(ast)
        r2 = engine.run(ast)
        self.assertEqual(len(r1.errors), 1)
        self.assertEqual(len(r2.errors), 1)


# ===========================================================================
# Tests: Default engine
# ===========================================================================

class TestValidationEngineDefaultEngine(unittest.TestCase):
    """Test the default_engine() factory."""

    def test_default_engine_returns_engine(self):
        """default_engine() must return a ValidationEngine instance."""
        engine = ValidationEngine.default_engine()
        self.assertIsInstance(engine, ValidationEngine)

    def test_default_engine_has_passes(self):
        """default_engine() must register at least one pass."""
        engine = ValidationEngine.default_engine()
        self.assertGreater(len(engine.passes), 0)

    def test_default_engine_pass_order_is_deterministic(self):
        """default_engine() must always return passes in the same order."""
        engine1 = ValidationEngine.default_engine()
        engine2 = ValidationEngine.default_engine()
        self.assertEqual(engine1.pass_names(), engine2.pass_names())

    def test_default_engine_includes_stage_validation_slot(self):
        """default_engine() must include a stage validation slot."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        self.assertIn("stage_validation", names)

    def test_default_engine_includes_transition_validation_slot(self):
        """default_engine() must include a transition validation slot."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        self.assertIn("transition_validation", names)

    def test_default_engine_includes_metadata_validation_slot(self):
        """default_engine() must include a metadata validation slot."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        self.assertIn("metadata_validation", names)

    def test_default_engine_includes_overlay_expansion_slot(self):
        """default_engine() must include an overlay/expansion pre-validation slot."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        self.assertIn("overlay_expansion_prevalidation", names)

    def test_default_engine_includes_version_validation_slot(self):
        """default_engine() must include a version validation slot."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        self.assertIn("version_validation", names)

    def test_default_engine_includes_determinism_slot(self):
        """default_engine() must include a determinism checks slot."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        self.assertIn("determinism_validation", names)

    def test_default_engine_includes_error_aggregation_slot(self):
        """default_engine() must include a final error aggregation slot."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        self.assertIn("error_aggregation", names)
        self.assertLess(names.index("error_aggregation"), names.index("determinism_validation"))

    def test_default_engine_stage_before_transition(self):
        """Stage validation must precede transition validation."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        stage_idx = names.index("stage_validation")
        transition_idx = names.index("transition_validation")
        self.assertLess(stage_idx, transition_idx)


# ===========================================================================
# Tests: validate_scena() entry point
# ===========================================================================

class TestValidateScenaEntryPoint(unittest.TestCase):
    """Test the public validate_scena() API function."""

    def test_returns_validated_scena(self):
        """validate_scena() must return a ValidatedScena."""
        ast = _make_ast()
        result = validate_scena(ast)
        self.assertIsInstance(result, ValidatedScena)

    def test_preserves_scena_name(self):
        """validate_scena() must preserve the scena name."""
        ast = _make_ast(name="my_workflow")
        result = validate_scena(ast)
        self.assertEqual(result.name, "my_workflow")

    def test_preserves_stages(self):
        """validate_scena() must map all AST stages into the result."""
        stages = (
            _make_stage("alpha", "router"),
            _make_stage("beta", "worker"),
        )
        ast = _make_ast(stages=stages)
        result = validate_scena(ast)
        stage_names = {s.name for s in result.stages}
        self.assertIn("alpha", stage_names)
        self.assertIn("beta", stage_names)

    def test_preserves_transitions(self):
        """validate_scena() must map all AST transitions into the result."""
        stages = (_make_stage("a", "router"), _make_stage("b", "worker"))
        transitions = (_make_transition("a", "b"),)
        ast = _make_ast(stages=stages, transitions=transitions)
        result = validate_scena(ast)
        self.assertEqual(len(result.transitions), 1)
        self.assertEqual(result.transitions[0].from_, "a")
        self.assertEqual(result.transitions[0].to, "b")

    def test_preserves_overlays(self):
        """validate_scena() must map all AST overlays into the result."""
        overlays = (OverlayAST(target="stage_a", values={"key": "value"}),)
        ast = _make_ast(overlays=overlays)
        result = validate_scena(ast)
        self.assertEqual(len(result.overlays), 1)
        self.assertEqual(result.overlays[0].target, "stage_a")

    def test_preserves_expansions(self):
        """validate_scena() must map all AST expansions into the result."""
        expansions = (ExpansionAST(name="my_macro"),)
        ast = _make_ast(expansions=expansions)
        result = validate_scena(ast)
        self.assertEqual(len(result.expansions), 1)
        self.assertEqual(result.expansions[0].name, "my_macro")

    def test_accepts_registry_argument(self):
        """validate_scena() must accept a registry argument without error."""
        ast = _make_ast()
        dummy_registry = object()
        result = validate_scena(ast, registry=dummy_registry)
        self.assertIsInstance(result, ValidatedScena)

    def test_registry_is_none_by_default(self):
        """validate_scena() must work without a registry (None default)."""
        ast = _make_ast()
        result = validate_scena(ast)
        self.assertIsInstance(result, ValidatedScena)

    def test_no_expansion_or_canonicalisation_occurs(self):
        """validate_scena() must not expand or canonicalise the scena."""
        stages = (_make_stage("alpha", "router"),)
        ast = _make_ast(stages=stages)
        result = validate_scena(ast)
        # Result should correspond 1:1 to the AST, with no added stages
        self.assertEqual(len(result.stages), 1)
        self.assertEqual(result.stages[0].name, "alpha")


# ===========================================================================
# Tests: Error aggregation and ordering
# ===========================================================================

class TestErrorAggregationAndOrdering(unittest.TestCase):
    """Test deterministic error accumulation and sorting."""

    def test_errors_sorted_by_severity(self):
        """Errors must be sorted: error < warning < info."""
        info_err = _make_error(code="X5-VAL-003", message="info", severity="info", ast_path=("scena",))
        warning_err = _make_error(code="X5-VAL-002", message="warning", severity="warning", ast_path=("scena",))
        error_err = _make_error(code="X5-VAL-001", message="error", severity="error", ast_path=("scena",))

        engine = ValidationEngine(passes=[
            MultiErrorPass([info_err, warning_err, error_err])
        ])
        ast = _make_ast()
        result = engine.run(ast)

        self.assertEqual(len(result.errors), 3)
        self.assertEqual(result.errors[0].severity, "error")
        self.assertEqual(result.errors[1].severity, "warning")
        self.assertEqual(result.errors[2].severity, "info")

    def test_errors_sorted_by_ast_path_within_severity(self):
        """Within the same severity, errors are sorted by ast_path."""
        err_b = _make_error(code="X5-VAL-001", message="b", severity="error", ast_path=("scena", "stages", "b"))
        err_a = _make_error(code="X5-VAL-001", message="a", severity="error", ast_path=("scena", "stages", "a"))

        engine = ValidationEngine(passes=[MultiErrorPass([err_b, err_a])])
        ast = _make_ast()
        result = engine.run(ast)

        self.assertEqual(result.errors[0].ast_path, ("scena", "stages", "a"))
        self.assertEqual(result.errors[1].ast_path, ("scena", "stages", "b"))

    def test_error_sorting_is_stable_across_runs(self):
        """Error sorting must be deterministic across identical runs."""
        err1 = _make_error(code="X5-VAL-001", message="error one", severity="error", ast_path=("scena",))
        err2 = _make_error(code="X5-VAL-002", message="warning one", severity="warning", ast_path=("scena",))

        engine = ValidationEngine(passes=[MultiErrorPass([err2, err1])])
        ast = _make_ast()
        r1 = engine.run(ast)
        r2 = engine.run(ast)

        self.assertEqual(
            [(e.code, e.severity) for e in r1.errors],
            [(e.code, e.severity) for e in r2.errors],
        )


# ===========================================================================
# Tests: Determinism
# ===========================================================================

class TestValidationDeterminism(unittest.TestCase):
    """Test that validation is deterministic."""

    def test_two_identical_asts_produce_identical_results(self):
        """Running validation twice with the same AST must yield identical results."""
        stages = (_make_stage("alpha", "router"), _make_stage("beta", "worker"))
        transitions = (_make_transition("alpha", "beta"),)
        ast = _make_ast(stages=stages, transitions=transitions)

        result1 = validate_scena(ast)
        result2 = validate_scena(ast)

        self.assertEqual(result1.name, result2.name)
        self.assertEqual(len(result1.stages), len(result2.stages))
        self.assertEqual(
            [s.name for s in result1.stages],
            [s.name for s in result2.stages],
        )
        self.assertEqual(result1.has_errors, result2.has_errors)

    def test_validated_scena_from_empty_ast_is_deterministic(self):
        """Validation of an empty AST is reproducible."""
        ast = _make_ast()
        r1 = validate_scena(ast)
        r2 = validate_scena(ast)
        self.assertEqual(r1, r2)


# ===========================================================================
# Tests: Placeholder mapping / output shape
# ===========================================================================

class TestPlaceholderMapping(unittest.TestCase):
    """Test that the validated scena has the correct shape from AST mapping."""

    def test_validated_scena_has_correct_stage_types(self):
        """Stage types from AST must be preserved in ValidatedScena."""
        stages = (
            _make_stage("alpha", "router"),
            _make_stage("beta", "worker"),
        )
        ast = _make_ast(stages=stages)
        result = validate_scena(ast)
        type_map = {s.name: s.type for s in result.stages}
        self.assertEqual(type_map["alpha"], "router")
        self.assertEqual(type_map["beta"], "worker")

    def test_validated_scena_preserves_transition_conditions(self):
        """Transition conditions from AST must be preserved."""
        t = TransitionAST(from_="a", to="b", condition="x == 1")
        ast = _make_ast(transitions=(t,))
        result = validate_scena(ast)
        self.assertEqual(result.transitions[0].condition, "x == 1")

    def test_validated_scena_metadata_preserved(self):
        """Scena metadata from AST must be included in ValidatedScena."""
        from chorais.scena.ast import MetadataAST
        meta = MetadataAST(values={"author": "test"})
        ast = ScenaAST(
            name="my_scena",
            version=_make_version(),
            metadata=meta,
        )
        result = validate_scena(ast)
        self.assertIsNotNone(result.metadata)
        self.assertEqual(result.metadata.values.get("author"), "test")

    def test_validated_scena_version_preserved(self):
        """Version from AST must be preserved in ValidatedScena."""
        ast = _make_ast()
        result = validate_scena(ast)
        self.assertIsNotNone(result.version)
        self.assertEqual(result.version.major, 1)


# ===========================================================================
# Tests: Acceptance criteria
# ===========================================================================

class TestX5100AcceptanceCriteria(unittest.TestCase):
    """End-to-end acceptance criteria for X.5.1.0."""

    def test_validation_engine_context_and_pass_interface_exist(self):
        """Engine, context, and pass interface must all exist and be typed."""
        engine = ValidationEngine()
        self.assertIsNotNone(engine)
        ast = _make_ast()
        ctx = ValidationContext(ast=ast)
        self.assertIsNotNone(ctx)
        noop = NoOpValidationPass()
        self.assertIsInstance(noop, ValidationPass)

    def test_entry_point_exists_and_returns_validated_scena(self):
        """validate_scena() must exist, be callable, and return ValidatedScena."""
        self.assertTrue(callable(validate_scena))
        ast = _make_ast()
        result = validate_scena(ast)
        self.assertIsInstance(result, ValidatedScena)

    def test_deterministic_pass_orchestration(self):
        """Passes must always run in the same deterministic order."""
        call_log: list[str] = []
        engine = ValidationEngine(passes=[
            OrderRecordingPass("one", call_log),
            OrderRecordingPass("two", call_log),
            OrderRecordingPass("three", call_log),
        ])
        ast = _make_ast()
        engine.run(ast)
        self.assertEqual(call_log, ["one", "two", "three"])

    def test_error_aggregation_and_ordering_implemented(self):
        """Error sorting is deterministic and consistent."""
        warning = _make_error(code="W001", message="warn", severity="warning", ast_path=("scena",))
        error = _make_error(code="E001", message="err", severity="error", ast_path=("scena",))
        engine = ValidationEngine(passes=[MultiErrorPass([warning, error])])
        result = engine.run(_make_ast())
        self.assertEqual(result.errors[0].severity, "error")
        self.assertEqual(result.errors[1].severity, "warning")

    def test_ast_to_validated_scena_transformation(self):
        """AST must be fully transformed to ValidatedScena."""
        stages = (_make_stage("s1", "router"),)
        transitions = (_make_transition("s1", "s1"),)
        ast = _make_ast(stages=stages, transitions=transitions, name="flow")
        result = validate_scena(ast)
        self.assertEqual(result.name, "flow")
        self.assertEqual(len(result.stages), 1)
        self.assertEqual(len(result.transitions), 1)

    def test_framework_ready_for_x511_through_x518(self):
        """Engine must have pluggable pass slots ready for X.5.1.1–X.5.1.8."""
        engine = ValidationEngine.default_engine()
        names = engine.pass_names()
        expected_slots = {
            "stage_validation",
            "transition_validation",
            "metadata_validation",
            "overlay_expansion_prevalidation",
            "version_validation",
            "error_aggregation",
            "determinism_validation",
        }
        for slot in expected_slots:
            self.assertIn(slot, names, f"Missing slot: {slot}")


if __name__ == "__main__":
    unittest.main()
