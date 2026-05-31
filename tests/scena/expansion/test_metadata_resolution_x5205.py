from __future__ import annotations

from typing import Any

from chorais.execution.runtime_registry import RuntimeRegistry
from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionMetadataError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.model import ExpandedMetadata
from chorais.scena.expansion.passes.cycle_detection import ExpansionCycleDetectionPass
from chorais.scena.expansion.passes.expansion_application import ExpansionApplicationPass
from chorais.scena.expansion.passes.inheritance_resolution import InheritanceResolutionPass
from chorais.scena.expansion.passes.metadata_resolution import MetadataResolutionPass
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.trace import TraceEvent
from chorais.scena.validated import (
    ValidatedMetadata,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


class _FakeRegistry(RuntimeRegistry[Any, Any]):
    def __init__(self, payload: dict[str, Any]) -> None:
        self._payload = payload

    def get(self, name: str) -> Any:
        if name not in self._payload:
            raise KeyError(name)
        return self._payload[name]

    def list(self) -> list[str]:
        return sorted(self._payload.keys())

    def capabilities(self, name: str) -> Any:
        return {}


def _stage(
    name: str,
    *,
    index: int,
    metadata: dict[str, Any],
    schema: dict[str, Any] | None = None,
    config: dict[str, Any] | None = None,
) -> ValidatedStage:
    return ValidatedStage(
        name=name,
        type="provider",
        index=index,
        config=config or {"mode": "base", "id": f"{name}-id"},
        metadata=ValidatedMetadata(values=metadata),
        schema=schema,
    )


def _scena(*, stages: tuple[ValidatedStage, ...], transitions: tuple[ValidatedTransition, ...] = (), metadata: dict[str, Any] | None = None) -> ValidatedScena:
    return ValidatedScena(
        name="meta-demo",
        stages=stages,
        transitions=transitions,
        metadata=ValidatedMetadata(values=metadata or {}),
    )


def _run(scena: ValidatedScena, registry: RuntimeRegistry[Any, Any] | None = None) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=registry)
    OverlayApplicationPass().run(ctx)
    ExpansionApplicationPass().run(ctx)
    ExpansionCycleDetectionPass().run(ctx)
    InheritanceResolutionPass().run(ctx)
    MetadataResolutionPass().run(ctx)
    return ctx


def test_schema_resolution_and_missing_schema_error() -> None:
    stage_no_schema = _stage("a", index=0, metadata={"owner": "x"}, schema=None)
    scena = _scena(stages=(stage_no_schema,), metadata={})
    ctx = _run(scena, registry=None)

    schema_errors = [e for e in ctx.errors if isinstance(e, ExpansionSchemaError)]
    assert any(e.code == "SCENA_METADATA_SCHEMA_NOT_FOUND" and e.semantic_path == "scena.metadata" for e in schema_errors)
    assert any(e.code == "SCENA_METADATA_SCHEMA_NOT_FOUND" and e.semantic_path == "stages.a.metadata" for e in schema_errors)

    registry = _FakeRegistry(
        {
            "scena.metadata": {
                "properties": {"owner": {"type": "string"}},
                "required": ["owner"],
            },
            "provider.metadata": {
                "properties": {"owner": {"type": "string"}},
                "required": ["owner"],
            },
            "transition.metadata": {
                "properties": {"tag": {"type": "string"}},
            },
        }
    )
    stage_with_registry = _stage("b", index=0, metadata={"owner": "x"}, schema=None)
    scena2 = _scena(stages=(stage_with_registry,), metadata={"owner": "root"})
    ctx2 = _run(scena2, registry=registry)
    assert not any(
        isinstance(e, ExpansionSchemaError) and e.code == "SCENA_METADATA_SCHEMA_NOT_FOUND" for e in ctx2.errors
    )


def test_layered_merging_conflict_and_unknown_field() -> None:
    schema = {
        "properties": {"owner": {"type": "string", "overridable": False}, "priority": {"type": "number"}},
        "additionalProperties": False,
        "non_overridable_fields": ["owner"],
    }
    stage = _stage(
        "a",
        index=0,
        metadata={"owner": "team-a", "priority": 2, "ghost": 1},
        schema={"metadata_schema": schema, "properties": {}, "additionalProperties": True},
    )
    scena = _scena(
        stages=(stage,),
        metadata={"stage_defaults_metadata": {"owner": "platform", "priority": 1}},
    )

    ctx = _run(scena)
    resolved = ctx.get_stage("a")
    assert resolved is not None
    assert resolved.metadata.values["owner"] == "platform"
    assert resolved.metadata.values["priority"] == 2

    conflicts = [e for e in ctx.errors if isinstance(e, ExpansionConflictError)]
    assert any(e.code in {"SCENA_METADATA_INHERITANCE_CONFLICT", "SCENA_METADATA_OVERRIDE_CONFLICT"} and e.field == "owner" for e in conflicts)

    metadata_errors = [e for e in ctx.errors if isinstance(e, ExpansionMetadataError)]
    assert any(e.code == "SCENA_METADATA_UNKNOWN_FIELD" for e in metadata_errors)


def test_defaults_required_and_type_mismatch() -> None:
    schema = {
        "properties": {
            "owner": {"type": "string"},
            "priority": {"type": "number", "default": 5},
            "tier": {"type": "string"},
        },
        "required": ["owner", "tier"],
        "defaults": {"tier": "gold"},
        "additionalProperties": False,
    }
    stage = _stage(
        "a",
        index=0,
        metadata={"owner": 5},
        schema={"metadata_schema": schema, "properties": {}, "additionalProperties": True},
    )
    scena = _scena(stages=(stage,), metadata={})

    ctx = _run(scena)
    resolved = ctx.get_stage("a")
    assert resolved is not None
    assert resolved.metadata.values["priority"] == 5
    assert resolved.metadata.values["tier"] == "gold"

    metadata_errors = [e for e in ctx.errors if isinstance(e, ExpansionMetadataError)]
    assert any(e.code == "SCENA_METADATA_TYPE_MISMATCH" for e in metadata_errors)

    stage_missing = _stage(
        "b",
        index=0,
        metadata={},
        schema={
            "metadata_schema": {
                "properties": {"owner": {"type": "string"}},
                "required": ["owner"],
                "additionalProperties": False,
            },
            "properties": {},
            "additionalProperties": True,
        },
    )
    ctx_missing = _run(_scena(stages=(stage_missing,), metadata={}))
    assert any(
        isinstance(e, ExpansionMetadataError) and e.code == "SCENA_METADATA_REQUIRED_FIELD_MISSING"
        for e in ctx_missing.errors
    )


def test_immutability_origin_and_trace_events() -> None:
    schema = {
        "metadata_schema": {
            "properties": {"owner": {"type": "string"}},
            "additionalProperties": True,
        },
        "properties": {},
        "additionalProperties": True,
    }
    stage = _stage("a", index=0, metadata={"owner": "x"}, schema=schema)
    scena = _scena(stages=(stage,), metadata={"metadata_defaults": {"region": "eu"}})

    ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(ctx)
    before = ctx.get_stage("a")
    assert before is not None
    before_meta = before.metadata

    ExpansionApplicationPass().run(ctx)
    ExpansionCycleDetectionPass().run(ctx)
    InheritanceResolutionPass().run(ctx)
    MetadataResolutionPass().run(ctx)

    after = ctx.get_stage("a")
    assert after is not None
    assert isinstance(after.metadata, ExpandedMetadata)
    assert after.metadata is not before_meta
    assert after.origin == before.origin

    traces = [e for e in ctx.trace.events if isinstance(e, TraceEvent) and e.kind == "metadata_resolution"]
    assert traces
    assert any(e.target_path == "stages.a" for e in traces)
    assert any("owner" in e.details["final_keys"] for e in traces)


def test_cycle_interaction_tainted_policy() -> None:
    schema = {
        "metadata_schema": {
            "properties": {"owner": {"type": "string"}},
            "additionalProperties": True,
        },
        "properties": {"extends": {"type": "string"}},
        "additionalProperties": True,
    }
    scena = _scena(
        stages=(
            _stage("A", index=0, metadata={"owner": "a"}, schema=schema, config={"extends": "B"}),
            _stage("B", index=1, metadata={"owner": "b"}, schema=schema, config={"extends": "A"}),
        ),
        metadata={},
    )

    ctx = _run(scena)
    assert any(
        isinstance(e, ExpansionMetadataError) and e.code == "SCENA_METADATA_CYCLE_TAINTED"
        for e in ctx.errors
    )


def test_determinism_across_order_and_runs() -> None:
    stage_schema = {
        "metadata_schema": {
            "properties": {"owner": {"type": "string"}, "priority": {"type": "number"}},
            "additionalProperties": False,
        },
        "properties": {},
        "additionalProperties": True,
    }

    def build(order: tuple[str, ...]) -> ValidatedScena:
        all_stages = {
            "a": _stage("a", index=0, metadata={"owner": "x", "priority": 1}, schema=stage_schema),
            "b": _stage("b", index=1, metadata={"owner": "y", "priority": 2}, schema=stage_schema),
        }
        return _scena(
            stages=tuple(all_stages[n] for n in order),
            metadata={"stage_defaults_metadata": {"priority": 0}, "metadata_defaults": {"owner": "root"}},
        )

    ctx1 = _run(build(("a", "b")))
    ctx2 = _run(build(("b", "a")))
    ctx3 = _run(build(("a", "b")))

    def stage_dump(ctx: ExpansionContext) -> list[tuple[str, dict]]:
        return sorted((k, v.metadata.to_dict()) for k, v in ctx.stage_index.items())

    def trace_dump(ctx: ExpansionContext) -> list[dict]:
        return [e.to_dict() for e in ctx.trace.events if e.kind == "metadata_resolution"]

    assert stage_dump(ctx1) == stage_dump(ctx2)
    assert stage_dump(ctx1) == stage_dump(ctx3)
    assert trace_dump(ctx1) == trace_dump(ctx2)
    assert trace_dump(ctx1) == trace_dump(ctx3)
