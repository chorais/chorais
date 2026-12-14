"""chorais-probe — System Probe reference plugin (WS-1, CS-P1).

Independently installable Chorais plugin declaring the ``chorus.providers``
entry point ``probe@0.1.0``. Implements the four declared System Probe
operations through independent shell subprocesses with fail-closed typed
argument validation. Depends on nothing but the Python standard library and
never imports ``chorais``; the canonical runtime consumes it through the
``ProviderAdapter`` seam.

Authority: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
(ratified CS-B grant, CS-P1; A-1 three-source version carrier, D9).
"""

from chorais_probe.adapter import (
    PROBE_ADAPTER_TARGET,
    PROBE_ENTRY_POINT_DECLARATION,
    ProbeCapabilities,
    ProbeProviderAdapter,
    ProbeResult,
)
from chorais_probe.operations import (
    MAX_DELAY_SECONDS,
    OPERATIONS,
    ProbeExecutionError,
    ProbeOperationError,
)
from chorais_probe.provenance import PROBE_PLUGIN_IDENTITY, probe_provenance

__version__ = "0.1.0"

__all__ = [
    "MAX_DELAY_SECONDS",
    "OPERATIONS",
    "PROBE_ADAPTER_TARGET",
    "PROBE_ENTRY_POINT_DECLARATION",
    "PROBE_PLUGIN_IDENTITY",
    "ProbeCapabilities",
    "ProbeExecutionError",
    "ProbeOperationError",
    "ProbeProviderAdapter",
    "ProbeResult",
    "__version__",
    "probe_provenance",
]
