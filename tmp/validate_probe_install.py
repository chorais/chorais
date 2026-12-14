"""CS-P1 real-installation validation: the A-1 three-source carrier against
real importlib.metadata discovery and the canonical RegistryExtensionLoader.

Run with the built chorais-probe wheel installed at /tmp/probe-target
(via PYTHONPATH). Not part of the test suite; validation evidence only.
"""

from __future__ import annotations

import importlib.metadata

from chorais.execution.admission import RegistryExtensionLoader

# --- Source 1 + Source 2: real entry-point discovery -----------------------
eps = importlib.metadata.entry_points(group="chorus.providers")
names = sorted(ep.name for ep in eps)
print("declared entry points:", names)
assert names == ["probe@0.1.0"], names
ep = next(ep for ep in eps)
assert ep.dist is not None
print("distribution:", ep.dist.name, ep.dist.version)
assert ep.dist.name == "chorais-probe"
assert ep.dist.version == "0.1.0"

# --- Canonical admission through the real loader ---------------------------
loader = RegistryExtensionLoader()
loader.ingest_entry_points()
print("admitted providers:", sorted(loader.providers))
print("entry_point_versions:", dict(loader.entry_point_versions))
print("load_errors:", loader.load_errors)
assert "probe@0.1.0" in loader.providers
assert loader.entry_point_versions["probe@0.1.0"] == "0.1.0"
assert not loader.load_errors, loader.load_errors
errors = [d for d in loader.boundary_diagnostics if d.get("severity") == "error"]
assert not errors, errors

adapter = loader.providers["probe@0.1.0"]

# --- R3 leg: the admitted adapter executes through its declared contract ---
result = adapter.invoke(
    type("R", (), {
        "provider_name": "probe",
        "model_name": None,
        "parameters": {"operation": "greet", "arguments": {"value": "canonical-admission"}},
        "metadata": {},
    })()
)
print("greet output:", result.output_text)
assert result.output_text == "Hello canonical-admission"

probe_result = adapter.invoke(
    type("R", (), {
        "provider_name": "probe",
        "model_name": None,
        "parameters": {"operation": "system_name"},
        "metadata": {},
    })()
)
print("system_name output:", probe_result.output_text.strip())
assert probe_result.output_text.strip()

fixture_result = adapter.invoke(
    type("R", (), {
        "provider_name": "probe",
        "model_name": None,
        "parameters": {"operation": "read_fixture"},
        "metadata": {},
    })()
)
assert "CHORAIS SYSTEM PROBE FIXTURE" in fixture_result.output_text
print("read_fixture: packaged content returned")

delayed = adapter.invoke(
    type("R", (), {
        "provider_name": "probe",
        "model_name": None,
        "parameters": {"operation": "delayed_echo", "arguments": {"identifier": "inv-9", "delay": 0.05}},
        "metadata": {},
    })()
)
print("delayed_echo output:", delayed.output_text)
assert delayed.output_text == "inv-9"

unknown_failed = False
try:
    adapter.invoke(
        type("R", (), {
            "provider_name": "probe",
            "model_name": None,
            "parameters": {"operation": "no_such_operation"},
            "metadata": {},
        })()
    )
except Exception as exc:  # noqa: BLE001 — the loud failure is the expectation
    unknown_failed = True
    print("unknown operation failed loudly as:", type(exc).__name__, "-", exc)
assert unknown_failed

print("CS-P1 REAL-INSTALL VALIDATION: PASS")
