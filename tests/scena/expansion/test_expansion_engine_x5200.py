from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from chorais.scena.expansion.api import expand_scena
from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.engine import ExpansionEngine, default_engine
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.model import ExpandedScena, ExpandedStage
from chorais.scena.expansion.passes import (
    ExpansionApplicationPass,
    ExpansionCycleDetectionPass,
    ExpansionDeterminismPass,
    ExpansionErrorAggregationPass,
    InheritanceResolutionPass,
    MetadataResolutionPass,
    OverlayApplicationPass,
    TraceFinalisationPass,
)
from chorais.scena.expansion.trace import TraceEvent
from chorais.scena.validated import (
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


def _validated_fixture() -> ValidatedScena:
    return ValidatedScena(
        name="demo",
        version=None,
        stages=(
            ValidatedStage(
                name="extract",
                type="python",
                config={"entry": "run.py"},
                metadata=ValidatedMetadata(values={"team": "data"}),
                index=0,
            ),
            ValidatedStage(
                name="load",
                type="sql",
                config={"dsn": "warehouse"},
                metadata=None,
                index=1,
            ),
        ),
        transitions=(
            ValidatedTransition(
                from_="extract",
                to="load",
                condition="ok",
                metadata=None,
                index=0,
            ),
        ),
        metadata=ValidatedMetadata(values={"owner": "analytics"}),
    )


def test_expanded_models_are_frozen_and_error_aware() -> None:
    expanded = ExpandedScena(name="demo")
    assert expanded.has_errors is False

    with pytest.raises(FrozenInstanceError):
        expanded.name = "changed"  # type: ignore[misc]

    errored = ExpandedScena(name="demo", errors=(ExpansionError(code="E", message="bad"),))
    assert errored.has_errors is True


def test_context_seeds_indices_and_mutation_helpers() -> None:
    validated = _validated_fixture()
    ctx = ExpansionContext(validated=validated, registry=None)

    assert ctx.get_stage("extract") is not None
    assert ctx.get_transition("extract", "load") is not None

    replacement = ExpandedStage(name="extract", type="python", config={"entry": "other.py"})
    ctx.set_stage(replacement)
    assert ctx.get_stage("extract") == replacement

    warning = ExpansionError(code="W001", message="warn", severity="warning")
    ctx.add_error(warning)
    assert ctx.errors[-1] == warning

    event = TraceEvent(kind="test", target_path="stages.extract", details={"k": "v"})
    ctx.add_trace(event)
    assert ctx.trace.events[-1] == event


def test_engine_runs_passes_in_order() -> None:
    validated = _validated_fixture()
    seen: list[str] = []

    class RecordingPass:
        def __init__(self, name: str) -> None:
            self.name = name

        def run(self, ctx: ExpansionContext) -> None:
            seen.append(self.name)
            if self.name == "second":
                stage = ctx.get_stage("extract")
                assert stage is not None
                ctx.set_stage(ExpandedStage(name=stage.name, type=stage.type, config={"entry": "mutated.py"}))

    engine = ExpansionEngine(passes=[RecordingPass("first"), RecordingPass("second")])
    expanded = engine.run(validated=validated, registry=None)

    assert seen == ["first", "second"]
    assert expanded.stages[0].name == "extract"
    assert expanded.stages[0].config["entry"] == "mutated.py"


def test_default_engine_has_placeholder_passes() -> None:
    engine = default_engine()
    assert isinstance(engine.passes[0], OverlayApplicationPass)
    assert isinstance(engine.passes[1], ExpansionApplicationPass)
    assert isinstance(engine.passes[2], ExpansionCycleDetectionPass)
    assert isinstance(engine.passes[3], InheritanceResolutionPass)
    assert isinstance(engine.passes[4], MetadataResolutionPass)
    assert isinstance(engine.passes[5], ExpansionDeterminismPass)
    assert isinstance(engine.passes[6], TraceFinalisationPass)
    assert isinstance(engine.passes[7], ExpansionErrorAggregationPass)
    names = [pass_.name for pass_ in engine.passes]
    assert names == [
        "overlay_application",
        "expansion_application",
        "expansion_cycle_detection",
        "inheritance_resolution",
        "metadata_resolution",
        "expansion_determinism",
        "trace_finalisation",
        "error_aggregation",
        "parameter_binding",
        "graph_materialization",
        "defaults_resolution",
        "conflict_detection",
    ]


def test_expand_scena_uses_default_engine(monkeypatch: pytest.MonkeyPatch) -> None:
    validated = _validated_fixture()
    sentinel = ExpandedScena(name="sentinel")

    class StubEngine:
        def run(self, validated: ValidatedScena, registry: object | None) -> ExpandedScena:
            _ = validated
            _ = registry
            return sentinel

    monkeypatch.setattr("chorais.scena.expansion.api.default_engine", lambda: StubEngine())

    result = expand_scena(validated=validated, registry=None)
    assert result is sentinel
