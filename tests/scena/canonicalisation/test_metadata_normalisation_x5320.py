"""Tests for X.5.3.2 — Canonical Metadata Normalisation."""

from __future__ import annotations

import math

from chorais.scena.canonical import CanonicalMetadata, CanonicalScena
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import CanonicalisationEngine, default_engine
from chorais.scena.canonicalisation.metadata import (
    normalise_metadata,
    normalise_metadata_value,
)
from chorais.scena.canonicalisation.passes.metadata_normalisation import (
    MetadataNormalisationPass,
)
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.transition_normalisation import (
    TransitionNormalisationPass,
)
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
)


def _expanded_scena_with_metadata() -> ExpandedScena:
    return ExpandedScena(
        name="meta_demo",
        metadata=ExpandedMetadata(
            values={
                "z": 3,
                "a": {"k2": 2, "k1": 1},
                "list": [3.0, {"b": 2, "a": 1}, "x"],
                "drop_nan": float("nan"),
            }
        ),
        stages=(
            ExpandedStage(
                name="load",
                type="python",
                metadata=ExpandedMetadata(values={"team": "data", "prio": 2.0}),
            ),
            ExpandedStage(
                name="extract",
                type="python",
                metadata=ExpandedMetadata(values={"team": "etl", "enabled": True}),
            ),
        ),
        transitions=(
            ExpandedTransition(
                from_="extract",
                to="load",
                condition=None,
                metadata=ExpandedMetadata(values={"kind": "edge", "weight": 1.0}),
            ),
        ),
    )


class TestMetadataValueNormalisation:
    def test_string_preserved(self) -> None:
        assert normalise_metadata_value("abc") == "abc"

    def test_boolean_preserved_as_boolean(self) -> None:
        value = normalise_metadata_value(True)
        assert isinstance(value, bool)
        assert value is True

    def test_int_preserved(self) -> None:
        assert normalise_metadata_value(7) == 7

    def test_float_integral_collapsed_to_int(self) -> None:
        value = normalise_metadata_value(7.0)
        assert value == 7
        assert isinstance(value, int)

    def test_float_fractional_preserved(self) -> None:
        value = normalise_metadata_value(7.25)
        assert value == 7.25
        assert isinstance(value, float)

    def test_none_preserved(self) -> None:
        assert normalise_metadata_value(None) is None

    def test_nan_dropped(self) -> None:
        from chorais.scena.canonicalisation import metadata as mod

        assert normalise_metadata_value(float("nan")) is mod._DROP

    def test_inf_dropped(self) -> None:
        from chorais.scena.canonicalisation import metadata as mod

        assert normalise_metadata_value(float("inf")) is mod._DROP

    def test_nested_dict_keys_sorted(self) -> None:
        value = normalise_metadata_value({"z": 1, "a": 2, "m": {"b": 1, "a": 0}})
        assert list(value.keys()) == ["a", "m", "z"]
        assert list(value["m"].keys()) == ["a", "b"]

    def test_array_order_preserved(self) -> None:
        value = normalise_metadata_value(["z", "a", "m"])
        assert value == ["z", "a", "m"]

    def test_array_items_recursively_normalised(self) -> None:
        value = normalise_metadata_value([{"b": 2, "a": 1}, 3.0])
        assert value == [{"a": 1, "b": 2}, 3]

    def test_unsupported_object_dropped(self) -> None:
        from chorais.scena.canonicalisation import metadata as mod

        assert normalise_metadata_value(object()) is mod._DROP


class TestMetadataMapNormalisation:
    def test_none_metadata_returns_none(self) -> None:
        assert normalise_metadata(None) is None

    def test_keys_sorted_lexicographically(self) -> None:
        meta = normalise_metadata({"z": 1, "a": 2, "m": 3})
        assert meta is not None
        assert list(meta.values.keys()) == ["a", "m", "z"]

    def test_non_string_keys_pruned(self) -> None:
        meta = normalise_metadata({"a": 1, 2: "drop", "b": 2})  # type: ignore[arg-type]
        assert meta is not None
        assert dict(meta.values) == {"a": 1, "b": 2}

    def test_unsupported_values_pruned(self) -> None:
        meta = normalise_metadata({"ok": 1, "bad": object()})
        assert meta is not None
        assert dict(meta.values) == {"ok": 1}

    def test_nan_and_inf_pruned(self) -> None:
        meta = normalise_metadata({"a": 1, "nan": float("nan"), "inf": float("inf")})
        assert meta is not None
        assert dict(meta.values) == {"a": 1}

    def test_nested_metadata_recursively_normalised(self) -> None:
        meta = normalise_metadata({"nested": {"z": 1, "a": [3.0, {"b": 2, "a": 1}]}})
        assert meta is not None
        assert dict(meta.values) == {"nested": {"a": (3, {"a": 1, "b": 2}), "z": 1}}

    def test_expanded_metadata_input_supported(self) -> None:
        expanded = ExpandedMetadata(values={"z": 1, "a": 2})
        meta = normalise_metadata(expanded)
        assert meta is not None
        assert dict(meta.values) == {"a": 2, "z": 1}

    def test_canonical_metadata_input_supported(self) -> None:
        existing = CanonicalMetadata(values={"z": 1, "a": 2})
        meta = normalise_metadata(existing)
        assert meta is not None
        assert dict(meta.values) == {"a": 2, "z": 1}

    def test_output_is_canonical_metadata(self) -> None:
        meta = normalise_metadata({"x": 1})
        assert isinstance(meta, CanonicalMetadata)


class TestMetadataPass:
    def test_pass_name(self) -> None:
        assert MetadataNormalisationPass.name == "metadata_normalisation"

    def test_pass_sets_root_metadata(self) -> None:
        expanded = _expanded_scena_with_metadata()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)
        assert ctx.canon_metadata is not None
        assert list(ctx.canon_metadata.values.keys()) == ["a", "list", "z"]

    def test_pass_replaces_stage_metadata(self) -> None:
        expanded = _expanded_scena_with_metadata()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)

        # pre-pass metadata comes from stage stub; pass should overwrite canon stage entries
        before = ctx.get_stage("extract")
        assert before is not None

        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)

        after = ctx.get_stage("extract")
        assert after is not None
        assert after.metadata is not None
        assert dict(after.metadata.values) == {"enabled": True, "team": "etl"}

    def test_pass_replaces_transition_metadata(self) -> None:
        expanded = _expanded_scena_with_metadata()
        ctx = CanonicalisationContext(expanded=expanded)
        StageNormalisationPass().run(ctx)
        TransitionNormalisationPass().run(ctx)
        MetadataNormalisationPass().run(ctx)

        trans = ctx.get_transition("extract", "load")
        assert trans is not None
        assert trans.metadata is not None
        assert dict(trans.metadata.values) == {"kind": "edge", "weight": 1}


class TestEngineIntegration:
    def test_default_engine_uses_metadata_pass(self) -> None:
        engine = default_engine()
        assert engine.passes[2].name == "metadata_normalisation"
        assert isinstance(engine.passes[2], MetadataNormalisationPass)

    def test_engine_output_contains_normalised_root_metadata(self) -> None:
        expanded = _expanded_scena_with_metadata()
        canon = default_engine().run(expanded)
        assert canon.metadata is not None
        assert dict(canon.metadata.values) == {
            "a": {"k1": 1, "k2": 2},
            "list": (3, {"a": 1, "b": 2}, "x"),
            "z": 3,
        }

    def test_engine_output_contains_normalised_stage_metadata(self) -> None:
        expanded = _expanded_scena_with_metadata()
        canon = default_engine().run(expanded)
        by_name = {s.name: s for s in canon.stages}
        assert dict(by_name["load"].metadata.values) == {"prio": 2, "team": "data"}

    def test_engine_output_contains_normalised_transition_metadata(self) -> None:
        expanded = _expanded_scena_with_metadata()
        canon = default_engine().run(expanded)
        t = canon.transitions[0]
        assert dict(t.metadata.values) == {"kind": "edge", "weight": 1}

    def test_canonicalise_api_includes_metadata_normalisation(self) -> None:
        expanded = _expanded_scena_with_metadata()
        canon = canonicalise(expanded)
        assert isinstance(canon, CanonicalScena)
        assert canon.metadata is not None
        assert "drop_nan" not in canon.metadata.values

    def test_metadata_normalisation_is_deterministic(self) -> None:
        expanded = _expanded_scena_with_metadata()
        canon1 = default_engine().run(expanded)
        canon2 = default_engine().run(expanded)
        assert canon1.to_dict()["metadata"] == canon2.to_dict()["metadata"]
