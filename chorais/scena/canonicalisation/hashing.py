"""Canonical hashing utilities for X.5.3.6."""

from __future__ import annotations

import hashlib
from dataclasses import replace

from chorais.scena.canonical import CanonicalScena
from chorais.scena.errors import ErrorOrigin, ScenaCanonicalisationError
from chorais.scena.canonicalisation.serialisation import serialise


def compute_hash(canonical_scena: CanonicalScena) -> str:
    """Compute canonical SHA-256 hash for a ``CanonicalScena``.

    Hash scope is the exact canonical serialisation bytes of the scena with
    its ``hash`` field cleared.

    # GOVERNANCE-CONTROLLED: hash algorithm/scope/format are compatibility surface.
    """
    try:
        hashless = replace(canonical_scena, hash="")
        payload = serialise(hashless)
        return hashlib.sha256(payload).hexdigest()
    except Exception as exc:  # pragma: no cover - exercised via tests with monkeypatch
        raise ScenaCanonicalisationError(
            code="SCENA_CANON_HASH_FAILED",
            message="Canonical hashing failed",
            severity="error",
            semantic_path="canonical.hash",
            origin=ErrorOrigin(source_type="canonical", source_name="HashingPass", path="hash"),
            suggested_fix="Ensure canonical serialisation succeeds before hashing.",
        ) from exc


__all__ = ["compute_hash"]
