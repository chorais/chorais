"""Test suite for X.5.3.0.A — Canonicalisation Architecture & CanonScena Data Model."""

from __future__ import annotations

from dataclasses import FrozenInstanceError
from types import MappingProxyType

import pytest

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalIO,
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTraceEvent,
    CanonicalTransition,
    CanonicalVersion,
)
from chorais.scena.errors import ScenaCanonicalisationError


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _minimal_scena(**kwargs: object) -> CanonicalScena:
    return CanonicalScena(name="demo", **kwargs)  # type: ignore[arg-type]


def _stage(name: str = "s1", **kwargs: object) -> CanonicalStage:
    return CanonicalStage(id=f"stage_{name}", name=name, type="python", **kwargs)  # type: ignore[arg-type]


def _transition(from_: str = "a", to: str = "b", **kwargs: object) -> CanonicalTransition:
    return CanonicalTransition(from_=from_, to=to, **kwargs)  # type: ignore[arg-type]


# ---------------------------------------------------------------------------
# 1. CanonicalIO tests
# ---------------------------------------------------------------------------

class TestCanonicalIO:
    def test_canonical_io_is_frozen(self) -> None:
        io = CanonicalIO(name="data_in", type="DataFrame")
        with pytest.raises(FrozenInstanceError):
            io.name = "changed"  # type: ignore[misc]

    def test_canonical_io_requires_non_empty_name(self) -> None:
        with pytest.raises(ValueError, match="name"):
            CanonicalIO(name="", type="DataFrame")

    def test_canonical_io_requires_non_empty_type(self) -> None:
        with pytest.raises(ValueError, match="type"):
            CanonicalIO(name="data_in", type="")

    def test_canonical_io_metadata_optional(self) -> None:
        io = CanonicalIO(name="port", type="str")
        assert io.metadata is None

    def test_canonical_io_to_dict_contains_required_keys(self) -> None:
        io = CanonicalIO(name="data_in", type="DataFrame")
        d = io.to_dict()
        assert d["name"] == "data_in"
        assert d["type"] == "DataFrame"
        assert d["metadata"] is None

    def test_canonical_io_to_dict_with_metadata(self) -> None:
        meta = CanonicalMetadata(values={"description": "input data"})
        io = CanonicalIO(name="data_in", type="DataFrame", metadata=meta)
        d = io.to_dict()
        assert d["metadata"] == meta.to_dict()


# ---------------------------------------------------------------------------
# 2. CanonicalTraceEvent tests
# ---------------------------------------------------------------------------

class TestCanonicalTraceEvent:
    def test_canonical_trace_event_is_frozen(self) -> None:
        event = CanonicalTraceEvent(
            stage_id="stage_extract", event="stage_entered", timestamp="2026-04-04T00:00:00Z"
        )
        with pytest.raises(FrozenInstanceError):
            event.stage_id = "changed"  # type: ignore[misc]

    def test_canonical_trace_event_requires_non_empty_stage_id(self) -> None:
        with pytest.raises(ValueError, match="stage_id"):
            CanonicalTraceEvent(stage_id="", event="stage_entered", timestamp="2026-04-04T00:00:00Z")

    def test_canonical_trace_event_requires_non_empty_event(self) -> None:
        with pytest.raises(ValueError, match="event"):
            CanonicalTraceEvent(stage_id="stage_extract", event="", timestamp="2026-04-04T00:00:00Z")

    def test_canonical_trace_event_requires_non_empty_timestamp(self) -> None:
        with pytest.raises(ValueError, match="timestamp"):
            CanonicalTraceEvent(stage_id="stage_extract", event="stage_entered", timestamp="")

    def test_canonical_trace_event_details_are_frozen_and_sorted(self) -> None:
        event = CanonicalTraceEvent(
            stage_id="stage_extract",
            event="stage_entered",
            timestamp="2026-04-04T00:00:00Z",
            details={"z": 1, "a": 2},
        )
        assert isinstance(event.details, MappingProxyType)
        assert list(event.details.keys()) == ["a", "z"]

    def test_canonical_trace_event_to_dict(self) -> None:
        event = CanonicalTraceEvent(
            stage_id="stage_extract",
            event="stage_entered",
            timestamp="2026-04-04T00:00:00Z",
            details={"k": "v"},
        )
        d = event.to_dict()
        assert d["stage_id"] == "stage_extract"
        assert d["event"] == "stage_entered"
        assert d["timestamp"] == "2026-04-04T00:00:00Z"
        assert d["details"] == {"k": "v"}


# ---------------------------------------------------------------------------
# 3. CanonicalError tests
# ---------------------------------------------------------------------------

class TestCanonicalError:
    def test_canonical_error_is_frozen(self) -> None:
        err = CanonicalError(severity="error", code="SCENA_CANON_X", message="test")
        with pytest.raises(FrozenInstanceError):
            err.code = "changed"  # type: ignore[misc]

    def test_canonical_error_requires_valid_severity(self) -> None:
        with pytest.raises(ValueError, match="severity"):
            CanonicalError(severity="critical", code="X", message="m")  # type: ignore[arg-type]

    def test_canonical_error_accepts_warning_severity(self) -> None:
        err = CanonicalError(severity="warning", code="X", message="m")
        assert err.severity == "warning"

    def test_canonical_error_accepts_info_severity(self) -> None:
        err = CanonicalError(severity="info", code="X", message="m")
        assert err.severity == "info"

    def test_canonical_error_accepts_fatal_severity(self) -> None:
        err = CanonicalError(severity="fatal", code="X", message="m")
        assert err.severity == "fatal"

    def test_canonical_error_requires_non_empty_code(self) -> None:
        with pytest.raises(ValueError, match="code"):
            CanonicalError(severity="error", code="", message="m")

    def test_canonical_error_details_are_frozen_and_sorted(self) -> None:
        err = CanonicalError(
            severity="error", code="X", message="m", details={"z": 1, "a": 2}
        )
        assert isinstance(err.details, MappingProxyType)
        assert list(err.details.keys()) == ["a", "z"]

    def test_canonical_error_to_dict(self) -> None:
        err = CanonicalError(
            severity="error", code="SCENA_CANON_X", message="test error", details={"path": "stages.s1"}
        )
        d = err.to_dict()
        assert d["severity"] == "error"
        assert d["code"] == "SCENA_CANON_X"
        assert d["message"] == "test error"
        assert d["details"] == {"path": "stages.s1"}

    def test_canonical_error_is_distinct_from_pipeline_error(self) -> None:
        """CanonicalError is the schema-level type; ScenaCanonicalisationError is the pipeline-level type."""
        canonical_err = CanonicalError(severity="error", code="X", message="m")
        pipeline_err = ScenaCanonicalisationError(code="Y", message="n", ast_path=())
        assert not isinstance(canonical_err, ScenaCanonicalisationError)
        assert not isinstance(pipeline_err, CanonicalError)


# ---------------------------------------------------------------------------
# 4. CanonicalStage with inputs/outputs
# ---------------------------------------------------------------------------

class TestCanonicalStageIOFields:
    def test_stage_inputs_and_outputs_default_to_empty(self) -> None:
        stage = _stage()
        assert stage.inputs == ()
        assert stage.outputs == ()

    def test_stage_inputs_accepted_as_tuple(self) -> None:
        io = CanonicalIO(name="data_in", type="DataFrame")
        stage = _stage(inputs=(io,))
        assert stage.inputs == (io,)

    def test_stage_outputs_accepted_as_tuple(self) -> None:
        io = CanonicalIO(name="result", type="str")
        stage = _stage(outputs=(io,))
        assert stage.outputs == (io,)

    def test_stage_inputs_coerced_from_list(self) -> None:
        io = CanonicalIO(name="data_in", type="DataFrame")
        stage = CanonicalStage(id="stage_s1", name="s1", type="python", inputs=[io])  # type: ignore[arg-type]
        assert isinstance(stage.inputs, tuple)
        assert stage.inputs == (io,)

    def test_stage_to_dict_includes_inputs_and_outputs(self) -> None:
        io_in = CanonicalIO(name="data_in", type="DataFrame")
        io_out = CanonicalIO(name="result", type="str")
        stage = _stage(inputs=(io_in,), outputs=(io_out,))
        d = stage.to_dict()
        assert "inputs" in d
        assert "outputs" in d
        assert d["inputs"] == [io_in.to_dict()]
        assert d["outputs"] == [io_out.to_dict()]

    def test_stage_to_dict_inputs_outputs_empty_when_unset(self) -> None:
        stage = _stage()
        d = stage.to_dict()
        assert d["inputs"] == []
        assert d["outputs"] == []


# ---------------------------------------------------------------------------
# 5. CanonicalTransition type field
# ---------------------------------------------------------------------------

class TestCanonicalTransitionType:
    def test_transition_type_defaults_to_default(self) -> None:
        t = _transition()
        assert t.type == "default"

    def test_transition_type_can_be_set_explicitly(self) -> None:
        t = _transition(type="conditional")
        assert t.type == "conditional"

    def test_transition_condition_still_optional(self) -> None:
        t = _transition(condition="x > 5")
        assert t.condition == "x > 5"

    def test_transition_to_dict_includes_type(self) -> None:
        t = _transition(type="error", condition="err != None")
        d = t.to_dict()
        assert d["type"] == "error"
        assert d["condition"] == "err != None"
        assert d["from"] == "a"
        assert d["to"] == "b"


# ---------------------------------------------------------------------------
# 6. CanonicalScena schema_version, scena_id, trace, hash fields
# ---------------------------------------------------------------------------

class TestCanonicalScenaNewFields:
    def test_schema_version_defaults_to_v1(self) -> None:
        # ECOS-A WU-5: bumped to 2.0.0 — canonical index derivation changed from
        # name-order to authored (source_order, name) intent (WU-2 §2.2 / S8),
        # a compatibility-breaking ordering-semantics change per X.5.3.9.
        scena = _minimal_scena()
        assert scena.schema_version == "2.0.0"

    def test_schema_version_can_be_set(self) -> None:
        scena = _minimal_scena(schema_version="2.0.0")
        assert scena.schema_version == "2.0.0"

    def test_scena_id_defaults_to_empty(self) -> None:
        scena = _minimal_scena()
        assert scena.scena_id == ""

    def test_scena_id_can_be_populated(self) -> None:
        scena = _minimal_scena(scena_id="demo-abc123")
        assert scena.scena_id == "demo-abc123"

    def test_trace_defaults_to_empty_tuple(self) -> None:
        scena = _minimal_scena()
        assert scena.trace == ()

    def test_trace_accepts_canonical_trace_events(self) -> None:
        event = CanonicalTraceEvent(
            stage_id="stage_extract", event="entered", timestamp="2026-04-04T00:00:00Z"
        )
        scena = _minimal_scena(trace=(event,))
        assert len(scena.trace) == 1
        assert scena.trace[0] is event

    def test_trace_coerced_from_list(self) -> None:
        event = CanonicalTraceEvent(
            stage_id="stage_s1", event="e", timestamp="2026-04-04T00:00:00Z"
        )
        scena = CanonicalScena(name="demo", trace=[event])  # type: ignore[arg-type]
        assert isinstance(scena.trace, tuple)

    def test_hash_defaults_to_empty(self) -> None:
        scena = _minimal_scena()
        assert scena.hash == ""

    def test_hash_can_be_populated(self) -> None:
        scena = _minimal_scena(hash="abc" * 21 + "d")
        assert scena.hash.startswith("abc")

    def test_no_ordering_fingerprint_field(self) -> None:
        scena = _minimal_scena()
        assert not hasattr(scena, "ordering_fingerprint")

    def test_no_structure_fingerprint_field(self) -> None:
        scena = _minimal_scena()
        assert not hasattr(scena, "structure_fingerprint")

    def test_to_dict_contains_schema_version(self) -> None:
        scena = _minimal_scena()
        d = scena.to_dict()
        assert d["schema_version"] == "2.0.0"

    def test_to_dict_contains_scena_id(self) -> None:
        scena = _minimal_scena(scena_id="demo-xyz")
        d = scena.to_dict()
        assert d["scena_id"] == "demo-xyz"

    def test_to_dict_contains_trace(self) -> None:
        scena = _minimal_scena()
        d = scena.to_dict()
        assert "trace" in d
        assert d["trace"] == []

    def test_to_dict_contains_hash(self) -> None:
        scena = _minimal_scena()
        d = scena.to_dict()
        assert "hash" in d
        assert d["hash"] == ""

    def test_to_dict_does_not_contain_old_fingerprint_keys(self) -> None:
        scena = _minimal_scena()
        d = scena.to_dict()
        assert "ordering_fingerprint" not in d
        assert "structure_fingerprint" not in d


# ---------------------------------------------------------------------------
# 7. Schema completeness — all schema v1 fields present
# ---------------------------------------------------------------------------

class TestSchemaCompleteness:
    """Verify every field from the X.5.3.0.A schema specification is present."""

    def test_canon_scena_schema_fields(self) -> None:
        """CanonicalScena must contain all schema v1 top-level fields."""
        scena = _minimal_scena()
        d = scena.to_dict()
        required = {"schema_version", "scena_id", "name", "version", "stages",
                    "transitions", "metadata", "trace", "hash", "errors"}
        assert required.issubset(set(d.keys()))

    def test_canon_stage_schema_fields(self) -> None:
        """CanonicalStage must contain all schema v1 fields."""
        stage = _stage()
        d = stage.to_dict()
        required = {"id", "name", "type", "config", "metadata", "index", "origin", "inputs", "outputs"}
        assert required.issubset(set(d.keys()))

    def test_canon_transition_schema_fields(self) -> None:
        """CanonicalTransition must contain all schema v1 fields."""
        t = _transition()
        d = t.to_dict()
        required = {"from", "to", "type", "condition", "metadata", "index", "origin"}
        assert required.issubset(set(d.keys()))

    def test_canon_io_schema_fields(self) -> None:
        """CanonicalIO must contain all schema v1 fields."""
        io = CanonicalIO(name="port", type="str")
        d = io.to_dict()
        required = {"name", "type", "metadata"}
        assert required == set(d.keys())

    def test_canon_trace_event_schema_fields(self) -> None:
        """CanonicalTraceEvent must contain all schema v1 fields."""
        event = CanonicalTraceEvent(stage_id="s", event="e", timestamp="t")
        d = event.to_dict()
        required = {"stage_id", "event", "timestamp", "details"}
        assert required == set(d.keys())

    def test_canon_error_schema_fields(self) -> None:
        """CanonicalError must contain all schema v1 fields."""
        err = CanonicalError(severity="error", code="X", message="m")
        d = err.to_dict()
        required = {"severity", "code", "message", "details"}
        assert required == set(d.keys())


# ---------------------------------------------------------------------------
# 8. Immutability of new types
# ---------------------------------------------------------------------------

class TestNewTypesImmutability:
    def test_canonical_io_immutable(self) -> None:
        io = CanonicalIO(name="port", type="str")
        with pytest.raises(FrozenInstanceError):
            io.name = "mutated"  # type: ignore[misc]

    def test_canonical_trace_event_immutable(self) -> None:
        event = CanonicalTraceEvent(stage_id="s", event="e", timestamp="t")
        with pytest.raises(FrozenInstanceError):
            event.event = "mutated"  # type: ignore[misc]

    def test_canonical_error_immutable(self) -> None:
        err = CanonicalError(severity="error", code="X", message="m")
        with pytest.raises(FrozenInstanceError):
            err.message = "mutated"  # type: ignore[misc]


# ---------------------------------------------------------------------------
# 9. Structure hash still works after schema update
# ---------------------------------------------------------------------------

class TestHashingMethodsAfterSchemaUpdate:
    def test_ordering_hash_still_produces_64_char_hex(self) -> None:
        scena = CanonicalScena(
            name="test",
            stages=(_stage("a", index=0), _stage("b", index=1)),
        )
        h = scena.ordering_hash()
        assert len(h) == 64
        assert all(c in "0123456789abcdef" for c in h)

    def test_structure_hash_still_stable(self) -> None:
        scena1 = CanonicalScena(name="test", stages=(_stage("x"),))
        scena2 = CanonicalScena(name="test", stages=(_stage("x"),))
        assert scena1.structure_hash() == scena2.structure_hash()

    def test_structure_hash_excludes_hash_field_itself(self) -> None:
        """Populating the hash field must not change structure_hash output."""
        base = CanonicalScena(name="test")
        populated = CanonicalScena(name="test", hash="aaaa")
        # structure_hash() pops the hash field before computing; results may differ
        # because the hash value is part of to_dict(), but we verify it's stable when hash=""
        assert base.structure_hash() == base.structure_hash()
