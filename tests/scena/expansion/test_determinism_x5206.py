from __future__ import annotations

from chorais.execution.runtime_registry import RuntimeRegistry
from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import ExpansionError
from chorais.scena.expansion.passes.cycle_detection import ExpansionCycleDetectionPass
from chorais.scena.expansion.passes.determinism import ExpansionDeterminismPass
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.inheritance_resolution import InheritanceResolutionPass
from chorais.scena.expansion.passes.metadata_resolution import MetadataResolutionPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.trace import TraceEvent
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


class _Registry(RuntimeRegistry[dict, dict]):
    def __init__(self, payload: dict[str, dict]) -> None:
        self.payload = payload

    def get(self, name: str) -> dict:
        if name not in self.payload:
            raise KeyError(name)
        return self.payload[name]

    def list(self) -> list[str]:
        return sorted(self.payload.keys())

    def capabilities(self, name: str) -> dict:
        return {}


def _schema() -> dict:
    return {
        "properties": {
            "mode": {"type": "string"},
            "id": {"type": "string"},
            "uses": {"type": ["string", "list"]},
        },
        "additionalProperties": True,
        "metadata_schema": {
            "properties": {
                "owner": {"type": "string"},
                "nested": {"type": "dict"},
                "priority": {"type": "number"},
            },
            "additionalProperties": True,
        },
    }


def _stage(name: str, index: int, uses: object | None = None) -> ValidatedStage:
    cfg = {"mode": f"mode-{name}", "id": name}
    if uses is not None:
        cfg["uses"] = uses
    return ValidatedStage(
        name=name,
        type="provider",
        index=index,
        config=cfg,
        metadata=ValidatedMetadata(values={"owner": name, "nested": {"z": 1, "a": 2}}),
        schema=_schema(),
    )


def _run(scena: ValidatedScena, registry: RuntimeRegistry[dict, dict] | None = None) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=registry)
    OverlayApplicationPass().run(ctx)
    ExpansionApplicationPass().run(ctx)
    ExpansionCycleDetectionPass().run(ctx)
    InheritanceResolutionPass().run(ctx)
    MetadataResolutionPass().run(ctx)
    # Add intentionally unsorted diagnostics and traces before determinism.
    ctx.add_error(ExpansionError(code="Z", message="later", severity="warning", semantic_path="z"))
    ctx.add_error(ExpansionError(code="A", message="early", severity="error", semantic_path="a"))
    ctx.add_trace(TraceEvent(kind="zzz", target_path="p.z", details={"b": 1, "a": 2}))
    ctx.add_trace(TraceEvent(kind="aaa", target_path="p.a", details={"d": 4, "c": 3}))
    ExpansionDeterminismPass().run(ctx)
    return ctx


def _scena(order: tuple[str, ...]) -> ValidatedScena:
    stage_map = {
        "gamma": _stage("gamma", 0, uses=["exp2", "exp1"]),
        "alpha": _stage("alpha", 1, uses=["exp1"]),
        "beta": _stage("beta", 2),
    }
    return ValidatedScena(
        name="det-demo",
        stages=tuple(stage_map[name] for name in order),
        transitions=(
            ValidatedTransition(from_="gamma", to="alpha", index=0, metadata=ValidatedMetadata(values={"nested": {"k2": 2, "k1": 1}})),
            ValidatedTransition(from_="alpha", to="beta", index=1, metadata=ValidatedMetadata(values={"nested": {"x2": 2, "x1": 1}})),
        ),
        expansions=(
            # expansion definitions intentionally unordered by name
            ValidatedExpansion(
                name="exp2",
                body={
                    "stages": [{"name": "h", "type": "provider", "config": {"v": 2}}],
                    "transitions": [{"from": "self", "to": "h"}],
                },
                metadata=ValidatedMetadata(values={}),
            ),
            ValidatedExpansion(
                name="exp1",
                body={
                    "stages": [{"name": "g", "type": "provider", "config": {"v": 1}}],
                    "transitions": [{"from": "self", "to": "g"}],
                },
                metadata=ValidatedMetadata(values={}),
            ),
        ),
        metadata=ValidatedMetadata(values={"metadata_defaults": {"root": {"z": 1, "a": 2}}}),
    )


def test_stage_ordering_and_indices_deterministic() -> None:
    ctx = _run(_scena(("gamma", "alpha", "beta")))
    names = list(ctx.stage_index.keys())
    assert names == sorted(names)
    assert [ctx.stage_index[name].index for name in names] == list(range(len(names)))


def test_transition_ordering_and_indices_deterministic() -> None:
    ctx = _run(_scena(("gamma", "alpha", "beta")))
    keys = list(ctx.transition_index.keys())
    assert keys == sorted(keys)
    assert [ctx.transition_index[key].index for key in keys] == list(range(len(keys)))


def test_metadata_recursive_ordering_stable() -> None:
    ctx = _run(_scena(("gamma", "alpha", "beta")))
    for stage in ctx.stage_index.values():
        values = dict(stage.metadata.values)
        assert list(values.keys()) == sorted(values.keys())
        if "nested" in values:
            nested = values["nested"]
            if isinstance(nested, dict):
                assert list(nested.keys()) == sorted(nested.keys())

    for transition in ctx.transition_index.values():
        values = dict(transition.metadata.values)
        if "nested" in values and isinstance(values["nested"], dict):
            assert list(values["nested"].keys()) == sorted(values["nested"].keys())


def test_trace_ordering_deterministic() -> None:
    ctx = _run(_scena(("gamma", "alpha", "beta")))
    sort_keys = [(e.kind, e.target_path, repr(dict(e.details))) for e in ctx.trace.events]
    assert sort_keys == sorted(sort_keys)


def test_error_ordering_deterministic() -> None:
    ctx = _run(_scena(("gamma", "alpha", "beta")))
    severities = [e.severity for e in ctx.errors]
    assert severities[0] == "error"
    assert severities[-1] == "warning"


def test_full_scena_determinism_across_orderings_and_runs() -> None:
    registry = _Registry(
        {
            "provider.metadata": {
                "metadata_schema": {
                    "properties": {
                        "owner": {"type": "string"},
                        "nested": {"type": "dict"},
                    },
                    "additionalProperties": True,
                }
            },
            "transition.metadata": {
                "metadata_schema": {
                    "properties": {
                        "nested": {"type": "dict"},
                    },
                    "additionalProperties": True,
                }
            },
            "scena.metadata": {
                "metadata_schema": {
                    "properties": {"root": {"type": "dict"}},
                    "additionalProperties": True,
                }
            },
        }
    )

    ctx1 = _run(_scena(("gamma", "alpha", "beta")), registry=registry)
    ctx2 = _run(_scena(("beta", "gamma", "alpha")), registry=registry)
    ctx3 = _run(_scena(("gamma", "alpha", "beta")), registry=registry)

    def stage_dump(ctx: ExpansionContext) -> list[tuple[str, dict]]:
        return sorted((k, v.to_dict()) for k, v in ctx.stage_index.items())

    def transition_dump(ctx: ExpansionContext) -> list[tuple[tuple[str, str], dict]]:
        return sorted((k, v.to_dict()) for k, v in ctx.transition_index.items())

    def trace_dump(ctx: ExpansionContext) -> list[dict]:
        return [e.to_dict() for e in ctx.trace.events]

    def error_dump(ctx: ExpansionContext) -> list[dict]:
        return [e.to_dict() for e in ctx.errors]

    assert stage_dump(ctx1) == stage_dump(ctx2)
    assert stage_dump(ctx1) == stage_dump(ctx3)
    assert transition_dump(ctx1) == transition_dump(ctx2)
    assert transition_dump(ctx1) == transition_dump(ctx3)
    assert trace_dump(ctx1) == trace_dump(ctx2)
    assert trace_dump(ctx1) == trace_dump(ctx3)
    assert error_dump(ctx1) == error_dump(ctx2)
    assert error_dump(ctx1) == error_dump(ctx3)
