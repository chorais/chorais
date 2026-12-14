"""WS-4 XM8 Re-Freeze — re-pin script (evidence artefact).

Executed 2026-12-13 under authority act
AUTHORITY-CHORAIS-MVP-ER-01-WS4-XM8-CONSOLIDATED-REFREEZE-01 (recorded at
.fugue/history/CHORAIS-MVP-ER/programme-history/), directed by
AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-DISPOSITION-01 (§7 XM8 Preservation,
§11 Recording Direction) as the mandatory WS-4 closure condition, on the
evidence basis of the WS-4 freeze ledger (WS4-FREEZE-DIGEST-LEDGER-01.md),
the re-freeze preparation report (WS4-D7-XM8-REFREEZE-PREPARATION-01.md)
and the corrected implementation phase (WS4-CD1..CD7).

Boundaries honoured (FCQR XM8-REFREEZE-EXECUTION-01 precedent,
xm8-refreeze-script.py; HITL-3 Batch-P p7 precedent):
- Membership is validated, never expanded: the 397 existing entries are
  checked; exactly the three authorised WS-4 surfaces are re-pinned.
  chorais/runtime/parallel_coordinator.py remains OUTSIDE manifest
  membership (closure disposition §7.2) and is tracked through the WS-4
  freeze ledger only.
- No prunes: all pinned files exist on disk; no entry is added or removed.
- version ("X.M.8"), status ("locked") and locked_surfaces are asserted
  unchanged (the lockdown test pins them; no epoch advancement is
  authorised by the re-freeze act).
- The manifest is updated rather than replaced; the correction is LOUD:
  before-copy, re-pin map, and post-freeze validation captures are
  preserved under tests/results/CHORAIS-MVP-ER/WS4-XM8-REFREEZE-EXECUTION-01/.
- tests/mvp/test_xm8_lockdown.py embeds no hashes (the comparative hashes
  live in the manifest itself); no test-file edit is needed or performed.
- Precondition (re-freeze act §4): every re-pinned digest is recomputed
  from disk and asserted equal to the authorised final digest; the live
  manifest digest is asserted equal to the recorded pre-freeze digest.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
MANIFEST_PATH = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"
BEFORE_COPY = (
    ROOT / "tests" / "results" / "CHORAIS-MVP-ER" / "WS4-XM8-REFREEZE-EXECUTION-01"
    / "ws4-xm8-lockdown-manifest-before-refreeze.json"
)

OLD_MANIFEST_DIGEST = "6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e"

# Re-freeze act §1: the authorised re-pin set, with authorised original
# (manifest) and final (on-disk) digests. Recomputed values must match.
AUTHORISED_REPINS = {
    "chorais/runtime/stage_executor.py": {  # ledger F2
        "from": "7168be3c06261aea761bbf3309c98bf7c45e1d16f9bedb81350e9cd340605b87",
        "to": "ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174",
    },
    "chorais/runtime/runtime_loop.py": {  # ledger F3/F3c
        "from": "ce81f2a15e8cb68b01a39e4bc916c2ec4eecf26aa4e17587260ba6e59c9e3b01",
        "to": "c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9",
    },
    "chorais/scena/ast.py": {  # ledger F4/F4b
        "from": "503ff1704ff71adc929fa5df2c5a1aeb49dbe8fce4fce8d983869c0e9d2ffbc5",
        "to": "e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331",
    },
}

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
assert before_digest == OLD_MANIFEST_DIGEST, "live manifest does not match the recorded pre-freeze digest — aborting"
assert before_digest == sha256_of(BEFORE_COPY), "live manifest drifted from the captured before-copy"

assert manifest["version"] == "X.M.8", "version must remain X.M.8"
assert manifest["status"] == "locked", "status must remain locked"
assert manifest["locked_surfaces"] == EXPECTED_LOCKED_SURFACES, "locked_surfaces must remain unchanged"

files = manifest["files"]
membership_count = len(files)
assert membership_count == 397, f"membership expected 397, found {membership_count}"

# Recompute every pinned digest from disk; the drift set must be exactly
# the authorised three, and each recomputed pair must match the act.
observed_drift = {}
for rel_path, expected_hash in files.items():
    path = ROOT / rel_path
    assert path.is_file(), f"missing locked file without authorisation: {rel_path}"
    live_hash = sha256_of(path)
    if live_hash != expected_hash:
        observed_drift[rel_path] = {"from": expected_hash, "to": live_hash}

assert sorted(observed_drift) == sorted(AUTHORISED_REPINS), (
    f"drift set must be exactly the three authorised WS-4 surfaces; found {sorted(observed_drift)}"
)
for rel_path, pair in AUTHORISED_REPINS.items():
    observed = observed_drift[rel_path]
    assert observed["from"] == pair["from"], f"{rel_path}: manifest digest does not match the authorised original"
    assert observed["to"] == pair["to"], f"{rel_path}: on-disk digest does not match the authorised final digest"

for rel_path, pair in AUTHORISED_REPINS.items():
    files[rel_path] = pair["to"]

manifest["rebaseline"]["ws4_xm8_consolidated_refreeze_01"] = {
    "date": "2026-12-13",
    "authority": (
        "AUTHORITY-CHORAIS-MVP-ER-01-WS4-XM8-CONSOLIDATED-REFREEZE-01, executed under "
        "AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-DISPOSITION-01 (§7 XM8 Preservation, §11 Recording Direction)"
    ),
    "old_digest": OLD_MANIFEST_DIGEST,
    "re_pinned": {rel: dict(pair) for rel, pair in sorted(AUTHORISED_REPINS.items())},
    "freeze_note": (
        "WS-4 Consolidated XM8 Re-freeze (2026-12-13; authority act "
        "AUTHORITY-CHORAIS-MVP-ER-01-WS4-XM8-CONSOLIDATED-REFREEZE-01, executed under the WS-4 closure "
        "disposition as its mandatory preservation condition): the three WS-4-pinned surfaces — "
        "chorais/runtime/stage_executor.py (F2, parallel stage execution), chorais/runtime/runtime_loop.py "
        "(F3/F3c, parallel consumption + corrective wait validation, partial/freeze consumption, flush-locus "
        "carriage and StrategyError fixes) and chorais/scena/ast.py (F4/F4b, Level-I qualifier carriage) — "
        "are re-pinned to their authorised final digests, each attributed through the WS-4 freeze-digest "
        "ledger chains (WS4-FREEZE-DIGEST-LEDGER-01.md §2/§3/§7) to authorised WS-4 implementation and "
        "corrective work accepted by AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-DISPOSITION-01. Drift was "
        "surfaced loudly at every posture capture since the WS-4 implementation (3 attributed subtest "
        "failures, never silently corrected); this freeze is the loud recorded correction event. Membership "
        "is unchanged at 397: no entry added or removed; chorais/runtime/parallel_coordinator.py remains "
        "outside manifest membership per closure disposition §7.2, tracked through the WS-4 freeze ledger "
        "only. Version remains X.M.8, status remains locked, locked_surfaces and epochs unchanged (no epoch "
        "advancement authorised). The manifest was updated rather than replaced. The pre-freeze manifest "
        "digest is preserved in this ledger; governance records citing it are superseded by citation, never "
        "historical edit. XM8 remains authoritative."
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
assert after_digest != OLD_MANIFEST_DIGEST, "digest must change across the re-freeze"

print(json.dumps({
    "membership_before": membership_count,
    "membership_after": len(files),
    "membership_never_expanded": True,
    "pruned_deleted_pinned": [],
    "re_pinned_count": len(AUTHORISED_REPINS),
    "re_pinned": AUTHORISED_REPINS,
    "manifest_digest_before": before_digest,
    "manifest_digest_after": after_digest,
    "digest_stable_on_reread": True,
    "live_hash_snapshots_stable": True,
    "epochs_unchanged": True,
    "coordinator_membership_excluded": True,
}, indent=2))
