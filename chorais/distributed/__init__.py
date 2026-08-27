"""Distributed subsystem for Chorais runtime.

This module provides distributed coordination and synchronization capabilities,
including:
- Distributed envelope propagation
- Cross-partition consistency
- Distributed routing
- Distributed provenance
"""

from .stability_envelope_propagation import (
    DistributedEnvelopeSnapshot,
    DistributedEnvelopePropagator,
    EnvelopeVersionMismatch,
    EnvelopeValueMismatch,
    MismatchSeverity,
    EnvelopeConsistencyCheckResult,
)

__all__ = [
    "DistributedEnvelopeSnapshot",
    "DistributedEnvelopePropagator",
    "EnvelopeVersionMismatch",
    "EnvelopeValueMismatch",
    "MismatchSeverity",
    "EnvelopeConsistencyCheckResult",
]
