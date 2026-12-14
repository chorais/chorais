"""Chord execution-conformance package (WS-1, EBC-1).

Holds the machine-checkable semantic-disposition register required by
AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §7 B6 and gate
WS1-A: every executable construct reachable from a Chord composition must be
classified as CONSUMED, DEFERRED-AUTHORISED or REJECTED-LOUD for the WS-1
runtime.  Unlisted executable constructs are conformance failures.
"""

from .dispositions import (
    CONFORMANCE_FATES,
    DISPOSITIONS,
    Disposition,
    ConformanceDispositionError,
    disposition_for,
)

__all__ = [
    "CONFORMANCE_FATES",
    "DISPOSITIONS",
    "Disposition",
    "ConformanceDispositionError",
    "disposition_for",
]
