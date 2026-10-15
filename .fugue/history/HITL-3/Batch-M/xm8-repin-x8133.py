#!/usr/bin/env python3
"""XM8 targeted re-pin for the x8133 determinism-hygiene fix (Q-M2.1-4 Option 1).

The tech-lead ruling (2026-09-28) approved the identity-hash boundary
normalisation in chorais/scena/execution_envelope.py (_stable_meta lifecycle-
stamp normalisation at all depths, incl. the Vector-3 enforcement_decisions
depth-2 path) plus a regression guard. That file is XM8-pinned and therefore
stales exactly one entry. This script:

  1. verifies the target is pinned and genuinely stale (mutation was intended);
  2. re-pins exactly that one entry;
  3. appends the x8133 Closure Determination record into the existing
     rebaseline object (append, not replace — the M.2.1 record is preserved);
  4. advances NO epochs (scena_version remains X.M.3, ir_version remains
     HITL-3-BATCH-M — the fix changes hash representation only, no schema
     or surface change);
  5. verifies the ENTIRE post-update manifest against the live tree before
     writing; any untargeted drift aborts the rebaseline.

Do NOT run xm8-repin-m21.py after this: its preconditions are consumed.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"

TARGET = "chorais/scena/execution_envelope.py"

CLOSURE_RECORD = {
    "date": "2026-09-28",
    "authority": (
        "tech-lead ruling Q-M2.1-4 Option 1 (x8133 Closure Determination; "
        "HITL-3 Batch M, M.2 closure)"
    ),
    "root_cause": (
        "Wall-clock lifecycle metadata leaked into deterministic identity "
        "hashing (hub-construction RegistryLifecycleMetadata stamps via the "
        "governance metadata bridge; vectors: scena_hash, entry/registry "
        "hashes, and enforcement_decisions[*].replay_metadata."
        "governance_contract at depth 2)."
    ),
    "verdict": (
        "Pre-existing defect. M.2 did not create the defect; M.2 exposed it "
        "(discovery and isolation)."
    ),
    "fix": (
        "Hash-boundary timestamp normalisation: _stable_meta normalises "
        "lifecycle stamps (creation_timestamp/update_timestamp) to a fixed "
        "epoch sentinel for hashing purposes only, recursively at all depths. "
        "Runtime metadata, diagnostics, observability, governance metadata "
        "and envelope contents are preserved; no governance metadata, "
        "governance_contract or lifecycle metadata removed; no envelope "
        "semantics changed."
    ),
    "classification": (
        "Determinism hygiene. Narrowly scoped. Closure-authorised."
    ),
    "regression_protection": (
        "Permanent guard added: tests/unit/test_runtime_replay_engine_x8133.py"
        "::test_replay_identity_hash_is_stable_across_fresh_hub_constructions "
        "(fresh Hub A + Hub B, same logical inputs, straddled wall-clock "
        "second -> identical scena_hash and registry_hash). Not XM8-pinned."
    ),
    "epochs": (
        "None advanced. scena_version remains X.M.3 (schema unchanged); "
        "ir_version remains HITL-3-BATCH-M."
    ),
    "deferred": (
        "Governance-contract overwrite by _collect_boundary_diagnostics: "
        "latent governance concern, deferred to Batch O / future governance "
        "review (separate issue, separate ruling, separate tranche)."
    ),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    raw = MANIFEST.read_text(encoding="utf-8")
    trailing_newline = raw.endswith("\n")
    manifest = json.loads(raw)

    assert manifest["version"] == "X.M.8", manifest["version"]
    assert manifest["status"] == "locked", manifest["status"]
    surfaces = manifest["locked_surfaces"]
    assert surfaces["ir_version"] == "HITL-3-BATCH-M", surfaces
    assert surfaces["scena_version"] == "X.M.3", surfaces  # must NOT advance
    assert surfaces["grammar_version"] == "HITL-3-BATCH-M", surfaces
    assert surfaces["ebnf_version"] == "HITL-3-BATCH-M", surfaces

    files = manifest["files"]
    assert TARGET in files, f"not pinned in manifest: {TARGET}"
    assert (ROOT / TARGET).is_file(), f"target missing on disk: {TARGET}"
    old = files[TARGET]
    live = sha256(ROOT / TARGET)
    assert old != live, f"expected stale but pinned hash matches: {TARGET}"

    files[TARGET] = live

    assert "rebaseline" in manifest, "expected existing rebaseline object"
    expected_prior = manifest["rebaseline"].get("epoch_target")
    assert expected_prior == "HITL-3-BATCH-M", expected_prior
    assert "x8133_closure_determination" not in manifest["rebaseline"], (
        "x8133 record already present — refusing to append twice"
    )
    manifest["rebaseline"]["x8133_closure_determination"] = CLOSURE_RECORD
    manifest["rebaseline"]["x8133_closure_determination"]["re_pinned"] = {
        TARGET: {"from": old, "to": live}
    }

    # Full-tree verification before write: every pinned file must match the
    # live tree exactly. Any untargeted drift aborts the rebaseline.
    unexpected = [
        rel
        for rel, pinned in files.items()
        if not (ROOT / rel).is_file() or sha256(ROOT / rel) != pinned
    ]
    assert not unexpected, f"untargeted drift detected: {unexpected}"

    MANIFEST.write_text(
        json.dumps(manifest, separators=(",", ":"))
        + ("\n" if trailing_newline else ""),
        encoding="utf-8",
    )

    print(f"re-pinned: 1 ({TARGET})")
    print("epochs: none advanced (scena_version X.M.3, ir_version HITL-3-BATCH-M)")
    print("x8133 Closure Determination appended to rebaseline object")
    print(f"post-update verification: {len(files)}/{len(files)} pinned files match live tree")
    print("manifest remains X.M.8 / locked")


if __name__ == "__main__":
    main()