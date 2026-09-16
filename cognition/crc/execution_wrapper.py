"""
Execution Wrapper Layer (CEIT‑1.9)

This module provides a single helper that takes the deterministic CRC‑logical core
produced by CEIT‑1.8 and augments it with runtime metadata to form a full
CRC‑1.0 envelope, as defined in the design contracts.

The implementation follows all contract requirements:
* Generates real UTC ISO‑8601 timestamps (second precision)
* Computes deterministic SHA‑256 trace hashes over the logical core and timestamp
* Omits optional fields when empty
* Preserves ordering of keys exactly as specified
"""

from __future__ import annotations

import datetime
import hashlib
import json
from typing import Any, Dict


def wrap_crc_logical(logical: dict, metadata: dict) -> dict:
    """Assemble a full CRC‑1.0 envelope from a CEIT‑1.8 logical core and runtime metadata.

    Parameters
    ----------
    logical : dict
        The deterministic CRC‑logical core produced by CEIT‑1.8.
    metadata : dict
        Runtime metadata collected by the invocation layer (e.g., provider,
        model, latency, token usage, tools_used, citations).

    Returns
    -------
    dict
        A new dictionary containing the full CRC‑1.0 envelope.
    """
    # 1. Compute real UTC timestamp with second precision
    now = datetime.datetime.now(tz=datetime.timezone.utc).replace(microsecond=0)
    timestamp_str = now.isoformat().replace("+00:00", "Z")

    # 2. Compute trace hash over logical and timestamp
    trace_input = json.dumps(
        {"logical": logical, "timestamp": timestamp_str}, sort_keys=True
    ).encode("utf-8")
    trace_hash_hex = hashlib.sha256(trace_input).hexdigest()
    trace_hash = f"sha256:{trace_hash_hex}"

    # 3. Assemble metadata dictionary
    token_usage_meta: Dict[str, Any] = {
        "input": metadata["token_usage"]["input"],
        "output": metadata["token_usage"]["output"],
        "total": metadata["token_usage"]["total"],
    }

    meta_dict: Dict[str, Any] = {
        "timestamp": timestamp_str,
        "trace_hash": trace_hash,
        "provider": metadata["provider"],
        "model": metadata["model"],
        "latency_ms": metadata["latency_ms"],
        "token_usage": token_usage_meta,
    }

    # Optional fields in metadata
    if metadata.get("tools_used"):
        meta_dict["tools_used"] = metadata["tools_used"]
    if metadata.get("citations"):
        meta_dict["citations"] = metadata["citations"]

    # 4. Assemble full CRC envelope preserving core fields
    full_crc: Dict[str, Any] = {
        "version": "1.0",
        "persona": logical["persona"],
        "persona_revision": logical["persona_revision"],
        "query": logical["query"],
        "answer": logical["answer"],
        "reasoning": logical["reasoning"],
        "confidence": logical["confidence"],
        "risk": logical["risk"],
    }

    # Optional fields from logical core
    if logical.get("dissent"):
        full_crc["dissent"] = logical["dissent"]
    full_crc["metadata"] = meta_dict
    if logical.get("persona_extensions"):
        full_crc["persona_extensions"] = logical["persona_extensions"]
    if logical.get("context"):
        full_crc["context"] = logical["context"]

    return full_crc
