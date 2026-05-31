from __future__ import annotations

from importlib import import_module

from . import (
    API_SURFACE_VERSION,
    DefaultProviderAdapter,
    DefaultToolInvoker,
    IntrinsicWorkspaceAdapter,
    PersonaRuntimeContext,
    ProviderBackedWorkspaceAdapter,
)

__all__ = [
    "API_SURFACE_VERSION",
    "PersonaRuntimeContext",
    "DefaultToolInvoker",
    "DefaultProviderAdapter",
    "IntrinsicWorkspaceAdapter",
    "ProviderBackedWorkspaceAdapter",
]

# Optional aliases are exported only when already available on the frozen runtime root.
_runtime_root = import_module("chorais.runtime")
for _optional_symbol in ("run_scena", "load_scena"):
    _value = getattr(_runtime_root, _optional_symbol, None)
    if callable(_value):
        globals()[_optional_symbol] = _value
        __all__.append(_optional_symbol)
