"""XM8 Re-Freeze for REAL-CHO-04 — PC-4 Addressability Layer And Designation.

Re-pins the lockdown manifest to the post-PC-4 tree state. Boundaries:

- Membership is validated, never expanded: the three edited entries are
  RE-PINNED to their live hashes. No paths were renamed and no new files are
  added to the manifest, so membership count is unchanged (397 -> 397).
  (Disposition: the two new governed modules — chorais/addressability.py and
  chorais/designation.py — are NOT pinned; new-surface pinning is routed to
  the Authority as RQ-D-3 / D-17 §7 A-D-5.)
- The 3 edited entries carry PC-4 reconciliation edits only: token-set
  re-sourcing from the frozen designation registry (behaviour-identical:
  the trusted-authority allowlist now IS the declared legacy-bootstrap
  designation set) and legacy-bootstrap labelling comments at the two
  synthetic ``registry-hub`` sites in the runtime hub builder.
- version ("X.M.8"), status ("locked") and locked_surfaces are asserted
  unchanged.
- The correction is LOUD: a rebaseline ledger entry is recorded.
- Trust classification outcomes are byte-identical (validated in
  D-REAL-CHO-19): zero behavioural delta from the re-sourcing.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
MANIFEST_PATH = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"

EDITED = [
    "chorais/admission_security_gate.py",
    "chorais/scena/execution_envelope.py",
    "chorais/execution/admission.py",
]


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

assert manifest["version"] == "X.M.8", "version must remain X.M.8"
assert manifest["status"] == "locked", "status must remain locked"
assert len(manifest["files"]) == 397, f"membership expected 397, found {len(manifest['files'])}"

mismatched = []
for rel_path, expected_hash in manifest["files"].items():
    path = ROOT / rel_path
    if not path.is_file() or sha256_of(path) != expected_hash:
        mismatched.append(rel_path)

assert sorted(mismatched) == sorted(EDITED), (
    f"mismatched set must be exactly the PC-4 edited entries; found: {sorted(mismatched)}"
)
print(f"re-pinning {len(mismatched)} edited entries")

for rel_path in mismatched:
    manifest["files"][rel_path] = sha256_of(ROOT / rel_path)

manifest["rebaseline"]["real_cho_04_addressability_refreeze"] = {
    "date": "2026-11-26",
    "authority": "REAL-CHO-04 commission (PC-4 Addressability Layer And Designation) under the REGISTRY-ARCHITECTURE programme",
    "freeze_note": (
        "PC-4 reconciliation re-freeze (2026-11-26; REAL-CHO-04 commission, D-CON-3 "
        "conformance pathway, doctrine ADR-0152 Registry Addressability model): 3 edited "
        "entries re-pinned to the post-reconciliation tree state — "
        "chorais/admission_security_gate.py and chorais/scena/execution_envelope.py "
        "(trusted-authority allowlist token sets re-sourced from the frozen declared "
        "designation registry, chorais.designation.LEGACY_BOOTSTRAP_DESIGNATION_TOKENS; "
        "classification predicates, inputs, and outcomes byte-identical per determination "
        "V-C3/U-4) and chorais/execution/admission.py (legacy-bootstrap labelling comments "
        "at the two synthetic registry-hub sites; tokens retained unchanged). No renames, "
        "no membership change (397 -> 397); new governed modules "
        "(chorais/addressability.py, chorais/designation.py) are NOT pinned — new-surface "
        "pinning routed to Authority (RQ-D-3). Version remains X.M.8 and status remains "
        "locked; locked_surfaces unchanged (no epoch advancement)."
    ),
    "re_pinned_count": len(mismatched),
}

# Validate post-freeze state.
for rel_path, expected_hash in manifest["files"].items():
    path = ROOT / rel_path
    assert path.is_file(), f"missing locked file after refreeze: {rel_path}"
    assert sha256_of(path) == expected_hash, f"hash mismatch after refreeze: {rel_path}"

assert len(manifest["files"]) == 397, "membership must remain 397"

MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"manifest re-frozen: {len(manifest['files'])} entries; {MANIFEST_PATH}")
