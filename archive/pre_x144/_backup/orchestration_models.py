"""Compatibility shim for legacy orchestration imports.

All orchestration symbols now live under ``chorais.runtime.orchestration``.
This module is kept temporarily to preserve backward compatibility and can be
removed once downstream imports are fully migrated.
"""

from .orchestration_legacy_surface import *  # noqa: F401,F403
