"""Validation pass interfaces and implementations for scena validation.

Defines the ValidationPass protocol, NoOp placeholder pass, and concrete pass
implementations such as StageValidationPass.
"""

from __future__ import annotations

from typing import Protocol, runtime_checkable

from chorais.scena.validation.context import ValidationContext


@runtime_checkable
class ValidationPass(Protocol):
    """Protocol that every validation pass must satisfy."""

    def run(self, ctx: ValidationContext) -> None:
        """Execute this validation pass against the context."""
        ...  # pragma: no cover


class NoOpValidationPass:
    """A do-nothing pass used as a placeholder and in tests."""

    name: str = "noop"

    def run(self, ctx: ValidationContext) -> None:
        """No-op: does nothing and accumulates no errors."""
        pass


from chorais.scena.validation.passes.stage_validation import StageValidationPass
from chorais.scena.validation.passes.transition_validation import TransitionValidationPass
from chorais.scena.validation.passes.metadata_validation import MetadataValidationPass
from chorais.scena.validation.passes.overlay_expansion_prevalidation import (
    OverlayExpansionPreValidationPass,
)
from chorais.scena.validation.passes.version_validation import VersionValidationPass
from chorais.scena.validation.passes.error_aggregation import ErrorAggregationPass
from chorais.scena.validation.passes.determinism_validation import DeterminismValidationPass


__all__ = [
    "ValidationPass",
    "NoOpValidationPass",
    "StageValidationPass",
    "TransitionValidationPass",
    "MetadataValidationPass",
    "OverlayExpansionPreValidationPass",
    "VersionValidationPass",
    "ErrorAggregationPass",
    "DeterminismValidationPass",
]
