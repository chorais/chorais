"""Expansion architecture surface for scena semantics."""

from chorais.scena.expansion.api import expand_scena
from chorais.scena.expansion.context import ExpansionContext
from chorais.scena.expansion.engine import (
    ExpansionEngine,
    ExpansionPass,
    NoOpExpansionPass,
    default_engine,
)
from chorais.scena.expansion.errors import (
    ExpansionConflictError,
    ExpansionCycleError,
    ExpansionError,
    ExpansionMetadataError,
    ExpansionReferenceError,
    ExpansionSchemaError,
    ExpansionSeverity,
)
from chorais.scena.expansion.model import (
    ExpandedMetadata,
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
    ExpansionOrigin,
    StageType,
)
from chorais.scena.expansion.passes import (
    ExpansionApplicationPass,
    ExpansionCycleDetectionPass,
    ExpansionDeterminismPass,
    ExpansionErrorAggregationPass,
    InheritanceResolutionPass,
    MetadataResolutionPass,
    OverlayApplicationPass,
    TraceFinalisationPass,
)
from chorais.scena.expansion.trace import (
    ExpansionApplicationTrace,
    ExpansionTrace,
    InheritanceTrace,
    OverlayApplicationTrace,
    TraceEvent,
)

__all__ = [
    "expand_scena",
    "ExpansionContext",
    "ExpansionPass",
    "ExpansionEngine",
    "NoOpExpansionPass",
    "default_engine",
    "ExpansionError",
    "ExpansionCycleError",
    "ExpansionReferenceError",
    "ExpansionSchemaError",
    "ExpansionConflictError",
    "ExpansionMetadataError",
    "ExpansionSeverity",
    "StageType",
    "ExpansionOrigin",
    "ExpandedMetadata",
    "ExpandedStage",
    "ExpandedTransition",
    "ExpandedScena",
    "ExpansionApplicationPass",
    "ExpansionCycleDetectionPass",
    "InheritanceResolutionPass",
    "MetadataResolutionPass",
    "ExpansionDeterminismPass",
    "TraceFinalisationPass",
    "ExpansionErrorAggregationPass",
    "OverlayApplicationPass",
    "TraceEvent",
    "OverlayApplicationTrace",
    "ExpansionApplicationTrace",
    "InheritanceTrace",
    "ExpansionTrace",
]
