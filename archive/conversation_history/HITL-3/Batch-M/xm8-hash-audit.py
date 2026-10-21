#!/usr/bin/env python3
"""XM8 lockdown hash audit (Batch M evidence, read-only).

Compares every pinned sha256 in tests/fixtures/mvp/lockdown_manifest.json
against the live tree and reports match / stale / missing counts with the
drifting paths listed. Output is saved as evidence for the M.1 closure
package; no files are mutated.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "tests" / "fixtures" / "mvp" / "lockdown_manifest.json"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    files = manifest["files"]
    ok: list[str] = []
    stale: list[str] = []
    missing: list[str] = []
    for rel, pinned in sorted(files.items()):
        target = ROOT / rel
        if not target.exists():
            missing.append(rel)
            continue
        if sha256(target) == pinned:
            ok.append(rel)
        else:
            stale.append(rel)
    print(f"manifest version: {manifest.get('version')}  status: {manifest.get('status')}")
    print(f"locked_surfaces: {manifest.get('locked_surfaces')}")
    print(f"pinned files: {len(files)}")
    print(f"matching: {len(ok)}")
    print(f"stale (hash drift): {len(stale)}")
    print(f"missing: {len(missing)}")
    if stale:
        print("\n-- stale entries --")
        for rel in stale:
            print(f"  {rel}")
    if missing:
        print("\n-- missing entries --")
        for rel in missing:
            print(f"  {rel}")


if __name__ == "__main__":
    main()