"""Chorais SDK — First-class developer experience for envelopes, Abyss, and formatters.

Phase 6 SDK layer provides:
- Typed envelope models for every envelope type
- Abyss resolution helpers
- Determinism validators
- Reusable formatters (lifted from CLI)
- Fixture library with golden files
- Test harness for deterministic output

This SDK makes envelopes a first-class integration surface, not just CLI transport.
"""

from chorais.sdk.envelopes import (
    ProfilingOutput,
    GovernanceOutput,
    PresenceOutput,
    WorkspaceOutput,
    ClusterOutput,
    DeterminismCheckOutput,
    LineageOutput,
    TestResultsOutput,
    DiagramOutput,
    RuntimeStatusOutput,
    MessageEventOutput,
)

from chorais.sdk.formatters import (
    SDKFormatterRegistry,
    get_sdk_formatter,
)

from chorais.sdk.abyss_resolver import (
    AbyssResolver,
)

from chorais.sdk.determinism import (
    DeterminismValidator,
)

from chorais.sdk.hydration import (
    EnvelopeHydrator,
)

__all__ = [
    # Envelope types
    "ProfilingOutput",
    "GovernanceOutput",
    "PresenceOutput",
    "WorkspaceOutput",
    "ClusterOutput",
    "DeterminismCheckOutput",
    "LineageOutput",
    "TestResultsOutput",
    "DiagramOutput",
    "RuntimeStatusOutput",
    "MessageEventOutput",
    # Formatters
    "SDKFormatterRegistry",
    "get_sdk_formatter",
    # Resolvers and validators
    "AbyssResolver",
    "DeterminismValidator",
    "EnvelopeHydrator",
]
