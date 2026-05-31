from __future__ import annotations

"""Compatibility forwarding surface for migrated ensemble scena loader."""

from ensemble.scena_library.loader import ScenaLibraryLoader, ScenaLibraryRecord

ScenaLibraryRegistryX103 = ScenaLibraryLoader

__all__ = ["ScenaLibraryLoader", "ScenaLibraryRecord", "ScenaLibraryRegistryX103"]
