from __future__ import annotations

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import ExpansionError, has_explicit_severity_policy, resolve_severity
from chorais.scena.expansion.passes.error_aggregation import ExpansionErrorAggregationPass
from chorais.scena.validated import ValidatedMetadata, ValidatedScena, ValidatedStage


def _validated_scena() -> ValidatedScena:
    return ValidatedScena(
        name="severity-demo",
        stages=(
            ValidatedStage(
                name="alpha",
                type="python",
                index=0,
                config={"entry": "main.py"},
                metadata=ValidatedMetadata(values={}),
            ),
        ),
        metadata=ValidatedMetadata(values={}),
    )


def _run(errors: list[ExpansionError]) -> ExpansionContext:
    ctx = ExpansionContext(validated=_validated_scena(), registry=None)
    for err in errors:
        ctx.add_error(err)
    ExpansionErrorAggregationPass().run(ctx)
    return ctx


def test_prefix_matching_maps_expected_severity() -> None:
    assert resolve_severity("SCENA_OVERLAY_CONFLICT") == "error"
    assert resolve_severity("SCENA_EXPANSION_UNKNOWN") == "error"
    assert resolve_severity("SCENA_EXPANSION_CYCLE_DEPENDENCY") == "error"
    assert resolve_severity("SCENA_INHERITANCE_CYCLE") == "error"
    assert resolve_severity("SCENA_INHERITANCE_CONFLICT") == "error"
    assert resolve_severity("SCENA_METADATA_TYPE_MISMATCH") == "error"
    assert resolve_severity("SCENA_DETERMINISM_INDEX_DRIFT") == "error"
    assert resolve_severity("SCENA_EXPANSION_DEPRECATED_FIELD") == "warning"


def test_fallback_behavior_for_unknown_codes_is_error() -> None:
    assert resolve_severity("CUSTOM_UNMAPPED_CODE") == "error"
    assert has_explicit_severity_policy("CUSTOM_UNMAPPED_CODE") is False


def test_integration_aggregation_uses_policy_not_heuristics() -> None:
    ctx = _run(
        [
            ExpansionError(code="SCENA_EXPANSION_DEPRECATED_CONFLICT", message="deprecated conflict", severity="error"),
            ExpansionError(code="SCENA_METADATA_DEPRECATED_FIELD", message="deprecated metadata", severity="warning"),
        ]
    )

    by_code = {err.code: err for err in ctx.errors}
    assert by_code["SCENA_EXPANSION_DEPRECATED_CONFLICT"].severity == "warning"
    assert by_code["SCENA_METADATA_DEPRECATED_FIELD"].severity == "error"


def test_missing_policy_detection_emits_governance_warning() -> None:
    ctx = _run(
        [
            ExpansionError(code="CUSTOM_UNMAPPED_CODE", message="unmapped"),
        ]
    )

    policy_warnings = [err for err in ctx.errors if err.code == "SCENA_SEVERITY_POLICY_MISSING"]
    assert policy_warnings
    assert policy_warnings[0].severity == "warning"
    assert policy_warnings[0].origin == "severity_policy"
    assert policy_warnings[0].details["missing_code"] == "CUSTOM_UNMAPPED_CODE"


def test_severity_assignment_is_deterministic_across_runs() -> None:
    errors = [
        ExpansionError(code="SCENA_EXPANSION_UNKNOWN", message="u1"),
        ExpansionError(code="SCENA_EXPANSION_DEPRECATED_FIELD", message="d1"),
        ExpansionError(code="CUSTOM_UNMAPPED_CODE", message="x1"),
    ]

    ctx1 = _run(list(errors))
    ctx2 = _run(list(reversed(errors)))

    assert [err.to_dict() for err in ctx1.errors] == [err.to_dict() for err in ctx2.errors]
