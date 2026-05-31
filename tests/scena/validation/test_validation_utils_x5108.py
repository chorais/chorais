"""Comprehensive tests for Validation Utilities & Helpers (X.5.1.8)."""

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
from chorais.scena.errors import ErrorOrigin, ScenaValidationError
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.defaults import (
    apply_defaults,
    merge_defaults,
    resolve_missing_fields,
)
from chorais.scena.validation.errors import (
    attach_origin,
    error,
    error_for_field,
    error_for_invalid_enum,
    error_for_invalid_type,
    error_for_missing,
)
from chorais.scena.validation.paths import ast_path_for, path_join, semantic_path_for
from chorais.scena.validation.resolvers import (
    resolve_metadata_schema,
    resolve_schema,
    resolve_stage,
    resolve_transition,
)
from chorais.scena.validation.schemas import (
    validate_config_schema,
    validate_metadata_schema,
    validate_schema,
)
from chorais.scena.validation.utils import (
    is_boolean,
    is_dict,
    is_list_of,
    is_number,
    is_string,
    is_valid_identifier,
    sort_dict_by_key,
    sort_errors,
    sort_stages,
    sort_transitions,
)


# ---------------------------------------------------------------------------
# AST helpers
# ---------------------------------------------------------------------------

def _version(major: int = 1, minor: int = 0, patch: int = 0) -> VersionAST:
    return VersionAST(raw=f"{major}.{minor}.{patch}", major=major, minor=minor, patch=patch)


def _stage(name: str = "alpha") -> StageAST:
    return StageAST(name=name, type="standard")


def _transition(from_: str = "alpha", to: str = "beta") -> TransitionAST:
    return TransitionAST(from_=from_, to=to)


def _ast(
    name: str = "test_scena",
    stages: tuple[StageAST, ...] = (),
    transitions: tuple[TransitionAST, ...] = (),
) -> ScenaAST:
    return ScenaAST(
        name=name,
        version=_version(),
        stages=stages,
        transitions=transitions,
        overlays=(),
        expansions=(),
    )


def _ctx(stages: tuple[StageAST, ...] = (), transitions: tuple[TransitionAST, ...] = (),
         metadata_schemas: dict[str, Any] | None = None) -> ValidationContext:
    return ValidationContext.for_ast(
        _ast(stages=stages, transitions=transitions),
        metadata_schemas=metadata_schemas,
    )


def _err(code: str = "X5-TST-001", message: str = "test", severity: str = "error",
         ast_path: tuple[str, ...] = ("scena",)) -> ScenaValidationError:
    return ScenaValidationError(code=code, message=message, severity=severity, ast_path=ast_path)


# ---------------------------------------------------------------------------
# TestTypeValidators
# ---------------------------------------------------------------------------

class TestTypeValidators(unittest.TestCase):

    # is_string

    def test_is_string_true(self):
        self.assertTrue(is_string("hello"))

    def test_is_string_false_for_int(self):
        self.assertFalse(is_string(42))

    def test_is_string_false_for_none(self):
        self.assertFalse(is_string(None))

    # is_number

    def test_is_number_true_int(self):
        self.assertTrue(is_number(42))

    def test_is_number_true_float(self):
        self.assertTrue(is_number(3.14))

    def test_is_number_false_for_bool(self):
        self.assertFalse(is_number(True))

    def test_is_number_false_for_string(self):
        self.assertFalse(is_number("42"))

    # is_boolean

    def test_is_boolean_true(self):
        self.assertTrue(is_boolean(True))

    def test_is_boolean_false_for_int_one(self):
        self.assertFalse(is_boolean(1))

    def test_is_boolean_false_for_string(self):
        self.assertFalse(is_boolean("true"))

    # is_list_of

    def test_is_list_of_true(self):
        self.assertTrue(is_list_of(["a", "b"], str))

    def test_is_list_of_false_mixed(self):
        self.assertFalse(is_list_of(["a", 1], str))

    def test_is_list_of_false_wrong_container(self):
        self.assertFalse(is_list_of({"a", "b"}, str))

    # is_dict

    def test_is_dict_true(self):
        self.assertTrue(is_dict({"key": "val"}))

    def test_is_dict_false_for_list(self):
        self.assertFalse(is_dict([]))

    # is_valid_identifier

    def test_is_valid_identifier_true(self):
        self.assertTrue(is_valid_identifier("my_stage"))

    def test_is_valid_identifier_false_starts_with_digit(self):
        self.assertFalse(is_valid_identifier("1stage"))

    def test_is_valid_identifier_false_empty(self):
        self.assertFalse(is_valid_identifier(""))

    def test_is_valid_identifier_false_has_space(self):
        self.assertFalse(is_valid_identifier("my stage"))

    def test_is_valid_identifier_false_non_string(self):
        self.assertFalse(is_valid_identifier(42))

    def test_is_valid_identifier_underscore_start(self):
        self.assertTrue(is_valid_identifier("_private"))


# ---------------------------------------------------------------------------
# TestErrorHelpers
# ---------------------------------------------------------------------------

class TestErrorHelpers(unittest.TestCase):

    def test_error_basic(self):
        e = error("X5-TST-001", "something wrong")
        self.assertIsInstance(e, ScenaValidationError)
        self.assertEqual(e.code, "X5-TST-001")
        self.assertEqual(e.message, "something wrong")
        self.assertEqual(e.severity, "error")
        self.assertEqual(e.ast_path, ())

    def test_error_basic_has_default_fix(self):
        e = error("X5-TST-001", "something wrong")
        self.assertIsNotNone(e.suggested_fix)
        self.assertNotEqual(e.suggested_fix, "")

    def test_error_with_path(self):
        e = error("X5-TST-001", "bad", ast_path=("scena", "stages"))
        self.assertEqual(e.ast_path, ("scena", "stages"))

    def test_error_with_fix(self):
        e = error("X5-TST-001", "bad", fix="do this")
        self.assertEqual(e.suggested_fix, "do this")

    def test_error_with_severity_warning(self):
        e = error("X5-TST-001", "notice", severity="warning")
        self.assertEqual(e.severity, "warning")

    def test_error_for_field_message_format(self):
        e = error_for_field("name", "too short")
        self.assertIn("name", e.message)
        self.assertIn("too short", e.message)

    def test_error_for_field_default_code(self):
        e = error_for_field("x", "bad")
        self.assertEqual(e.code, "X5-VAL-010")

    def test_error_for_missing_code(self):
        e = error_for_missing("stage")
        self.assertEqual(e.code, "X5-VAL-001")

    def test_error_for_missing_includes_field_name(self):
        e = error_for_missing("my_field")
        self.assertIn("my_field", e.message)

    def test_error_for_invalid_type_code(self):
        e = error_for_invalid_type("count", "number", "hello")
        self.assertEqual(e.code, "X5-VAL-002")

    def test_error_for_invalid_type_reports_actual_type(self):
        e = error_for_invalid_type("x", "string", 42)
        self.assertIn("int", e.message)

    def test_error_for_invalid_enum_code(self):
        e = error_for_invalid_enum("mode", "fast", ["slow", "med"])
        self.assertEqual(e.code, "X5-VAL-003")

    def test_error_for_invalid_enum_lists_allowed(self):
        e = error_for_invalid_enum("mode", "fast", ["slow", "med"])
        self.assertIn("slow", e.message)
        self.assertIn("med", e.message)

    def test_attach_origin_sets_origin(self):
        e = error("X5-TST-001", "test")
        origin = ErrorOrigin(source_type="ast", source_name="test")
        e2 = attach_origin(e, origin)
        self.assertEqual(e2.origin, origin)

    def test_attach_origin_preserves_other_fields(self):
        e = error("X5-TST-001", "test", ast_path=("scena",), fix="fix it")
        origin = ErrorOrigin(source_type="validated")
        e2 = attach_origin(e, origin)
        self.assertEqual(e2.code, e.code)
        self.assertEqual(e2.message, e.message)
        self.assertEqual(e2.ast_path, e.ast_path)
        self.assertEqual(e2.suggested_fix, e.suggested_fix)


# ---------------------------------------------------------------------------
# TestPathUtilities
# ---------------------------------------------------------------------------

class TestPathUtilities(unittest.TestCase):

    def test_ast_path_for_no_identifiers(self):
        self.assertEqual(ast_path_for("stages"), ("scena", "stages"))

    def test_ast_path_for_with_identifier(self):
        self.assertEqual(ast_path_for("stages", "alpha"), ("scena", "stages", "alpha"))

    def test_ast_path_for_multiple_identifiers(self):
        self.assertEqual(
            ast_path_for("transitions", "alpha", "beta"),
            ("scena", "transitions", "alpha", "beta"),
        )

    def test_semantic_path_for_no_identifiers(self):
        self.assertEqual(semantic_path_for("metadata"), "scena.metadata")

    def test_semantic_path_for_with_identifier(self):
        self.assertEqual(
            semantic_path_for("stages", "my_stage"), "scena.stages.my_stage"
        )

    def test_path_join_strings(self):
        self.assertEqual(path_join("scena", "stages"), ("scena", "stages"))

    def test_path_join_tuple_and_string(self):
        self.assertEqual(
            path_join(("scena", "stages"), "alpha"),
            ("scena", "stages", "alpha"),
        )

    def test_path_join_excludes_empty_strings(self):
        self.assertEqual(path_join("scena", "", "stages"), ("scena", "stages"))


# ---------------------------------------------------------------------------
# TestSchemaValidation
# ---------------------------------------------------------------------------

class TestSchemaValidation(unittest.TestCase):

    # required fields

    def test_required_field_present_no_error(self):
        schema = {"required": ["name"], "properties": {"name": {"type": "string"}}}
        errors = validate_schema({"name": "alpha"}, schema)
        self.assertEqual(errors, [])

    def test_required_field_missing_produces_error(self):
        schema = {"required": ["name"]}
        errors = validate_schema({}, schema)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "X5-VAL-001")

    # type checking

    def test_string_type_valid(self):
        schema = {"properties": {"x": {"type": "string"}}}
        errors = validate_schema({"x": "hello"}, schema)
        self.assertEqual(errors, [])

    def test_string_type_invalid(self):
        schema = {"properties": {"x": {"type": "string"}}}
        errors = validate_schema({"x": 99}, schema)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "X5-VAL-002")

    def test_number_type_valid(self):
        schema = {"properties": {"n": {"type": "number"}}}
        errors = validate_schema({"n": 42}, schema)
        self.assertEqual(errors, [])

    def test_boolean_not_accepted_as_number(self):
        schema = {"properties": {"n": {"type": "number"}}}
        errors = validate_schema({"n": True}, schema)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "X5-VAL-002")

    def test_boolean_type_valid(self):
        schema = {"properties": {"flag": {"type": "boolean"}}}
        errors = validate_schema({"flag": False}, schema)
        self.assertEqual(errors, [])

    # enum

    def test_enum_valid_value(self):
        schema = {"properties": {"mode": {"type": "string", "enum": ["a", "b"]}}}
        errors = validate_schema({"mode": "a"}, schema)
        self.assertEqual(errors, [])

    def test_enum_invalid_value(self):
        schema = {"properties": {"mode": {"type": "string", "enum": ["a", "b"]}}}
        errors = validate_schema({"mode": "c"}, schema)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "X5-VAL-003")

    # nested dict

    def test_nested_dict_valid(self):
        schema = {
            "properties": {
                "cfg": {
                    "type": "dict",
                    "required": ["key"],
                    "properties": {"key": {"type": "string"}},
                }
            }
        }
        errors = validate_schema({"cfg": {"key": "val"}}, schema)
        self.assertEqual(errors, [])

    def test_nested_dict_missing_required(self):
        schema = {
            "properties": {
                "cfg": {
                    "type": "dict",
                    "required": ["key"],
                    "properties": {"key": {"type": "string"}},
                }
            }
        }
        errors = validate_schema({"cfg": {}}, schema)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "X5-VAL-001")

    # list items

    def test_list_items_valid(self):
        schema = {"properties": {"tags": {"type": "list", "items": {"type": "string"}}}}
        errors = validate_schema({"tags": ["a", "b"]}, schema)
        self.assertEqual(errors, [])

    def test_list_items_wrong_type(self):
        schema = {"properties": {"tags": {"type": "list", "items": {"type": "string"}}}}
        errors = validate_schema({"tags": ["a", 99]}, schema)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "X5-VAL-002")

    # union type

    def test_union_type_valid(self):
        schema = {"properties": {"val": {"type": ["string", "number"]}}}
        errors = validate_schema({"val": "hi"}, schema)
        self.assertEqual(errors, [])
        errors2 = validate_schema({"val": 3}, schema)
        self.assertEqual(errors2, [])

    def test_union_type_invalid(self):
        schema = {"properties": {"val": {"type": ["string", "number"]}}}
        errors = validate_schema({"val": True}, schema)
        self.assertEqual(len(errors), 1)

    # path prefix propagation

    def test_path_prefix_propagated(self):
        schema = {"required": ["x"]}
        errors = validate_schema({}, schema, path_prefix=("scena", "stages", "s1"))
        self.assertTrue(errors[0].ast_path[0] == "scena")

    # validate_metadata_schema

    def test_validate_metadata_schema_basic(self):
        schema = {"properties": {"title": {"type": "string"}}}
        meta = MetadataAST(values={"title": "hello"})
        errors = validate_metadata_schema(meta, schema)
        self.assertEqual(errors, [])

    # validate_config_schema

    def test_validate_config_schema_basic(self):
        schema = {"required": ["provider"]}
        errors = validate_config_schema({"provider": "noop"}, schema)
        self.assertEqual(errors, [])

    def test_validate_config_schema_missing_required(self):
        schema = {"required": ["provider"]}
        errors = validate_config_schema({}, schema)
        self.assertEqual(len(errors), 1)


# ---------------------------------------------------------------------------
# TestDefaultResolvers
# ---------------------------------------------------------------------------

class TestDefaultResolvers(unittest.TestCase):

    def test_apply_defaults_fills_missing(self):
        result = apply_defaults({"a": 1}, {"b": 2})
        self.assertEqual(result["b"], 2)

    def test_apply_defaults_preserves_existing(self):
        result = apply_defaults({"a": 1}, {"a": 99})
        self.assertEqual(result["a"], 1)

    def test_apply_defaults_non_destructive(self):
        original = {"a": 1}
        apply_defaults(original, {"b": 2})
        self.assertNotIn("b", original)

    def test_merge_defaults_config_wins(self):
        result = merge_defaults({"x": "config"}, {"x": "inherited"})
        self.assertEqual(result["x"], "config")

    def test_merge_defaults_fills_missing(self):
        result = merge_defaults({"a": 1}, {"b": 2})
        self.assertEqual(result["b"], 2)
        self.assertEqual(result["a"], 1)

    def test_merge_defaults_non_destructive(self):
        config = {"a": 1}
        inherited = {"b": 2}
        merge_defaults(config, inherited)
        self.assertNotIn("b", config)

    def test_resolve_missing_fields_uses_schema_defaults(self):
        schema = {"defaults": {"color": "blue", "size": 10}}
        result = resolve_missing_fields({"color": "red"}, schema)
        self.assertEqual(result["color"], "red")   # preserved
        self.assertEqual(result["size"], 10)        # filled

    def test_resolve_missing_fields_no_defaults_in_schema(self):
        result = resolve_missing_fields({"a": 1}, {"properties": {}})
        self.assertEqual(result, {"a": 1})


# ---------------------------------------------------------------------------
# TestReferenceResolvers
# ---------------------------------------------------------------------------

class TestReferenceResolvers(unittest.TestCase):

    def _ctx_with_stage(self, name: str) -> ValidationContext:
        return _ctx(stages=(_stage(name),))

    def _ctx_with_transition(self, from_: str, to: str) -> ValidationContext:
        return _ctx(
            stages=(_stage(from_), _stage(to)),
            transitions=(_transition(from_, to),),
        )

    # resolve_stage

    def test_resolve_stage_found(self):
        ctx = self._ctx_with_stage("alpha")
        result = resolve_stage(ctx, "alpha")
        self.assertIsNotNone(result)
        self.assertEqual(result.name, "alpha")

    def test_resolve_stage_missing_returns_none(self):
        ctx = _ctx()
        result = resolve_stage(ctx, "ghost")
        self.assertIsNone(result)

    def test_resolve_stage_missing_adds_error(self):
        ctx = _ctx()
        resolve_stage(ctx, "ghost")
        self.assertEqual(ctx.error_count(), 1)
        self.assertEqual(ctx.errors[0].code, "X5-REF-001")

    # resolve_transition

    def test_resolve_transition_found(self):
        ctx = self._ctx_with_transition("a", "b")
        result = resolve_transition(ctx, "a", "b")
        self.assertIsNotNone(result)

    def test_resolve_transition_missing_returns_none(self):
        ctx = _ctx()
        result = resolve_transition(ctx, "x", "y")
        self.assertIsNone(result)

    def test_resolve_transition_missing_adds_error(self):
        ctx = _ctx()
        resolve_transition(ctx, "x", "y")
        self.assertEqual(ctx.error_count(), 1)
        self.assertEqual(ctx.errors[0].code, "X5-REF-002")

    # resolve_schema

    def test_resolve_schema_found(self):
        ctx = _ctx(metadata_schemas={"noop": {"required": []}})
        result = resolve_schema(ctx, "noop")
        self.assertIsNotNone(result)

    def test_resolve_schema_missing_adds_warning(self):
        ctx = _ctx()
        result = resolve_schema(ctx, "unknown_type")
        self.assertIsNone(result)
        self.assertEqual(ctx.error_count(), 1)
        self.assertEqual(ctx.errors[0].severity, "warning")
        self.assertEqual(ctx.errors[0].code, "X5-REF-003")

    # resolve_metadata_schema (silent)

    def test_resolve_metadata_schema_found(self):
        ctx = _ctx(metadata_schemas={"agent": {"required": []}})
        result = resolve_metadata_schema(ctx, "agent")
        self.assertIsNotNone(result)

    def test_resolve_metadata_schema_missing_is_silent(self):
        ctx = _ctx()
        result = resolve_metadata_schema(ctx, "unknown")
        self.assertIsNone(result)
        self.assertEqual(ctx.error_count(), 0)  # no error added


# ---------------------------------------------------------------------------
# TestOrderingHelpers
# ---------------------------------------------------------------------------

class TestOrderingHelpers(unittest.TestCase):

    def test_sort_dict_by_key(self):
        d = {"z": 3, "a": 1, "m": 2}
        result = sort_dict_by_key(d)
        self.assertEqual(list(result.keys()), ["a", "m", "z"])

    def test_sort_dict_by_key_returns_new_dict(self):
        d = {"b": 2, "a": 1}
        result = sort_dict_by_key(d)
        self.assertIsNot(result, d)

    def test_sort_errors_by_severity(self):
        errs = [
            _err(code="X5-TST-001", severity="warning"),
            _err(code="X5-TST-002", severity="error"),
        ]
        sorted_errs = sort_errors(errs)
        self.assertEqual(sorted_errs[0].severity, "error")
        self.assertEqual(sorted_errs[1].severity, "warning")

    def test_sort_errors_within_severity_by_path(self):
        errs = [
            _err(code="X5-TST-001", ast_path=("scena", "z")),
            _err(code="X5-TST-001", ast_path=("scena", "a")),
        ]
        sorted_errs = sort_errors(errs)
        self.assertEqual(sorted_errs[0].ast_path, ("scena", "a"))

    def test_sort_errors_prefers_semantic_path_before_ast_path(self):
        errs = [
            ScenaValidationError(
                code="X5-TST-001",
                message="later semantic path",
                severity="error",
                ast_path=("scena", "a"),
                semantic_path="scena.z",
            ),
            ScenaValidationError(
                code="X5-TST-001",
                message="earlier semantic path",
                severity="error",
                ast_path=("scena", "z"),
                semantic_path="scena.a",
            ),
        ]
        sorted_errs = sort_errors(errs)
        self.assertEqual(sorted_errs[0].semantic_path, "scena.a")

    def test_sort_errors_deterministic(self):
        errs = [_err(code=f"X5-TST-{i:03d}") for i in range(5, 0, -1)]
        result = sort_errors(errs)
        codes = [e.code for e in result]
        self.assertEqual(codes, sorted(codes))

    def test_sort_stages_by_name(self):
        stages = [_stage("z"), _stage("a"), _stage("m")]
        result = sort_stages(stages)
        self.assertEqual([s.name for s in result], ["a", "m", "z"])

    def test_sort_transitions_by_from_then_to(self):
        t1 = _transition("b", "c")
        t2 = _transition("a", "z")
        t3 = _transition("a", "b")
        result = sort_transitions([t1, t2, t3])
        self.assertEqual([(t.from_, t.to) for t in result], [("a", "b"), ("a", "z"), ("b", "c")])


# ---------------------------------------------------------------------------
# TestContextIntegration
# ---------------------------------------------------------------------------

class TestContextIntegration(unittest.TestCase):

    def test_apply_defaults_fills_missing_via_context(self):
        ctx = _ctx()
        schema = {"defaults": {"timeout": 30}}
        result = ctx.apply_defaults({"host": "localhost"}, schema)
        self.assertEqual(result["timeout"], 30)
        self.assertEqual(result["host"], "localhost")

    def test_apply_defaults_preserves_existing_via_context(self):
        ctx = _ctx()
        schema = {"defaults": {"timeout": 30}}
        result = ctx.apply_defaults({"timeout": 5}, schema)
        self.assertEqual(result["timeout"], 5)

    def test_apply_defaults_with_none_schema(self):
        ctx = _ctx()
        result = ctx.apply_defaults({"a": 1}, None)
        self.assertEqual(result, {"a": 1})

    def test_validate_metadata_passes_valid(self):
        ctx = _ctx()
        schema = {"properties": {"title": {"type": "string"}}}
        meta = MetadataAST(values={"title": "my scena"})
        errors = ctx.validate_metadata(meta, schema)
        self.assertEqual(errors, [])

    def test_validate_metadata_returns_errors_for_invalid(self):
        ctx = _ctx()
        schema = {"required": ["title"]}
        meta = MetadataAST(values={})
        errors = ctx.validate_metadata(meta, schema)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].code, "X5-VAL-001")


# ---------------------------------------------------------------------------
# TestAcceptanceCriteria
# ---------------------------------------------------------------------------

class TestAcceptanceCriteria(unittest.TestCase):

    def test_all_modules_importable_via_package(self):
        import chorais.scena.validation as pkg
        for name in [
            "is_string", "is_number", "is_boolean", "is_valid_identifier",
            "error", "error_for_missing", "error_for_invalid_type",
            "validate_schema", "validate_metadata_schema",
            "apply_defaults", "merge_defaults", "resolve_missing_fields",
            "resolve_stage", "resolve_transition",
            "ast_path_for", "semantic_path_for", "path_join",
            "sort_errors", "sort_stages",
        ]:
            self.assertTrue(hasattr(pkg, name), f"Missing symbol: {name}")

    def test_error_helpers_produce_valid_scena_errors(self):
        e = error_for_missing("field", ast_path=("scena", "stages"))
        self.assertIsInstance(e, ScenaValidationError)
        self.assertTrue(all(isinstance(s, str) and s for s in e.ast_path))

    def test_schema_validation_consistent_with_type_validators(self):
        # booleans must not match "number" in schema validation
        schema = {"properties": {"n": {"type": "number"}}}
        errors = validate_schema({"n": True}, schema)
        self.assertEqual(len(errors), 1)
        # booleans must not match "string" in schema validation
        schema2 = {"properties": {"s": {"type": "string"}}}
        errors2 = validate_schema({"s": False}, schema2)
        self.assertEqual(len(errors2), 1)

    def test_resolver_errors_use_x5_ref_codes(self):
        ctx = _ctx()
        resolve_stage(ctx, "ghost")
        self.assertTrue(ctx.errors[0].code.startswith("X5-REF-"))
        ctx2 = _ctx()
        resolve_transition(ctx2, "x", "y")
        self.assertTrue(ctx2.errors[0].code.startswith("X5-REF-"))


if __name__ == "__main__":
    unittest.main()
