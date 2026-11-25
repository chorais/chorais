"""XM8 Re-Freeze — re-pin script (evidence artefact).

Executed 2026-11-25 under authority determination AD-XM8-REFREEZE-01
(Outcome A: REFREEZE NOW), on the evidence basis of
XM8-REFREEZE-REVIEW-01 (2026-11-25), which consumed the deferral chain
WU-3E §3.5 → ECOS §E3 → ALPHA-DEMO §A4 → ALPHA-DEMO:4 F-5 → FCQR
DA-FC-17 (Priority 0) and confirmed all original deferral reasons
resolved.

Boundaries honoured (P7 precedent, p7-refreeze-script.py):
- Membership is validated, never expanded: the 403 existing entries are
  re-pinned to the current accepted tree state. Five entries whose
  pinned files no longer exist on disk (deleted by accepted commits:
  3 x `chorais/execution/x9_enforcement_*` in the DEMO-ALIGNMENT X9
  realignment; 2 x `chorais/scena/{compiled,expanded}.py` in the ECOS-A
  RET-1 retirement) are PRUNED with a recorded reason — removal is not
  expansion, and the historical `pruned` rebaseline-key precedent
  applies. Membership becomes 398.
- version ("X.M.8"), status ("locked") and locked_surfaces are asserted
  unchanged (the lockdown test pins them; no epoch advancement is
  authorised by AD-XM8-REFREEZE-01).
- The manifest is updated rather than replaced; the correction is LOUD:
  before-copy, re-pin map, pruned-deleted ledger, and post-freeze
  validation captures are preserved under
  tests/results/FCQR/XM8-REFREEZE-EXECUTION-01/.
- tests/mvp/test_xm8_lockdown.py embeds no hashes (the comparative
  hashes live in the manifest itself); no test-file edit is needed or
  performed.
- The historical frozen digest 72586f2b8f29d366dfcd8aa7b3124073ee8faaf4
  d2ca0a16b8642acaada328c6 is preserved in this record and in the
  manifest's rebaseline ledger; citation-based supersession (never
  historical edits) applies across the governance corpus per the
  execution record.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
MANIFEST_PATH = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"
BEFORE_COPY = (
    ROOT / "tests" / "results" / "FCQR" / "XM8-REFREEZE-EXECUTION-01"
    / "xm8-lockdown-manifest-before-refreeze.json"
)

OLD_DIGEST = "72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6"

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

PRUNE_REASONS = {
    "chorais/execution/x9_enforcement_conformance_report.py":
        "file removed by accepted DEMO-ALIGNMENT X9 enforcement realignment work (commit a212ec26, 2026-11-24)",
    "chorais/execution/x9_enforcement_contract.py":
        "file removed by accepted DEMO-ALIGNMENT X9 enforcement realignment work (commit a212ec26, 2026-11-24)",
    "chorais/execution/x9_enforcement_runtime.py":
        "file removed by accepted DEMO-ALIGNMENT X9 enforcement realignment work (commit a212ec26, 2026-11-24)",
    "chorais/scena/compiled.py":
        "file removed by accepted ECOS-A RET-1 retirement (commit 91636a6f, 2026-10-21)",
    "chorais/scena/expanded.py":
        "file removed by accepted ECOS-A RET-1 retirement (commit 91636a6f, 2026-10-21)",
}


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
before_digest = sha256_of(MANIFEST_PATH)
assert before_digest == OLD_DIGEST, "live manifest does not match the frozen digest — aborting"
assert before_digest == sha256_of(BEFORE_COPY), "live manifest drifted from the captured before-copy"

assert manifest["version"] == "X.M.8", "version must remain X.M.8"
assert manifest["status"] == "locked", "status must remain locked"
assert manifest["locked_surfaces"] == EXPECTED_LOCKED_SURFACES, "locked_surfaces must remain unchanged"

files = manifest["files"]
membership_count = len(files)
assert membership_count == 403, f"membership expected 403, found {membership_count}"

missing = []
re_pinned = {}
for rel_path, expected_hash in files.items():
    path = ROOT / rel_path
    if not path.is_file():
        assert rel_path in PRUNE_REASONS, f"missing locked file without a recorded prune reason: {rel_path}"
        missing.append(rel_path)
        continue
    live_hash = sha256_of(path)
    if live_hash != expected_hash:
        re_pinned[rel_path] = {"from": expected_hash, "to": live_hash}

assert sorted(missing) == sorted(PRUNE_REASONS), "prune set must exactly match the five recorded deleted-pinned entries"

for rel_path in missing:
    del files[rel_path]

for rel_path, pair in re_pinned.items():
    files[rel_path] = pair["to"]

manifest["rebaseline"]["ad_xm8_refreeze_01"] = {
    "date": "2026-11-25",
    "authority": "AD-XM8-REFREEZE-01 (Outcome A: REFREEZE NOW) on the evidence of XM8-REFREEZE-REVIEW-01",
    "old_digest": OLD_DIGEST,
    "pruned_deleted_pinned": {rel: PRUNE_REASONS[rel] for rel in sorted(missing)},
    "freeze_note": (
        "XM8 Re-Freeze (2026-11-25; authority determination AD-XM8-REFREEZE-01, Outcome A "
        "REFREEZE NOW, on the evidence of XM8-REFREEZE-REVIEW-01; FCQR concern DA-FC-17): the "
        "re-freeze event deferred since the WU-3E authority ruling of 2026-10-16 executed at the "
        "arrived closure-window destination under FCQR successor governance. The 398 surviving "
        "entries are re-pinned to the current accepted tree state — drift accumulated across "
        "ECOS-A..C (WU-3D convergence, scena family, RET-1), ECOS-E/F (memory/providers), "
        "ALPHA-DEMO:1-4 (demo plumbing, goldens) and DEMO-ALIGNMENT AL:1-5 (WP-2/WP-3, X9 "
        "realignment), all committed and accepted work of closed programmes. Membership is "
        "REDUCED 403 -> 398 solely by pruning the five entries whose pinned files were removed "
        "by accepted commits (3 x X9 enforcement realignment; 2 x RET-1 scena retirement), each "
        "with a recorded reason; no entry was added; epochs and locked_surfaces are unchanged "
        "(no epoch advancement authorised); version remains X.M.8 and status remains locked. "
        "The manifest was updated rather than replaced. The drift was surfaced loudly at every "
        "posture capture since 2026-10-16 (97 subtest failures at the 2026-11-25 pre-freeze "
        "census, never silently corrected); this freeze is the loud recorded correction event. "
        "The historical digest 72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6 "
        "is preserved in this ledger; governance records citing it are superseded by citation, "
        "never historical edit. XM8 remains authoritative."
    ),
}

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
assert after_digest != OLD_DIGEST, "digest must change across the re-freeze"

print(json.dumps({
    "membership_before": membership_count,
    "membership_after": len(files),
    "pruned_deleted_pinned": sorted(missing),
    "re_pinned_count": len(re_pinned),
    "re_pinned": re_pinned,
    "manifest_digest_before": before_digest,
    "manifest_digest_after": after_digest,
    "digest_stable_on_reread": True,
    "live_hash_snapshots_stable": True,
    "epochs_unchanged": True,
    "membership_never_expanded": True,
}, indent=2))
