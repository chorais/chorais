"""L-3 negative-conformance conformance tests for the Chord sanity mechanism.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01,
Work Unit C (L3-01..L3-12 acceptance matrix).

Verifies that expected-failure markers are genuinely enforced at the correct
validation layer by chord/tools/chord_sanity.py:

  // @expect_parse_error      - parse must fail
  // @expect_ir_error         - parse must succeed, lowering must fail
  // @expect_validation_error - parse and lowering must succeed,
                                IRValidator must raise IRValidationError

A fixture must NOT pass merely because an unrelated exception is raised, and
a failure at the wrong layer must be reported as WrongLayer.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from chord.tools.chord_sanity import ChordSanityChecker  # noqa: E402

TESTS_DIR = PROJECT_ROOT / "tests"
GOLDEN_ERRORS_DIR = PROJECT_ROOT / "tests" / "golden" / "errors"


def _checker() -> ChordSanityChecker:
    return ChordSanityChecker()


def _last_error(checker: ChordSanityChecker):
    assert checker.errors, "expected at least one recorded error"
    return checker.errors[-1]


def _write(tmp_path: Path, name: str, marker: str | None, body: str) -> Path:
    path = tmp_path / name
    content = (marker + "\n" + body) if marker else body
    path.write_text(content)
    return path


# --------------------------------------------------------------------------
# Positive body used to build files that parse and lower cleanly.
# --------------------------------------------------------------------------

VALID_BODY = """assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > Probe@1.0.0 {
  stage transition {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
"""

# IR-layer negative: duplicate scena stage name fails in IRBuilder.
IR_NEGATIVE_BODY = """assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > Probe@1.0.0 {
  stage transition {
    tool noop()
  }
  stage transition {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
"""

# Validation-layer negative: chorus references an undeclared assembly.
VALIDATION_NEGATIVE_BODY = """assembly Main@1.0 {}

chorus > Suite@1.0 {
  assemblies { main Missing@1.0 }
}

scena > Probe@1.0.0 {
  stage transition {
    tool noop()
  }
  run { chorus: Suite@1.0 }
}
"""

# Parse-layer negative: mismatched input.
PARSE_NEGATIVE_BODY = """this is not chord source at all !!!
"""


# --------------------------------------------------------------------------
# L3-01 / L3-12: existing corpus parser negatives still pass.
# --------------------------------------------------------------------------

def test_l3_01_existing_parser_negative_fixture_passes():
    fixture = GOLDEN_ERRORS_DIR / "parse_error.chord"
    assert fixture.exists()
    checker = _checker()
    assert checker.check_file(fixture) is True
    assert checker.files_passed == 1
    assert checker.files_failed == 0


@pytest.mark.parametrize(
    "fixture_name",
    [
        "parse_error.chord",
        "aggregate_invalid_timeout_mode.chord",
        "parallel_lowercase_strategy_all.chord",
        "parallel_parenthesised_quorum.chord",
        "wait_invalid_timeout_duration.chord",
        "wait_invalid_timeout_mode.chord",
        "wait_timeout_missing_duration.chord",
        "ir_error.chord",
        "validation_error.chord",
    ],
)
def test_l3_12_golden_error_fixtures_all_pass(fixture_name):
    fixture = GOLDEN_ERRORS_DIR / fixture_name
    assert fixture.exists()
    checker = _checker()
    assert checker.check_file(fixture) is True, checker.format_human_readable()


# --------------------------------------------------------------------------
# L3-02: parser-negative fixture that unexpectedly parses must FAIL.
# --------------------------------------------------------------------------

def test_l3_02_parse_negative_unexpectedly_parses_fails(tmp_path):
    fixture = _write(tmp_path, "unexpected_parse_success.chord",
                     "// @expect_parse_error", VALID_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "UnexpectedSuccess"


# --------------------------------------------------------------------------
# L3-03 / L3-04: IR-layer expectations.
# --------------------------------------------------------------------------

def test_l3_03_expected_ir_failure_passes(tmp_path):
    fixture = _write(tmp_path, "ir_negative.chord",
                     "// @expect_ir_error", IR_NEGATIVE_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is True
    assert checker.files_passed == 1
    assert checker.files_failed == 0


def test_l3_04_expected_ir_failure_absent_fails(tmp_path):
    fixture = _write(tmp_path, "ir_unexpected_success.chord",
                     "// @expect_ir_error", VALID_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "UnexpectedSuccess"


# --------------------------------------------------------------------------
# L3-05 / L3-06: validation-layer expectations.
# --------------------------------------------------------------------------

def test_l3_05_expected_validation_failure_passes(tmp_path):
    fixture = _write(tmp_path, "validation_negative.chord",
                     "// @expect_validation_error", VALIDATION_NEGATIVE_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is True
    assert checker.files_passed == 1
    assert checker.files_failed == 0


def test_l3_06_expected_validation_failure_absent_fails(tmp_path):
    fixture = _write(tmp_path, "validation_unexpected_success.chord",
                     "// @expect_validation_error", VALID_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "UnexpectedSuccess"


# --------------------------------------------------------------------------
# L3-07: failures at the wrong layer must FAIL, not pass.
# --------------------------------------------------------------------------

def test_l3_07a_ir_expectation_with_parse_failure_fails_wrong_layer(tmp_path):
    fixture = _write(tmp_path, "wrong_layer_parse.chord",
                     "// @expect_ir_error", PARSE_NEGATIVE_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "WrongLayer"


def test_l3_07b_validation_expectation_with_parse_failure_fails_wrong_layer(tmp_path):
    fixture = _write(tmp_path, "wrong_layer_parse_val.chord",
                     "// @expect_validation_error", PARSE_NEGATIVE_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "WrongLayer"


def test_l3_07c_validation_expectation_with_lowering_failure_fails_wrong_layer(tmp_path):
    fixture = _write(tmp_path, "wrong_layer_lower.chord",
                     "// @expect_validation_error", IR_NEGATIVE_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "WrongLayer"


# --------------------------------------------------------------------------
# L3-08: unrecognised expectation markers produce an explicit diagnostic.
# --------------------------------------------------------------------------

def test_l3_08_unrecognised_marker_fails_explicitly(tmp_path):
    fixture = _write(tmp_path, "unknown_marker.chord",
                     "// @expect_wobble_error", VALID_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "UnsupportedExpectationMarker"


def test_l3_08_multiple_markers_fails_explicitly(tmp_path):
    fixture = _write(tmp_path, "multi_marker.chord",
                     "// @expect_parse_error // @expect_ir_error", VALID_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is False
    error = _last_error(checker)
    assert error.error_type == "UnsupportedExpectationMarker"


# --------------------------------------------------------------------------
# L3-09: valid positive fixture passes unchanged.
# --------------------------------------------------------------------------

def test_l3_09_positive_fixture_passes(tmp_path):
    fixture = _write(tmp_path, "positive.chord", None, VALID_BODY)
    checker = _checker()
    assert checker.check_file(fixture) is True
    assert checker.files_passed == 1
    assert checker.files_failed == 0


# --------------------------------------------------------------------------
# L3-10: mixed positive and negative corpus produces correct aggregates.
# --------------------------------------------------------------------------

def test_l3_10_mixed_corpus_aggregate(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    _write(corpus, "a_positive.chord", None, VALID_BODY)
    _write(corpus, "b_positive.chord", None, VALID_BODY)
    _write(corpus, "c_parse_negative.chord", "// @expect_parse_error",
           PARSE_NEGATIVE_BODY)
    _write(corpus, "d_ir_negative.chord", "// @expect_ir_error",
           IR_NEGATIVE_BODY)
    _write(corpus, "e_validation_negative.chord", "// @expect_validation_error",
           VALIDATION_NEGATIVE_BODY)

    checker = _checker()
    checker.check_directory(corpus)
    summary = checker.get_summary()
    assert summary.files_scanned == 5
    assert summary.files_passed == 5
    assert summary.files_failed == 0
    assert summary.total_errors == 0


# --------------------------------------------------------------------------
# L3-11: repeated execution is stable.
# --------------------------------------------------------------------------

def test_l3_11_repeated_execution_stable(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    _write(corpus, "positive.chord", None, VALID_BODY)
    _write(corpus, "parse_negative.chord", "// @expect_parse_error",
           PARSE_NEGATIVE_BODY)
    _write(corpus, "ir_negative.chord", "// @expect_ir_error", IR_NEGATIVE_BODY)
    _write(corpus, "validation_negative.chord", "// @expect_validation_error",
           VALIDATION_NEGATIVE_BODY)
    # One wrong-layer file to exercise the failing path repeatedly.
    _write(corpus, "wrong_layer.chord", "// @expect_validation_error",
           IR_NEGATIVE_BODY)

    first = _checker()
    first.check_directory(corpus)
    second = _checker()
    second.check_directory(corpus)

    assert first.get_summary() == second.get_summary()
    assert [(e.file, e.error_type) for e in first.errors] == [
        (e.file, e.error_type) for e in second.errors
    ]
