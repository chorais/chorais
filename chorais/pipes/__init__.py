"""
Pipe registry module for the Chorus runtime.

Owns pipe adapter registration, lookup, capability metadata, and IO contract enforcement.
"""

from chorais.pipes.adapter import (
    PipeAdapter,
    PipeCompatibilityError,
    PipeContext,
    PipeGovernanceError,
    PipeNotFoundError,
    PipeSecurityError,
)
from chorais.pipes.adapters import (
    AggregatePipeAdapter,
    EmitPipeAdapter,
    ExtractPipeAdapter,
    RoutePipeAdapter,
    SanitizePipeAdapter,
    TransformPipeAdapter,
)
from chorais.pipes.registry import (
    PipeCapabilityContract,
    PipeCapabilityError,
    PipeMetadataError,
    PipeRegistry,
)
from chorais.pipes.optimizer import PipeOptimizerEngine

__all__ = [
    "PipeAdapter",
    "AggregatePipeAdapter",
    "EmitPipeAdapter",
    "ExtractPipeAdapter",
    "PipeCompatibilityError",
    "PipeCapabilityContract",
    "PipeCapabilityError",
    "PipeContext",
    "PipeGovernanceError",
    "PipeMetadataError",
    "PipeNotFoundError",
    "PipeOptimizerEngine",
    "RoutePipeAdapter",
    "SanitizePipeAdapter",
    "PipeRegistry",
    "PipeSecurityError",
    "TransformPipeAdapter",
]
