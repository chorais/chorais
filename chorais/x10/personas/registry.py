from __future__ import annotations

"""Compatibility forwarding surface for migrated ensemble persona loader."""

from ensemble.personas.loader import PersonaBundleLoader, PersonaBundleRecord

PersonaRegistryX102 = PersonaBundleLoader

__all__ = ["PersonaBundleLoader", "PersonaBundleRecord", "PersonaRegistryX102"]
