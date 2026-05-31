"""Tests for X.5.3.4 — Canonical Error Normalisation."""

from __future__ import annotations

from chorais.scena.canonical import CanonicalError, CanonicalScena
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.canonicalisation.passes.error_normalisation import (
    ErrorNormalisationPass,
    _normalise_error_code,
    _normalise_message,
    _normalise_severity,
)
from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.trace_normalisation import TraceNormalisationPass
from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.model import ExpandedScena, ExpandedStage


def _expanded_with_errors(errors: tuple[ExpansionError, ...]) -> ExpandedScena:
    return ExpandedScena(
        name="errors_demo",
        stages=(ExpandedStage(name="extract", type="python"),),
        transitions=(),
        errors=errors,
    )


class TestSeverityNormalisation:
    def test_warn_maps_to_warning(self) -> None:
        assert _normalise_severity("warn") == "warning"

    def test_case_insensitive(self) -> None:
        assert _normalise_severity("ERROR") == "error"

    def test_critical_maps_to_fatal(self) -> None:
        assert _normalise_severity("critical") == "fatal"

    def test_unknown_defaults_to_error(self) -> None:
        assert _normalise_severity("mystery") == "error"


class TestErrorCodeNormalisation:
    def test_upper_snake_normalisation(self) -> None:
        assert _normalise_error_code("expansion cycle detected") == "EXPANSION_CYCLE_DETECTED"

    def test_known_registry_value_preserved(self) -> None:
        assert _normalise_error_code("SCENA_VALIDATION_FAILED") == "SCENA_VALIDATION_FAILED"

    def test_scena_prefix_allowed(self) -> None:
        assert _normalise_error_code("scena_custom_failure") == "SCENA_CUSTOM_FAILURE"

    def test_unknown_without_prefix_maps_to_unknown(self) -> None:
        assert _normalise_error_code("boom") == "SCENA_UNKNOWN_ERROR"

    def test_empty_maps_to_unknown(self) -> None:
        assert _normalise_error_code("") == "SCENA_UNKNOWN_ERROR"


class TestMessageNormalisation:
    def test_trims_whitespace(self) -> None:
        assert _normalise_message("  failed  ") == "failed"

    def test_collapses_internal_whitespace(self) -> None:
        assert _normalise_message("a\n\t  b") == "a b"

    def test_none_message_falls_back(self) -> None:
        assert _normalise_message(None) == "Unknown error"


class TestErrorPass:
    def test_pass_name(self) -> None:
        assert ErrorNormalisationPass.name == "error_normalisation"

    def test_pass_builds_canonical_errors(self) -> None:
        expanded = _expanded_with_errors(
            (
                ExpansionError(code="expansion_cycle_detected", message="cycle", severity="error"),
            )
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)
        ErrorNormalisationPass().run(ctx)

        assert len(ctx.canon_errors) == 1
        assert isinstance(ctx.canon_errors[0], CanonicalError)

    def test_pass_normalises_severity_code_message(self) -> None:
        expanded = _expanded_with_errors(
            (
                ExpansionError(
                    code="expansion cycle detected",
                    message="  cycle   detected\n",
                    severity="warning",
                ),
            )
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)
        ErrorNormalisationPass().run(ctx)

        err = ctx.canon_errors[0]
        assert err.severity == "warning"
        assert err.code == "EXPANSION_CYCLE_DETECTED"
        assert err.message == "cycle detected"

    def test_pass_orders_errors_by_severity_code_message(self) -> None:
        expanded = _expanded_with_errors(
            (
                ExpansionError(code="scena_b", message="z", severity="warning"),
                ExpansionError(code="scena_a", message="y", severity="error"),
                ExpansionError(code="scena_a", message="x", severity="error"),
            )
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)
        ErrorNormalisationPass().run(ctx)

        ordered = [(e.severity, e.code, e.message) for e in ctx.canon_errors]
        assert ordered == sorted(ordered)

    def test_pass_routes_details_through_metadata_normaliser(self) -> None:
        expanded = _expanded_with_errors(
            (
                ExpansionError(
                    code="SCENA_TEST",
                    message="m",
                    details={"b": 2.0, "a": 1, "bad": object()},
                ),
            )
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)
        ErrorNormalisationPass().run(ctx)

        details = dict(ctx.canon_errors[0].details)
        assert details["a"] == 1
        assert details["b"] == 2
        assert "bad" not in details


class TestEngineAndApiIntegration:
    def test_default_engine_error_pass_is_concrete(self) -> None:
        engine = default_engine()
        assert isinstance(engine.passes[4], ErrorNormalisationPass)

    def test_engine_emits_canonical_errors(self) -> None:
        expanded = _expanded_with_errors(
            (
                ExpansionError(code="SCENA_VALIDATION_FAILED", message="validation failed", severity="error"),
            )
        )
        canon = default_engine().run(expanded)
        assert isinstance(canon, CanonicalScena)
        assert len(canon.errors) == 1
        assert canon.errors[0].code == "SCENA_VALIDATION_FAILED"

    def test_canonicalise_api_includes_normalised_errors(self) -> None:
        expanded = _expanded_with_errors(
            (
                ExpansionError(code="scena_validation_failed", message="  failed  ", severity="error"),
            )
        )
        canon = canonicalise(expanded)
        assert len(canon.errors) == 1
        assert canon.errors[0].code == "SCENA_VALIDATION_FAILED"
        assert canon.errors[0].message == "failed"

    def test_error_schema_fields_present(self) -> None:
        expanded = _expanded_with_errors((ExpansionError(code="X", message="m"),))
        canon = default_engine().run(expanded)
        payload = canon.errors[0].to_dict()
        assert set(payload.keys()) == {"severity", "code", "message", "details"}

    def test_error_normalisation_is_deterministic(self) -> None:
        expanded = _expanded_with_errors(
            (
                ExpansionError(code="scena_a", message="y", severity="error"),
                ExpansionError(code="scena_b", message="z", severity="warning"),
            )
        )
        canon1 = default_engine().run(expanded)
        canon2 = default_engine().run(expanded)
        assert [e.to_dict() for e in canon1.errors] == [e.to_dict() for e in canon2.errors]
