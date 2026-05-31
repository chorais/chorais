"""Public API entry point for scena canonicalisation (X.5.3.0)."""

from __future__ import annotations

from chorais.scena.canonical import CanonicalScena
from chorais.scena.canonicalisation.engine import default_engine
from chorais.scena.expansion.model import ExpandedScena


def canonicalise(expanded: ExpandedScena) -> CanonicalScena:
    """Transform an ``ExpandedScena`` into a ``CanonicalScena``.

    This is the single, stable entry point for all canonicalisation work.
    The engine is composed of an ordered pass chain defined in
    ``chorais/scena/canonicalisation/engine.py::default_engine()``.

    Args:
        expanded: A macro-free, deterministically expanded scena produced
                  by the X.5.2 expansion engine (``expand_scena()``).

    Returns:
        An immutable ``CanonicalScena`` — the canonical normal form of the
        scena, ready for hashing, caching, diffing, and compilation (X.5.4).
    """
    engine = default_engine()
    return engine.run(expanded=expanded)


__all__ = ["canonicalise"]
