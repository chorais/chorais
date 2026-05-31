"""Tests for X.5.3.9 — Shared Canonical Ordering Policy Module.

Acceptance criteria:
AC1  Shared ordering module implemented with all sort helpers.
AC2  All components (serialisation, hashing, engine, trace) use shared module — no inline lambda sort keys.
AC3  Ordering rules match X.5.3.0.A schema.
AC4  Determinism verified: ordering is stable across repeated calls.
AC5  Sort key functions are exported and importable.
AC6  Canonical output is identical to pre-refactor output (no behavioural drift).
AC7  Error handling: ORDERING_POLICY_FAILED emitted on unexpected failure (spec R5).
"""

from __future__ import annotations

import inspect
from typing import Any

import pytest

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTraceEvent,
    CanonicalTransition,
)
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.canonicalisation.ordering import (
    _error_key,
    _stage_key,
    _trace_key,
    _transition_key,
    sort_errors,
    sort_object_keys,
    sort_stages,
    sort_trace,
    sort_transitions,
)
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedScena, ExpandedStage, ExpandedTransition


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _stage(id: str, index: int = 0) -> CanonicalStage:
    return CanonicalStage(id=id, name=id, type="python", index=index)


def _transition(from_: str, to: str, index: int = 0) -> CanonicalTransition:
    return CanonicalTransition(from_=from_, to=to, index=index)


def _trace_event(stage_id: str, event: str, timestamp: str) -> CanonicalTraceEvent:
    return CanonicalTraceEvent(stage_id=stage_id, event=event, timestamp=timestamp)


def _error(severity: str, code: str, message: str = "msg") -> CanonicalError:
    return CanonicalError(severity=severity, code=code, message=message)


def _expanded_multistate() -> ExpandedScena:
    return ExpandedScena(
        name="ordering_test",
        metadata=ExpandedMetadata(values={"x": 1, "a": 2}),
        stages=(
            ExpandedStage(name="z_stage", type="python"),
            ExpandedStage(name="a_stage", type="python"),
            ExpandedStage(name="m_stage", type="python"),
        ),
        transitions=(
            ExpandedTransition(from_="z_stage", to="a_stage", condition=None),
            ExpandedTransition(from_="a_stage", to="m_stage", condition=None),
        ),
    )


# ---------------------------------------------------------------------------
# AC1 / AC5 — module API presence
# ---------------------------------------------------------------------------

class TestModuleAPI:
    """AC1, AC5 — all required symbols exported."""

    def test_sort_stages_exported(self) -> None:
        assert callable(sort_stages)

    def test_sort_transitions_exported(self) -> None:
        assert callable(sort_transitions)

    def test_sort_trace_exported(self) -> None:
        assert callable(sort_trace)

    def test_sort_errors_exported(self) -> None:
        assert callable(sort_errors)

    def test_sort_object_keys_exported(self) -> None:
        assert callable(sort_object_keys)

    def test_stage_key_exported(self) -> None:
        assert callable(_stage_key)

    def test_transition_key_exported(self) -> None:
        assert callable(_transition_key)

    def test_trace_key_exported(self) -> None:
        assert callable(_trace_key)

    def test_error_key_exported(self) -> None:
        assert callable(_error_key)


# ---------------------------------------------------------------------------
# Sort key correctness
# ---------------------------------------------------------------------------

class TestSortKeys:
    """AC3 — ordering rules match spec."""

    def test_stage_key_returns_index_and_id(self) -> None:
        s = _stage("beta", index=3)
        assert _stage_key(s) == (3, "beta")

    def test_transition_key_returns_index_from_to(self) -> None:
        t = _transition("alpha", "beta", index=2)
        assert _transition_key(t) == (2, "alpha", "beta")

    def test_trace_key_returns_stage_event_timestamp(self) -> None:
        e = _trace_event("s1", "stage_started", "2024-01-01T00:00:00.000Z")
        assert _trace_key(e) == ("s1", "stage_started", "2024-01-01T00:00:00.000Z")

    def test_error_key_returns_severity_code_message(self) -> None:
        e = _error("warning", "SOME_CODE", "some message")
        assert _error_key(e) == ("warning", "SOME_CODE", "some message")


# ---------------------------------------------------------------------------
# sort_stages
# ---------------------------------------------------------------------------

class TestSortStages:
    """Stage ordering: (index, id)."""

    def test_sorted_by_index(self) -> None:
        stages = [_stage("b", index=2), _stage("a", index=1), _stage("c", index=0)]
        result = sort_stages(stages)
        assert [s.id for s in result] == ["c", "a", "b"]

    def test_tie_broken_by_id(self) -> None:
        stages = [_stage("z", index=0), _stage("a", index=0), _stage("m", index=0)]
        result = sort_stages(stages)
        assert [s.id for s in result] == ["a", "m", "z"]

    def test_returns_tuple(self) -> None:
        result = sort_stages([_stage("x")])
        assert isinstance(result, tuple)

    def test_empty_input(self) -> None:
        assert sort_stages([]) == ()

    def test_single_element(self) -> None:
        s = _stage("solo")
        assert sort_stages([s]) == (s,)

    def test_generator_input_accepted(self) -> None:
        result = sort_stages(s for s in [_stage("b"), _stage("a")])
        assert [s.id for s in result] == ["a", "b"]


# ---------------------------------------------------------------------------
# sort_transitions
# ---------------------------------------------------------------------------

class TestSortTransitions:
    """Transition ordering: (index, from_, to)."""

    def test_sorted_by_index(self) -> None:
        transitions = [
            _transition("z", "a", index=2),
            _transition("a", "b", index=0),
            _transition("m", "n", index=1),
        ]
        result = sort_transitions(transitions)
        assert [(t.from_, t.to) for t in result] == [("a", "b"), ("m", "n"), ("z", "a")]

    def test_tie_broken_by_from_(self) -> None:
        transitions = [_transition("z", "x", index=0), _transition("a", "x", index=0)]
        result = sort_transitions(transitions)
        assert result[0].from_ == "a"

    def test_tie_broken_by_to(self) -> None:
        transitions = [
            _transition("a", "z", index=0),
            _transition("a", "b", index=0),
        ]
        result = sort_transitions(transitions)
        assert result[0].to == "b"

    def test_returns_tuple(self) -> None:
        assert isinstance(sort_transitions([]), tuple)


# ---------------------------------------------------------------------------
# sort_trace
# ---------------------------------------------------------------------------

class TestSortTrace:
    """Trace ordering: (stage_id, event, timestamp)."""

    def test_sorted_by_stage_id(self) -> None:
        events = [
            _trace_event("z", "stage_started", "2024-01-01T00:00:00.000Z"),
            _trace_event("a", "stage_started", "2024-01-01T00:00:00.000Z"),
        ]
        result = sort_trace(events)
        assert result[0].stage_id == "a"

    def test_stage_tie_broken_by_event(self) -> None:
        events = [
            _trace_event("s1", "transition_fired", "2024-01-01T00:00:00.000Z"),
            _trace_event("s1", "stage_completed", "2024-01-01T00:00:00.000Z"),
        ]
        result = sort_trace(events)
        assert result[0].event == "stage_completed"

    def test_event_tie_broken_by_timestamp(self) -> None:
        events = [
            _trace_event("s1", "stage_started", "2024-01-02T00:00:00.000Z"),
            _trace_event("s1", "stage_started", "2024-01-01T00:00:00.000Z"),
        ]
        result = sort_trace(events)
        assert result[0].timestamp == "2024-01-01T00:00:00.000Z"

    def test_returns_tuple(self) -> None:
        assert isinstance(sort_trace([]), tuple)

    def test_metadata_decisions_sort_correctly(self) -> None:
        """Metadata decision events (epoch ts) appear at start when stage_id="scena"."""
        events = [
            _trace_event("z_stage", "stage_started", "2024-01-01T00:00:00.000Z"),
            _trace_event("scena", "metadata_normalised", "1970-01-01T00:00:00.000Z"),
        ]
        result = sort_trace(events)
        # "scena" < "z_stage" lexicographically
        assert result[0].stage_id == "scena"


# ---------------------------------------------------------------------------
# sort_errors
# ---------------------------------------------------------------------------

class TestSortErrors:
    """Error ordering: (severity, code, message)."""

    def test_sorted_by_severity(self) -> None:
        errors = [
            _error("warning", "W1"),
            _error("error", "E1"),
            _error("info", "I1"),
        ]
        result = sort_errors(errors)
        assert [e.severity for e in result] == ["error", "info", "warning"]

    def test_tie_broken_by_code(self) -> None:
        errors = [_error("error", "Z_CODE"), _error("error", "A_CODE")]
        result = sort_errors(errors)
        assert result[0].code == "A_CODE"

    def test_tie_broken_by_message(self) -> None:
        errors = [
            _error("error", "X", "z message"),
            _error("error", "X", "a message"),
        ]
        result = sort_errors(errors)
        assert result[0].message == "a message"

    def test_returns_tuple(self) -> None:
        assert isinstance(sort_errors([]), tuple)


# ---------------------------------------------------------------------------
# sort_object_keys
# ---------------------------------------------------------------------------

class TestSortObjectKeys:
    """Object key ordering: lexicographic."""

    def test_keys_sorted(self) -> None:
        result = sort_object_keys({"z": 1, "a": 2, "m": 3})
        assert list(result.keys()) == ["a", "m", "z"]

    def test_returns_dict(self) -> None:
        assert isinstance(sort_object_keys({"b": 1, "a": 2}), dict)

    def test_empty_dict(self) -> None:
        assert sort_object_keys({}) == {}

    def test_values_preserved(self) -> None:
        result = sort_object_keys({"b": 99, "a": 42})
        assert result["a"] == 42
        assert result["b"] == 99


# ---------------------------------------------------------------------------
# AC4 — determinism
# ---------------------------------------------------------------------------

class TestDeterminism:
    """AC4 — ordering is stable across repeated calls."""

    def test_sort_stages_deterministic(self) -> None:
        stages = [_stage("c", 1), _stage("a", 0), _stage("b", 0)]
        assert sort_stages(stages) == sort_stages(stages)

    def test_sort_transitions_deterministic(self) -> None:
        ts = [_transition("z", "a"), _transition("a", "b"), _transition("m", "n")]
        assert sort_transitions(ts) == sort_transitions(ts)

    def test_sort_trace_deterministic(self) -> None:
        events = [
            _trace_event("s2", "stage_started", "2024-01-02T00:00:00.000Z"),
            _trace_event("s1", "stage_started", "2024-01-01T00:00:00.000Z"),
        ]
        assert sort_trace(events) == sort_trace(events)

    def test_sort_errors_deterministic(self) -> None:
        errors = [_error("warning", "B"), _error("error", "A")]
        assert sort_errors(errors) == sort_errors(errors)

    def test_canonicalise_output_deterministic(self) -> None:
        expanded = _expanded_multistate()
        canon1 = canonicalise(expanded)
        canon2 = canonicalise(expanded)
        assert canon1.to_dict() == canon2.to_dict()


# ---------------------------------------------------------------------------
# AC2 — components use shared module (no inline lambda sort keys)
# ---------------------------------------------------------------------------

class TestNoInlineSortKeys:
    """AC2 — confirm inline lambda sort keys have been removed from all components."""

    def _source(self, module_path: str) -> str:
        import importlib
        mod = importlib.import_module(module_path)
        return inspect.getsource(mod)

    def test_serialisation_pass_no_inline_sort_lambda(self) -> None:
        src = self._source("chorais.scena.canonicalisation.passes.serialisation")
        # Old pattern: sorted(..., key=lambda s: (s.index, s.id))
        assert "key=lambda s: (s.index" not in src
        assert "key=lambda t: (t.index" not in src
        assert "key=lambda e: (e.stage_id" not in src

    def test_hashing_pass_no_inline_sort_lambda(self) -> None:
        src = self._source("chorais.scena.canonicalisation.passes.hashing")
        assert "key=lambda s: (s.index" not in src
        assert "key=lambda t: (t.index" not in src
        assert "key=lambda e: (e.stage_id" not in src

    def test_engine_no_inline_sort_lambda(self) -> None:
        src = self._source("chorais.scena.canonicalisation.engine")
        assert "key=lambda s: (s.index" not in src
        assert "key=lambda t: (t.index" not in src

    def test_trace_normalisation_uses_trace_key(self) -> None:
        src = self._source("chorais.scena.canonicalisation.passes.trace_normalisation")
        assert "key=lambda e: (e.stage_id" not in src
        assert "_trace_key" in src


# ---------------------------------------------------------------------------
# AC6 — no behavioural drift
# ---------------------------------------------------------------------------

class TestNoBehaviouralDrift:
    """AC6 — canonical output unchanged by the refactor."""

    def test_stage_order_preserved(self) -> None:
        """Stages appear in canonical id order (lexicographic), since StageNormalisationPass
        assigns indices after sorting by id, so (index, id) sort ≡ (id) sort."""
        expanded = _expanded_multistate()
        canon = default_engine().run(expanded)
        names = [s.name for s in canon.stages]
        # StageNormalisationPass sorts by id ("stage_a_stage" < "stage_m_stage" < "stage_z_stage")
        # and assigns indices 0, 1, 2 in that order.
        assert names == ["a_stage", "m_stage", "z_stage"]

    def test_transition_order_preserved(self) -> None:
        """Transitions appear in canonical (from_, to) order, since TransitionNormalisationPass
        sorts by (from_, to, type) and assigns indices in that order."""
        expanded = _expanded_multistate()
        canon = default_engine().run(expanded)
        pairs = [(t.from_, t.to) for t in canon.transitions]
        # Sorted by (from_, to): a_stage→m_stage (index=0), z_stage→a_stage (index=1)
        assert pairs == [("a_stage", "m_stage"), ("z_stage", "a_stage")]

    def test_hash_stable_across_reruns(self) -> None:
        expanded = _expanded_multistate()
        h1 = default_engine().run(expanded).hash
        h2 = default_engine().run(expanded).hash
        assert h1 == h2
        assert len(h1) == 64  # SHA-256 hex

    def test_metadata_keys_sorted(self) -> None:
        expanded = _expanded_multistate()
        canon = default_engine().run(expanded)
        assert list(canon.metadata.values.keys()) == ["a", "x"]

    def test_serialised_output_stable(self) -> None:
        import json
        from chorais.scena.canonicalisation.context import CanonicalisationContext
        from chorais.scena.canonicalisation.passes.serialisation import SerialisationPass
        from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
        from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass

        expanded = _expanded_multistate()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        SerialisationPass().run(ctx)

        payload = json.loads(ctx.canon_serialised.decode("utf-8"))
        stage_names = [s["name"] for s in payload["stages"]]
        # StageNormalisationPass assigns indices by lexicographic id order
        assert stage_names == ["a_stage", "m_stage", "z_stage"]
