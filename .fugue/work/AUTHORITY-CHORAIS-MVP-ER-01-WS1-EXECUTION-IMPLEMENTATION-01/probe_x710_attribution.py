"""X710 attribution probe (AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01).

Test-only probe. Modifies nothing. Demonstrates:

  P1 — the historical X710 synthetic entry point (`demo-provider`, bare name,
       synthetic `ep.version`, no dist) fails the A-1 three-source carrier at
       step 1 (name-encoded version) — the exact authorised contract change.
  P2 — the same synthetic, re-expressed as an A-1-compliant carrier
       (`demo-provider@1.0.0` + `dist.version="1.0.0"`), passes version
       resolution, is admitted under the byte-unchanged strict gate, and
       restores the historical wiring outcome: registered provider + X8701
       shim-lifecycle code + recorded entry-point version.
  P3 — the non-admitted case leaves providers empty and the failure recorded
       as a collected load error (RegistryAdmissionError), not silent.

Run from the repository root:
    python .fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01/probe_x710_attribution.py
"""

from __future__ import annotations

import json
import sys
from types import SimpleNamespace

from chorais.execution.admission import (
    RegistryAdmissionError,
    RegistryExtensionLoader,
    RegistryIdentityVersionError,
    _resolve_entry_point_identity_version,
)


class _FakeEntryPoint:
    """Byte-equivalent to tests/golden/x69_asset_generators.py:414-426."""

    def __init__(self, name: str, value: str) -> None:
        self.name = name
        self.value = value
        self.version = "1.0.0"
        self.provenance_chain = ["workspace", "entry_point_scan"]
        self.signature_status = "signed"
        self.signature_authority = "registry-hub"
        self.signature_revoked = False
        self.signature_expired = False

    def load(self) -> object:
        return object()


def main() -> int:
    results: dict[str, object] = {}

    # P1 — historical fake, current A-1 code: fail-closed at name decoding.
    historical = _FakeEntryPoint("demo-provider", "demo.module:Adapter")
    try:
        _resolve_entry_point_identity_version(historical, subject="plugin")
        results["P1"] = "UNEXPECTED-ADMITTED"
    except RegistryIdentityVersionError as exc:
        results["P1"] = {
            "outcome": "FAIL-CLOSED",
            "exception": type(exc).__name__,
            "message": str(exc),
        }

    # P1b — also fails step 2: no supplying distribution metadata at all.
    results["P1b"] = {
        "has_dist": getattr(historical, "dist", None) is not None,
        "synthetic_ep_version_present": hasattr(historical, "version"),
        "synthetic_ep_version_value": getattr(historical, "version", None),
        "note": (
            "the pre-A-1 single-source carrier (synthetic ep.version) is "
            "present but no longer read by _resolve_entry_point_identity_version"
        ),
    }

    # P2 — A-1-compliant re-expression of the same synthetic.
    compliant = _FakeEntryPoint("demo-provider@1.0.0", "demo.module:Adapter")
    compliant.dist = SimpleNamespace(name="chorais-demo-provider", version="1.0.0")
    resolved = _resolve_entry_point_identity_version(compliant, subject="plugin")
    results["P2_version_resolution"] = {"resolved_version": resolved}

    loader = RegistryExtensionLoader()
    loader._load_entry_point(compliant, "provider", "_providers")
    results["P2_admission"] = {
        "admitted_names": sorted(loader.providers),
        "shim_codes": [d.get("code") for d in loader.shim_diagnostics],
        "boundary_codes": [d.get("code") for d in loader.boundary_diagnostics],
        "load_errors": [
            {"entry_point": e.entry_point, "category": e.category, "cause": type(e.cause).__name__}
            for e in loader.load_errors
        ],
        "entry_point_versions": dict(loader._entry_point_versions),
    }

    # P3 — historical fake through the full loader: collected load error,
    # no registration, no partial state.
    loader_strict = RegistryExtensionLoader()
    loader_strict._load_entry_point(historical, "provider", "_providers")
    results["P3_strict_path"] = {
        "admitted_names": sorted(loader_strict.providers),
        "load_errors": [
            {"entry_point": e.entry_point, "category": e.category, "cause": type(e.cause).__name__}
            for e in loader_strict.load_errors
        ],
        "cause_message": (
            str(loader_strict.load_errors[0].cause) if loader_strict.load_errors else None
        ),
        "no_boundary_diagnostic_for_provider_load_error": (
            # provider-category load errors are collected, not boundary-rendered
            [d.get("code") for d in loader_strict.boundary_diagnostics]
        ),
    }

    print(json.dumps(results, indent=2, default=str))

    # Assertions the report relies on.
    assert results["P1"]["outcome"] == "FAIL-CLOSED"
    assert "declares no version" in results["P1"]["message"]
    assert results["P2_admission"]["admitted_names"] == ["demo-provider@1.0.0"]
    assert results["P2_admission"]["load_errors"] == []
    assert results["P2_version_resolution"]["resolved_version"] == "1.0.0"
    assert results["P3_strict_path"]["admitted_names"] == []
    assert results["P3_strict_path"]["load_errors"][0]["cause"] == "RegistryIdentityVersionError"
    assert results["P3_strict_path"]["no_boundary_diagnostic_for_provider_load_error"] == []
    print("PROBE ASSERTIONS PASSED", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
