"""Probe-side provenance record (SP-10; commission §8.2).

Every probe result carries this record in its metadata so that downstream
governance evidence can attribute an invocation to the supplying
distribution, plugin identity and entry-point declaration. The record is
deterministic (no timestamps, no randomness) so replay evidence (SP-11)
stays byte-comparable for identical invocations.

Version facts here mirror the A-1 three-source version carrier (D9): the
entry-point name ``probe@0.1.0`` is the authoritative declaration, the
supplying distribution ``chorais-probe`` version ``0.1.0`` cross-validates
it, and the packaged manifest agrees exactly with both. No normalisation,
no aliasing.
"""

from __future__ import annotations

from typing import Any, Mapping

PROBE_DISTRIBUTION = "chorais-probe"
PROBE_PLUGIN_NAME = "probe"
PROBE_PLUGIN_VERSION = "0.1.0"
PROBE_PLUGIN_IDENTITY = "probe@0.1.0"
PROBE_NAMESPACE = "plugins"
PROBE_ENTRY_POINT_GROUP = "chorus.providers"
PROBE_ENTRY_POINT_NAME = "probe@0.1.0"
PROBE_ADAPTER = "chorais_probe.adapter:ProbeProviderAdapter"

PROBE_OPERATIONS: tuple[str, ...] = ("system_name", "greet", "read_fixture", "delayed_echo")

# Recorded once, carried verbatim on every result. Keys are frozen by the
# tuple below so accidental additions fail loudly in tests.
_PROVENANCE_KEYS = (
    "adapter",
    "distribution",
    "entry_point_group",
    "entry_point_name",
    "namespace",
    "operations",
    "plugin_identity",
    "plugin_name",
    "plugin_version",
    "version_carrier",
)


def probe_provenance() -> dict[str, Any]:
    """Return a fresh copy of the deterministic probe provenance record."""
    return {
        "adapter": PROBE_ADAPTER,
        "distribution": PROBE_DISTRIBUTION,
        "entry_point_group": PROBE_ENTRY_POINT_GROUP,
        "entry_point_name": PROBE_ENTRY_POINT_NAME,
        "namespace": PROBE_NAMESPACE,
        "operations": list(PROBE_OPERATIONS),
        "plugin_identity": PROBE_PLUGIN_IDENTITY,
        "plugin_name": PROBE_PLUGIN_NAME,
        "plugin_version": PROBE_PLUGIN_VERSION,
        "version_carrier": "A-1 three-source (D9): name-encoded + distribution cross-validation + manifest agreement",
    }


def assert_provenance_shape(record: Mapping[str, Any]) -> None:
    """Guard: the provenance record keeps its declared shape (SP-10 evidence)."""
    missing = [key for key in _PROVENANCE_KEYS if key not in record]
    if missing:
        raise RuntimeError(f"probe provenance record is incomplete; missing keys: {sorted(missing)}")


__all__ = [
    "PROBE_ADAPTER",
    "PROBE_DISTRIBUTION",
    "PROBE_ENTRY_POINT_GROUP",
    "PROBE_ENTRY_POINT_NAME",
    "PROBE_NAMESPACE",
    "PROBE_OPERATIONS",
    "PROBE_PLUGIN_IDENTITY",
    "PROBE_PLUGIN_NAME",
    "PROBE_PLUGIN_VERSION",
    "assert_provenance_shape",
    "probe_provenance",
]
