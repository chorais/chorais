from __future__ import annotations

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.engine import default_engine
from chorais.scena.expansion.errors import ExpansionConflictError, ExpansionReferenceError, ExpansionSchemaError
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.trace import ExpansionApplicationTrace
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
)


def _stage(name: str, *, stage_type: str = "provider", uses: object | None = None) -> ValidatedStage:
    config = {"mode": "base", "timeout": 10}
    if uses is not None:
        config["uses"] = uses
    return ValidatedStage(
        name=name,
        type=stage_type,
        index=0 if name == "s1" else 1,
        config=config,
        metadata=ValidatedMetadata(values={"owner": "base"}),
        schema={
            "properties": {
                "mode": {"type": "string"},
                "timeout": {"type": "number"},
                "uses": {"type": "list"},
            },
            "additionalProperties": False,
            "metadata_schema": {
                "properties": {
                    "owner": {"type": "string"},
                    "priority": {"type": "number"},
                },
                "additionalProperties": False,
            },
        },
    )


def _expansion(
    name: str,
    *,
    body: dict,
) -> ValidatedExpansion:
    return ValidatedExpansion(name=name, body=body, metadata=ValidatedMetadata(values={"kind": "macro"}))


def _scena(*, stages: tuple[ValidatedStage, ...], expansions: tuple[ValidatedExpansion, ...]) -> ValidatedScena:
    return ValidatedScena(
        name="expansion-demo",
        stages=stages,
        expansions=expansions,
        metadata=ValidatedMetadata(values={"root": 1}),
    )


def _run(scena: ValidatedScena) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(ctx)
    ExpansionApplicationPass().run(ctx)
    return ctx


def test_expansion_reference_resolution_and_missing_target_errors() -> None:
    scena = _scena(
        stages=(_stage("s1", uses=["missing_exp"]),),
        expansions=(),
    )
    ctx = _run(scena)
    errors = [e for e in ctx.errors if isinstance(e, ExpansionReferenceError)]
    assert any(e.code == "SCENA_EXPANSION_UNKNOWN" for e in errors)

    scena2 = _scena(
        stages=(_stage("s1", uses=["known"]),),
        expansions=(_expansion("known", body={}),),
    )
    ctx2 = ExpansionContext(validated=scena2, registry=None)
    OverlayApplicationPass().run(ctx2)
    del ctx2.stage_index["s1"]
    ExpansionApplicationPass().run(ctx2)
    errors2 = [e for e in ctx2.errors if isinstance(e, ExpansionReferenceError)]
    assert any(e.code == "SCENA_EXPANSION_TARGET_MISSING" for e in errors2)


def test_invalid_target_type_emits_schema_error() -> None:
    scena = _scena(
        stages=(_stage("s1", stage_type="unsupported", uses=["macro"]),),
        expansions=(_expansion("macro", body={}),),
    )
    ctx = _run(scena)
    errors = [e for e in ctx.errors if isinstance(e, ExpansionSchemaError)]
    assert any(e.code == "SCENA_EXPANSION_INVALID_TARGET_TYPE" for e in errors)


def test_body_instantiation_unique_names_and_parameter_substitution() -> None:
    scena = _scena(
        stages=(
            _stage(
                "s1",
                uses=[
                    {"name": "macro", "params": {"mode": "fast", "cond": "ok"}},
                    {"name": "macro", "params": {"mode": "slow", "cond": "later"}},
                ],
            ),
        ),
        expansions=(
            _expansion(
                "macro",
                body={
                    "stages": [
                        {"name": "helper", "type": "provider", "config": {"mode": "${mode}"}},
                    ],
                    "transitions": [
                        {"from": "self", "to": "helper", "condition": "${cond}"},
                    ],
                },
            ),
        ),
    )

    ctx = _run(scena)

    assert "s1__macro__1__helper" in ctx.stage_index
    assert "s1__macro__2__helper" in ctx.stage_index
    assert ctx.stage_index["s1__macro__1__helper"].config["mode"] == "fast"
    assert ctx.stage_index["s1__macro__2__helper"].config["mode"] == "slow"
    assert ("s1", "s1__macro__1__helper") in ctx.transition_index
    assert ("s1", "s1__macro__2__helper") in ctx.transition_index
    assert ctx.transition_index[("s1", "s1__macro__1__helper")].condition == "ok"


def test_target_stage_modification_and_conflict_preserves_immutability() -> None:
    scena = _scena(
        stages=(
            _stage(
                "s1",
                uses=["exp_a", "exp_b"],
            ),
        ),
        expansions=(
            _expansion("exp_a", body={"target": {"config": {"mode": "a"}, "metadata": {"priority": 2}}}),
            _expansion("exp_b", body={"target": {"config": {"mode": "b"}}}),
        ),
    )

    base_ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(base_ctx)
    before = base_ctx.get_stage("s1")
    assert before is not None

    ExpansionApplicationPass().run(base_ctx)

    after = base_ctx.get_stage("s1")
    assert after is not None
    assert after is not before
    assert before.config["mode"] == "base"
    assert after.config["mode"] == "a"
    assert after.metadata.values["priority"] == 2

    conflicts = [e for e in base_ctx.errors if isinstance(e, ExpansionConflictError)]
    assert any(e.code == "SCENA_EXPANSION_CONFIG_CONFLICT" for e in conflicts)


def test_transition_unknown_endpoint_emits_reference_error() -> None:
    scena = _scena(
        stages=(_stage("s1", uses=["macro"]),),
        expansions=(
            _expansion(
                "macro",
                body={
                    "transitions": [{"from": "self", "to": "missing_helper"}],
                },
            ),
        ),
    )
    ctx = _run(scena)
    errors = [e for e in ctx.errors if isinstance(e, ExpansionReferenceError)]
    assert any(e.code == "SCENA_EXPANSION_TRANSITION_ENDPOINT_UNKNOWN" for e in errors)


def test_origin_trace_and_determinism() -> None:
    exp_a = _expansion(
        "alpha",
        body={
            "stages": [{"name": "h", "type": "provider", "config": {"mode": "m"}}],
            "target": {"metadata": {"priority": 7}},
        },
    )
    exp_b = _expansion(
        "beta",
        body={
            "stages": [{"name": "k", "type": "provider", "config": {"mode": "n"}}],
        },
    )

    scena1 = _scena(
        stages=(_stage("s1", uses=["beta", "alpha"]),),
        expansions=(exp_b, exp_a),
    )
    scena2 = _scena(
        stages=(_stage("s1", uses=["alpha", "beta"]),),
        expansions=(exp_a, exp_b),
    )

    ctx1 = _run(scena1)
    ctx2 = _run(scena2)

    s1 = ctx1.get_stage("s1")
    assert s1 is not None
    assert list(s1.origin.expansions) == ["alpha", "beta"]

    trace_events = [e for e in ctx1.trace.events if isinstance(e, ExpansionApplicationTrace)]
    assert len(trace_events) == 2
    assert [e.expansion_name for e in trace_events] == ["alpha", "beta"]

    stage_dump_1 = sorted((k, v.to_dict()) for k, v in ctx1.stage_index.items())
    stage_dump_2 = sorted((k, v.to_dict()) for k, v in ctx2.stage_index.items())
    trans_dump_1 = sorted((k, v.to_dict()) for k, v in ctx1.transition_index.items())
    trans_dump_2 = sorted((k, v.to_dict()) for k, v in ctx2.transition_index.items())

    assert stage_dump_1 == stage_dump_2
    assert trans_dump_1 == trans_dump_2

    ctx3 = _run(scena1)
    assert sorted((k, v.to_dict()) for k, v in ctx3.stage_index.items()) == stage_dump_1


def test_default_engine_registers_expansion_pass_after_overlay() -> None:
    engine = default_engine()
    names = [p.name for p in engine.passes]
    assert names[0] == "overlay_application"
    assert names[1] == "expansion_application"
