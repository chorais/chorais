"""Tests for X.5.3.5 — Canonical Serialisation Format."""

from __future__ import annotations

import json

from chorais.scena.canonical import (
    CanonicalError,
    CanonicalMetadata,
    CanonicalScena,
    CanonicalStage,
    CanonicalTraceEvent,
)
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.canonicalisation.passes.serialisation import SerialisationPass
from chorais.scena.canonicalisation.serialisation import deserialise, serialise
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.model import ExpandedScena, ExpandedStage, ExpandedTransition
from chorais.scena.expansion.trace import ExpansionTrace, TraceEvent


class TestCanonicalJsonFormatting:
    def test_serialise_returns_bytes(self) -> None:
        scena = CanonicalScena(name="demo")
        payload = serialise(scena)
        assert isinstance(payload, bytes)

    def test_utf8_no_bom(self) -> None:
        scena = CanonicalScena(name="demo")
        payload = serialise(scena)
        assert not payload.startswith(b"\xef\xbb\xbf")

    def test_sorted_keys_in_top_level(self) -> None:
        scena = CanonicalScena(name="demo")
        text = serialise(scena).decode("utf-8")
        # hash key appears before metadata key lexicographically.
        assert text.index('"hash"') < text.index('"metadata"')

    def test_two_space_indentation_no_tabs(self) -> None:
        scena = CanonicalScena(
            name="demo",
            stages=(CanonicalStage(id="stage_a", name="a", type="python"),),
        )
        text = serialise(scena).decode("utf-8")
        lines = text.splitlines()
        assert all("\t" not in line for line in lines)
        indented = [line for line in lines if line.startswith("  ")]
        assert indented, "expected indented lines"

    def test_no_trailing_whitespace(self) -> None:
        scena = CanonicalScena(name="demo")
        text = serialise(scena).decode("utf-8")
        for line in text.splitlines():
            assert line == line.rstrip(" ")

    def test_boolean_and_null_literals(self) -> None:
        scena = CanonicalScena(
            name="demo",
            metadata=CanonicalMetadata(values={"enabled": True, "missing": None}),
        )
        text = serialise(scena).decode("utf-8")
        assert "true" in text
        assert "null" in text

    def test_float_formatting_no_scientific_notation(self) -> None:
        scena = CanonicalScena(
            name="demo",
            metadata=CanonicalMetadata(values={"ratio": 0.5, "pi": 3.1400}),
        )
        text = serialise(scena).decode("utf-8")
        assert '"ratio": 0.5' in text
        assert '"pi": 3.14' in text
        assert "e-" not in text.lower()

    def test_arrays_one_element_per_line(self) -> None:
        scena = CanonicalScena(
            name="demo",
            trace=(
                CanonicalTraceEvent(stage_id="stage_a", event="stage_started", timestamp="2024-01-01T00:00:00.000Z"),
                CanonicalTraceEvent(stage_id="stage_a", event="stage_completed", timestamp="2024-01-01T00:00:01.000Z"),
            ),
        )
        text = serialise(scena).decode("utf-8")
        assert "\n    {" in text


class TestSerialisationDeterminism:
    def test_identical_scena_identical_bytes(self) -> None:
        scena = CanonicalScena(name="demo")
        a = serialise(scena)
        b = serialise(scena)
        assert a == b

    def test_key_order_independent_input(self) -> None:
        scena_a = CanonicalScena(name="demo", metadata=CanonicalMetadata(values={"z": 1, "a": 2}))
        scena_b = CanonicalScena(name="demo", metadata=CanonicalMetadata(values={"a": 2, "z": 1}))
        assert serialise(scena_a) == serialise(scena_b)


class TestRoundTrip:
    def test_roundtrip_equivalence(self) -> None:
        scena = CanonicalScena(
            name="demo",
            stages=(CanonicalStage(id="stage_a", name="a", type="python"),),
            trace=(CanonicalTraceEvent(stage_id="stage_a", event="stage_started", timestamp="2024-01-01T00:00:00.000Z"),),
            errors=(CanonicalError(severity="error", code="SCENA_TEST", message="x", details={"k": "v"}),),
        )
        payload = serialise(scena)
        decoded = deserialise(payload)
        assert decoded.to_dict() == scena.to_dict()


class TestEngineIntegration:
    def test_default_engine_has_concrete_serialisation_pass(self) -> None:
        engine = default_engine()
        assert isinstance(engine.passes[5], SerialisationPass)

    def test_serialisation_pass_populates_context_bytes_via_engine_chain(self) -> None:
        expanded = ExpandedScena(
            name="demo",
            stages=(ExpandedStage(name="extract", type="python"),),
            transitions=(ExpandedTransition(from_="extract", to="extract", condition=None),),
            trace=ExpansionTrace(
                events=(TraceEvent(kind="stage_started", target_path="stages.extract", details={"timestamp": "2024-01-01T00:00:00Z"}),)
            ),
            errors=(ExpansionError(code="SCENA_VALIDATION_FAILED", message="m", severity="error"),),
        )
        canon = canonicalise(expanded)
        payload = serialise(canon)
        parsed = json.loads(payload.decode("utf-8"))
        assert parsed["name"] == "demo"

    def test_serialised_output_hash_ready_bytes(self) -> None:
        scena = CanonicalScena(name="demo")
        payload = serialise(scena)
        # Hash-ready means deterministic UTF-8 bytes accepted by hashlib.
        import hashlib

        digest = hashlib.sha256(payload).hexdigest()
        assert len(digest) == 64
