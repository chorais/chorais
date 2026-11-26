"""Evidence script B — Items 1 and 7 (CLI `chorais registry inspect` + inspector-substrate proof).

Run: .venv/bin/python .fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_b_inspector.py
(working directory: repo root). Read-only against the code tree; instrumentation is in-process
monkeypatching that is discarded on exit.
"""

from __future__ import annotations

import json
import sys
import warnings
from pathlib import Path

import chorais
from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.discovery import RuntimeRegistryHubBuilder
from chorais.registry.base_registry import BaseCategoryRegistry
from chorais.governor.registry import GovernorRegistry
from chorais.ingress.registry import IngressRegistry

print(f"python: {sys.version.split()[0]}  package: {chorais.__file__}")

# ---------------------------------------------------------------------------
# Part 1 — in-process replay of the `chorais registry inspect` CLI handler
# (chorais/cli/main.py:1312-1332 -> chorais/cli/registry_loader.load_registry)
# with get_registry instrumentation to record the actual code path executed.
# ---------------------------------------------------------------------------

from chorais.cli.registry_loader import load_registry

calls: list[str] = []
built_hubs: list[RuntimeRegistryHub] = []

_original_get_registry = RuntimeRegistryHub.get_registry
_original_builder_build = RuntimeRegistryHubBuilder.build


def _recording_get_registry(self, category: str):
    calls.append(category)
    return _original_get_registry(self, category)


def _recording_build(self):
    hub = _original_builder_build(self)
    built_hubs.append(hub)
    return hub


RuntimeRegistryHub.get_registry = _recording_get_registry
RuntimeRegistryHubBuilder.build = _recording_build

try:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        loader = load_registry(workspace_roots=[str(Path.cwd())])
    print("\n[PART 1] in-process replay of CLI 'registry inspect' handler path")
    print("warnings emitted during load():", [str(w.message)[:90] for w in caught])
    print("hubs built during load():", len(built_hubs))
    print("get_registry categories resolved by the loader:", sorted(set(calls)),
          f"({len(calls)} calls)")
    hub = built_hubs[0]
    print("loader hub type:", type(hub).__module__ + "." + type(hub).__name__)
    print("loader.get_summary():", json.dumps(loader.get_summary(), sort_keys=True))
    print("total entries extracted by inspector path:", len(loader.get_all_entries()))
finally:
    RuntimeRegistryHub.get_registry = _original_get_registry
    RuntimeRegistryHubBuilder.build = _original_builder_build

# Inspector substrate assertions on the hub the inspector built:
print("\n[ITEM 7a] substrate assertions on the inspector-built hub")
assert isinstance(hub, RuntimeRegistryHub)
for category in sorted(set(calls)):
    reg = hub.get_registry(category)
    assert isinstance(reg, BaseCategoryRegistry), (category, type(reg))
    print(f"  hub.get_registry({category!r}) -> {type(reg).__module__}.{type(reg).__name__} "
          f"(BaseCategoryRegistry subclass: {issubclass(type(reg), BaseCategoryRegistry)})")
# The loader's extraction loop (registry_loader.py:245-268) iterates 9 categories;
# ingress/governors are not in that list, so dormant neutralised accessors are never reached.
print("  loader extraction categories (registry_loader.py:245-255) exclude ingress/governors:",
      "ingress" not in calls and "governors" not in calls)

# ---------------------------------------------------------------------------
# Part 2 — the same inspector hub-consumption surface resolves the reconciled
# dormant registries when they are present (builder `with_registry` route,
# the surface a populated runtime workspace would use).
# ---------------------------------------------------------------------------

print("\n[ITEM 7b] inspector consumption surface with dormant categories present")
ing = IngressRegistry()
gov = GovernorRegistry()
ing.register("inspected-ingress", type("B", (), {"capabilities": lambda self: __import__(
    "chorais.ingress.models", fromlist=["IngressBackendCapabilities"]).IngressBackendCapabilities()})())
gov.register_backend("inspected-governor", _EphemeralGov := type(
    "G",
    (),
    {
        "evaluate_token_budget": lambda self, u, b: None,
        "evaluate_concurrency": lambda self, c, l: None,
        "evaluate_rate_limit": lambda self, n, l: None,
        "capabilities": lambda self: __import__(
            "chorais.governor.models", fromlist=["GovernorBackendCapabilities"]).GovernorBackendCapabilities(),
    },
)())

inspector_hub = (
    RuntimeRegistryHubBuilder()
    .with_registry("ingress", ing)
    .with_registry("governors", gov)
    .build()
)

assert isinstance(inspector_hub.ingress, IngressRegistry)
assert isinstance(inspector_hub.governors, GovernorRegistry)
assert issubclass(IngressRegistry, BaseCategoryRegistry)
assert issubclass(GovernorRegistry, BaseCategoryRegistry)
assert inspector_hub.get_registry("ingress") is inspector_hub.ingress
assert inspector_hub.get_registry("governors") is inspector_hub.governors
print("  inspector_hub.ingress is IngressRegistry:", isinstance(inspector_hub.ingress, IngressRegistry))
print("  inspector_hub.governors is GovernorRegistry:", isinstance(inspector_hub.governors, GovernorRegistry))
print("  issubclass(IngressRegistry, BaseCategoryRegistry):", issubclass(IngressRegistry, BaseCategoryRegistry))
print("  issubclass(GovernorRegistry, BaseCategoryRegistry):", issubclass(GovernorRegistry, BaseCategoryRegistry))
print("  identity: get_registry('ingress') is hub.ingress ->",
      inspector_hub.get_registry("ingress") is inspector_hub.ingress)
print("  identity: get_registry('governors') is hub.governors ->",
      inspector_hub.get_registry("governors") is inspector_hub.governors)
print("  facade: resolve_ingress_backend('inspected-ingress') ->",
      type(inspector_hub.resolve_ingress_backend("inspected-ingress")).__name__)
print("  facade: resolve_governor_backend('inspected-governor') ->",
      type(inspector_hub.resolve_governor_backend("inspected-governor")).__name__)
for attr in ("get_entry", "iter_entries", "get_metadata_extensions", "get_capabilities", "attach_diagnostic"):
    assert getattr(IngressRegistry, attr) is None and getattr(GovernorRegistry, attr) is None
print("  neutralised accessors are None on both dormant classes: OK")

# ---------------------------------------------------------------------------
# Part 3 — RegistryInspector (chorais/cli/registry_inspector.py) exercised
# directly with state derived from the reconciled substrate.
# ---------------------------------------------------------------------------

print("\n[PART 3] RegistryInspector.inspect_local_registry on substrate-derived state")
from chorais.cli.registry_inspector import RegistryInspector

registry_state = {
    "partitions": {
        "ingress": {
            "consistency_status": "consistent",
            "entries": {
                "inspected-ingress": {
                    "value": {"type": "EphemeralIngressBackend"},
                    "trust_rank": 1.0,
                    "governance_posture": "canonical",
                }
            },
        },
        "governors": {
            "consistency_status": "consistent",
            "entries": {
                "inspected-governor": {
                    "value": {"type": "GovernorBackend instance"},
                    "trust_rank": 1.0,
                    "governance_posture": "canonical",
                }
            },
        },
    }
}
inspector = RegistryInspector(registry_state=registry_state)
local_view = inspector.inspect_local_registry()
print(json.dumps(local_view, indent=2, sort_keys=True))
assert local_view["registry_type"] == "local"
assert local_view["partition_count"] == 2
assert local_view["total_entries"] == 2

print("\nSCRIPT B: ALL ASSERTIONS PASSED")
