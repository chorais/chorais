"""X.4.10.4 canonical metadata schemas for full-pipeline fixtures.

This module is the single source of truth for deterministic metadata shapes
used by X.4.9 full-pipeline tests and X.4.10 fixture libraries.
"""

from __future__ import annotations

from typing import Final


METADATA_LIBRARY_VERSION: Final[str] = "x4.10.4"


# Success schemas
INGRESS_METADATA_SCHEMA: Final[dict[str, type]] = {
    "ingress_version": str,
    "received": bool,
}

SAFETY_METADATA_SCHEMA: Final[dict[str, type]] = {
    "safety_checks": list,
    "risk_score": int,
}

GOVERNOR_METADATA_SCHEMA: Final[dict[str, type]] = {
    "token_usage": int,
    "quota_remaining": int,
}

PROVIDER_METADATA_SCHEMA: Final[dict[str, type]] = {
    "model": str,
    "latency_ms": int,
}

MEMORY_METADATA_SCHEMA: Final[dict[str, type]] = {
    "memory_write_count": int,
}

PERSONA_METADATA_SCHEMA: Final[dict[str, type]] = {
    "transition_from": str,
    "transition_to": str,
}

CLUSTER_METADATA_SCHEMA: Final[dict[str, type]] = {
    "transition_from": str,
    "transition_to": str,
}

FINALIZE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "finalized": bool,
}

CUSTOM_STAGE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "custom_stage": str,
}


# Failure schemas
SAFETY_FAILURE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "reason": str,
}

GOVERNOR_FAILURE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "reason": str,
}

PROVIDER_FAILURE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "reason": str,
}

MEMORY_FAILURE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "reason": str,
}

PERSONA_FAILURE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "reason": str,
}

CLUSTER_FAILURE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "reason": str,
}

CUSTOM_STAGE_FAILURE_METADATA_SCHEMA: Final[dict[str, type]] = {
    "reason": str,
}


ALL_METADATA_SCHEMAS: Final[dict[str, dict[str, type]]] = {
    "ingress": INGRESS_METADATA_SCHEMA,
    "safety": SAFETY_METADATA_SCHEMA,
    "governor": GOVERNOR_METADATA_SCHEMA,
    "provider": PROVIDER_METADATA_SCHEMA,
    "memory": MEMORY_METADATA_SCHEMA,
    "persona": PERSONA_METADATA_SCHEMA,
    "cluster": CLUSTER_METADATA_SCHEMA,
    "finalize": FINALIZE_METADATA_SCHEMA,
    "custom": CUSTOM_STAGE_METADATA_SCHEMA,
}


ALL_FAILURE_METADATA_SCHEMAS: Final[dict[str, dict[str, type]]] = {
    "safety": SAFETY_FAILURE_METADATA_SCHEMA,
    "governor": GOVERNOR_FAILURE_METADATA_SCHEMA,
    "provider": PROVIDER_FAILURE_METADATA_SCHEMA,
    "memory": MEMORY_FAILURE_METADATA_SCHEMA,
    "persona": PERSONA_FAILURE_METADATA_SCHEMA,
    "cluster": CLUSTER_FAILURE_METADATA_SCHEMA,
    "custom": CUSTOM_STAGE_FAILURE_METADATA_SCHEMA,
}


def validate_metadata_shape(metadata: dict[str, object], schema: dict[str, type]) -> bool:
    """Return True when metadata contains schema keys with matching value types.

    Extra keys are allowed so stage-specific metadata can include deterministic
    auxiliary fields (for example call counters or stress-volume payloads).
    """
    for key, expected_type in schema.items():
        if key not in metadata:
            return False
        if not isinstance(metadata[key], expected_type):
            return False
    return True


__all__ = [
    "ALL_FAILURE_METADATA_SCHEMAS",
    "ALL_METADATA_SCHEMAS",
    "CLUSTER_FAILURE_METADATA_SCHEMA",
    "CLUSTER_METADATA_SCHEMA",
    "CUSTOM_STAGE_FAILURE_METADATA_SCHEMA",
    "CUSTOM_STAGE_METADATA_SCHEMA",
    "FINALIZE_METADATA_SCHEMA",
    "GOVERNOR_FAILURE_METADATA_SCHEMA",
    "GOVERNOR_METADATA_SCHEMA",
    "INGRESS_METADATA_SCHEMA",
    "MEMORY_FAILURE_METADATA_SCHEMA",
    "MEMORY_METADATA_SCHEMA",
    "METADATA_LIBRARY_VERSION",
    "PERSONA_FAILURE_METADATA_SCHEMA",
    "PERSONA_METADATA_SCHEMA",
    "PROVIDER_FAILURE_METADATA_SCHEMA",
    "PROVIDER_METADATA_SCHEMA",
    "SAFETY_FAILURE_METADATA_SCHEMA",
    "SAFETY_METADATA_SCHEMA",
    "validate_metadata_shape",
]