from __future__ import annotations

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionCycleError,
    ExpansionMetadataError,
    ExpansionReferenceError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.passes.cycle_detection import ExpansionCycleDetectionPass
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.inheritance_resolution import InheritanceResolutionPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.trace import InheritanceTrace
from chorais.scena.validated import (
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


def _schema() -> dict:
    return {
        "properties": {
            "mode": {"type": "string"},
            "timeout": {"type": "number"},
            "id": {"type": "string"},
            "extends": {"type": ["string", "list"]},
        },
        "additionalProperties": False,
        "immutable_fields": ["id"],
        "metadata_schema": {
            "properties": {
                "owner": {"type": "string", "overridable": False},
                "priority": {"type": "number"},
                "tier": {"type": "string"},
            },
            "additionalProperties": False,
            "non_overridable_fields": ["owner"],
        },
    }


def _stage(
    name: str,
    *,
    index: int,
    config: dict,
    metadata: dict,
) -> ValidatedStage:
    return ValidatedStage(
        name=name,
        type="provider",
        index=index,
        config=config,
        metadata=ValidatedMetadata(values=metadata),
        schema=_schema(),
    )


def _run(scena: ValidatedScena) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(ctx)
    ExpansionApplicationPass().run(ctx)
    ExpansionCycleDetectionPass().run(ctx)
    InheritanceResolutionPass().run(ctx)
    return ctx


def test_scena_to_stage_inheritance_defaults_conflicts_and_trace() -> None:
    scena = ValidatedScena(
        name="demo",
        stages=(
            _stage(
                "s1",
                index=0,
                config={"mode": "fast", "id": "s1-fixed"},
                metadata={"owner": "team-a"},
            ),
        ),
        metadata=ValidatedMetadata(
            values={
                "stage_defaults_config": {"timeout": 30, "id": "root-fixed"},
                "stage_defaults_metadata": {"owner": "platform", "tier": "gold"},
            }
        ),
    )

    ctx = _run(scena)
    stage = ctx.get_stage("s1")
    assert stage is not None
    assert stage.config["timeout"] == 30
    assert stage.metadata.values["tier"] == "gold"
    assert "scena.defaults" in stage.origin.inherited_from

    conflicts = [e for e in ctx.errors if isinstance(e, ExpansionConflictError)]
    assert any(e.code == "SCENA_INHERITANCE_SCENA_STAGE_CONFLICT" and e.field == "id" for e in conflicts)
    assert any(e.code == "SCENA_INHERITANCE_SCENA_STAGE_CONFLICT" and e.field == "owner" for e in conflicts)

    traces = [e for e in ctx.trace.events if isinstance(e, InheritanceTrace)]
    assert any(e.from_path == "scena.defaults" and e.to_path == "stages.s1" for e in traces)


def test_stage_to_stage_inheritance_merge_unknown_reference_and_trace() -> None:
    scena = ValidatedScena(
        name="demo",
        stages=(
            _stage("parent", index=0, config={"mode": "parent", "timeout": 10, "id": "p"}, metadata={"owner": "p", "priority": 1}),
            _stage("child", index=1, config={"extends": "parent", "mode": "child", "id": "c"}, metadata={"owner": "c"}),
            _stage("orphan", index=2, config={"extends": "ghost", "mode": "solo", "id": "o"}, metadata={"owner": "o"}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)

    child = ctx.get_stage("child")
    assert child is not None
    assert child.config["timeout"] == 10
    assert child.config["mode"] == "child"
    assert "stages.parent" in child.origin.inherited_from

    refs = [e for e in ctx.errors if isinstance(e, ExpansionReferenceError)]
    assert any(e.code == "SCENA_INHERITANCE_STAGE_UNKNOWN" for e in refs)

    conflicts = [e for e in ctx.errors if isinstance(e, ExpansionConflictError)]
    assert any(e.code == "SCENA_INHERITANCE_CONFIG_CONFLICT" and e.field == "id" for e in conflicts)
    assert any(e.code == "SCENA_INHERITANCE_CONFIG_CONFLICT" and e.field == "owner" for e in conflicts)

    traces = [e for e in ctx.trace.events if isinstance(e, InheritanceTrace)]
    assert any(e.from_path == "stages.parent" and e.to_path == "stages.child" for e in traces)


def test_inheritance_cycle_detected_and_nodes_not_fully_resolved() -> None:
    scena = ValidatedScena(
        name="demo",
        stages=(
            _stage("A", index=0, config={"extends": "B", "mode": "a", "id": "A"}, metadata={"owner": "a"}),
            _stage("B", index=1, config={"extends": "A", "mode": "b", "id": "B"}, metadata={"owner": "b"}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)

    cycle_errors = [e for e in ctx.errors if isinstance(e, ExpansionCycleError)]
    assert any(e.code == "SCENA_INHERITANCE_CYCLE" for e in cycle_errors)

    a_stage = ctx.get_stage("A")
    b_stage = ctx.get_stage("B")
    assert a_stage is not None and b_stage is not None
    assert a_stage.config["mode"] == "a"
    assert b_stage.config["mode"] == "b"

    assert "inheritance_graph" in ctx.cycle_state
    assert "inheritance_cycles" in ctx.cycle_state


def test_transition_inheritance_merge_and_conflict() -> None:
    scena = ValidatedScena(
        name="demo",
        stages=(
            _stage("s1", index=0, config={"mode": "m", "id": "1"}, metadata={"owner": "a"}),
            _stage("s2", index=1, config={"mode": "m", "id": "2"}, metadata={"owner": "b"}),
            _stage("s3", index=2, config={"mode": "m", "id": "3"}, metadata={"owner": "c"}),
        ),
        transitions=(
            ValidatedTransition(
                from_="s1",
                to="s2",
                index=0,
                condition="ok",
                metadata=ValidatedMetadata(values={"priority": 1}),
            ),
            ValidatedTransition(
                from_="s2",
                to="s3",
                index=1,
                condition="no",
                metadata=ValidatedMetadata(values={"extends_transition": "s1->s2"}),
            ),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)

    child = ctx.get_transition("s2", "s3")
    assert child is not None
    assert child.metadata.values["priority"] == 1

    conflicts = [e for e in ctx.errors if isinstance(e, ExpansionConflictError)]
    assert any(e.code == "SCENA_INHERITANCE_TRANSITION_CONFLICT" for e in conflicts)


def test_schema_adherence_emits_schema_and_metadata_errors() -> None:
    scena = ValidatedScena(
        name="demo",
        stages=(
            _stage("parent", index=0, config={"mode": "parent", "timeout": 10, "id": "p", "extra": 99}, metadata={"owner": "p", "priority": "high"}),
            _stage("child", index=1, config={"extends": "parent", "mode": "child", "id": "c"}, metadata={"owner": "c"}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    ctx = _run(scena)

    schema_errors = [e for e in ctx.errors if isinstance(e, ExpansionSchemaError)]
    metadata_errors = [e for e in ctx.errors if isinstance(e, ExpansionMetadataError)]
    assert any(e.code == "SCENA_INHERITANCE_SCHEMA_MISMATCH" for e in schema_errors)
    assert any(e.code == "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH" for e in metadata_errors)


def test_determinism_across_ordering_and_runs() -> None:
    def build(order: tuple[str, ...]) -> ValidatedScena:
        by_name = {
            "base": _stage("base", index=0, config={"mode": "base", "timeout": 5, "id": "b"}, metadata={"owner": "root", "priority": 1}),
            "mid": _stage("mid", index=1, config={"extends": "base", "mode": "mid", "id": "m"}, metadata={"owner": "root"}),
            "leaf": _stage("leaf", index=2, config={"extends": ["mid"], "mode": "leaf", "id": "l"}, metadata={"owner": "root"}),
        }
        stages = tuple(by_name[name] for name in order)
        return ValidatedScena(
            name="demo",
            stages=stages,
            metadata=ValidatedMetadata(values={"stage_defaults_config": {"timeout": 20}}),
        )

    ctx1 = _run(build(("base", "mid", "leaf")))
    ctx2 = _run(build(("leaf", "base", "mid")))
    ctx3 = _run(build(("base", "mid", "leaf")))

    def stage_dump(ctx: ExpansionContext) -> list[tuple[str, dict]]:
        return sorted((k, v.to_dict()) for k, v in ctx.stage_index.items())

    def trace_dump(ctx: ExpansionContext) -> list[dict]:
        return [e.to_dict() for e in ctx.trace.events if isinstance(e, InheritanceTrace)]

    assert stage_dump(ctx1) == stage_dump(ctx2)
    assert stage_dump(ctx1) == stage_dump(ctx3)
    assert trace_dump(ctx1) == trace_dump(ctx2)
    assert trace_dump(ctx1) == trace_dump(ctx3)
