"""Evidence script C — Item 8 (retired adapter execution impossibility).

Run: .venv/bin/python .fugue/work/REGISTRY-ARCHITECTURE/RVR-REAL-CHO-01/scripts/evidence_c_impossibility.py
(working directory: repo root). Read-only against the code tree.
"""

from __future__ import annotations

import importlib
import json
import subprocess
import sys
import sysconfig
from pathlib import Path

print(f"python: {sys.version.split()[0]}")

REPO = Path.cwd()

# (1) The retired orphan module must not exist on disk.
retired_path = REPO / "chorais/execution/registry_entry_boundary_adapter.py"
retired_pyc = REPO / "chorais/execution/__pycache__/registry_entry_boundary_adapter"
print("\n[1] retired module on disk?")
print("    chorais/execution/registry_entry_boundary_adapter.py exists:", retired_path.exists())
print("    stale __pycache__ artefacts:", sorted(p.name for p in retired_pyc.parent.glob("registry_entry_boundary_adapter*")) if retired_pyc.parent.exists() else "(no __pycache__)")

# (2) Import must fail with ModuleNotFoundError.
print("\n[2] import of retired module must raise ModuleNotFoundError")
try:
    importlib.import_module("chorais.execution.registry_entry_boundary_adapter")
except ModuleNotFoundError as exc:
    print("    importlib.import_module('chorais.execution.registry_entry_boundary_adapter') ->",
          type(exc).__name__, "-", exc)
    result = "ModuleNotFoundError"
except Exception as exc:  # pragma: no cover
    result = type(exc).__name__ + ": " + str(exc)
    print("    unexpected:", result)
else:
    result = "IMPORT SUCCEEDED (IMPOSSIBILITY VIOLATION)"
    print("    ", result)
assert result == "ModuleNotFoundError", result

# (2b) Also prove stale bytecode cannot resurrect it: the retired module would
# compile into chorais/execution/__pycache__/ — no artefact may exist there.
# (The root-level chorais/__pycache__/registry_entry_boundary_adapter*.pyc belongs
# to the RETAINED root adapter and is expected to exist.)
exec_pycache = REPO / "chorais/execution/__pycache__"
pyc_hits = [str(p) for p in exec_pycache.glob("registry_entry_boundary_adapter*.pyc")] if exec_pycache.exists() else []
print("    .pyc artefacts for retired module under chorais/execution/__pycache__/:", pyc_hits or "none")
assert not pyc_hits
root_pyc = [str(p) for p in (REPO / "chorais/__pycache__").glob("registry_entry_boundary_adapter*.pyc")]
print("    (retained root adapter .pyc present, expected):", root_pyc)

# (3) The retained root-level adapter must still import and expose its surface.
print("\n[3] retained root-level adapter still importable")
root_adapter = importlib.import_module("chorais.registry_entry_boundary_adapter")
print("    importlib.import_module('chorais.registry_entry_boundary_adapter') ->",
      type(root_adapter).__module__ + "." + type(root_adapter).__name__,
      "| file:", getattr(root_adapter, "__file__", None))
print("    public names:", sorted(n for n in getattr(root_adapter, "__all__", dir(root_adapter)) if not n.startswith("_"))[:20])

# (4) Live-tree reference scan: zero references to the retired module path under
# the live code trees (chorais/, sutarti/, tests/, contracts/) and repo config.
# archive/ (retired RET-1 estate copies) and .fugue/ (this evidence) are out of scope.
print("\n[4] live-tree reference scan (chorais.execution.registry_entry_boundary_adapter)")
scan = subprocess.run(
    ["grep", "-rn", "--include=*.py", "--include=*.toml", "--include=*.cfg", "--include=*.ini",
     "execution.registry_entry_boundary_adapter",
     str(REPO / "chorais"), str(REPO / "sutarti"), str(REPO / "tests"), str(REPO / "contracts"),
     str(REPO / "pyproject.toml")],
    capture_output=True, text=True,
)
matches = [l for l in scan.stdout.splitlines() if "__pycache__" not in l]
print("    exit:", scan.returncode, "| matches (excluding __pycache__):")
print("\n".join("    " + l for l in matches) or "    (none)")
assert not matches, "expected zero live references"

# (4c) For the record: retired-estate (archive/) copies may still reference the
# retired name — documented as out of scope, not live.
scan_arch = subprocess.run(
    ["grep", "-rln", "--include=*.py", "execution.registry_entry_boundary_adapter", str(REPO / "archive")],
    capture_output=True, text=True,
)
arch_hits = [l for l in scan_arch.stdout.splitlines() if l.strip()]
print("    archive/ (retired RET-1 estate) files referencing the retired name (out of scope):",
        len(arch_hits))

# (4b) Broader scan: any reference to the bare module name at all, for the record.
scan2 = subprocess.run(
    ["grep", "-rn", "--include=*.py", "--include=*.toml", "--include=*.cfg", "--include=*.ini",
     "registry_entry_boundary_adapter", str(REPO / "chorais"), str(REPO / "sutarti"), str(REPO / "tests")],
    capture_output=True, text=True,
)
lines = [l for l in scan2.stdout.splitlines() if "__pycache__" not in l]
print("\n[4b] bare-name references under chorais/ sutarti/ tests/ (excluding __pycache__):")
print("\n".join("    " + l for l in lines) or "    (none)")

# (5) sys.modules hygiene: nothing pre-registered under the retired name.
print("\n[5] sys.modules hygiene")
print("    'chorais.execution.registry_entry_boundary_adapter' in sys.modules:",
      "chorais.execution.registry_entry_boundary_adapter" in sys.modules)

print("\nSCRIPT C: ALL ASSERTIONS PASSED")
