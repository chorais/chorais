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
from chorais.pipes.registry import (
    PipeCapabilityContract,
    PipeCapabilityError,
    PipeMetadataError,
    PipeRegistry,
)

__all__ = [
    "PipeAdapter",
    "PipeCompatibilityError",
    "PipeCapabilityContract",
    "PipeCapabilityError",
    "PipeContext",
    "PipeGovernanceError",
    "PipeMetadataError",
    "PipeNotFoundError",
    "PipeRegistry",
    "PipeSecurityError",
]
