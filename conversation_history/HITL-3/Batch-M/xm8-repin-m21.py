#!/usr/bin/env python3
"""XM8 lockdown re-pin for M.2.1 closure (tech-lead ruled §3.3, 2026-09-28).

Ruling: XM8 RETAIN / RE-PIN / ADVANCE EPOCH.
Re-pins the 37 stale hashes produced by ratified M.2.1 IR unification work
(R-B/R-C/R-D/R-E/R-F/R-G) plus the consequential 38th (the lockdown test
itself, edited to advance locked_surfaces.ir_version — the M.1 "fifth
consequential re-pin" pattern). Prunes the chord/ir/inheritance.py pin
(file deleted under R-D(b) — authorised; recorded, not re-hashed) and the
tests/golden/__pycache__/x69_asset_generators.cpython-312.pyc pin (build
residue with an inherently unstable hash — Q-M2.1-5(a) APPROVED).
Advances ir_version X.M.3 -> HITL-3-BATCH-M. All other surfaces untouched:
scena_version X.M.3 NOT advanced (canonical-scena schema unchanged),
governance_metadata X.M.3, runtime_surface X.M.4, documentation/test_corpus
X.M.8, grammar/ebnf HITL-3-BATCH-M, version X.M.8, status locked.

Before writing, the script verifies the ENTIRE post-update manifest against
the live tree; any untargeted drift aborts the rebaseline.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"

# The 37 ratified M.2.1 mutation surfaces (stale per xm8-hash-audit, 2026-09-28;
# lineage: R-D(c) rename / R-C kind propagation / R-C comment / R-E.3 docstring /
# R-D(a)(c)+R-F+R-G / R-E.4 / ratified golden regeneration).
STALE_SURFACES = [
    "chorais/execution/engine.py",
    "chorais/execution/error_router.py",
    "chorais/execution/event_router.py",
    "chorais/execution/hook_manager.py",
    "chorais/execution/node_executor.py",
    "chorais/execution/registry.py",
    "chorais/execution/signal_manager.py",
    "chorais/execution/sync_engine.py",
    "chorais/runtime/assembly_executor.py",
    "chorais/runtime/context.py",
    "chorais/runtime/executable_plan.py",
    "chorais/runtime/execution_engine.py",
    "chorais/scena/ast.py",
    "chorais/scena/canonical.py",
    "chorais/scena/canonicalisation/passes/transition_normalisation.py",
    "chorais/scena/expansion/context.py",
    "chorais/scena/expansion/model.py",
    "chorais/scena/expansion/passes/determinism.py",
    "chorais/scena/expansion/passes/inheritance_resolution.py",
    "chorais/scena/expansion/passes/metadata_resolution.py",
    "chorais/scena/validated.py",
    "chorais/scena/validation/engine.py",
    "chorais/scena/validation/passes/determinism_validation.py",
    "chorais/scena/validation/passes/metadata_validation.py",
    "chorais/scena/validation/passes/transition_validation.py",
    "chord/bootstrap/run_chord.py",
    "chord/emitter/common.py",
    "chord/expansion/engine.py",
    "chord/ir/effective_builder.py",
    "chord/ir/normalizer.py",
    "chord/ir/types.py",
    "chord/upgrade/minor_to_major.py",
    "tests/golden/expansions/canonical_scena.json",
    "tests/golden/invocations/canonical_scena.json",
    "tests/golden/multi_stage/canonical_scena.json",
    "tests/golden/multi_stage/executable_plan.json",
    "tests/golden/transitions/canonical_scena.json",
]
assert len(STALE_SURFACES) == 37, len(STALE_SURFACES)

# Consequential re-pin: editing this test's locked_surfaces assertion to the
# new ir_version epoch stales its own pinned hash.
TEST_SURFACE = "tests/mvp/test_xm8_lockdown.py"

# Prune: module deleted under R-D(b) (authorised); pin removed, not re-hashed.
PRUNE = "chord/ir/inheritance.py"

# Prune: __pycache__ build residue. A .pyc hash embeds source mtime/size, so
# any pytest recompile drifts the pin — zero governance value as a lock
# target. Q-M2.1-5(a) APPROVED: prune permanently, do not re-pin.
PYC_PRUNE = "tests/golden/__pycache__/x69_asset_generators.cpython-312.pyc"

EPOCH_SURFACE = "ir_version"
EPOCH_SOURCE = "X.M.3"
EPOCH_TARGET = "HITL-3-BATCH-M"

CLOSURE_NOTE = (
    "XM8 remains authoritative. The stale entries and two pruned entries are "
    "the direct result of ratified M.2.1 IR unification work "
    "(R-B/R-C/R-D/R-E/R-F/R-G) plus governed manifest hygiene (Q-M2.1-5(a)). "
    "No unexpected surface drift was detected. "
    "The manifest was updated rather than replaced."
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    raw = MANIFEST.read_text(encoding="utf-8")
    trailing_newline = raw.endswith("\n")
    manifest = json.loads(raw)

    assert manifest["version"] == "X.M.8", manifest["version"]
    assert manifest["status"] == "locked", manifest["status"]
    surfaces = manifest["locked_surfaces"]
    assert surfaces["ir_version"] == EPOCH_SOURCE, surfaces
    assert surfaces["scena_version"] == "X.M.3", surfaces  # must NOT advance
    assert surfaces["grammar_version"] == "HITL-3-BATCH-M", surfaces
    assert surfaces["ebnf_version"] == "HITL-3-BATCH-M", surfaces
    assert surfaces["governance_metadata_version"] == "X.M.3", surfaces
    assert surfaces["runtime_surface_version"] == "X.M.4", surfaces
    assert surfaces["documentation_version"] == "X.M.8", surfaces
    assert surfaces["test_corpus_version"] == "X.M.8", surfaces

    files = manifest["files"]
    re_pinned: dict[str, dict[str, str]] = {}

    targets = list(STALE_SURFACES) + [TEST_SURFACE]
    for rel in targets:
        assert rel in files, f"not pinned in manifest: {rel}"
        assert (ROOT / rel).is_file(), f"target missing on disk: {rel}"
        old = files[rel]
        live = sha256(ROOT / rel)
        assert old != live, f"expected stale but pinned hash matches: {rel}"
        files[rel] = live
        re_pinned[rel] = {"from": old, "to": live}

    assert PRUNE in files, f"expected pinned entry absent: {PRUNE}"
    assert not (ROOT / PRUNE).exists(), f"prune target exists on disk: {PRUNE}"
    del files[PRUNE]

    # Pruned pyc: the file legitimately exists on disk (pytest owns it); only
    # the manifest entry is removed. No file-absence assertion here.
    assert PYC_PRUNE in files, f"expected pinned entry absent: {PYC_PRUNE}"
    del files[PYC_PRUNE]

    surfaces["ir_version"] = EPOCH_TARGET

    # Full-tree verification before write: every remaining pinned file must
    # match the live tree exactly. Any untargeted drift aborts the rebaseline.
    unexpected = [
        rel
        for rel, pinned in files.items()
        if not (ROOT / rel).is_file() or sha256(ROOT / rel) != pinned
    ]
    assert not unexpected, f"untargeted drift detected: {unexpected}"

    manifest["rebaseline"] = {
        "date": "2026-09-28",
        "authority": (
            "tech-lead rulings §3.3 (XM8 RETAIN / RE-PIN / ADVANCE EPOCH) "
            "+ Q-M2.1-5(a) __pycache__ prune (HITL-3 Batch M, M.2 closure)"
        ),
        "epoch_source": EPOCH_SOURCE,
        "epoch_target": EPOCH_TARGET,
        "closure_note": CLOSURE_NOTE,
        "re_pinned": re_pinned,
        "pruned": {
            PRUNE: (
                "pin removed — module deleted under R-D(b) (authorised "
                "M.2.1 mutation); recorded, not re-hashed"
            ),
            PYC_PRUNE: (
                "pin removed — __pycache__ build residue (Q-M2.1-5(a)); "
                "inherently unstable hash target, file left in place"
            ),
        },
        "note": (
            "38 re-pins = 37 sanctioned M.2.1 surfaces + 1 consequential "
            "(tests/mvp/test_xm8_lockdown.py, whose ir_version assertion was "
            "edited to the new epoch). 2 pins pruned (chord/ir/inheritance.py "
            "deleted under R-D(b); __pycache__ pyc per Q-M2.1-5(a)). "
            "ir_version advanced; scena_version deliberately NOT advanced "
            "(schema unchanged)."
        ),
    }

    MANIFEST.write_text(
        json.dumps(manifest, separators=(",", ":"))
        + ("\n" if trailing_newline else ""),
        encoding="utf-8",
    )

    print(f"epoch: {EPOCH_SURFACE} {EPOCH_SOURCE} -> {EPOCH_TARGET}")
    print(f"re-pinned: {len(re_pinned)} (37 sanctioned + 1 consequential lockdown test)")
    print(f"pruned: {PRUNE}; {PYC_PRUNE}")
    print(f"post-update verification: {len(files)}/{len(files)} pinned files match live tree")
    print("rebaseline object written; manifest remains X.M.8 / locked")


if __name__ == "__main__":
    main()