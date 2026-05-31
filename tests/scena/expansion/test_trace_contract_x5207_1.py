from __future__ import annotations

from typing import Any

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.passes.cycle_detection import ExpansionCycleDetectionPass
from chorais.scena.expansion.passes.determinism import ExpansionDeterminismPass
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.inheritance_resolution import InheritanceResolutionPass
from chorais.scena.expansion.passes.metadata_resolution import MetadataResolutionPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.passes.trace_finalisation import TraceFinalisationPass
from chorais.scena.validated import ValidatedExpansion, ValidatedMetadata, ValidatedScena, ValidatedStage

_ALLOWED_GROUPS = {"overlay", "expansion", "inheritance", "metadata", "cycle"}
_ALLOWED_KINDS = {
    "overlay_application",
    "expansion_application",
    "inheritance_application",
    "metadata_resolution",
    "expansion_cycle_detected",
}


def _stage(name: str, index: int, uses: object | None = None) -> ValidatedStage:
    cfg: dict[str, Any] = {"mode": name, "id": name}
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
        name="trace-contract-demo",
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
    TraceFinalisationPass().run(ctx)
    return ctx


def _target_path_is_valid(ctx: ExpansionContext, path: str) -> bool:
    if path == "scena.metadata":
        return True
    if path.startswith("stages."):
        name = path.split(".", 2)[1]
        return name in ctx.stage_index
    if path.startswith("transitions."):
        tail = path[len("transitions.") :]
        if "->" not in tail:
            return False
        left, right = tail.split("->", 1)
        return (left, right) in ctx.transition_index
    return False


def test_schema_compliance_required_and_optional_fields_present() -> None:
    ctx = _run(_scena(("a", "b")))
    for event in ctx.trace.events:
        payload = event.to_dict()
        assert payload["kind"] in _ALLOWED_KINDS
        assert isinstance(payload["target_path"], str) and payload["target_path"]
        assert isinstance(payload["details"], dict)
        assert payload["group"] in _ALLOWED_GROUPS
        assert "ast_path" in payload
        assert "origin" in payload
        assert "semantic_context" in payload


def test_ordering_compliance_group_target_kind_details_origin() -> None:
    ctx = _run(_scena(("a", "b")))
    group_rank = {"overlay": 0, "expansion": 1, "inheritance": 2, "metadata": 3, "cycle": 4}

    keys = []
    for event in ctx.trace.events:
        keys.append(
            (
                group_rank[event.group],
                event.target_path,
                event.kind,
                repr(dict(event.details)),
                str(event.origin or ""),
            )
        )
    assert keys == sorted(keys)


def test_grouping_compliance_exactly_one_allowed_group() -> None:
    ctx = _run(_scena(("a", "b")))
    for event in ctx.trace.events:
        assert event.group in _ALLOWED_GROUPS


def test_invariant_compliance_dedup_paths_sorted_details_and_no_macro_residue() -> None:
    ctx = _run(_scena(("a", "b")))

    seen: set[tuple[str, str, str]] = set()
    for event in ctx.trace.events:
        signature = (event.kind, event.target_path, repr(dict(event.details)))
        assert signature not in seen
        seen.add(signature)

        assert _target_path_is_valid(ctx, event.target_path)
        assert list(dict(event.details).keys()) == sorted(dict(event.details).keys())

        # Minimum macro-residue guard for trace paths.
        assert ".uses." not in event.target_path
        assert ".expansion" not in event.target_path


def test_determinism_across_runs_and_ast_orderings() -> None:
    ctx1 = _run(_scena(("a", "b")))
    ctx2 = _run(_scena(("b", "a")))
    ctx3 = _run(_scena(("a", "b")))

    dump1 = [e.to_dict() for e in ctx1.trace.events]
    dump2 = [e.to_dict() for e in ctx2.trace.events]
    dump3 = [e.to_dict() for e in ctx3.trace.events]

    assert dump1 == dump2
    assert dump1 == dump3
