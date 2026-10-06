#!/usr/bin/env python3
"""XM8 lockdown re-pin (Batch M, tech-lead ruled).

Ruling: XM8 RETAIN / RE-PIN / ADVANCE EPOCH.
Re-pins the four stale hashes produced by ratified M.1 grammar
reconciliation plus the consequential fifth (the lockdown test itself,
edited to advance locked_surfaces). Advances grammar_version/ebnf_version
X.M.2 -> HITL-3-BATCH-M and records the rebaseline rationale inside the
manifest. All other surfaces untouched (ir/scena/governance X.M.3,
runtime_surface X.M.4, documentation/test_corpus X.M.8, version X.M.8,
status locked).
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"

# The four ratified M.1 mutation surfaces (stale per xm8-hash-audit.txt).
MUTATION_SURFACES = {
    "chord/parser/ast.py": (
        "0f6dafc4aac705b09a233d85e6c7ebb3e6b031fbb86fd0ea951d4f838c197f6e"
    ),
    "chord/parser/generated/ChordLexer.py": (
        "48b73bdbe18d895d5815eb91157fa80d6e17a75fd0ed3b0c4eb456a5dc141d91"
    ),
    "chord/parser/generated/ChordParser.py": (
        "d6db567489c965d3291da6bc462ecddf65e654657592f38d8f8ab064ea1548b2"
    ),
    "chord/parser/generated/ChordVisitor.py": (
        "9ca12b9e2d708c70e9ab836b36d499efa05cd16d4144a1ff52ea4417380a9709"
    ),
}
# Fifth consequential re-pin: editing this test's locked_surfaces assertion
# to the new epoch stales its own pinned hash.
TEST_SURFACE = "tests/mvp/test_xm8_lockdown.py"
TEST_OLD_PIN = (
    "236f2602f2fbafbc34421090140da0c5e238802c239b308c9993a88021384158"
)

EPOCH_SOURCE = "X.M.2"
EPOCH_TARGET = "HITL-3-BATCH-M"

CLOSURE_NOTE = (
    "XM8 remains authoritative. The four stale entries are the direct "
    "result of ratified M.1 grammar reconciliation work. No unexpected "
    "surface drift was detected. The manifest was updated rather than "
    "replaced."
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
    assert surfaces["grammar_version"] == EPOCH_SOURCE, surfaces
    assert surfaces["ebnf_version"] == EPOCH_SOURCE, surfaces

    files = manifest["files"]
    re_pinned: dict[str, dict[str, str]] = {}

    targets = dict(MUTATION_SURFACES)
    targets[TEST_SURFACE] = TEST_OLD_PIN
    for rel, expected_old in targets.items():
        assert rel in files, f"not pinned in manifest: {rel}"
        old = files[rel]
        assert old == expected_old, f"unexpected pinned hash for {rel}: {old}"
        new = sha256(ROOT / rel)
        files[rel] = new
        re_pinned[rel] = {"from": old, "to": new}

    surfaces["grammar_version"] = EPOCH_TARGET
    surfaces["ebnf_version"] = EPOCH_TARGET

    manifest["rebaseline"] = {
        "date": "2026-09-28",
        "authority": (
            "tech-lead ruling: XM8 RETAIN / RE-PIN / ADVANCE EPOCH "
            "(HITL-3 Batch M)"
        ),
        "epoch_source": EPOCH_SOURCE,
        "epoch_target": EPOCH_TARGET,
        "closure_note": CLOSURE_NOTE,
        "re_pinned": re_pinned,
        "note": (
            "Fifth re-pin (tests/mvp/test_xm8_lockdown.py) is consequential: "
            "advancing locked_surfaces in the test stales its own pinned "
            "hash. All other locked surfaces untouched."
        ),
    }

    MANIFEST.write_text(
        json.dumps(manifest, separators=(",", ":"))
        + ("\n" if trailing_newline else ""),
        encoding="utf-8",
    )

    print(f"epoch: {EPOCH_SOURCE} -> {EPOCH_TARGET}")
    for rel, pair in re_pinned.items():
        print(f"re-pinned {rel}")
        print(f"  from {pair['from']}")
        print(f"  to   {pair['to']}")
    print("rebaseline object written; manifest remains X.M.8 / locked")


if __name__ == "__main__":
    main()