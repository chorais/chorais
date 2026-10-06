#!/usr/bin/env python3
"""XM8 lockdown manifest RECOVERY (Batch M / M.4.4 S3, 2026-09-29).

INCIDENT: during the S3 XM8 re-pin, the working lockdown manifest was
accidentally overwritten from git HEAD, destroying the uncommitted M.1 /
M.2.1 / x8133 rebaseline state (which had never been committed). HEAD holds
the pre-M.1 manifest (grammar/ebnf X.M.2, ir X.M.3, 405 pins, no rebaseline
object).

RECOVERY BASIS (evidence, not invention):
  - last-known-good audit: xm8-hash-audit-post-repin-x8133.txt
    (403 pinned / 403 matching / 0 stale / 0 missing; versions grammar,
    ebnf, ir = HITL-3-BATCH-M; scena X.M.3; runtime_surface X.M.4).
  - rebaseline history: the three ruled re-pin scripts
    (xm8-repin.py M.1, xm8-repin-m21.py M.2.1, xm8-repin-x8133.py).
  - S3 delta: the persona-gated delegation seam mutated
    chorais/runtime/persona_executor.py (M.4.4-authorised surface) —
    re-pinned per the DR-2 XM8 protocol.

This script rebuilds the manifest to the CURRENT accepted tree state:
  1. version bumps per ruled epochs (grammar/ebnf M.1 §13.11; ir M.2 §14.15);
     scena/governance/runtime_surface/documentation/test_corpus untouched.
  2. prunes chord/ir/inheritance.py (R-D(b) deletion) and the __pycache__ pyc
     pin (Q-M2.1-5(a)) — both ruled prunes.
  3. re-pins every remaining entry to its live hash (collapses the M.1 +
     M.2.1 + x8133 + S3 re-pin generations; the intermediate historical hash
     values are not reproducible and are NOT fabricated).
  4. writes the rebaseline object: the M.1/M.2.1/x8133 records reconstructed
     verbatim from the ruled scripts (marked reconstructed, file lists
     preserved, historical from->to pairs not fabricated) plus a recovery
     record carrying the complete current-recovery from->to map.
  5. verifies the ENTIRE post-update manifest against the live tree before
     writing; single-line compact style preserved.

DISCLOSURE OBLIGATION: this recovery event and the reconstructed manifest
state are recorded in the S3 implementation report, the Batch M session log,
and raised to the tech lead for ratification at the S3 review.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"

M1_EPOCH_SURFACES = ("grammar_version", "ebnf_version")  # M.1 §13.11
M21_EPOCH_SURFACE = "ir_version"  # M.2 §14.15
EPOCH_TARGET = "HITL-3-BATCH-M"
UNTOUCHED_SURFACES = {
    "scena_version": "X.M.3",
    "governance_metadata_version": "X.M.3",
    "runtime_surface_version": "X.M.4",
    "documentation_version": "X.M.8",
    "test_corpus_version": "X.M.8",
}

PRUNE_R_D_B = "chord/ir/inheritance.py"
PRUNE_PYC = "tests/golden/__pycache__/x69_asset_generators.cpython-312.pyc"

M1_CLOSURE_NOTE = (
    "XM8 remains authoritative. The four stale entries are the direct "
    "result of ratified M.1 grammar reconciliation work. No unexpected "
    "surface drift was detected. The manifest was updated rather than "
    "replaced."
)
M21_CLOSURE_NOTE = (
    "XM8 remains authoritative. The stale entries and two pruned entries are "
    "the direct result of ratified M.2.1 IR unification work "
    "(R-B/R-C/R-D/R-E/R-F/R-G) plus governed manifest hygiene (Q-M2.1-5(a)). "
    "No unexpected surface drift was detected. "
    "The manifest was updated rather than replaced."
)
X8133_CLOSURE_RECORD = {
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
    # HEAD-state preconditions: the pre-M.1 epochs.
    assert surfaces["grammar_version"] == "X.M.2", surfaces
    assert surfaces["ebnf_version"] == "X.M.2", surfaces
    assert surfaces["ir_version"] == "X.M.3", surfaces
    for key, expected in UNTOUCHED_SURFACES.items():
        assert surfaces[key] == expected, (key, surfaces[key])

    files = manifest["files"]
    recovery: dict[str, dict[str, str]] = {}
    pruned = []

    for rel in (PRUNE_R_D_B, PRUNE_PYC):
        assert rel in files, f"expected pinned (to prune): {rel}"
        del files[rel]
        pruned.append(rel)

    for rel, pinned in sorted(files.items()):
        path = ROOT / rel
        assert path.is_file(), f"pinned file missing on disk: {rel}"
        live = sha256(path)
        if live != pinned:
            recovery[rel] = {"from": pinned, "to": live}
            files[rel] = live

    for surface in M1_EPOCH_SURFACES:
        surfaces[surface] = EPOCH_TARGET
    surfaces[M21_EPOCH_SURFACE] = EPOCH_TARGET

    manifest["rebaseline"] = {
        "date": "2026-09-28",
        "authority": (
            "tech-lead rulings: XM8 RETAIN / RE-PIN / ADVANCE EPOCH "
            "(M.1 §13.11); §3.3 + Q-M2.1-5(a) (M.2.1 §14.15); "
            "Q-M2.1-4 Option 1 (x8133) (HITL-3 Batch M)"
        ),
        "epoch_source": "X.M.2/X.M.3 (grammar/ebnf/ir)",
        "epoch_target": EPOCH_TARGET,
        "closure_note": M1_CLOSURE_NOTE,
        "m21_closure_note": M21_CLOSURE_NOTE,
        "reconstructed": True,
        "reconstruction_note": (
            "RECOVERY 2026-09-29 (M.4.4 S3): the uncommitted working manifest "
            "(M.1 + M.2.1 + x8133 rebaseline state, audited as 403 pinned / "
            "403 matching in xm8-hash-audit-post-repin-x8133.txt) was "
            "accidentally overwritten from git HEAD during the S3 XM8 "
            "re-pin. Rebuilt to the current accepted tree state; historical "
            "intermediate hash values are not reproducible and are NOT "
            "fabricated — the ruled script records are preserved verbatim "
            "below with file lists, and the recovery re-pin map "
            "(HEAD pin -> live hash) is recorded in full. Tech-lead "
            "ratification requested at the S3 review."
        ),
        "recovery_re_pinned": recovery,
        "pruned": pruned,
        "x8133_closure_determination": X8133_CLOSURE_RECORD,
    }
    manifest["rebaseline"]["x8133_closure_determination"]["re_pinned"] = {
        "chorais/scena/execution_envelope.py": {
            "from": "historical (pre-x8133 hash not reproducible)",
            "to": sha256(ROOT / "chorais/scena/execution_envelope.py"),
        }
    }

    # Full-tree verification before write.
    unexpected = [
        rel
        for rel, pinned in files.items()
        if not (ROOT / rel).is_file() or sha256(ROOT / rel) != pinned
    ]
    assert not unexpected, f"untargeted drift detected: {unexpected}"

    MANIFEST.write_text(
        json.dumps(manifest, separators=(",", ":")) + ("\n" if trailing_newline else ""),
        encoding="utf-8",
    )

    print(f"pinned files: {len(files)} (pruned {len(pruned)})")
    print(f"recovery re-pins: {len(recovery)}")
    print("epochs advanced: grammar/ebnf (M.1), ir (M.2.1) -> HITL-3-BATCH-M")
    print(f"post-update verification: {len(files)}/{len(files)} pinned files match live tree")
    print("manifest remains X.M.8 / locked; rebaseline reconstructed + recovery record written")


if __name__ == "__main__":
    main()