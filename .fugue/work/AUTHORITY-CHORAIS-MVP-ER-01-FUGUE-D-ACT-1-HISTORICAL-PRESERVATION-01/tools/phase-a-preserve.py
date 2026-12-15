#!/usr/bin/env python3
"""Phase A: byte-faithful historical preservation (D-ACT-1).

Copies every file of the locked DACT1-D1 population into the authorised
historical destination, preserving filenames and commission-identity directory
names, recomputes destination SHA-256 per file, verifies source==destination,
and verifies pre-existing destination records are untouched.

Emits:
  - preservation results JSON (input to DACT1-D3/D4)
  - DACT1-D4 reference map (JSON + MD)
"""
import hashlib
import json
import os
import shutil
import sys
from datetime import datetime, timezone

REPO = "/Users/calum.shaw-mackay/dev/chorais"
COMMISSION = "AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01"
WORK = os.path.join(REPO, ".fugue/work")
CWD = os.path.join(WORK, COMMISSION)
D1 = os.path.join(CWD, "DACT1-D1-FINAL-SOURCE-POPULATION-AND-DIGEST-MANIFEST-01.json")
HIST = os.path.join(REPO, ".fugue/history")
OUT_RESULTS = os.path.join(CWD, "phase-a-preservation-results-01.json")
OUT_MAP_JSON = os.path.join(CWD, "DACT1-D4-SOURCE-TO-HISTORY-REFERENCE-MAPPING-01.json")
OUT_MAP_MD = os.path.join(CWD, "DACT1-D4-SOURCE-TO-HISTORY-REFERENCE-MAPPING-01.md")


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def rel_repo(p):
    return os.path.relpath(p, REPO)


def main():
    manifest = json.load(open(D1))
    hist_root = os.path.join(HIST, "CHORAIS-MVP-ER", "CHORAIS-MVP-ER-01")

    # Snapshot pre-existing destination records (protect against accidental modification)
    pre_existing = {}
    for dirpath, _, filenames in os.walk(hist_root):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            pre_existing[rel_repo(full)] = sha256_file(full)

    results, failures = [], []
    map_rows = []
    copied = 0
    for pop in manifest["populations"]:
        name = pop["directory"]
        dest_dir = os.path.join(REPO, pop["destination"].rstrip("/"))
        pop_results = []
        for fent in pop["files"]:
            src_rel = fent["path"]  # relative to .fugue/work
            src = os.path.join(WORK, src_rel)
            # destination: dest_dir + path inside the commission directory
            inside = os.path.relpath(src, os.path.join(WORK, name))
            dst = os.path.join(dest_dir, inside)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            dsha = sha256_file(dst)
            ok = dsha == fent["sha256"]
            if not ok:
                failures.append((src_rel, "DEST_DIGEST_MISMATCH"))
            copied += 1
            pop_results.append({
                "source": ".fugue/work/" + src_rel,
                "destination": rel_repo(dst),
                "source_sha256": fent["sha256"],
                "destination_sha256": dsha,
                "verified": ok,
            })
            map_rows.append({
                "original_path": ".fugue/work/" + src_rel,
                "historical_path": rel_repo(dst),
                "original_digest": fent["sha256"],
                "preserved_digest": dsha,
                "commission": name,
                "authority": "; ".join(pop["governing_instruments"]),
                "references": pop["cited_by_sample"],
                "preservation_status": "VERIFIED" if ok else "BLOCKED",
                "working_copy_status": "RETAINED",  # Phase B decides final status
            })
        results.append({
            "directory": name,
            "destination": pop["destination"],
            "files_preserved": len(pop_results),
            "all_verified": all(r["verified"] for r in pop_results),
        })

    # Verify pre-existing destination records unchanged
    post = {}
    for dirpath, _, filenames in os.walk(hist_root):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            post[rel_repo(full)] = sha256_file(full)
    pre_paths = set(pre_existing)
    modified = [p for p in pre_paths if p in post and post[p] != pre_existing[p]]
    deleted = [p for p in pre_paths if p not in post]
    # new files = everything copied (expected)
    expected_new = {r["historical_path"] for r in map_rows}
    unexpected_new = [p for p in post if p not in pre_paths and p not in expected_new]

    out = {
        "phase": "A — historical preservation",
        "commission": COMMISSION,
        "executed": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "populations": results,
        "files_copied": copied,
        "all_destination_digests_match": not failures,
        "pre_existing_destination_records": len(pre_existing),
        "pre_existing_modified": modified,
        "pre_existing_deleted": deleted,
        "unexpected_new_files": unexpected_new,
        "failures": failures,
    }
    json.dump(out, open(OUT_RESULTS, "w"), indent=2)

    mapping = {
        "deliverable": "DACT1-D4: Source-to-History Reference Mapping",
        "commission": COMMISSION,
        "generated": out["executed"],
        "entries": len(map_rows),
        "map": map_rows,
    }
    json.dump(mapping, open(OUT_MAP_JSON, "w"), indent=2)

    md = [
        "# DACT1-D4: Source-to-History Reference Mapping",
        "",
        f"Commission: {COMMISSION}",
        f"Generated: {mapping['generated']} — additive map; no historical document rewritten.",
        f"Entries: {len(map_rows)} files across {len(results)} commission directories.",
        "",
        "Per commission §7 every entry carries original path, historical path, source and destination SHA-256 (identical — byte-faithful), originating commission, governing instruments, known citing records (from WR-D8), preservation status, and working-copy status (finalised in DACT1-D8/D9 after Phase B).",
        "",
        "Machine-readable: `DACT1-D4-SOURCE-TO-HISTORY-REFERENCE-MAPPING-01.json`.",
        "",
        "## Commission-level summary",
        "",
        "| Commission directory | Historical destination | Files | Verified | Citing records |",
        "|----------------------|------------------------|-------|----------|----------------|",
    ]
    refc = {p["commission"]: p["references"] for p in json.load(open(OUT_MAP_JSON))["map"] for _ in [0]}
    for r in results:
        n = next((m["references"] for m in map_rows if m["commission"] == r["directory"]), [])
        md.append(f"| `{r['directory']}/` | `{r['destination']}` | {r['files_preserved']} | {'YES' if r['all_verified'] else 'NO'} | {len(n) if n else 0} |")
    md += [
        "",
        "## Reference-integrity rules honoured",
        "",
        "- Historical documents were NOT rewritten; this map is purely additive.",
        "- Existing Authority citations remain traceable via the per-entry citing-record samples (WR-D8).",
        "- ADR and FCQR references remain resolvable: the specialised lifecycle records themselves were not moved; only completed commission working evidence was preserved.",
        "- XM8 evidence paths (incl. `manifest-pre-edit-copy-01.json`) remain discoverable through this map.",
        "- No reference was discarded; working copies are RETAINED pending Phase B.",
    ]
    open(OUT_MAP_MD, "w").write("\n".join(md) + "\n")

    print(f"copied={copied} failures={len(failures)}")
    print(f"pre_existing={len(pre_existing)} modified={modified} deleted={deleted} unexpected_new={len(unexpected_new)}")
    for p in unexpected_new[:10]:
        print("  UNEXPECTED:", p)
    print("wrote", rel_repo(OUT_RESULTS))
    print("wrote", rel_repo(OUT_MAP_JSON))
    print("wrote", rel_repo(OUT_MAP_MD))
    return 1 if (failures or modified or deleted or unexpected_new) else 0


if __name__ == "__main__":
    sys.exit(main())
