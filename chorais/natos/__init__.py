"""Natos — Chorais Unified Deterministic Input/Output Notation System.

The Natos system provides:
- NatosEnvelope: Unified, deterministic envelope format for all I/O
- Abyss: Object store for large/unstructured/binary outputs
- Execution Identity: Stable, deterministic execution tracking
- Hydrate/Realise: Lazy loading and reference resolution semantics

Natos ensures:
- Deterministic JSON output across all commands
- Stable execution identity under replay
- Composable, embeddable envelope fragments
- Consistent schema across CLI, Web, WebSocket, Persona, Scena, IR, Registry

Version: 1.0.0
"""

from .natos_envelope import (
    NatosEnvelope,
    NatosEnvelopeKind,
    NatosEnvelopeType,
    NatosFragment,
    HydrationMode,
    HydrationPolicy,
)
from .abyss import (
    AbyssRef,
    AbyssObject,
    AbyssMetadata,
    AbyssMixin,
    AbyssObjectKind,
    EncryptionMetadata,
)
from .abyss_file import FileAbyss
from .execution_identity import (
    ExecutionIdentity,
    ExecutionIdentityResolver,
)
from .hydration import (
    Hydrator,
    HydrationResult,
)
from .envelope_converters import (
    EnvelopeConverters,
)

__all__ = [
    "NatosEnvelope",
    "NatosEnvelopeKind",
    "NatosEnvelopeType",
    "NatosFragment",
    "HydrationMode",
    "HydrationPolicy",
    "AbyssRef",
    "AbyssObject",
    "AbyssMetadata",
    "AbyssMixin",
    "AbyssObjectKind",
    "EncryptionMetadata",
    "FileAbyss",
    "ExecutionIdentity",
    "ExecutionIdentityResolver",
    "Hydrator",
    "HydrationResult",
    "EnvelopeConverters",
]
