from __future__ import annotations

from dataclasses import dataclass

from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.engine import ExpansionEngine
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionCycleError,
    ExpansionError,
    ExpansionReferenceError,
    ExpansionSchemaError,
)
from chorais.scena.expansion.passes.error_aggregation import ExpansionErrorAggregationPass
from chorais.scena.validated import ValidatedMetadata, ValidatedScena, ValidatedStage, ValidatedTransition


def _validated_scena(order: tuple[str, ...] = ("alpha", "beta")) -> ValidatedScena:
    stage_map = {
        "alpha": ValidatedStage(
            name="alpha",
            type="python",
            index=0,
            config={"entry": "alpha.py"},
            metadata=ValidatedMetadata(values={"owner": "a"}),
        ),
        "beta": ValidatedStage(
            name="beta",
            type="python",
            index=1,
            config={"entry": "beta.py"},
            metadata=ValidatedMetadata(values={"owner": "b"}),
        ),
    }
    return ValidatedScena(
        name="agg-demo",
        stages=tuple(stage_map[name] for name in order),
        transitions=(
            ValidatedTransition(from_="alpha", to="beta", index=0, metadata=ValidatedMetadata(values={})),
        ),
        metadata=ValidatedMetadata(values={"owner": "root"}),
    )


def _run(errors: list[ExpansionError], order: tuple[str, ...] = ("alpha", "beta")) -> ExpansionContext:
    ctx = ExpansionContext(validated=_validated_scena(order=order), registry=None)
    for err in errors:
        ctx.add_error(err)
    ExpansionErrorAggregationPass().run(ctx)
    return ctx


def _error_dump(ctx: ExpansionContext) -> list[dict]:
    return [err.to_dict() for err in ctx.errors]


def test_collection_and_normalisation() -> None:
    ctx = _run(
        [
            ExpansionSchemaError(
                code="SCENA_OVERLAY_SCHEMA_MISMATCH",
                message="overlay schema mismatch",
                ast_path="stages[0].config.entry",
                details={"z": 1, "a": 2},
            ),
            ExpansionReferenceError(
                code="SCENA_EXPANSION_UNKNOWN_REFERENCE",
                message="unknown expansion",
                severity="warning",
                ast_path="stages[1].config.uses",
                reference="missing",
            ),
            ExpansionError(
                code="SCENA_METADATA_DEPRECATED_FIELD",
                message="deprecated metadata key",
                severity="warning",
            ),
        ]
    )

    assert len(ctx.errors) == 3
    for err in ctx.errors:
        assert err.code
        assert err.message
        assert err.severity in {"error", "warning"}
        assert err.semantic_path is not None
        details = dict(err.details)
        assert details["category"] in {"overlay", "expansion", "metadata", "cycle", "inheritance", "determinism", "other"}
        assert details["group"] == details["category"]


def test_path_mapping_ast_to_semantic_and_root_fallback() -> None:
    ctx = _run(
        [
            ExpansionError(
                code="SCENA_OVERLAY_INVALID_TARGET",
                message="invalid target",
                ast_path="stages[0].config.entry",
            ),
            ExpansionError(
                code="SCENA_EXPANSION_UNKNOWN_REFERENCE",
                message="missing expansion",
            ),
        ]
    )

    by_code = {err.code: err for err in ctx.errors}
    assert by_code["SCENA_OVERLAY_INVALID_TARGET"].semantic_path == "stages.alpha.config.entry"
    assert by_code["SCENA_EXPANSION_UNKNOWN_REFERENCE"].semantic_path == "scena"


def test_severity_rules_and_categorisation() -> None:
    ctx = _run(
        [
            ExpansionCycleError(
                code="SCENA_EXPANSION_CYCLE_DEPENDENCY",
                message="cycle",
                severity="warning",
                cycle_paths=("a", "b"),
            ),
            ExpansionConflictError(
                code="SCENA_INHERITANCE_CONFLICT",
                message="inheritance conflict",
                severity="warning",
                field="mode",
                sources=("s1", "s2"),
            ),
            ExpansionError(
                code="SCENA_METADATA_DEPRECATED_FIELD",
                message="deprecated",
                severity="warning",
            ),
        ]
    )

    got = {err.code: err for err in ctx.errors}
    assert got["SCENA_EXPANSION_CYCLE_DEPENDENCY"].severity == "error"
    assert got["SCENA_INHERITANCE_CONFLICT"].severity == "error"
    assert got["SCENA_METADATA_DEPRECATED_FIELD"].severity == "error"
    assert got["SCENA_EXPANSION_CYCLE_DEPENDENCY"].details["category"] == "cycle"
    assert got["SCENA_INHERITANCE_CONFLICT"].details["category"] == "inheritance"
    assert got["SCENA_METADATA_DEPRECATED_FIELD"].details["category"] == "metadata"


def test_sorting_is_deterministic_and_stable_across_orderings() -> None:
    errors = [
        ExpansionError(
            code="SCENA_METADATA_DEPRECATED_FIELD",
            message="warn",
            severity="warning",
            semantic_path="scena.metadata",
        ),
        ExpansionError(
            code="SCENA_EXPANSION_UNKNOWN_REFERENCE",
            message="missing",
            severity="warning",
            ast_path="stages[1].config.uses",
        ),
        ExpansionError(
            code="SCENA_OVERLAY_INVALID_TARGET",
            message="bad target",
            ast_path="stages[0]",
        ),
        ExpansionError(
            code="SCENA_INHERITANCE_CONFLICT",
            message="conflict",
            severity="warning",
            semantic_path="stages.alpha",
        ),
    ]

    ctx_a = _run(list(errors), order=("alpha", "beta"))
    ctx_b = _run(list(reversed(errors)), order=("beta", "alpha"))

    group_rank = {
        "overlay": 0,
        "expansion": 1,
        "inheritance": 2,
        "metadata": 3,
        "cycle": 4,
        "determinism": 5,
        "other": 6,
    }

    keys = [
        (
            0 if err.severity == "error" else 1,
            group_rank.get(str(err.details.get("group")), 99),
            err.semantic_path or "",
            err.ast_path or "",
            err.code,
            err.message,
        )
        for err in ctx_a.errors
    ]

    assert keys == sorted(keys)
    assert _error_dump(ctx_a) == _error_dump(ctx_b)


def test_deduplication_keeps_single_deterministic_error() -> None:
    ctx = _run(
        [
            ExpansionError(
                code="SCENA_EXPANSION_UNKNOWN_REFERENCE",
                message="duplicate-b",
                ast_path="stages[0].config.uses",
                details={"k": "v"},
            ),
            ExpansionError(
                code="SCENA_EXPANSION_UNKNOWN_REFERENCE",
                message="duplicate-a",
                ast_path="stages[0].config.uses",
                details={"k": "v"},
            ),
            ExpansionError(
                code="SCENA_EXPANSION_UNKNOWN_REFERENCE",
                message="unique",
                ast_path="stages[1].config.uses",
                details={"k": "v"},
            ),
        ]
    )

    assert len(ctx.errors) == 2
    messages = [err.message for err in ctx.errors]
    assert "unique" in messages
    assert "duplicate-a" in messages


@dataclass
class _SeedErrorsPass:
    name: str = "seed_errors"

    def run(self, ctx: ExpansionContext) -> None:
        ctx.add_error(
            ExpansionError(
                code="SCENA_OVERLAY_INVALID_TARGET",
                message="bad target",
                ast_path="stages[0]",
            )
        )
        ctx.add_error(
            ExpansionError(
                code="SCENA_OVERLAY_INVALID_TARGET",
                message="duplicate bad target",
                ast_path="stages[0]",
            )
        )
        ctx.add_error(
            ExpansionError(
                code="SCENA_METADATA_DEPRECATED_FIELD",
                message="deprecated",
                severity="warning",
            )
        )


def test_integration_ctx_errors_ready_for_expanded_scena_attachment() -> None:
    engine = ExpansionEngine(passes=[_SeedErrorsPass(), ExpansionErrorAggregationPass()])
    expanded = engine.run(validated=_validated_scena(), registry=None)

    assert len(expanded.errors) == 2
    assert expanded.errors[0].severity == "error"
    assert expanded.errors[0].details["group"] == "overlay"
    assert expanded.errors[0].semantic_path == "stages.alpha"
    assert expanded.errors[1].severity == "error"
    assert expanded.errors[1].semantic_path == "scena"
