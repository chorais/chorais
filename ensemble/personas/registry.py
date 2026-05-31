from __future__ import annotations

"""Compatibility shim for renamed persona bundle loader."""

from ensemble.personas.loader import PersonaBundleLoader, PersonaBundleRecord

PersonaRegistryX102 = PersonaBundleLoader

__all__ = ["PersonaBundleLoader", "PersonaBundleRecord", "PersonaRegistryX102"]
