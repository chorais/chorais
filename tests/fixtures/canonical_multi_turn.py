"""X.4.10.7 canonical multi-turn conversation fixtures for full-pipeline tests.

This module is the single source of truth for deterministic multi-turn signal
sequences, persona evolution, cluster evolution, memory accumulation, and
provider outputs used across all X.4.9 multi-turn tests (X.4.9.2, X.4.9.11,
X.4.9.14). All multi-turn tests must import fixtures from this library.
"""

from __future__ import annotations

from typing import Any, Final

from tests.fixtures.canonical_transitions import (
    CLUSTER_A,
    CLUSTER_B,
    CLUSTER_C,
    PERSONA_A,
    PERSONA_B,
    PERSONA_C,
)


MULTI_TURN_LIBRARY_VERSION: Final[str] = "x4.10.7"

# ---------------------------------------------------------------------------
# Canonical multi-turn signal sequences
# ---------------------------------------------------------------------------

# 10-turn canonical sequence — used in X.4.9.2
MULTI_TURN_10: Final[list[str]] = [
    "Hello",
    "Tell me more",
    "Explain that in detail",
    "What about X",
    "Continue",
    "Summarise so far",
    "Shift tone",
    "Now answer as an expert",
    "Now answer concisely",
    "Wrap up",
]

# 20-turn extended sequence — used in X.4.9.11
MULTI_TURN_20: Final[list[str]] = MULTI_TURN_10 + [
    "Provide an example",
    "Give a counterexample",
    "Rephrase that",
    "Deepen the explanation",
    "Simplify it",
    "Contrast with the earlier point",
    "Add nuance",
    "Generalise the idea",
    "Specialise the idea",
    "Conclude the discussion",
]

# ---------------------------------------------------------------------------
# Canonical persona evolution
# ---------------------------------------------------------------------------
# Turns 1-2 → PERSONA_A, turns 3-4 → PERSONA_B, turns 5+ → PERSONA_C

# 10-turn persona evolution sequence
PERSONA_EVOLUTION_10: Final[list[str]] = [
    PERSONA_A,  # Turn 1
    PERSONA_A,  # Turn 2
    PERSONA_B,  # Turn 3
    PERSONA_B,  # Turn 4
    PERSONA_C,  # Turn 5
    PERSONA_C,  # Turn 6
    PERSONA_C,  # Turn 7
    PERSONA_C,  # Turn 8
    PERSONA_C,  # Turn 9
    PERSONA_C,  # Turn 10
]

# 20-turn persona evolution sequence (stable PERSONA_C for turns 11-20)
PERSONA_EVOLUTION_20: Final[list[str]] = PERSONA_EVOLUTION_10 + [
    PERSONA_C, PERSONA_C, PERSONA_C, PERSONA_C, PERSONA_C,
    PERSONA_C, PERSONA_C, PERSONA_C, PERSONA_C, PERSONA_C,
]

# ---------------------------------------------------------------------------
# Canonical cluster evolution
# ---------------------------------------------------------------------------
# Turns 1-2 → CLUSTER_A, turns 3-4 → CLUSTER_B, turns 5+ → CLUSTER_C

# 10-turn cluster evolution sequence
CLUSTER_EVOLUTION_10: Final[list[str]] = [
    CLUSTER_A,  # Turn 1
    CLUSTER_A,  # Turn 2
    CLUSTER_B,  # Turn 3
    CLUSTER_B,  # Turn 4
    CLUSTER_C,  # Turn 5
    CLUSTER_C,  # Turn 6
    CLUSTER_C,  # Turn 7
    CLUSTER_C,  # Turn 8
    CLUSTER_C,  # Turn 9
    CLUSTER_C,  # Turn 10
]

# 20-turn cluster evolution sequence (stable CLUSTER_C for turns 11-20)
CLUSTER_EVOLUTION_20: Final[list[str]] = CLUSTER_EVOLUTION_10 + [
    CLUSTER_C, CLUSTER_C, CLUSTER_C, CLUSTER_C, CLUSTER_C,
    CLUSTER_C, CLUSTER_C, CLUSTER_C, CLUSTER_C, CLUSTER_C,
]

# ---------------------------------------------------------------------------
# Canonical memory accumulation
# ---------------------------------------------------------------------------
# Each entry: {"turn": n, "value": signal_text}; immutable; no metadata leakage.

MEMORY_ACCUMULATION_10: Final[list[dict[str, Any]]] = [
    {"turn": n, "value": signal}
    for n, signal in enumerate(MULTI_TURN_10, start=1)
]

MEMORY_ACCUMULATION_20: Final[list[dict[str, Any]]] = [
    {"turn": n, "value": signal}
    for n, signal in enumerate(MULTI_TURN_20, start=1)
]

# ---------------------------------------------------------------------------
# Canonical provider outputs per turn
# ---------------------------------------------------------------------------
# Formula: f"provider_output[{persona}][{cluster}]"

PROVIDER_OUTPUTS_10: Final[list[str]] = [
    f"provider_output[{persona}][{cluster}]"
    for persona, cluster in zip(PERSONA_EVOLUTION_10, CLUSTER_EVOLUTION_10)
]

PROVIDER_OUTPUTS_20: Final[list[str]] = [
    f"provider_output[{persona}][{cluster}]"
    for persona, cluster in zip(PERSONA_EVOLUTION_20, CLUSTER_EVOLUTION_20)
]

# ---------------------------------------------------------------------------
# Registry for programmatic access
# ---------------------------------------------------------------------------

MULTI_TURN_FIXTURES: Final[dict[str, dict[str, Any]]] = {
    "10_turn": {
        "signals": MULTI_TURN_10,
        "persona": PERSONA_EVOLUTION_10,
        "cluster": CLUSTER_EVOLUTION_10,
        "memory": MEMORY_ACCUMULATION_10,
        "provider": PROVIDER_OUTPUTS_10,
    },
    "20_turn": {
        "signals": MULTI_TURN_20,
        "persona": PERSONA_EVOLUTION_20,
        "cluster": CLUSTER_EVOLUTION_20,
        "memory": MEMORY_ACCUMULATION_20,
        "provider": PROVIDER_OUTPUTS_20,
    },
}
