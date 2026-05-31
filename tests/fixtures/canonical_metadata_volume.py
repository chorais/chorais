"""X.4.10.10 canonical metadata volume fixtures for full-pipeline tests.

This module is the single source of truth for high-volume, deterministic
metadata blobs used by X.4.9.13 (metadata volume stress) and X.4.9.14
(regression suite). Every blob is large (500 extra fields by default),
fully deterministic, and aligned with—but broader than—the base schemas
defined in X.4.10.4.

Shape contract per blob:
  {
      "call_index": int,        # always 1 — deterministic
      "timestamp": str,         # fixed ISO-8601 string — no real clock
      "details": {
          "tokens_used": int,
          "latency_ms": int,
          "debug": {
              "trace": [str, str, str],   # three deterministic step labels
              "hash": str                  # deterministic hash label
          },
          # plus any base-schema fields embedded in details (see per-blob notes)
      },
      "extra": {
          "<prefix>_field_NNN": "<prefix>_value_NNN",   # 1..count, zero-padded
          ...
      }
  }

Base-schema fields are also promoted to the top level of each blob so that
validate_metadata_shape() from X.4.10.4 can verify schema alignment without
looking inside nested structures.
"""

from __future__ import annotations

from typing import Any, Final


METADATA_VOLUME_LIBRARY_VERSION: Final[str] = "x4.10.10"

_FIXED_TIMESTAMP: Final[str] = "2025-01-01T00:00:00Z"


# ---------------------------------------------------------------------------
# Deterministic large-metadata generator
# ---------------------------------------------------------------------------


def make_large_metadata(prefix: str, count: int = 500) -> dict[str, Any]:
    """Return a deterministic high-volume metadata blob for *prefix*.

    The returned dict has a fixed structure:
      - call_index, timestamp — stable sentinel values
      - details.tokens_used, details.latency_ms — fixed integers
      - details.debug.trace / .hash — stable labels derived from prefix
      - extra — `count` key-value pairs, deterministically zero-padded
    """
    return {
        "call_index": 1,
        "timestamp": _FIXED_TIMESTAMP,
        "details": {
            "tokens_used": 42,
            "latency_ms": 5,
            "debug": {
                "trace": [
                    f"{prefix}_step1",
                    f"{prefix}_step2",
                    f"{prefix}_step3",
                ],
                "hash": f"{prefix}_hash_001",
            },
        },
        "extra": {
            f"{prefix}_field_{i:03d}": f"{prefix}_value_{i:03d}"
            for i in range(1, count + 1)
        },
    }


# ---------------------------------------------------------------------------
# Canonical high-volume metadata blobs per subsystem
# ---------------------------------------------------------------------------
# Each blob is generated with its subsystem's canonical prefix so that field
# names are unambiguous during debugging.  Base-schema required fields are
# added at the top level so that X.4.10.4's validate_metadata_shape() can
# confirm schema alignment directly.

# ingress: base schema requires {"ingress_version": str, "received": bool}
INGRESS_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("ingress"),
    "ingress_version": "x4",
    "received": True,
}

# safety: base schema requires {"safety_checks": list, "risk_score": int}
SAFETY_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("safety"),
    "safety_checks": ["check_content", "check_policy"],
    "risk_score": 0,
}

# governor: base schema requires {"token_usage": int, "quota_remaining": int}
GOVERNOR_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("governor"),
    "token_usage": 42,
    "quota_remaining": 958,
}

# provider: base schema requires {"model": str, "latency_ms": int}
PROVIDER_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("provider"),
    "model": "mock-model",
    "latency_ms": 5,
}

# memory: base schema requires {"memory_write_count": int}
MEMORY_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("memory"),
    "memory_write_count": 1,
}

# persona: base schema requires {"transition_from": str, "transition_to": str}
PERSONA_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("persona"),
    "transition_from": "Persona@A",
    "transition_to": "Persona@A",
}

# cluster: base schema requires {"transition_from": str, "transition_to": str}
CLUSTER_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("cluster"),
    "transition_from": "Cluster@A",
    "transition_to": "Cluster@A",
}

# finalize: base schema requires {"finalized": bool}
FINALIZE_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("finalize"),
    "finalized": True,
}

# custom: base schema requires {"custom_stage": str}
CUSTOM_STAGE_METADATA_LARGE: Final[dict[str, Any]] = {
    **make_large_metadata("custom"),
    "custom_stage": "volume_test",
}

# ---------------------------------------------------------------------------
# Registry for programmatic access
# ---------------------------------------------------------------------------

METADATA_VOLUME_FIXTURES: Final[dict[str, dict[str, Any]]] = {
    "ingress": INGRESS_METADATA_LARGE,
    "safety": SAFETY_METADATA_LARGE,
    "governor": GOVERNOR_METADATA_LARGE,
    "provider": PROVIDER_METADATA_LARGE,
    "memory": MEMORY_METADATA_LARGE,
    "persona": PERSONA_METADATA_LARGE,
    "cluster": CLUSTER_METADATA_LARGE,
    "finalize": FINALIZE_METADATA_LARGE,
    "custom": CUSTOM_STAGE_METADATA_LARGE,
}
