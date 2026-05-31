"""Canonicalisation engine architecture surface for scena semantics (X.5.3.0)."""

from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.canonicalisation.context import CanonicalisationContext
from chorais.scena.canonicalisation.engine import (
    CanonicalisationEngine,
    CanonicalisationPass,
    NoOpCanonicalisationPass,
    default_engine,
)
from chorais.scena.canonicalisation.hashing import compute_hash
from chorais.scena.canonicalisation.errors import (
    CanonicalisationError,
    CanonicalisationOrderingError,
    CanonicalisationSchemaError,
    CanonicalisationSeverity,
    resolve_severity,
)
from chorais.scena.canonicalisation.metadata import normalise_metadata, normalise_metadata_value
from chorais.scena.canonicalisation.serialisation import deserialise, serialise

__all__ = [
    "canonicalise",
    "CanonicalisationContext",
    "CanonicalisationPass",
    "CanonicalisationEngine",
    "NoOpCanonicalisationPass",
    "default_engine",
    "CanonicalisationError",
    "CanonicalisationOrderingError",
    "CanonicalisationSchemaError",
    "CanonicalisationSeverity",
    "resolve_severity",
    "normalise_metadata",
    "normalise_metadata_value",
    "compute_hash",
    "serialise",
    "deserialise",
]
