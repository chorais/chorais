"""Scena adapter for the Chord test-runner scaffold."""

from __future__ import annotations

from chorais.scena.canonical import CanonicalScena

from chord.bootstrap.chord_to_scena import chord_to_scena


def build_scena(source: str, *, filename: str | None = None) -> CanonicalScena:
    """Build canonical scena using the existing Chord bootstrap bridge.

    TODO: Capture structured stage diagnostics for richer runner reporting.
    """
    return chord_to_scena(source, filename=filename)


def build_canonical_scena(source: str, *, filename: str | None = None) -> CanonicalScena:
    """Backward-compatible alias for scena construction.

    TODO: Remove alias once callers standardize on ``build_scena``.
    """
    return build_scena(source, filename=filename)
