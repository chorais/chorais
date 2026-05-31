from __future__ import annotations

from dataclasses import replace
from random import Random
from typing import Any

from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


def _stage(
    name: str,
    index: int,
    *,
    stage_type: str = "provider",
    config: dict[str, Any] | None = None,
    metadata: dict[str, Any] | None = None,
    schema: dict[str, Any] | None = None,
) -> ValidatedStage:
    return ValidatedStage(
        name=name,
        type=stage_type,
        index=index,
        config=config or {},
        metadata=ValidatedMetadata(values=metadata or {}),
        schema=schema,
    )


def _transition(
    from_: str,
    to: str,
    index: int,
    *,
    condition: str | None = None,
    metadata: dict[str, Any] | None = None,
) -> ValidatedTransition:
    return ValidatedTransition(
        from_=from_,
        to=to,
        index=index,
        condition=condition,
        metadata=ValidatedMetadata(values=metadata or {}),
    )


def _overlay(target: str, patch: dict[str, Any], metadata: dict[str, Any] | None = None) -> ValidatedOverlay:
    return ValidatedOverlay(target=target, patch=patch, metadata=ValidatedMetadata(values=metadata or {}))


def _expansion(name: str, body: dict[str, Any]) -> ValidatedExpansion:
    return ValidatedExpansion(name=name, body=body, metadata=ValidatedMetadata(values={}))


def _provider_schema(additional: bool = True) -> dict[str, Any]:
    return {
        "properties": {
            "mode": {"type": "string"},
            "id": {"type": "string"},
            "uses": {"type": ["string", "list"]},
            "extends": {"type": "string"},
            "entry": {"type": "string"},
        },
        "additionalProperties": additional,
        "metadata_schema": {
            "properties": {
                "owner": {"type": "string"},
                "priority": {"type": "number"},
            },
            "required": ["owner"],
            "additionalProperties": additional,
        },
    }


def get_regression_cases() -> dict[str, ValidatedScena]:
    combined = ValidatedScena(
        name="combined-feature-set",
        stages=(
            _stage(
                "ingest",
                0,
                config={"mode": "raw", "id": "ingest", "uses": ["macro_a"]},
                metadata={"owner": "ops", "priority": 1},
                schema=_provider_schema(),
            ),
            _stage(
                "base",
                1,
                config={"mode": "base", "id": "base"},
                metadata={"owner": "platform"},
                schema=_provider_schema(),
            ),
            _stage(
                "derived",
                2,
                config={"mode": "derived", "id": "derived", "extends": "base"},
                metadata={"owner": "platform"},
                schema=_provider_schema(),
            ),
        ),
        transitions=(
            _transition("ingest", "derived", 0, condition="ok", metadata={"owner": "ops"}),
        ),
        overlays=(
            _overlay(
                "ingest",
                patch={"name": "ov_ingest", "mode": "overlayed", "metadata": {"priority": 2}},
            ),
        ),
        expansions=(
            _expansion(
                "macro_a",
                {
                    "stages": [
                        {
                            "name": "a",
                            "type": "provider",
                            "config": {"mode": "macro-a", "uses": ["macro_b"]},
                            "metadata": {"owner": "macro-a"},
                        }
                    ],
                    "transitions": [{"from": "self", "to": "a"}],
                },
            ),
            _expansion(
                "macro_b",
                {
                    "stages": [
                        {
                            "name": "b",
                            "type": "provider",
                            "config": {"mode": "macro-b", "id": "b"},
                            "metadata": {"owner": "macro-b"},
                        }
                    ],
                    "transitions": [{"from": "self", "to": "b"}],
                },
            ),
        ),
        metadata=ValidatedMetadata(
            values={
                "stage_defaults_metadata": {"owner": "root-owner"},
                "stage_defaults_config": {"entry": "main.py"},
            }
        ),
    )

    dependency_cycle = ValidatedScena(
        name="dependency-cycle",
        stages=(
            _stage("root", 0, config={"mode": "root", "id": "root", "uses": ["cycle_a"]}, metadata={"owner": "root"}, schema=_provider_schema()),
        ),
        expansions=(
            _expansion("cycle_a", {"uses": ["cycle_b"]}),
            _expansion("cycle_b", {"uses": ["cycle_a"]}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    inheritance_cycle = ValidatedScena(
        name="inheritance-cycle",
        stages=(
            _stage("s1", 0, config={"mode": "one", "id": "s1", "extends": "s2"}, metadata={"owner": "a"}, schema=_provider_schema()),
            _stage("s2", 1, config={"mode": "two", "id": "s2", "extends": "s1"}, metadata={"owner": "b"}, schema=_provider_schema()),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    metadata_violation = ValidatedScena(
        name="metadata-violation",
        stages=(
            _stage(
                "typed",
                0,
                config={"mode": "v", "id": "typed"},
                metadata={"owner": 7, "extra": True},
                schema={
                    "properties": {"mode": {"type": "string"}, "id": {"type": "string"}},
                    "additionalProperties": True,
                    "metadata_schema": {
                        "properties": {"owner": {"type": "string"}},
                        "required": ["owner"],
                        "additionalProperties": False,
                    },
                },
            ),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    overlay_conflict = ValidatedScena(
        name="overlay-conflict",
        stages=(
            _stage(
                "target",
                0,
                config={"mode": "base", "id": "fixed", "timeout": 10},
                metadata={"owner": "team"},
                schema={
                    "properties": {
                        "mode": {"type": "string"},
                        "id": {"type": "string"},
                        "timeout": {"type": "number"},
                    },
                    "additionalProperties": False,
                    "immutable_fields": ["id"],
                    "metadata_schema": {
                        "properties": {"owner": {"type": "string", "overridable": False}},
                        "additionalProperties": False,
                    },
                },
            ),
        ),
        overlays=(
            _overlay("target", {"name": "ov2", "timeout": 22}),
            _overlay("target", {"name": "ov1", "timeout": 33}),
            _overlay("target", {"name": "ov_mutate", "id": "mutate"}),
        ),
        metadata=ValidatedMetadata(values={}),
    )

    return {
        "combined_feature_set": combined,
        "dependency_cycle": dependency_cycle,
        "inheritance_cycle": inheritance_cycle,
        "metadata_violation": metadata_violation,
        "overlay_conflict": overlay_conflict,
    }


def permute_case(scena: ValidatedScena, seed: int) -> ValidatedScena:
    rng = Random(seed)
    stages = list(scena.stages)
    overlays = list(scena.overlays)
    expansions = list(scena.expansions)
    transitions = list(scena.transitions)

    rng.shuffle(stages)
    rng.shuffle(overlays)
    rng.shuffle(expansions)
    rng.shuffle(transitions)

    return replace(
        scena,
        stages=tuple(stages),
        overlays=tuple(overlays),
        expansions=tuple(expansions),
        transitions=tuple(transitions),
    )
