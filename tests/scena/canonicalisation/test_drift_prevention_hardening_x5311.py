"""Tests for X.5.3.11 — Canonicalisation Drift-Prevention Audit & Hardening."""

from __future__ import annotations

import inspect

import pytest

from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.drift_guard import assert_post_pass_invariants
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.canonicalisation.passes.error_normalisation import ErrorNormalisationPass
from chorais.scena.canonicalisation.passes.hashing import HashingPass
from chorais.scena.canonicalisation.passes.metadata_normalisation import MetadataNormalisationPass
from chorais.scena.canonicalisation.passes.serialisation import SerialisationPass
from chorais.scena.canonicalisation.passes.stage_normalisation import StageNormalisationPass
from chorais.scena.canonicalisation.passes.trace_normalisation import TraceNormalisationPass
from chorais.scena.canonicalisation.passes.transition_normalisation import TransitionNormalisationPass
from chorais.scena.errors import ScenaCanonicalisationError
from chorais.scena.expansion.model import ExpandedMetadata, ExpandedScena, ExpandedStage, ExpandedTransition


def _expanded_fixture() -> ExpandedScena:
    return ExpandedScena(
        name="drift_demo",
        metadata=ExpandedMetadata(values={"z": 1, "a": 2}),
        stages=(
            ExpandedStage(name="extract", type="python", metadata=ExpandedMetadata(values={"team": "etl"})),
            ExpandedStage(name="load", type="python", metadata=ExpandedMetadata(values={"prio": 2.0})),
        ),
        transitions=(
            ExpandedTransition(from_="extract", to="load", condition=None, metadata=ExpandedMetadata(values={"weight": 1.0})),
        ),
    )


def _ctx_after(pass_names: tuple[str, ...]) -> CanonicalisationContext:
    ctx = CanonicalisationContext(expanded=_expanded_fixture())
    registry = {
        "stage_normalisation": StageNormalisationPass(),
        "transition_normalisation": TransitionNormalisationPass(),
        "metadata_normalisation": MetadataNormalisationPass(),
        "trace_normalisation": TraceNormalisationPass(),
        "error_normalisation": ErrorNormalisationPass(),
        "serialisation": SerialisationPass(),
        "hashing": HashingPass(),
    }
    for name in pass_names:
        registry[name].run(ctx)
        assert_post_pass_invariants(ctx, name)
    return ctx


class TestOrderingCentralisationAudit:
    def test_stage_pass_uses_shared_sort_helper(self) -> None:
        import chorais.scena.canonicalisation.passes.stage_normalisation as mod

        src = inspect.getsource(mod)
        assert "sort_stages" in src
        assert "raw.sort(key=lambda" not in src

    def test_transition_pass_uses_shared_sort_helper(self) -> None:
        import chorais.scena.canonicalisation.passes.transition_normalisation as mod

        src = inspect.getsource(mod)
        assert "sort_transitions" in src
        assert "raw.sort(key=lambda" not in src

    def test_error_pass_uses_shared_sort_helper(self) -> None:
        import chorais.scena.canonicalisation.passes.error_normalisation as mod

        src = inspect.getsource(mod)
        assert "sort_errors" in src
        assert "normalised.sort(key=lambda" not in src


class TestMetadataTraceErrorCentralisationAudit:
    def test_metadata_pass_uses_tracked_metadata_normaliser(self) -> None:
        import chorais.scena.canonicalisation.passes.metadata_normalisation as mod

        src = inspect.getsource(mod)
        assert "normalise_metadata_tracked" in src

    def test_trace_pass_uses_metadata_normaliser_for_details(self) -> None:
        import chorais.scena.canonicalisation.passes.trace_normalisation as mod

        src = inspect.getsource(mod)
        assert "normalise_metadata(payload)" in src

    def test_error_pass_uses_metadata_normaliser_for_details(self) -> None:
        import chorais.scena.canonicalisation.passes.error_normalisation as mod

        src = inspect.getsource(mod)
        assert "normalise_metadata(details)" in src


class TestDriftDetectionAssertions:
    def test_stage_order_drift_detected(self) -> None:
        ctx = _ctx_after(("stage_normalisation",))
        # Introduce a drift by mutating stage index to non-contiguous sequence.
        stage = ctx.get_stage("extract")
        assert stage is not None
        ctx.set_stage(type(stage)(
            id=stage.id,
            name=stage.name,
            type=stage.type,
            config=dict(stage.config),
            metadata=stage.metadata,
            index=99,
            origin=stage.origin,
            inputs=stage.inputs,
            outputs=stage.outputs,
        ))

        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "stage_normalisation")

        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"

    def test_serialisation_drift_detected(self) -> None:
        ctx = _ctx_after(
            (
                "stage_normalisation",
                "transition_normalisation",
                "metadata_normalisation",
                "trace_normalisation",
                "error_normalisation",
                "serialisation",
            )
        )
        assert ctx.canon_serialised is not None
        ctx.canon_serialised = ctx.canon_serialised + b"\n"

        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "serialisation")

        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"

    def test_hash_drift_detected(self) -> None:
        ctx = _ctx_after(
            (
                "stage_normalisation",
                "transition_normalisation",
                "metadata_normalisation",
                "trace_normalisation",
                "error_normalisation",
                "serialisation",
                "hashing",
            )
        )
        ctx.canon_hash = "0" * 64

        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "hashing")

        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"

    def test_hash_format_drift_detected(self) -> None:
        ctx = _ctx_after(
            (
                "stage_normalisation",
                "transition_normalisation",
                "metadata_normalisation",
                "trace_normalisation",
                "error_normalisation",
                "serialisation",
                "hashing",
            )
        )
        ctx.canon_hash = "SHA256:abc"

        with pytest.raises(ScenaCanonicalisationError):
            assert_post_pass_invariants(ctx, "hashing")

        assert ctx.canon_errors[-1].code == "CANONICAL_DRIFT_DETECTED"


class TestEngineFailFastIntegration:
    def test_engine_fails_fast_when_pass_introduces_drift(self, monkeypatch: pytest.MonkeyPatch) -> None:
        original_run = HashingPass.run

        def _run_with_drift(self: HashingPass, ctx: CanonicalisationContext) -> None:
            original_run(self, ctx)
            ctx.canon_hash = "f" * 63  # invalid length; guard should fail immediately

        monkeypatch.setattr(HashingPass, "run", _run_with_drift)

        with pytest.raises(ScenaCanonicalisationError):
            default_engine().run(_expanded_fixture())
