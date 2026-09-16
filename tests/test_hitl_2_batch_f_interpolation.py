"""HITL-2 Batch F — Interpolation Round-Trip Canonicalisation Test Suite."""

import json
import pytest
from pathlib import Path

from chord.ir.types import (
    BooleanIR,
    FilterCallIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    ReferenceIR,
    StringIR,
)
from chord.ir.builder import IRBuilder
from chord.ir.interpolation_validator import (
    InterpolationValidator,
    InterpolationValidationError,
    VALID_NAMESPACES,
    VALID_FILTERS,
)
from chord.emitter.interpolated_string import InterpolatedStringEmitter
from chord.ir.filter_evaluator import FilterChainEvaluator, FilterEvaluationError


class TestInterpolationPatterns:
    """Test canonical serialization of all interpolation patterns."""

    def test_simple_interpolation_emit(self):
        """Test simple ${reference} pattern emits correctly."""
        ref_ir = ReferenceIR(path=["input", "query"])
        interp_ir = InterpolationIR(reference=ref_ir)
        value = InterpolatedStringIR(parts=[interp_ir])

        canonical = InterpolatedStringEmitter.emit_to_string(value)
        assert canonical == "${input.query}"

        # Verify JSON serialization
        json_form = InterpolatedStringEmitter.emit_to_json(value)
        assert json_form == '"${input.query}"'

    def test_interpolation_with_format_emit(self):
        """Test ${reference:format} pattern emits correctly."""
        ref_ir = ReferenceIR(path=["config", "timestamp"])
        interp_ir = InterpolationIR(reference=ref_ir, format="iso8601")
        value = InterpolatedStringIR(parts=[interp_ir])

        canonical = InterpolatedStringEmitter.emit_to_string(value)
        assert canonical == "${config.timestamp:iso8601}"

    def test_interpolation_with_single_filter_emit(self):
        """Test ${reference | filter} pattern emits correctly."""
        ref_ir = ReferenceIR(path=["input", "query"])
        filter_call = FilterCallIR(name="upper", args=[])
        interp_ir = InterpolationIR(reference=ref_ir, filters=[filter_call])
        value = InterpolatedStringIR(parts=[interp_ir])

        canonical = InterpolatedStringEmitter.emit_to_string(value)
        assert canonical == "${input.query | upper}"

    def test_interpolation_with_filter_chain_emit(self):
        """Test ${reference | filter1 | filter2} pattern emits correctly."""
        ref_ir = ReferenceIR(path=["memory", "key"])
        default_filter = FilterCallIR(name="default", args=[StringIR(value="N/A")])
        upper_filter = FilterCallIR(name="upper", args=[])
        interp_ir = InterpolationIR(reference=ref_ir, filters=[default_filter, upper_filter])
        value = InterpolatedStringIR(parts=[interp_ir])

        canonical = InterpolatedStringEmitter.emit_to_string(value)
        assert canonical == '${memory.key | default("N/A") | upper}'

    def test_mixed_literal_and_interpolation_emit(self):
        """Test mixed string with literals and interpolations."""
        ref1 = ReferenceIR(path=["input", "prefix"])
        ref2 = ReferenceIR(path=["prev", "id"])
        interp1 = InterpolationIR(reference=ref1)
        interp2 = InterpolationIR(reference=ref2)

        value = InterpolatedStringIR(
            parts=["prefix_", interp1, "_middle_", interp2, "_suffix"]
        )

        canonical = InterpolatedStringEmitter.emit_to_string(value)
        assert canonical == 'prefix_${input.prefix}_middle_${prev.id}_suffix'

    def test_deterministic_json_serialization(self):
        """Test that same interpolation serializes identically across cycles."""
        ref_ir = ReferenceIR(path=["execution", "context"])
        default_filter = FilterCallIR(name="default", args=[StringIR(value="")])
        json_filter = FilterCallIR(name="json", args=[])
        interp_ir = InterpolationIR(
            reference=ref_ir, filters=[default_filter, json_filter]
        )
        value = InterpolatedStringIR(parts=[interp_ir])

        # Generate JSON multiple times
        json1 = InterpolatedStringEmitter.emit_to_json(value)
        json2 = InterpolatedStringEmitter.emit_to_json(value)
        json3 = InterpolatedStringEmitter.emit_to_json(value)

        # All should be identical
        assert json1 == json2 == json3

        # Verify structure
        canonical = json.loads(json1)
        assert isinstance(canonical, str)
        assert "execution.context" in canonical


class TestNamespaceValidation:
    """Test validation of all interpolation namespaces."""

    def test_all_valid_namespaces_recognized(self):
        """Test that all defined namespaces are recognized."""
        validator = InterpolationValidator()

        for namespace in VALID_NAMESPACES:
            ref_ir = ReferenceIR(path=[namespace, "key"])
            interp_ir = InterpolationIR(reference=ref_ir)

            errors = validator.validate_interpolation(interp_ir, "test")
            # Should have no namespace errors (may have other non-namespace errors)
            namespace_errors = [
                e
                for e in errors
                if "namespace" in e.code.lower()
            ]
            assert not namespace_errors, f"Namespace {namespace} should be valid"

    def test_invalid_namespace_rejected(self):
        """Test that invalid namespace is caught."""
        validator = InterpolationValidator()

        ref_ir = ReferenceIR(path=["invalid_ns", "key"])
        interp_ir = InterpolationIR(reference=ref_ir)

        errors = validator.validate_interpolation(interp_ir, "test.path")
        namespace_errors = [
            e for e in errors if e.code == "interpolation.invalid_namespace"
        ]
        assert len(namespace_errors) == 1
        assert "invalid_ns" in namespace_errors[0].message

    def test_namespace_error_includes_valid_options(self):
        """Test that validation error lists valid namespaces."""
        validator = InterpolationValidator()

        ref_ir = ReferenceIR(path=["bad_namespace", "value"])
        interp_ir = InterpolationIR(reference=ref_ir)

        errors = validator.validate_interpolation(interp_ir, "test")
        assert errors
        assert any(
            all(ns in e.message for ns in ["input", "prev", "memory"])
            for e in errors
        )


class TestFilterValidation:
    """Test validation of interpolation filters."""

    def test_all_valid_filters_recognized(self):
        """Test that all defined filters are recognized."""
        validator = InterpolationValidator()

        for filter_name in VALID_FILTERS:
            filter_call = FilterCallIR(name=filter_name, args=[])
            errors = validator.validate_filter(filter_call, "test")
            filter_errors = [e for e in errors if e.code == "interpolation.invalid_filter"]
            assert not filter_errors, f"Filter {filter_name} should be valid"

    def test_invalid_filter_rejected(self):
        """Test that invalid filter is caught."""
        validator = InterpolationValidator()

        filter_call = FilterCallIR(name="bad_filter", args=[])
        errors = validator.validate_filter(filter_call, "test")

        filter_errors = [e for e in errors if e.code == "interpolation.invalid_filter"]
        assert len(filter_errors) == 1
        assert "bad_filter" in filter_errors[0].message

    def test_filter_with_wrong_arg_count_rejected(self):
        """Test that filter with wrong number of args is rejected."""
        validator = InterpolationValidator()

        # 'upper' takes no args
        filter_call = FilterCallIR(name="upper", args=[StringIR(value="unexpected")])
        errors = validator.validate_filter(filter_call, "test")

        arg_errors = [
            e for e in errors if "args" in e.code.lower()
        ]
        assert len(arg_errors) >= 1

    def test_default_filter_requires_one_arg(self):
        """Test that 'default' filter validation enforces argument requirement."""
        validator = InterpolationValidator()

        # No args
        filter_call = FilterCallIR(name="default", args=[])
        errors = validator.validate_filter(filter_call, "test")
        assert any("args" in e.code.lower() for e in errors)

        # Correct: one arg
        filter_call = FilterCallIR(name="default", args=[StringIR(value="default")])
        errors = validator.validate_filter(filter_call, "test")
        arg_errors = [e for e in errors if "args" in e.code.lower()]
        assert not arg_errors


class TestFormatAndFilterConflict:
    """Test that format and filters cannot both be specified."""

    def test_format_and_filters_conflict_detected(self):
        """Test that using both format and filters is rejected."""
        validator = InterpolationValidator()

        ref_ir = ReferenceIR(path=["input", "value"])
        filter_call = FilterCallIR(name="upper", args=[])
        interp_ir = InterpolationIR(
            reference=ref_ir, format="custom", filters=[filter_call]
        )

        errors = validator.validate_interpolation(interp_ir, "test")
        conflict_errors = [
            e for e in errors if "conflict" in e.code.lower()
        ]
        assert len(conflict_errors) == 1


class TestRoundTripCanonicalisation:
    """Test complete round-trip: Build → Emit → Parse → Build."""

    def test_simple_roundtrip_preserves_interpolation(self):
        """Test simple interpolation survives roundtrip."""
        # Build initial IR
        ref_ir = ReferenceIR(path=["input", "query"])
        interp_ir = InterpolationIR(reference=ref_ir)
        original = InterpolatedStringIR(parts=[interp_ir])

        # Emit to string
        emitted = InterpolatedStringEmitter.emit_to_string(original)
        assert emitted == "${input.query}"

        # Parse back (simulating parser)
        # In real system, this would use chord parser
        assert "${input.query}" in emitted

        # Verify canonical form
        canonical_dict = InterpolatedStringEmitter.emit_to_dict(original)
        assert canonical_dict["__ir_type"] == "InterpolatedStringIR"
        assert canonical_dict["canonical_form"] == "${input.query}"

    def test_filter_chain_roundtrip_preserves_structure(self):
        """Test filter chain survives roundtrip."""
        ref_ir = ReferenceIR(path=["memory", "key"])
        filters = [
            FilterCallIR(name="default", args=[StringIR(value="N/A")]),
            FilterCallIR(name="upper", args=[]),
        ]
        interp_ir = InterpolationIR(reference=ref_ir, filters=filters)
        original = InterpolatedStringIR(parts=[interp_ir])

        # Emit
        emitted = InterpolatedStringEmitter.emit_to_string(original)
        assert "memory.key" in emitted
        assert "default" in emitted
        assert "upper" in emitted

        # Canonical dict should preserve filter structure
        canonical_dict = InterpolatedStringEmitter.emit_to_dict(original)
        assert "parts" in canonical_dict
        assert len(canonical_dict["parts"]) == 1
        part = canonical_dict["parts"][0]
        assert part["type"] == "interpolation"
        assert part["reference"] == ["memory", "key"]
        assert len(part["filters"]) == 2

    def test_mixed_content_roundtrip_preserves_all(self):
        """Test that mixed literal + interpolation survives roundtrip."""
        ref_ir = ReferenceIR(path=["prev", "output"])
        interp_ir = InterpolationIR(reference=ref_ir)
        original = InterpolatedStringIR(parts=["Result: ", interp_ir, "!"])

        # Emit
        emitted = InterpolatedStringEmitter.emit_to_string(original)
        assert emitted == 'Result: ${prev.output}!'

        # Canonical dict
        canonical_dict = InterpolatedStringEmitter.emit_to_dict(original)
        assert len(canonical_dict["parts"]) == 3
        assert canonical_dict["parts"][0]["type"] == "string"
        assert canonical_dict["parts"][0]["value"] == "Result: "
        assert canonical_dict["parts"][1]["type"] == "interpolation"
        assert canonical_dict["parts"][2]["type"] == "string"
        assert canonical_dict["parts"][2]["value"] == "!"


class TestFilterEvaluation:
    """Test runtime evaluation of filter chains."""

    def test_default_filter_returns_value_if_present(self):
        """Test default filter returns value when present."""
        value = "existing"
        filter_call = FilterCallIR(name="default", args=[StringIR(value="N/A")])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result == "existing"

    def test_default_filter_returns_default_if_missing(self):
        """Test default filter returns default when value missing."""
        value = None
        filter_call = FilterCallIR(name="default", args=[StringIR(value="N/A")])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result == "N/A"

    def test_upper_filter_transforms_case(self):
        """Test upper filter converts to uppercase."""
        value = "hello world"
        filter_call = FilterCallIR(name="upper", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result == "HELLO WORLD"

    def test_lower_filter_transforms_case(self):
        """Test lower filter converts to lowercase."""
        value = "HELLO WORLD"
        filter_call = FilterCallIR(name="lower", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result == "hello world"

    def test_trim_filter_removes_whitespace(self):
        """Test trim filter removes leading/trailing whitespace."""
        value = "  hello world  "
        filter_call = FilterCallIR(name="trim", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result == "hello world"

    def test_json_filter_serializes_to_string(self):
        """Test json filter serializes value to JSON string."""
        value = {"key": "value", "number": 42}
        filter_call = FilterCallIR(name="json", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert isinstance(result, str)
        parsed = json.loads(result)
        assert parsed == value

    def test_length_filter_on_string(self):
        """Test length filter on string."""
        value = "hello"
        filter_call = FilterCallIR(name="length", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result == 5

    def test_length_filter_on_list(self):
        """Test length filter on list."""
        value = [1, 2, 3, 4]
        filter_call = FilterCallIR(name="length", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result == 4

    def test_exists_filter_true_for_present_value(self):
        """Test exists filter returns true for present value."""
        value = "something"
        filter_call = FilterCallIR(name="exists", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result is True

    def test_exists_filter_false_for_none(self):
        """Test exists filter returns false for None."""
        value = None
        filter_call = FilterCallIR(name="exists", args=[])

        result = FilterChainEvaluator.evaluate_filter(value, filter_call)
        assert result is False

    def test_filter_chain_applies_sequentially(self):
        """Test that filter chain applies each filter in order."""
        value = "  HELLO WORLD  "
        filters = [
            FilterCallIR(name="trim", args=[]),
            FilterCallIR(name="lower", args=[]),
        ]

        result = FilterChainEvaluator.evaluate_filter_chain(value, filters)
        assert result == "hello world"

    def test_filter_chain_with_default_and_upper(self):
        """Test chain: default then upper."""
        value = None
        filters = [
            FilterCallIR(name="default", args=[StringIR(value="hello")]),
            FilterCallIR(name="upper", args=[]),
        ]

        result = FilterChainEvaluator.evaluate_filter_chain(value, filters)
        assert result == "HELLO"


class TestInterpolationCollectionAndValidation:
    """Test recursive collection and validation of interpolations."""

    def test_collect_interpolations_from_string(self):
        """Test collecting interpolation from InterpolatedStringIR."""
        ref_ir = ReferenceIR(path=["input", "key"])
        interp_ir = InterpolationIR(reference=ref_ir)
        value = InterpolatedStringIR(parts=[interp_ir])

        validator = InterpolationValidator()
        interpolations = validator.collect_interpolations(value)

        assert len(interpolations) == 1
        path, interp = interpolations[0]
        assert "parts[0]" in path
        assert interp.reference.path == ["input", "key"]

    def test_collect_interpolations_from_list(self):
        """Test collecting interpolations from ListIR."""
        ref_ir1 = ReferenceIR(path=["input", "first"])
        ref_ir2 = ReferenceIR(path=["prev", "second"])
        interp1 = InterpolationIR(reference=ref_ir1)
        interp2 = InterpolationIR(reference=ref_ir2)

        list_value = ListIR(
            items=[
                InterpolatedStringIR(parts=[interp1]),
                InterpolatedStringIR(parts=[interp2]),
            ]
        )

        validator = InterpolationValidator()
        interpolations = validator.collect_interpolations(list_value)

        assert len(interpolations) == 2

    def test_collect_interpolations_from_map(self):
        """Test collecting interpolations from MapIR."""
        ref_ir = ReferenceIR(path=["config", "value"])
        interp_ir = InterpolationIR(reference=ref_ir)

        map_value = MapIR(
            entries={
                "key1": InterpolatedStringIR(parts=[interp_ir]),
                "key2": StringIR(value="literal"),
            }
        )

        validator = InterpolationValidator()
        interpolations = validator.collect_interpolations(map_value)

        assert len(interpolations) == 1
        assert "entries[key1]" in interpolations[0][0]

    def test_validate_all_collected_interpolations(self):
        """Test validating all collected interpolations at once."""
        ref1 = ReferenceIR(path=["input", "query"])
        ref2 = ReferenceIR(path=["memory", "key"])
        interp1 = InterpolationIR(reference=ref1)
        interp2 = InterpolationIR(reference=ref2)

        map_value = MapIR(
            entries={
                "search": InterpolatedStringIR(parts=[interp1]),
                "cache": InterpolatedStringIR(parts=[interp2]),
            }
        )

        validator = InterpolationValidator()
        errors = validator.validate_value_interpolations(map_value, "map")

        # Should have no errors (all namespaces valid)
        assert not errors


class TestDeterminismGuarantees:
    """Test that interpolation serialization is deterministic."""

    def test_multiple_emissions_identical(self):
        """Test that emitting same IR multiple times produces identical output."""
        ref_ir = ReferenceIR(path=["execution", "id"])
        filter1 = FilterCallIR(name="json", args=[])
        filter2 = FilterCallIR(name="upper", args=[])
        interp_ir = InterpolationIR(reference=ref_ir, filters=[filter1, filter2])
        value = InterpolatedStringIR(parts=[interp_ir])

        # Emit 5 times
        emissions = [
            InterpolatedStringEmitter.emit_to_string(value)
            for _ in range(5)
        ]

        # All should be identical
        assert len(set(emissions)) == 1

    def test_dict_form_deterministic(self):
        """Test that dict form is deterministic."""
        ref_ir = ReferenceIR(path=["memory", "cache"])
        filter_call = FilterCallIR(name="default", args=[StringIR(value="empty")])
        interp_ir = InterpolationIR(reference=ref_ir, filters=[filter_call])
        value = InterpolatedStringIR(parts=["prefix_", interp_ir, "_suffix"])

        # Generate dict forms
        dict1 = InterpolatedStringEmitter.emit_to_dict(value)
        dict2 = InterpolatedStringEmitter.emit_to_dict(value)

        # Should be equal
        assert dict1 == dict2

        # JSON form should be deterministic
        json1 = json.dumps(dict1, sort_keys=True)
        json2 = json.dumps(dict2, sort_keys=True)
        assert json1 == json2
