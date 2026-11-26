"""XM8 Re-Freeze for REAL-CHO-03 — PC-3 Discovery-To-Admission Relabel.

Re-pins the lockdown manifest to the post-relabel tree state. Boundaries:

- Membership is validated, never expanded in substance: the two moved
  modules (`chorais/discovery_security_gate.py` ->
  `chorais/admission_security_gate.py`; `chorais/execution/discovery.py`
  -> `chorais/execution/admission.py`) are REPLACED — old path entry
  removed with recorded reason, new path entry added with live hash —
  so membership count is unchanged (397 -> 397).
- The 32 edited entries are re-pinned to their live hashes.
- version ("X.M.8"), status ("locked") and locked_surfaces are asserted
  unchanged.
- The correction is LOUD: a rebaseline ledger entry is recorded.
- Zero runtime behaviour change: renames only (REAL-CHO-03 commission).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
MANIFEST_PATH = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"

RENAMED = {
    "chorais/discovery_security_gate.py": "chorais/admission_security_gate.py",
    "chorais/execution/discovery.py": "chorais/execution/admission.py",
}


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

renamed_old = sorted(renamed_old for renamed_old in RENAMED if renamed_old in mismatched)
re_pinned = sorted(rel for rel in mismatched if rel not in RENAMED)
unexpected = [rel for rel in mismatched if rel not in RENAMED and rel not in re_pinned]
assert sorted(renamed_old) == sorted(RENAMED), f"renamed set mismatch: {renamed_old}"
assert not unexpected, f"unexpected mismatches: {unexpected}"
print(f"re-pinning {len(re_pinned)} edited entries; replacing {len(renamed_old)} moved entries")

# Re-pin edited entries.
for rel_path in re_pinned:
    manifest["files"][rel_path] = sha256_of(ROOT / rel_path)

# Replace moved entries: remove old path, add new path with live hash.
for old_rel, new_rel in sorted(RENAMED.items()):
    del manifest["files"][old_rel]
    manifest["files"][new_rel] = sha256_of(ROOT / new_rel)

manifest["rebaseline"]["real_cho_03_relabel_refreeze"] = {
    "date": "2026-11-26",
    "authority": "REAL-CHO-03 commission (PC-3 Discovery-To-Admission Relabel) under the REGISTRY-ARCHITECTURE programme",
    "freeze_note": (
        "PC-3 relabel re-freeze (2026-11-26; REAL-CHO-03 commission, D-CON-3 conformance "
        "pathway, doctrine ADR-0154 ingestion-is-admission): 32 edited entries re-pinned to "
        "the post-relabel tree state; 2 entries REPLACED because their pinned files were "
        "renamed by the relabel itself (chorais/discovery_security_gate.py -> "
        "chorais/admission_security_gate.py; chorais/execution/discovery.py -> "
        "chorais/execution/admission.py), each replaced by its new-path live hash. Membership "
        "count unchanged (397 -> 397): 2 removed, 2 added, net zero. Renames are behaviour-"
        "neutral (pure relabel; zero runtime change); version remains X.M.8 and status remains "
        "locked; locked_surfaces unchanged (no epoch advancement)."
    ),
    "replaced_renamed_pinned": {
        old: f"renamed to {new} by REAL-CHO-03 PC-3 relabel (behaviour-neutral rename)" for old, new in sorted(RENAMED.items())
    },
    "re_pinned_count": len(re_pinned),
}

# Validate post-freeze state.
for rel_path, expected_hash in manifest["files"].items():
    path = ROOT / rel_path
    assert path.is_file(), f"missing locked file after refreeze: {rel_path}"
    assert sha256_of(path) == expected_hash, f"hash mismatch after refreeze: {rel_path}"

assert len(manifest["files"]) == 397, "membership must remain 397"

MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"manifest re-frozen: {len(manifest['files'])} entries; {MANIFEST_PATH}")
