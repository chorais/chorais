"""Public API entrypoint for scena expansion."""

from __future__ import annotations

from typing import Any

from chorais.execution.runtime_registry import RuntimeRegistry
from chorais.scena.expansion.engine import default_engine
from chorais.scena.expansion.model import ExpandedScena
from chorais.scena.validated import ValidatedScena


def expand_scena(
    validated: ValidatedScena,
    registry: RuntimeRegistry[Any, Any] | None,
) -> ExpandedScena:
    engine = default_engine()
    return engine.run(validated=validated, registry=registry)


__all__ = ["expand_scena"]
