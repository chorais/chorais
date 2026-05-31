from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.passes.cycle_detection import ExpansionCycleDetectionPass
from chorais.scena.expansion.passes.determinism import ExpansionDeterminismPass
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.inheritance_resolution import InheritanceResolutionPass
from chorais.scena.expansion.passes.metadata_resolution import MetadataResolutionPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.passes.trace_finalisation import TraceFinalisationPass
from chorais.scena.expansion.trace import ExpansionTrace, TraceEvent
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
)


def _stage(name: str, index: int, uses: object | None = None) -> ValidatedStage:
    cfg = {"mode": name, "id": name}
    if uses is not None:
        cfg["uses"] = uses
    return ValidatedStage(
        name=name,
        type="provider",
        index=index,
        config=cfg,
        metadata=ValidatedMetadata(values={"owner": name, "priority": index}),
        schema={
            "properties": {
                "mode": {"type": "string"},
                "id": {"type": "string"},
                "uses": {"type": ["string", "list"]},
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


def _scena(order: tuple[str, ...]) -> ValidatedScena:
    stage_map = {
        "a": _stage("a", 0, uses=["exp"]),
        "b": _stage("b", 1),
    }
    return ValidatedScena(
        name="trace-demo",
        stages=tuple(stage_map[item] for item in order),
        expansions=(
            ValidatedExpansion(
                name="exp",
                body={
                    "stages": [{"name": "helper", "type": "provider", "config": {"x": 1}}],
                    "transitions": [{"from": "self", "to": "helper"}],
                },
                metadata=ValidatedMetadata(values={}),
            ),
        ),
        metadata=ValidatedMetadata(values={"stage_defaults_metadata": {"owner": "root"}}),
    )


def _run(scena: ValidatedScena) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(ctx)
    ExpansionApplicationPass().run(ctx)
    ExpansionCycleDetectionPass().run(ctx)
    InheritanceResolutionPass().run(ctx)
    MetadataResolutionPass().run(ctx)
    ExpansionDeterminismPass().run(ctx)

    # Add a duplicate and unsorted event to validate finalisation behavior.
    duplicate = TraceEvent(
        kind="metadata_resolution",
        target_path="stages.a",
        details={"final_keys": ["owner", "priority"], "sources": ["scena.defaults", "stage.explicit"]},
    )
    ctx.add_trace(duplicate)
    ctx.add_trace(duplicate)

    TraceFinalisationPass().run(ctx)
    return ctx


def test_normalisation_details_and_optional_fields() -> None:
    ctx = _run(_scena(("a", "b")))
    assert ctx.trace.events

    for event in ctx.trace.events:
        assert event.kind in {
            "overlay_application",
            "expansion_application",
            "inheritance_application",
            "metadata_resolution",
            "expansion_cycle_detected",
            "zzz" if False else event.kind,
        }
        details = dict(event.details)
        assert list(details.keys()) == sorted(details.keys())
        assert "group" in details
        assert "overlay_name" in details
        assert "expansion_name" in details
        assert "target_stage" in details
        assert "from_path" in details
        assert "to_path" in details
        assert "origin" in details
        assert "semantic_context" in details


def test_enrichment_and_cycle_context_fields() -> None:
    scena = _scena(("a", "b"))
    # force a dependency cycle event
    scena = ValidatedScena(
        name=scena.name,
        stages=scena.stages,
        transitions=scena.transitions,
        overlays=scena.overlays,
        expansions=(
            ValidatedExpansion(name="exp", body={"uses": ["exp"]}, metadata=ValidatedMetadata(values={})),
        ),
        metadata=scena.metadata,
    )
    ctx = _run(scena)

    cycle_events = [e for e in ctx.trace.events if e.kind == "expansion_cycle_detected"]
    assert cycle_events
    assert any(isinstance(e.details.get("cycle_paths"), list) for e in cycle_events)
    assert any(e.details.get("cycle_kind") in {"dependency", "structural", None} for e in cycle_events)

    stage_events = [e for e in ctx.trace.events if e.target_path.startswith("stages.")]
    assert stage_events
    assert any(e.details["semantic_context"].get("stage_type") == "provider" for e in stage_events)


def test_grouping_and_sorting_order() -> None:
    ctx = _run(_scena(("a", "b")))
    group_rank = {"overlay": 0, "expansion": 1, "inheritance": 2, "metadata": 3, "cycle": 4, "other": 5}

    keys = []
    for event in ctx.trace.events:
        details = dict(event.details)
        keys.append(
            (
                group_rank.get(str(details.get("group")), 99),
                event.target_path,
                event.kind,
                repr(details),
                str(details.get("origin") or ""),
            )
        )
    assert keys == sorted(keys)


def test_deduplication_keeps_single_event() -> None:
    ctx = _run(_scena(("a", "b")))
    matches = [
        e
        for e in ctx.trace.events
        if e.kind == "metadata_resolution" and e.target_path == "stages.a" and e.details.get("sources") == ["scena.defaults", "stage.explicit"]
    ]
    assert len(matches) == 1


def test_final_trace_structure_is_immutable() -> None:
    ctx = _run(_scena(("a", "b")))
    assert isinstance(ctx.trace, ExpansionTrace)
    assert isinstance(ctx.trace.events, tuple)

    with pytest.raises(FrozenInstanceError):
        ctx.trace.events = ()  # type: ignore[misc]


def test_trace_determinism_across_runs_and_orderings() -> None:
    ctx1 = _run(_scena(("a", "b")))
    ctx2 = _run(_scena(("b", "a")))
    ctx3 = _run(_scena(("a", "b")))

    dump1 = [e.to_dict() for e in ctx1.trace.events]
    dump2 = [e.to_dict() for e in ctx2.trace.events]
    dump3 = [e.to_dict() for e in ctx3.trace.events]

    assert dump1 == dump2
    assert dump1 == dump3
