"""Tests for X.5.3.3 — Canonical Trace Normalisation."""

from __future__ import annotations

from datetime import datetime, timezone

from chorais.scena.canonical import CanonicalScena, CanonicalTraceEvent
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.trace_normalisation import (
    TraceNormalisationPass,
    _canonical_details,
    _canonical_stage_id,
    _canonicalise_timestamp,
    _normalise_event_type,
)
from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
from chorais.scena.expansion.model import ExpandedScena, ExpandedStage
from chorais.scena.expansion.trace import ExpansionTrace, TraceEvent


def _expanded_with_trace(events: tuple[TraceEvent, ...]) -> ExpandedScena:
    return ExpandedScena(
        name="trace_demo",
        stages=(
            ExpandedStage(name="extract", type="python"),
            ExpandedStage(name="load", type="sql"),
        ),
        transitions=(),
        trace=ExpansionTrace(events=events),
    )


class TestEventTypeNormalisation:
    def test_lower_snake_case_preserved(self) -> None:
        assert _normalise_event_type("stage_started") == "stage_started"

    def test_camel_case_normalised(self) -> None:
        assert _normalise_event_type("StageCompleted") == "stage_completed"

    def test_mixed_punctuation_normalised(self) -> None:
        assert _normalise_event_type("transition-fired.now") == "unknown_event"

    def test_unknown_event_maps_to_unknown(self) -> None:
        assert _normalise_event_type("myCustomEvent") == "unknown_event"

    def test_empty_event_maps_to_unknown(self) -> None:
        assert _normalise_event_type("  ") == "unknown_event"


class TestTimestampNormalisation:
    def test_iso_z_string_to_millisecond_utc(self) -> None:
        event = TraceEvent(
            kind="stage_started",
            target_path="stages.extract",
            details={"timestamp": "2024-01-15T12:34:56.789123Z"},
        )
        assert _canonicalise_timestamp(event) == "2024-01-15T12:34:56.789Z"

    def test_offset_string_converted_to_utc(self) -> None:
        event = TraceEvent(
            kind="stage_started",
            target_path="stages.extract",
            details={"timestamp": "2024-01-15T14:34:56.789+02:00"},
        )
        assert _canonicalise_timestamp(event) == "2024-01-15T12:34:56.789Z"

    def test_datetime_value_supported(self) -> None:
        event = TraceEvent(
            kind="stage_started",
            target_path="stages.extract",
            details={"timestamp": datetime(2024, 1, 15, 12, 34, 56, 789999, tzinfo=timezone.utc)},
        )
        assert _canonicalise_timestamp(event) == "2024-01-15T12:34:56.789Z"

    def test_semantic_context_timestamp_fallback(self) -> None:
        event = TraceEvent(
            kind="stage_started",
            target_path="stages.extract",
            semantic_context={"timestamp": "2024-01-15T12:34:56.001Z"},
        )
        assert _canonicalise_timestamp(event) == "2024-01-15T12:34:56.001Z"

    def test_missing_timestamp_uses_epoch(self) -> None:
        event = TraceEvent(kind="stage_started", target_path="stages.extract")
        assert _canonicalise_timestamp(event) == "1970-01-01T00:00:00.000Z"


class TestStageIdResolution:
    def test_details_target_stage_used(self) -> None:
        event = TraceEvent(
            kind="stage_started",
            target_path="stages.extract",
            details={"target_stage": "extract"},
        )
        assert _canonical_stage_id(event, {"extract": "stage_extract"}) == "stage_extract"

    def test_target_path_stage_prefix_used(self) -> None:
        event = TraceEvent(kind="stage_started", target_path="stages.load.config")
        assert _canonical_stage_id(event, {"load": "stage_load"}) == "stage_load"

    def test_unresolved_stage_falls_back_unknown(self) -> None:
        event = TraceEvent(kind="stage_started", target_path="clusters.analytics")
        assert _canonical_stage_id(event, {"load": "stage_load"}) == "stage_unknown"


class TestTraceDetailsNormalisation:
    def test_details_include_governed_fields(self) -> None:
        event = TraceEvent(
            kind="overlay_application",
            target_path="stages.extract",
            group="overlay",
            ast_path="ast.stages[0]",
            origin="overlay:prod",
            semantic_context={"scope": "root"},
            details={"overlay_name": "prod", "extra": 1},
        )
        details = _canonical_details(event)
        assert details["group"] == "overlay"
        assert details["target_path"] == "stages.extract"
        assert details["overlay_name"] == "prod"
        assert details["extra"] == 1

    def test_details_prune_non_canonical_values(self) -> None:
        event = TraceEvent(
            kind="stage_started",
            target_path="stages.extract",
            details={"ok": 1, "bad": object()},
        )
        details = _canonical_details(event)
        assert details["ok"] == 1
        assert "bad" not in details


class TestTracePass:
    def test_pass_name(self) -> None:
        assert TraceNormalisationPass.name == "trace_normalisation"

    def test_pass_produces_canonical_trace_events(self) -> None:
        expanded = _expanded_with_trace(
            (
                TraceEvent(
                    kind="stage_started",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-15T12:34:56.100Z"},
                ),
            )
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)

        assert len(ctx.canon_trace) == 1
        assert isinstance(ctx.canon_trace[0], CanonicalTraceEvent)

    def test_trace_sorted_by_stage_event_timestamp(self) -> None:
        expanded = _expanded_with_trace(
            (
                TraceEvent(kind="StageCompleted", target_path="stages.load", details={"timestamp": "2024-01-15T12:34:56.300Z"}),
                TraceEvent(kind="stage_started", target_path="stages.extract", details={"timestamp": "2024-01-15T12:34:56.200Z"}),
                TraceEvent(kind="stage_started", target_path="stages.extract", details={"timestamp": "2024-01-15T12:34:56.100Z"}),
            )
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)

        ordered = [(e.stage_id, e.event, e.timestamp) for e in ctx.canon_trace]
        assert ordered == sorted(ordered)

    def test_pass_routes_details_through_metadata_normaliser(self) -> None:
        expanded = _expanded_with_trace(
            (
                TraceEvent(
                    kind="stage_started",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-15T12:34:56.100Z", "nan": float("nan"), "a": 1},
                ),
            )
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)

        details = dict(ctx.canon_trace[0].details)
        assert details["a"] == 1
        assert "nan" not in details


class TestEngineAndApiIntegration:
    def test_default_engine_trace_pass_is_concrete(self) -> None:
        engine = default_engine()
        assert isinstance(engine.passes[3], TraceNormalisationPass)

    def test_engine_emits_trace_on_canonical_scena(self) -> None:
        expanded = _expanded_with_trace(
            (
                TraceEvent(
                    kind="stage_started",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-15T12:34:56.123Z"},
                ),
            )
        )
        canon = default_engine().run(expanded)
        assert isinstance(canon, CanonicalScena)
        assert len(canon.trace) == 1
        assert canon.trace[0].stage_id == "stage_extract"

    def test_canonicalise_api_includes_trace(self) -> None:
        expanded = _expanded_with_trace(
            (
                TraceEvent(
                    kind="stage_started",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-15T12:34:56.123Z"},
                ),
            )
        )
        canon = canonicalise(expanded)
        assert len(canon.trace) == 1

    def test_trace_schema_fields_present(self) -> None:
        expanded = _expanded_with_trace(
            (
                TraceEvent(
                    kind="stage_started",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-15T12:34:56.123Z"},
                ),
            )
        )
        canon = default_engine().run(expanded)
        payload = canon.trace[0].to_dict()
        assert set(payload.keys()) == {"stage_id", "event", "timestamp", "details"}

    def test_trace_normalisation_is_deterministic(self) -> None:
        expanded = _expanded_with_trace(
            (
                TraceEvent(kind="StageCompleted", target_path="stages.load", details={"timestamp": "2024-01-15T12:34:56.300Z"}),
                TraceEvent(kind="stage_started", target_path="stages.extract", details={"timestamp": "2024-01-15T12:34:56.200Z"}),
            )
        )
        canon1 = default_engine().run(expanded)
        canon2 = default_engine().run(expanded)
        assert [e.to_dict() for e in canon1.trace] == [e.to_dict() for e in canon2.trace]
