from __future__ import annotations

import json
import os
import traceback
from typing import Any

from chorais.runtime.errors import RuntimeErrorBase, context_snapshot_from_context


def capture_error(error: Exception, context: Any) -> dict:
    """Capture structured diagnostics for a runtime error."""
    snapshot = context_snapshot_from_context(context)

    if isinstance(error, RuntimeErrorBase):
        # Error-level snapshot takes precedence when present.
        if error.context_snapshot:
            merged_snapshot = dict(snapshot)
            merged_snapshot.update(error.context_snapshot)
            snapshot = merged_snapshot
        underlying = error.underlying
        message = error.message
    else:
        underlying = getattr(error, "__cause__", None)
        message = str(error)

    underlying_repr = None
    if underlying is not None:
        underlying_repr = {
            "type": type(underlying).__name__,
            "message": str(underlying),
        }

    metadata = getattr(error, "metadata", {})
    if not isinstance(metadata, dict):
        metadata = {}

    diagnostics = {
        "error_type": type(error).__name__,
        "message": message,
        "underlying_error": underlying_repr,
        "context_snapshot": snapshot,
        "logs": list(snapshot.get("logs", [])) if isinstance(snapshot.get("logs", []), list) else [],
        "persona_id": snapshot.get("persona_id"),
        "cluster_id": snapshot.get("cluster_id"),
        "assembly_id": snapshot.get("assembly_id"),
        "provider_metadata": snapshot.get("provider_info", {}),
        "metadata": metadata,
    }

    return diagnostics


def format_error(error: Exception) -> str:
    """Format an error deterministically without stack traces unless debug is enabled."""
    debug_enabled = os.getenv("CHORD_RUNTIME_DEBUG", "0") in {"1", "true", "TRUE"}

    context = None
    if isinstance(error, RuntimeErrorBase):
        context = {"metadata": error.context_snapshot, "logs": error.context_snapshot.get("logs", [])}

    diagnostics = capture_error(error, context)

    if debug_enabled:
        diagnostics["traceback"] = "".join(
            traceback.format_exception(type(error), error, error.__traceback__)
        )

    return json.dumps(diagnostics, sort_keys=True, separators=(",", ":"))


__all__ = ["capture_error", "format_error"]
