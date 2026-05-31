"""Scena loading helpers for X.4.9 full-pipeline integration tests."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any


def load_scena(
    source: str | Path | dict[str, Any],
    *,
    custom_stages: list[dict[str, Any]] | None = None,
    scena_policies: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Load, normalize, and validate a scena config from dict/JSON/YAML."""

    if isinstance(source, dict):
        scena = deepcopy(source)
    else:
        scena = _load_from_text_or_path(source)

    if custom_stages:
        _inject_custom_stages(scena, custom_stages)
    if scena_policies:
        scena.update(deepcopy(scena_policies))

    _normalize_transitions(scena)
    validate_scena(scena)
    return scena


def validate_scena(scena: dict[str, Any]) -> None:
    """Validate minimum structure required by orchestrator stage coordinator."""

    required_top_level = ("name", "stages", "transitions", "entrypoint")
    missing = [key for key in required_top_level if key not in scena]
    if missing:
        raise ValueError(f"Scena is missing required keys: {missing}")

    if not isinstance(scena["name"], str) or not scena["name"]:
        raise ValueError("scena.name must be a non-empty string")

    stages = scena["stages"]
    if not isinstance(stages, list) or not stages:
        raise ValueError("scena.stages must be a non-empty list")

    stage_names: list[str] = []
    for index, stage in enumerate(stages):
        if not isinstance(stage, dict):
            raise ValueError(f"scena.stages[{index}] must be an object")
        name = stage.get("name")
        stage_type = stage.get("stage_type")
        if not isinstance(name, str) or not name:
            raise ValueError(f"scena.stages[{index}].name must be non-empty string")
        if not isinstance(stage_type, str) or not stage_type:
            raise ValueError(f"scena.stages[{index}].stage_type must be non-empty string")
        stage_names.append(name)

    transitions = scena["transitions"]
    if not isinstance(transitions, dict):
        raise ValueError("scena.transitions must be a mapping")

    for name in stage_names:
        targets = transitions.get(name)
        if not isinstance(targets, list):
            raise ValueError(f"scena.transitions[{name!r}] must be a list")
        for target in targets:
            if target not in stage_names:
                raise ValueError(f"transition target {target!r} is not a known stage")

    entrypoint = scena["entrypoint"]
    if not isinstance(entrypoint, str) or entrypoint not in stage_names:
        raise ValueError("scena.entrypoint must reference an existing stage name")


def _load_from_text_or_path(source: str | Path) -> dict[str, Any]:
    path = Path(source)
    if path.exists():
        text = path.read_text(encoding="utf-8")
        suffix = path.suffix.lower()
        if suffix in {".yml", ".yaml"}:
            return _parse_yaml(text)
        return _parse_json_or_yaml(text)

    if isinstance(source, Path):
        raise ValueError(f"scena path not found: {source}")
    return _parse_json_or_yaml(source)


def _parse_json_or_yaml(text: str) -> dict[str, Any]:
    try:
        payload = json.loads(text)
        if isinstance(payload, dict):
            return payload
        raise ValueError("scena content must decode to an object")
    except json.JSONDecodeError:
        return _parse_yaml(text)


def _parse_yaml(text: str) -> dict[str, Any]:
    try:
        import yaml  # type: ignore[import-not-found]
    except Exception as exc:
        raise ValueError("YAML support requires PyYAML") from exc

    payload = yaml.safe_load(text)
    if not isinstance(payload, dict):
        raise ValueError("scena YAML must decode to an object")
    return payload


def _inject_custom_stages(scena: dict[str, Any], custom_stages: list[dict[str, Any]]) -> None:
    stages = scena.setdefault("stages", [])
    transitions = scena.setdefault("transitions", {})
    if not isinstance(stages, list):
        raise ValueError("scena.stages must be a list before custom stage injection")
    if not isinstance(transitions, dict):
        raise ValueError("scena.transitions must be a mapping before custom stage injection")

    for stage in custom_stages:
        stages.append(deepcopy(stage))


def _normalize_transitions(scena: dict[str, Any]) -> None:
    stages = scena.get("stages")
    transitions = scena.get("transitions")
    if not isinstance(stages, list) or not isinstance(transitions, dict):
        return

    ordered_names = [stage.get("name") for stage in stages if isinstance(stage, dict)]
    ordered_names = [name for name in ordered_names if isinstance(name, str) and name]
    if not ordered_names:
        return

    for index, name in enumerate(ordered_names):
        transitions.setdefault(name, [ordered_names[index + 1]] if index + 1 < len(ordered_names) else [])
