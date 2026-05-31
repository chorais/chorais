from __future__ import annotations

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.engine import default_engine
from chorais.scena.expansion.errors import ExpansionCycleError
from chorais.scena.expansion.passes.cycle_detection import ExpansionCycleDetectionPass
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.trace import TraceEvent
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


def _stage(name: str, *, uses: object | None = None) -> ValidatedStage:
    cfg = {"mode": "base", "timeout": 10}
    if uses is not None:
        cfg["uses"] = uses
    return ValidatedStage(
        name=name,
        type="provider",
        index=0 if name == "s1" else 1,
        config=cfg,
        metadata=ValidatedMetadata(values={"owner": "team"}),
        schema={
            "properties": {
                "mode": {"type": "string"},
                "timeout": {"type": "number"},
                "uses": {"type": "list"},
            },
            "additionalProperties": True,
            "metadata_schema": {
                "properties": {
                    "owner": {"type": "string"},
                    "priority": {"type": "number"},
                },
                "additionalProperties": True,
            },
        },
    )


def _exp(name: str, body: dict) -> ValidatedExpansion:
    return ValidatedExpansion(name=name, body=body, metadata=ValidatedMetadata(values={"kind": "macro"}))


def _base_scena(
    *,
    stages: tuple[ValidatedStage, ...],
    expansions: tuple[ValidatedExpansion, ...],
    transitions: tuple[ValidatedTransition, ...] = (),
) -> ValidatedScena:
    return ValidatedScena(
        name="cycle-demo",
        stages=stages,
        expansions=expansions,
        transitions=transitions,
        metadata=ValidatedMetadata(values={"root": 1}),
    )


def _run(scena: ValidatedScena) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(ctx)
    ExpansionApplicationPass().run(ctx)
    ExpansionCycleDetectionPass().run(ctx)
    return ctx


def test_dependency_cycles_self_and_multi_node_detected() -> None:
    scena = _base_scena(
        stages=(_stage("s1"),),
        expansions=(
            _exp("expA", {"uses": ["expA", "expB"]}),
            _exp("expB", {"uses": ["expC"]}),
            _exp("expC", {"uses": ["expA"]}),
        ),
    )

    ctx = _run(scena)

    errors = [e for e in ctx.errors if isinstance(e, ExpansionCycleError)]
    dependency = [e for e in errors if e.code == "SCENA_EXPANSION_CYCLE_DEPENDENCY"]
    assert len(dependency) == 1
    cycle_paths = list(dependency[0].cycle_paths)
    assert "expA -> expA" in cycle_paths
    assert "expA -> expB -> expC -> expA" in cycle_paths


def test_acyclic_dependency_graph_has_no_false_positive() -> None:
    scena = _base_scena(
        stages=(_stage("s1"),),
        expansions=(
            _exp("expA", {"uses": ["expB"]}),
            _exp("expB", {"uses": []}),
        ),
    )

    ctx = _run(scena)

    assert not any(
        isinstance(err, ExpansionCycleError) and err.code == "SCENA_EXPANSION_CYCLE_DEPENDENCY"
        for err in ctx.errors
    )


def test_structural_expansion_cycle_detected_but_runtime_cycle_allowed() -> None:
    scena = _base_scena(
        stages=(_stage("s1", uses=["loop"]),),
        expansions=(
            _exp(
                "loop",
                {
                    "stages": [{"name": "helper", "type": "provider", "config": {"mode": "x"}}],
                    "transitions": [
                        {"from": "self", "to": "helper"},
                        {"from": "helper", "to": "self"},
                    ],
                },
            ),
        ),
    )

    ctx = _run(scena)

    structural = [
        err for err in ctx.errors if isinstance(err, ExpansionCycleError) and err.code == "SCENA_EXPANSION_CYCLE_STRUCTURAL"
    ]
    assert len(structural) == 1
    assert any("s1 -> s1__loop__1__helper -> s1" in p for p in structural[0].cycle_paths)

    runtime_only = _base_scena(
        stages=(_stage("a"), _stage("b")),
        expansions=(),
        transitions=(
            ValidatedTransition(from_="a", to="b", index=0),
            ValidatedTransition(from_="b", to="a", index=1),
        ),
    )
    runtime_ctx = _run(runtime_only)
    assert not any(
        isinstance(err, ExpansionCycleError) and err.code == "SCENA_EXPANSION_CYCLE_STRUCTURAL"
        for err in runtime_ctx.errors
    )


def test_cycle_state_population_and_trace_events() -> None:
    scena = _base_scena(
        stages=(_stage("s1", uses=["self_cycle"]),),
        expansions=(_exp("self_cycle", {"uses": ["self_cycle"]}),),
    )

    ctx = _run(scena)

    assert "expansion_graph" in ctx.cycle_state
    assert "stage_graph" in ctx.cycle_state
    assert "expansion_cycles" in ctx.cycle_state
    assert "stage_cycles" in ctx.cycle_state

    assert "self_cycle" in ctx.cycle_state["expansion_graph"]
    assert any("self_cycle -> self_cycle" in c for c in ctx.cycle_state["expansion_cycles"])

    traces = [e for e in ctx.trace.events if isinstance(e, TraceEvent) and e.kind == "expansion_cycle_detected"]
    assert traces
    assert any(e.details.get("kind") == "dependency" for e in traces)


def test_determinism_across_runs_and_input_order() -> None:
    scena1 = _base_scena(
        stages=(_stage("s1", uses=["b", "a"]),),
        expansions=(
            _exp("b", {"uses": ["a"]}),
            _exp("a", {"uses": ["b"]}),
        ),
    )
    scena2 = _base_scena(
        stages=(_stage("s1", uses=["a", "b"]),),
        expansions=(
            _exp("a", {"uses": ["b"]}),
            _exp("b", {"uses": ["a"]}),
        ),
    )

    ctx1 = _run(scena1)
    ctx2 = _run(scena2)
    ctx3 = _run(scena1)

    def _errors(ctx: ExpansionContext) -> list[dict]:
        return [err.to_dict() for err in ctx.errors if isinstance(err, ExpansionCycleError)]

    def _traces(ctx: ExpansionContext) -> list[dict]:
        return [ev.to_dict() for ev in ctx.trace.events if ev.kind == "expansion_cycle_detected"]

    assert _errors(ctx1) == _errors(ctx2)
    assert _errors(ctx1) == _errors(ctx3)
    assert _traces(ctx1) == _traces(ctx2)
    assert _traces(ctx1) == _traces(ctx3)


def test_default_engine_registers_cycle_detection_after_expansion_application() -> None:
    engine = default_engine()
    names = [p.name for p in engine.passes]
    assert names[0] == "overlay_application"
    assert names[1] == "expansion_application"
    assert names[2] == "expansion_cycle_detection"
