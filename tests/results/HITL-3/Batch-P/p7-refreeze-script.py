"""P7 HITL-3 Provenance Freeze — re-pin script (evidence artefact).

Executed 2026-10-13 under tech-lead ruling P-R11 (Batch P Work Session 7
Authority), which authorised: review lockdown-manifest contents; review
recorded residuals; re-freeze hashes; update xm8 lockdown test comparative
hashes; update provenance records; verify deterministic artefact state;
validate final manifest membership.

Boundaries honoured:
- Membership is validated, never expanded: the 403 existing entries are
  re-pinned to the current accepted tree state; no entries are added,
  removed, or pruned.
- version ("X.M.8"), status ("locked") and locked_surfaces are asserted
  unchanged (the lockdown test pins them; no epoch advancement is
  authorised by any Batch P ruling).
- The manifest is updated rather than replaced; the correction is LOUD:
  before-copy, re-pin map, and post-freeze validation captures are
  preserved under tests/results/HITL-3/Batch-P/.
- tests/mvp/test_xm8_lockdown.py embeds no hashes (the comparative hashes
  live in the manifest itself); no test-file edit is needed or performed.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
MANIFEST_PATH = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"
BEFORE_COPY = ROOT / "tests" / "results" / "HITL-3" / "Batch-P" / "p7-lockdown-manifest-before-freeze.json"

EXPECTED_LOCKED_SURFACES = {
    "grammar_version": "HITL-3-BATCH-M",
    "ebnf_version": "HITL-3-BATCH-M",
    "ir_version": "HITL-3-BATCH-M",
    "scena_version": "X.M.3",
    "governance_metadata_version": "X.M.3",
    "runtime_surface_version": "X.M.4",
    "documentation_version": "X.M.8",
    "test_corpus_version": "X.M.8",
}


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
before_digest = sha256_of(MANIFEST_PATH)
assert before_digest == sha256_of(BEFORE_COPY), "live manifest drifted from the captured before-copy"

assert manifest["version"] == "X.M.8", "version must remain X.M.8"
assert manifest["status"] == "locked", "status must remain locked"
assert manifest["locked_surfaces"] == EXPECTED_LOCKED_SURFACES, "locked_surfaces must remain unchanged"

files = manifest["files"]
membership_count = len(files)
missing = []
re_pinned = {}
for rel_path, expected_hash in files.items():
    path = ROOT / rel_path
    if not path.is_file():
        missing.append(rel_path)
        continue
    live_hash = sha256_of(path)
    if live_hash != expected_hash:
        re_pinned[rel_path] = {"from": expected_hash, "to": live_hash}

assert not missing, f"missing locked files (membership validation failure): {missing}"

for rel_path, pair in re_pinned.items():
    files[rel_path] = pair["to"]

manifest["rebaseline"]["p7_re_pinned"] = re_pinned
manifest["rebaseline"]["p7_freeze_note"] = (
    "P7 HITL-3 Provenance Freeze (2026-10-13; tech-lead ruling P-R11, Batch P Work "
    "Session 7 Authority): the late-stage provenance freeze scheduled by the xm8 "
    "Scheduling Decision (Work Session 2 authority) executed under P-R11, with the "
    "manifest-owning authority deemed to be the Batch P Tech Lead for P7 execution "
    "only. The stale entries are re-pinned to the current accepted tree state — the "
    "drift accumulated across HITL-3 Batch N/O/P work since the M-era pin "
    "(chorus_executor.py carries the recorded Batch P P1 C1 unfencing and P2 "
    "provider-transport surface changes). Membership is UNCHANGED (403 entries; all "
    "present on disk; no additions and no pruning); epochs and locked_surfaces are "
    "unchanged (no epoch advancement authorised); version remains X.M.8 and status "
    "remains locked. The manifest was updated rather than replaced. The residual was "
    "surfaced at every Batch P P1-P5 posture capture (never silently corrected); this "
    "freeze is the loud recorded correction event and its ratification remains a "
    "Batch P reconciliation act. xm8 remains authoritative."
)

# Deterministic artefact state: re-hash the pinned set twice and require stability.
snapshot_a = {rel: sha256_of(ROOT / rel) for rel in files}
snapshot_b = {rel: sha256_of(ROOT / rel) for rel in files}
assert snapshot_a == snapshot_b, "live-hash snapshots differ across re-hash passes"
assert all(files[rel] == snapshot_a[rel] for rel in files), "manifest diverges from live state after re-pin"

payload = json.dumps(manifest, indent=2, ensure_ascii=True) + "\n"
MANIFEST_PATH.write_text(payload, encoding="utf-8")

after_digest = sha256_of(MANIFEST_PATH)
after_digest_repeat = sha256_of(MANIFEST_PATH)
assert after_digest == after_digest_repeat, "manifest digest unstable across re-reads"

print(json.dumps({
    "membership_count": membership_count,
    "missing_entries": missing,
    "re_pinned_count": len(re_pinned),
    "re_pinned": re_pinned,
    "manifest_digest_before": before_digest,
    "manifest_digest_after": after_digest,
    "digest_stable_on_reread": True,
    "live_hash_snapshots_stable": True,
    "epochs_unchanged": True,
    "membership_unchanged": True,
}, indent=2))