"""X.8.15 Canonical Persona/Cluster Behavioural Matrices.

Governance-only canonical matrix shapes for downstream X.9.x enforcement.
This module intentionally contains data structures only:
- no runtime behavior
- no evaluator integration
- no enforcement logic
- no implicit transitions or inferred defaults
"""

from __future__ import annotations

from types import MappingProxyType
from typing import Final, Mapping

# Canonical matrix type aliases (X.8.15 governance contract surface).
PersonaTransitionMatrix = Mapping[str, tuple[str, ...]]
ClusterTransitionMatrix = Mapping[str, tuple[str, ...]]
PersonaProviderCompatibilityMatrix = Mapping[str, tuple[str, ...]]
PersonaPipeCompatibilityMatrix = Mapping[str, tuple[str, ...]]
ClusterProviderCompatibilityMatrix = Mapping[str, tuple[str, ...]]

# X.8.15R remediation: canonical identifiers extracted from runtime/evaluator
# wiring surfaces. These are data-only governance declarations.
X815R_DISCOVERED_PERSONA_IDS: Final[tuple[str, ...]] = (
    "PersonaReplay@1.0",
    "analyst@1.0",
    "governor",
)
X815R_DISCOVERED_CLUSTER_IDS: Final[tuple[str, ...]] = (
    "ClusterReplay@1.0",
)
X815R_DISCOVERED_PROVIDER_NAMES: Final[tuple[str, ...]] = (
    "openai",
)
X815R_DISCOVERED_PIPE_NAMES: Final[tuple[str, ...]] = (
    "sanitize",
)

# X.8.15 canonical persona transition matrix.
# Purpose: explicit personaId -> allowedNextPersonaIds mappings only.
# X.9.x use: enforcement consumes this matrix to validate persona transitions.
# No behavioral semantics are defined here.
PERSONA_TRANSITION_MATRIX: Final[PersonaTransitionMatrix] = MappingProxyType(
    {
        "PersonaReplay@1.0": ("PersonaReplay@1.0",),
        "analyst@1.0": ("analyst@1.0",),
        "governor": ("governor",),
    }
)

# X.8.15 canonical cluster transition matrix.
# Purpose: explicit clusterId -> allowedNextClusterIds mappings only.
# X.9.x use: enforcement consumes this matrix to validate cluster transitions.
# No behavioral semantics are defined here.
CLUSTER_TRANSITION_MATRIX: Final[ClusterTransitionMatrix] = MappingProxyType(
    {
        "ClusterReplay@1.0": ("ClusterReplay@1.0",),
    }
)

# X.8.15 canonical persona -> provider compatibility matrix.
# Purpose: explicit personaId -> allowedProviderNames mappings only.
# X.9.x use: enforcement consumes this matrix for provider compatibility checks.
# No behavioral semantics are defined here.
PERSONA_PROVIDER_COMPATIBILITY_MATRIX: Final[PersonaProviderCompatibilityMatrix] = (
    MappingProxyType(
        {
            "PersonaReplay@1.0": (),
            "analyst@1.0": ("openai",),
            "governor": (),
        }
    )
)

# X.8.15 canonical persona -> pipe compatibility matrix.
# Purpose: explicit personaId -> allowedPipeNames mappings only.
# X.9.x use: enforcement consumes this matrix for pipe compatibility checks.
# No behavioral semantics are defined here.
PERSONA_PIPE_COMPATIBILITY_MATRIX: Final[PersonaPipeCompatibilityMatrix] = MappingProxyType(
    {
        "PersonaReplay@1.0": (),
        "analyst@1.0": ("sanitize",),
        "governor": (),
    }
)

# X.8.15 canonical cluster -> provider compatibility matrix (optional surface).
# Purpose: explicit clusterId -> allowedProviderNames mappings only.
# X.9.x use: enforcement may consume this matrix for cluster-provider constraints.
# No behavioral semantics are defined here.
CLUSTER_PROVIDER_COMPATIBILITY_MATRIX: Final[ClusterProviderCompatibilityMatrix] = (
    MappingProxyType(
        {
            "ClusterReplay@1.0": (),
        }
    )
)


__all__ = [
    "ClusterProviderCompatibilityMatrix",
    "ClusterTransitionMatrix",
    "PersonaPipeCompatibilityMatrix",
    "PersonaProviderCompatibilityMatrix",
    "PersonaTransitionMatrix",
    "X815R_DISCOVERED_CLUSTER_IDS",
    "X815R_DISCOVERED_PERSONA_IDS",
    "X815R_DISCOVERED_PIPE_NAMES",
    "X815R_DISCOVERED_PROVIDER_NAMES",
    "CLUSTER_PROVIDER_COMPATIBILITY_MATRIX",
    "CLUSTER_TRANSITION_MATRIX",
    "PERSONA_PIPE_COMPATIBILITY_MATRIX",
    "PERSONA_PROVIDER_COMPATIBILITY_MATRIX",
    "PERSONA_TRANSITION_MATRIX",
]
