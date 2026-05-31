"""Tests for X.5.3.8 — Metadata Decision Trace Integration.

Acceptance criteria:
AC1  Every normalisation decision emits a ``CanonicalTraceEvent(event="metadata_normalised")``.
AC2  Events have deterministic epoch timestamp ``1970-01-01T00:00:00.000Z``.
AC3  Event details contain at minimum ``path``, ``action``, ``reason``.
AC4  MetadataNormalisationPass appends events to ``ctx.canon_trace``.
AC5  TraceNormalisationPass merges pre-formed events instead of replacing them.
AC6  ``normalise_metadata_tracked`` output is identical to ``normalise_metadata``.
AC7  Clean input (no decisions needed) emits no events.
AC8  Full ``canonicalise()`` trace contains metadata decision events, deterministically ordered.
AC9  ``METADATA_TRACE_EMISSION_FAILED`` error is recorded when emission fails.
"""

from __future__ import annotations

import math
from typing import Any

import pytest

from chorais.scena.canonical import CanonicalError, CanonicalMetadata, CanonicalTraceEvent
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.canonicalisation.metadata import (
    normalise_metadata,
    normalise_metadata_tracked,
)
from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.trace_normalisation import TraceNormalisationPass
from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
)
from chorais.scena.expansion.trace import ExpansionTrace, TraceEvent

_EPOCH_TS = "1970-01-01T00:00:00.000Z"


# ---------------------------------------------------------------------------
# Shared fixtures
# ---------------------------------------------------------------------------

def _expanded_clean() -> ExpandedScena:
    """Scena whose metadata is fully canonical — no decisions needed."""
    return ExpandedScena(
        name="clean",
        metadata=ExpandedMetadata(values={"env": "prod", "retries": 3}),
        stages=(
            ExpandedStage(
                name="extract",
                type="python",
                metadata=ExpandedMetadata(values={"team": "data"}),
            ),
        ),
        transitions=(),
    )


def _expanded_with_decisions() -> ExpandedScena:
    """Scena with metadata that will trigger all decision types."""
    return ExpandedScena(
        name="demo",
        metadata=ExpandedMetadata(
            values={
                "ok": "keep",
                "nan_val": float("nan"),
                "inf_val": float("inf"),
                "float_int": 7.0,
                "arr": [float("nan"), "keep_me", object()],
                1: "non_string_key",
            }
        ),
        stages=(
            ExpandedStage(
                name="load",
                type="python",
                metadata=ExpandedMetadata(values={"prio": 2.0}),
            ),
        ),
        transitions=(
            ExpandedTransition(
                from_="load",
                to="load",
                condition=None,
                metadata=ExpandedMetadata(values={"weight": 1.0}),
            ),
        ),
    )


def _run_up_to_metadata(expanded: ExpandedScena) -> CanonicalisationContext:
    """Run stage, transition, then metadata normalisation passes."""
    ctx = CanonicalisationContext(expanded=expanded)
    StageNormalisationPass().run(ctx)
    TransitionNormalisationPass().run(ctx)
    MetadataNormalisationPass().run(ctx)
    return ctx


# ---------------------------------------------------------------------------
# AC6 / unit: normalise_metadata_tracked === normalise_metadata
# ---------------------------------------------------------------------------

class TestDecisionAwareNormaliserOutputParity:
    """AC6 — tracked variant produces identical canonical output."""

    def _assert_parity(self, raw: Any) -> None:
        expected = normalise_metadata(raw)
        actual, _ = normalise_metadata_tracked(raw, context_id="test", path_prefix="metadata")
        if expected is None:
            assert actual is None
        else:
            assert actual is not None
            assert dict(actual.values) == dict(expected.values)

    def test_none_input(self) -> None:
        self._assert_parity(None)

    def test_clean_dict(self) -> None:
        self._assert_parity({"a": 1, "b": "x"})

    def test_nan_dropped(self) -> None:
        self._assert_parity({"a": float("nan"), "b": 1})

    def test_inf_dropped(self) -> None:
        self._assert_parity({"a": float("inf")})

    def test_integral_float_coerced(self) -> None:
        self._assert_parity({"a": 3.0})

    def test_non_string_key_dropped(self) -> None:
        self._assert_parity({1: "v", "ok": 2})

    def test_unsupported_type_dropped(self) -> None:
        self._assert_parity({"obj": object()})

    def test_array_with_bad_elements(self) -> None:
        self._assert_parity({"arr": [float("nan"), "keep", object()]})

    def test_nested_dict(self) -> None:
        self._assert_parity({"outer": {"z": 2.0, "a": float("nan")}})

    def test_expanded_metadata_input(self) -> None:
        raw = ExpandedMetadata(values={"x": 1.0})
        self._assert_parity(raw)

    def test_canonical_metadata_input(self) -> None:
        raw = CanonicalMetadata(values={"x": 1})
        self._assert_parity(raw)


# ---------------------------------------------------------------------------
# AC1–AC3 / unit: decision event properties
# ---------------------------------------------------------------------------

class TestDecisionEvents:
    """AC1–AC3 — each decision produces a well-formed CanonicalTraceEvent."""

    def _events(self, raw: Any, **kwargs: Any) -> list[CanonicalTraceEvent]:
        _, events = normalise_metadata_tracked(
            raw, context_id=kwargs.get("context_id", "ctx"),
            path_prefix=kwargs.get("path_prefix", "metadata"),
        )
        return events

    # AC7 — clean input emits nothing
    def test_clean_input_emits_no_events(self) -> None:
        events = self._events({"a": 1, "b": "x"})
        assert events == []

    def test_none_emits_no_events(self) -> None:
        assert self._events(None) == []

    # AC1 — event type
    def test_event_field_is_metadata_normalised(self) -> None:
        events = self._events({"a": float("nan")})
        assert len(events) == 1
        assert events[0].event == "metadata_normalised"

    # AC2 — epoch timestamp
    def test_timestamp_is_epoch(self) -> None:
        events = self._events({"a": float("nan")})
        assert events[0].timestamp == _EPOCH_TS

    # AC3 — details contain path, action, reason
    def test_details_contain_path_action_reason(self) -> None:
        events = self._events({"a": float("nan")})
        d = dict(events[0].details)
        assert "path" in d
        assert "action" in d
        assert "reason" in d

    # Decision: NaN pruned
    def test_nan_emits_pruned_nan_or_infinity(self) -> None:
        events = self._events({"a": float("nan")})
        assert len(events) == 1
        d = dict(events[0].details)
        assert d["action"] == "pruned"
        assert d["reason"] == "nan_or_infinity"
        assert "metadata.a" in d["path"]

    # Decision: Inf pruned
    def test_inf_emits_pruned_nan_or_infinity(self) -> None:
        events = self._events({"a": float("inf")})
        assert len(events) == 1
        d = dict(events[0].details)
        assert d["action"] == "pruned"
        assert d["reason"] == "nan_or_infinity"

    # Decision: negative Inf pruned
    def test_neg_inf_emits_pruned(self) -> None:
        events = self._events({"a": float("-inf")})
        assert len(events) == 1

    # Decision: integral float coerced
    def test_integral_float_emits_coerced(self) -> None:
        events = self._events({"a": 4.0})
        assert len(events) == 1
        d = dict(events[0].details)
        assert d["action"] == "coerced"
        assert d["reason"] == "integral_float_to_int"
        assert d["old_value"] == 4.0
        assert d["new_value"] == 4

    # Non-integral float — no event
    def test_non_integral_float_no_event(self) -> None:
        assert self._events({"a": 3.14}) == []

    # Decision: unsupported type pruned
    def test_unsupported_type_emits_pruned(self) -> None:
        events = self._events({"a": object()})
        assert len(events) == 1
        d = dict(events[0].details)
        assert d["action"] == "pruned"
        assert d["reason"] == "unsupported_type"

    # Decision: non-string key
    def test_non_string_key_emits_pruned_non_string_key(self) -> None:
        events = self._events({1: "v", "ok": 2})
        assert len(events) == 1
        d = dict(events[0].details)
        assert d["action"] == "pruned"
        assert d["reason"] == "non_string_key"

    # Decision: array element removed — two events (leaf + array_filtered)
    def test_array_element_removal_emits_array_filtered(self) -> None:
        events = self._events({"arr": [float("nan")]})
        actions = [dict(e.details)["action"] for e in events]
        assert "pruned" in actions
        assert "array_filtered" in actions

    # stage_id from context_id
    def test_stage_id_from_context_id(self) -> None:
        events = self._events({"x": float("nan")}, context_id="stage_extract")
        assert events[0].stage_id == "stage_extract"

    # Multiple decisions — all recorded
    def test_multiple_decisions_all_recorded(self) -> None:
        raw = {"a": float("nan"), "b": 5.0, "c": object()}
        events = self._events(raw)
        # nan=1, coerced=1, unsupported=1
        assert len(events) == 3

    # Path prefix appears in detail path
    def test_path_prefix_in_detail_path(self) -> None:
        _, events = normalise_metadata_tracked(
            {"x": float("nan")}, context_id="s", path_prefix="stage.load.metadata"
        )
        assert dict(events[0].details)["path"].startswith("stage.load.metadata")


# ---------------------------------------------------------------------------
# AC4 — MetadataNormalisationPass appends events to ctx.canon_trace
# ---------------------------------------------------------------------------

class TestMetadataNormalisationPassTrace:
    """AC4 — pass appends trace events to ctx.canon_trace."""

    def test_decisions_appended_to_ctx_canon_trace(self) -> None:
        expanded = _expanded_with_decisions()
        ctx = _run_up_to_metadata(expanded)
        assert len(ctx.canon_trace) > 0

    def test_all_appended_events_are_metadata_normalised(self) -> None:
        expanded = _expanded_with_decisions()
        ctx = _run_up_to_metadata(expanded)
        for evt in ctx.canon_trace:
            assert evt.event == "metadata_normalised"

    def test_clean_input_appends_no_events(self) -> None:
        ctx = _run_up_to_metadata(_expanded_clean())
        assert ctx.canon_trace == []

    def test_root_metadata_events_use_scena_context_id(self) -> None:
        expanded = ExpandedScena(
            name="s",
            metadata=ExpandedMetadata(values={"x": float("nan")}),
            stages=(),
            transitions=(),
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        assert any(e.stage_id == "scena" for e in ctx.canon_trace)

    def test_stage_metadata_events_use_stage_id(self) -> None:
        expanded = ExpandedScena(
            name="s",
            metadata=None,
            stages=(
                ExpandedStage(
                    name="extract",
                    type="python",
                    metadata=ExpandedMetadata(values={"x": float("nan")}),
                ),
            ),
            transitions=(),
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        # stage id is generated by StageNormalisationPass — should NOT be "scena"
        assert len(ctx.canon_trace) > 0
        stage_event = ctx.canon_trace[0]
        assert stage_event.stage_id != "scena"

    def test_events_have_epoch_timestamp(self) -> None:
        expanded = _expanded_with_decisions()
        ctx = _run_up_to_metadata(expanded)
        for evt in ctx.canon_trace:
            assert evt.timestamp == _EPOCH_TS

    def test_events_have_path_action_reason_in_details(self) -> None:
        expanded = _expanded_with_decisions()
        ctx = _run_up_to_metadata(expanded)
        for evt in ctx.canon_trace:
            d = dict(evt.details)
            assert "path" in d
            assert "action" in d
            assert "reason" in d

    def test_metadata_output_unchanged_by_tracing(self) -> None:
        """AC6 — pass-level output identical to before X.5.3.8."""
        expanded = _expanded_with_decisions()
        ctx = _run_up_to_metadata(expanded)
        assert ctx.canon_metadata is not None
        values = dict(ctx.canon_metadata.values)
        assert "nan_val" not in values
        assert "inf_val" not in values
        assert values.get("float_int") == 7
        assert isinstance(values.get("float_int"), int)


# ---------------------------------------------------------------------------
# AC5 — TraceNormalisationPass merges pre-formed events
# ---------------------------------------------------------------------------

class TestTraceNormalisationMerge:
    """AC5 — TraceNormalisationPass merges metadata decision events."""

    def _expanded_with_trace_events(self) -> ExpandedScena:
        return ExpandedScena(
            name="merge_demo",
            metadata=ExpandedMetadata(values={"x": float("nan")}),
            stages=(
                ExpandedStage(name="extract", type="python"),
            ),
            transitions=(),
            trace=ExpansionTrace(events=(
                TraceEvent(
                    kind="stage_started",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-01T00:00:00.000Z"},
                ),
            )),
        )

    def test_pre_formed_events_survive_trace_pass(self) -> None:
        expanded = self._expanded_with_trace_events()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)

        metadata_events_before = list(ctx.canon_trace)
        assert len(metadata_events_before) > 0

        TraceNormalisationPass().run(ctx)

        # After trace pass, metadata decision events must still be present
        event_types = {e.event for e in ctx.canon_trace}
        assert "metadata_normalised" in event_types

    def test_expansion_events_also_present_after_merge(self) -> None:
        expanded = self._expanded_with_trace_events()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)

        event_types = {e.event for e in ctx.canon_trace}
        assert "stage_started" in event_types
        assert "metadata_normalised" in event_types

    def test_merged_result_is_sorted(self) -> None:
        expanded = self._expanded_with_trace_events()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        TraceNormalisationPass().run(ctx)

        events = list(ctx.canon_trace)
        keys = [(e.stage_id, e.event, e.timestamp) for e in events]
        assert keys == sorted(keys)

    def test_no_preformed_events_behaves_as_before(self) -> None:
        """When no metadata decisions were emitted, trace pass works normally."""
        expanded = ExpandedScena(
            name="no_decisions",
            metadata=ExpandedMetadata(values={"ok": 1}),
            stages=(
                ExpandedStage(name="extract", type="python"),
            ),
            transitions=(),
            trace=ExpansionTrace(events=(
                TraceEvent(
                    kind="stage_started",
                    target_path="stages.extract",
                    details={"timestamp": "2024-01-01T00:00:00.000Z"},
                ),
            )),
        )
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)

        assert ctx.canon_trace == []  # no decisions on clean metadata

        TraceNormalisationPass().run(ctx)
        assert len(ctx.canon_trace) == 1
        assert ctx.canon_trace[0].event == "stage_started"


# ---------------------------------------------------------------------------
# AC8 — end-to-end canonicalise() contains metadata decisions
# ---------------------------------------------------------------------------

class TestEndToEndMetadataDecisionTrace:
    """AC8 — full pipeline outputs metadata decisions in canonical trace."""

    def test_canonicalise_trace_contains_metadata_decisions(self) -> None:
        expanded = ExpandedScena(
            name="e2e",
            metadata=ExpandedMetadata(values={"x": float("nan"), "ok": "yes"}),
            stages=(),
            transitions=(),
        )
        canon = canonicalise(expanded)
        event_types = {e.event for e in canon.trace}
        assert "metadata_normalised" in event_types

    def test_trace_is_deterministic(self) -> None:
        expanded = _expanded_with_decisions()
        canon1 = canonicalise(expanded)
        canon2 = canonicalise(expanded)
        assert [e.to_dict() for e in canon1.trace] == [e.to_dict() for e in canon2.trace]

    def test_clean_metadata_adds_no_metadata_decisions_to_trace(self) -> None:
        expanded = _expanded_clean()
        canon = canonicalise(expanded)
        metadata_events = [e for e in canon.trace if e.event == "metadata_normalised"]
        assert metadata_events == []

    def test_trace_order_is_sorted(self) -> None:
        expanded = _expanded_with_decisions()
        canon = canonicalise(expanded)
        events = list(canon.trace)
        keys = [(e.stage_id, e.event, e.timestamp) for e in events]
        assert keys == sorted(keys)


# ---------------------------------------------------------------------------
# AC9 — METADATA_TRACE_EMISSION_FAILED on unexpected failure
# ---------------------------------------------------------------------------

class TestMetadataTraceEmissionError:
    """AC9 — error recorded when emission raises unexpectedly."""

    def test_error_code_added_on_failure(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Monkeypatching normalise_metadata_tracked to raise simulates unexpected failure."""
        import chorais.scena.canonicalisation.passes.metadata_normalisation as mod

        def _boom(*args: Any, **kwargs: Any) -> None:
            raise RuntimeError("simulated failure")

        monkeypatch.setattr(mod, "normalise_metadata_tracked", _boom)

        expanded = _expanded_clean()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)

        with pytest.raises(RuntimeError):
            MetadataNormalisationPass().run(ctx)

        codes = [e.code for e in ctx.canon_errors]
        assert "METADATA_TRACE_EMISSION_FAILED" in codes

    def test_error_severity_is_error(self, monkeypatch: pytest.MonkeyPatch) -> None:
        import chorais.scena.canonicalisation.passes.metadata_normalisation as mod

        def _boom(*args: Any, **kwargs: Any) -> None:
            raise RuntimeError("simulated")

        monkeypatch.setattr(mod, "normalise_metadata_tracked", _boom)

        expanded = _expanded_clean()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)

        with pytest.raises(RuntimeError):
            MetadataNormalisationPass().run(ctx)

        err = next(e for e in ctx.canon_errors if e.code == "METADATA_TRACE_EMISSION_FAILED")
        assert err.severity == "error"
