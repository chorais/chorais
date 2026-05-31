from __future__ import annotations

from typing import Any, Mapping

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import ExpansionCycleError
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.trace import ExpansionApplicationTrace
from chorais.scena.validated import ValidatedExpansion, ValidatedMetadata, ValidatedScena, ValidatedStage


def _stage(name: str, index: int, uses: object | None = None) -> ValidatedStage:
    config: dict[str, Any] = {"mode": name}
    if uses is not None:
        config["uses"] = uses
    return ValidatedStage(
        name=name,
        type="provider",
        index=index,
        config=config,
        metadata=ValidatedMetadata(values={"owner": name}),
        schema={
            "properties": {
                "mode": {"type": "string"},
                "uses": {"type": ["string", "list"]},
            },
            "additionalProperties": True,
            "metadata_schema": {
                "properties": {"owner": {"type": "string"}},
                "additionalProperties": True,
            },
        },
    )


def _expansion(name: str, body: dict[str, Any]) -> ValidatedExpansion:
    return ValidatedExpansion(name=name, body=body, metadata=ValidatedMetadata(values={}))


def _run(scena: ValidatedScena) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(ctx)
    ExpansionApplicationPass().run(ctx)
    return ctx


def _has_directive_keys(value: Any) -> bool:
    directive_keys = {"expansion", "expansion_params"}
    if isinstance(value, Mapping):
        if any(str(key) in directive_keys for key in value.keys()):
            return True
        return any(_has_directive_keys(item) for item in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_directive_keys(item) for item in value)
    return False


def test_basic_nested_expansion_resolution_reaches_fixed_point() -> None:
    scena = ValidatedScena(
        name="nested-basic",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(
            _expansion(
                "A",
                {
                    "stages": [{"name": "a", "type": "provider", "config": {"uses": ["B"]}}],
                    "transitions": [{"from": "self", "to": "a"}],
                },
            ),
            _expansion(
                "B",
                {
                    "stages": [{"name": "b", "type": "provider", "config": {"uses": ["C"]}}],
                    "transitions": [{"from": "self", "to": "b"}],
                },
            ),
            _expansion(
                "C",
                {
                    "stages": [{"name": "c", "type": "provider", "config": {"mode": "done"}}],
                    "transitions": [{"from": "self", "to": "c"}],
                },
            ),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)

    assert any(name.endswith("__a") for name in ctx.stage_index)
    assert any(name.endswith("__b") for name in ctx.stage_index)
    assert any(name.endswith("__c") for name in ctx.stage_index)

    trace = [e for e in ctx.trace.events if isinstance(e, ExpansionApplicationTrace)]
    assert [e.expansion_name for e in trace] == ["A", "B", "C"]
    assert trace[0].details.get("nested") is False
    assert trace[1].details.get("nested") is True
    assert trace[2].details.get("nested") is True


def test_deep_nesting_resolves_until_no_sites_left() -> None:
    scena = ValidatedScena(
        name="nested-deep",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(
            _expansion("A", {"stages": [{"name": "a", "type": "provider", "config": {"uses": ["B"]}}]}),
            _expansion("B", {"stages": [{"name": "b", "type": "provider", "config": {"uses": ["C"]}}]}),
            _expansion("C", {"stages": [{"name": "c", "type": "provider", "config": {"uses": ["D"]}}]}),
            _expansion("D", {"stages": [{"name": "d", "type": "provider", "config": {"uses": ["E"]}}]}),
            _expansion("E", {"stages": [{"name": "e", "type": "provider", "config": {"mode": "final"}}]}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)
    trace = [e for e in ctx.trace.events if isinstance(e, ExpansionApplicationTrace)]
    assert [e.expansion_name for e in trace] == ["A", "B", "C", "D", "E"]
    assert len(ctx.errors) == 0


def test_self_recursive_nested_expansion_emits_cycle_error_and_terminates() -> None:
    scena = ValidatedScena(
        name="nested-self-cycle",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(
            _expansion(
                "A",
                {
                    "stages": [{"name": "a", "type": "provider", "config": {"uses": ["A"]}}],
                },
            ),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)
    cycle_errors = [
        e for e in ctx.errors if isinstance(e, ExpansionCycleError) and e.code == "SCENA_EXPANSION_CYCLE_NESTED"
    ]
    assert cycle_errors


def test_mutual_recursive_nested_expansion_emits_cycle_error_and_no_infinite_loop() -> None:
    scena = ValidatedScena(
        name="nested-mutual-cycle",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(
            _expansion("A", {"stages": [{"name": "a", "type": "provider", "config": {"uses": ["B"]}}]}),
            _expansion("B", {"stages": [{"name": "b", "type": "provider", "config": {"uses": ["A"]}}]}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)
    cycle_errors = [
        e for e in ctx.errors if isinstance(e, ExpansionCycleError) and e.code == "SCENA_EXPANSION_CYCLE_NESTED"
    ]
    assert cycle_errors


def test_nested_expansion_determinism_across_orderings_and_runs() -> None:
    base_a = _expansion("A", {"stages": [{"name": "a", "type": "provider", "config": {"uses": ["B"]}}]})
    base_b = _expansion("B", {"stages": [{"name": "b", "type": "provider", "config": {"mode": "x"}}]})

    scena1 = ValidatedScena(
        name="nested-determinism",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(base_a, base_b),
        metadata=ValidatedMetadata(values={}),
    )
    scena2 = ValidatedScena(
        name="nested-determinism",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(base_b, base_a),
        metadata=ValidatedMetadata(values={}),
    )

    ctx1 = _run(scena1)
    ctx2 = _run(scena2)
    ctx3 = _run(scena1)

    dump1 = sorted((k, v.to_dict()) for k, v in ctx1.stage_index.items())
    dump2 = sorted((k, v.to_dict()) for k, v in ctx2.stage_index.items())
    dump3 = sorted((k, v.to_dict()) for k, v in ctx3.stage_index.items())
    trace1 = [e.to_dict() for e in ctx1.trace.events]
    trace2 = [e.to_dict() for e in ctx2.trace.events]
    trace3 = [e.to_dict() for e in ctx3.trace.events]

    assert dump1 == dump2
    assert dump1 == dump3
    assert trace1 == trace2
    assert trace1 == trace3


def test_no_macro_residue_after_fixed_point_resolution() -> None:
    scena = ValidatedScena(
        name="nested-no-residue",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(
            _expansion(
                "A",
                {
                    "stages": [
                        {
                            "name": "a",
                            "type": "provider",
                            "config": {"uses": ["B"], "expansion": "B", "expansion_params": {"x": 1}},
                            "metadata": {"uses": "not-a-directive"},
                        }
                    ]
                },
            ),
            _expansion("B", {"stages": [{"name": "b", "type": "provider", "config": {"mode": "ok"}}]}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)
    for stage in ctx.stage_index.values():
        assert "uses" not in stage.config
        assert "expansion" not in stage.config
        assert "expansion_params" not in stage.config
        assert not _has_directive_keys(stage.config)
        assert not _has_directive_keys(dict(stage.metadata.values))


def test_nested_trace_events_are_marked_and_ordered_stably() -> None:
    scena = ValidatedScena(
        name="nested-trace",
        stages=(_stage("root", 0, uses=["A"]),),
        expansions=(
            _expansion("A", {"stages": [{"name": "a", "type": "provider", "config": {"uses": ["B"]}}]}),
            _expansion("B", {"stages": [{"name": "b", "type": "provider", "config": {"mode": "ok"}}]}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)
    trace = [e for e in ctx.trace.events if isinstance(e, ExpansionApplicationTrace)]
    assert [e.expansion_name for e in trace] == ["A", "B"]
    assert trace[0].details.get("nested") is False
    assert trace[1].details.get("nested") is True
