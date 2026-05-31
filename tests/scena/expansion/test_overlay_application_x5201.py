from __future__ import annotations

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionMetadataError,
    ExpansionReferenceError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.model import ExpandedStage
from chorais.scena.expansion.passes.overlay_application import OverlayApplicationPass
from chorais.scena.expansion.trace import OverlayApplicationTrace
from chorais.scena.validated import (
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedScena,
    ValidatedStage,
)


def _validated_with_overlays(
    *,
    overlays: tuple[ValidatedOverlay, ...],
    stage_type: str = "provider",
    additional_properties: bool = False,
) -> ValidatedScena:
    stage_schema = {
        "category": "provider",
        "properties": {
            "timeout": {"type": "number"},
            "mode": {"type": "string"},
            "id": {"type": "string"},
        },
        "additionalProperties": additional_properties,
        "immutable_fields": ["id"],
        "metadata_schema": {
            "properties": {
                "owner": {"type": "string", "overridable": False},
                "priority": {"type": "number"},
            },
            "additionalProperties": False,
        },
    }
    return ValidatedScena(
        name="overlay-demo",
        stages=(
            ValidatedStage(
                name="s1",
                type=stage_type,
                index=0,
                config={"timeout": 10, "mode": "base", "id": "fixed"},
                metadata=ValidatedMetadata(values={"owner": "base-owner", "priority": 1}),
                schema=stage_schema,
            ),
        ),
        overlays=overlays,
        metadata=ValidatedMetadata(values={"x": 1}),
    )


def _run(scena: ValidatedScena) -> ExpansionContext:
    ctx = ExpansionContext(validated=scena, registry=None)
    OverlayApplicationPass().run(ctx)
    return ctx


def test_target_resolution_unknown_target_emits_reference_error() -> None:
    scena = _validated_with_overlays(
        overlays=(ValidatedOverlay(target="missing", patch={"timeout": 5}),)
    )

    ctx = _run(scena)

    errors = [e for e in ctx.errors if isinstance(e, ExpansionReferenceError)]
    assert len(errors) == 1
    assert errors[0].code == "SCENA_OVERLAY_UNKNOWN_TARGET"


def test_target_resolution_invalid_target_type_emits_schema_error() -> None:
    scena = _validated_with_overlays(
        overlays=(ValidatedOverlay(target="s1", patch={"timeout": 5}),),
        stage_type="invalid_kind",
    )

    ctx = _run(scena)

    errors = [e for e in ctx.errors if isinstance(e, ExpansionSchemaError)]
    assert any(e.code == "SCENA_OVERLAY_INVALID_TARGET_TYPE" for e in errors)


def test_config_patching_merges_and_validates_fields() -> None:
    scena = _validated_with_overlays(
        overlays=(
            ValidatedOverlay(target="s1", patch={"timeout": 20}),
            ValidatedOverlay(target="s1", patch={"timeout": "slow"}),
            ValidatedOverlay(target="s1", patch={"unknown": 1}),
            ValidatedOverlay(target="s1", patch={"id": "mutated"}),
        )
    )

    ctx = _run(scena)

    s1 = ctx.get_stage("s1")
    assert s1 is not None
    assert s1.config["timeout"] == 20
    assert s1.config["id"] == "fixed"

    schema_errors = [e for e in ctx.errors if isinstance(e, ExpansionSchemaError)]
    codes = {e.code for e in schema_errors}
    assert "SCENA_OVERLAY_CONFIG_TYPE_MISMATCH" in codes
    assert "SCENA_OVERLAY_CONFIG_UNKNOWN_FIELD" in codes
    assert "SCENA_OVERLAY_CONFIG_IMMUTABLE_FIELD" in codes


def test_config_unknown_field_can_be_warning_when_additional_properties_allowed() -> None:
    scena = _validated_with_overlays(
        overlays=(ValidatedOverlay(target="s1", patch={"extra": 99}),),
        additional_properties=True,
    )

    ctx = _run(scena)

    errors = [e for e in ctx.errors if isinstance(e, ExpansionSchemaError)]
    assert any(e.code == "SCENA_OVERLAY_CONFIG_UNKNOWN_FIELD" and e.severity == "warning" for e in errors)
    s1 = ctx.get_stage("s1")
    assert s1 is not None
    assert s1.config["extra"] == 99


def test_metadata_patching_merge_unknown_and_conflict() -> None:
    scena = _validated_with_overlays(
        overlays=(
            ValidatedOverlay(target="s1", patch={"metadata": {"priority": 2}}),
            ValidatedOverlay(target="s1", metadata=ValidatedMetadata(values={"priority": "high"})),
            ValidatedOverlay(target="s1", patch={"metadata": {"ghost": 1}}),
            ValidatedOverlay(target="s1", patch={"metadata": {"owner": "override"}}),
        )
    )

    ctx = _run(scena)

    s1 = ctx.get_stage("s1")
    assert s1 is not None
    assert s1.metadata.values["priority"] == 2
    assert s1.metadata.values["owner"] == "base-owner"

    metadata_errors = [e for e in ctx.errors if isinstance(e, ExpansionMetadataError)]
    assert any(e.code == "SCENA_OVERLAY_METADATA_TYPE_MISMATCH" for e in metadata_errors)
    assert any(e.code == "SCENA_OVERLAY_METADATA_UNKNOWN_FIELD" for e in metadata_errors)

    conflict_errors = [e for e in ctx.errors if isinstance(e, ExpansionConflictError)]
    assert any(e.code == "SCENA_OVERLAY_CONFLICT" and e.field == "owner" for e in conflict_errors)


def test_multiple_overlays_are_deterministic_with_conflict_detection() -> None:
    scena = _validated_with_overlays(
        overlays=(
            ValidatedOverlay(target="s1", patch={"name": "zz", "timeout": 20}),
            ValidatedOverlay(target="s1", patch={"name": "aa", "timeout": 30}),
            ValidatedOverlay(target="s1", patch={"name": "mm", "mode": "fast"}),
        )
    )

    ctx = _run(scena)

    s1 = ctx.get_stage("s1")
    assert s1 is not None
    assert s1.config["timeout"] == 30
    assert s1.config["mode"] == "fast"

    overlay_sequence = list(s1.origin.overlays)
    assert overlay_sequence == [
        "aa",
        "mm",
        "zz",
    ]

    conflict_errors = [e for e in ctx.errors if isinstance(e, ExpansionConflictError)]
    assert any(e.code == "SCENA_OVERLAY_CONFLICT" and e.field == "timeout" for e in conflict_errors)


def test_origin_trace_and_context_integration_preserve_immutability() -> None:
    scena = _validated_with_overlays(
        overlays=(ValidatedOverlay(target="s1", patch={"name": "ov1", "timeout": 44}),)
    )
    ctx = ExpansionContext(validated=scena, registry=None)
    baseline = ctx.get_stage("s1")
    assert baseline is not None
    baseline_config = dict(baseline.config)

    OverlayApplicationPass().run(ctx)

    final_stage = ctx.get_stage("s1")
    assert final_stage is not None
    assert isinstance(final_stage, ExpandedStage)
    assert final_stage is not baseline
    assert baseline.config == baseline_config

    assert list(final_stage.origin.overlays) == ["ov1"]

    trace_events = [e for e in ctx.trace.events if isinstance(e, OverlayApplicationTrace)]
    assert len(trace_events) == 1
    assert trace_events[0].kind == "overlay_application"
    assert trace_events[0].overlay_name == "ov1"
    assert trace_events[0].target_stage == "s1"
