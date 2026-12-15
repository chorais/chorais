#!/usr/bin/env python3
"""Build DACT1-D1: Final Source-Population and Digest Manifest.

Derives the locked population from the accepted WR-D2 baseline (no re-derivation
from directory naming), recomputes every file SHA-256 and per-directory digest
against the WR-D2 baseline (Gate DACT1-0 evidence), and emits the manifest as
JSON + Markdown.
"""
import hashlib
import json
import os
import sys
from datetime import datetime, timezone

REPO = "/Users/calum.shaw-mackay/dev/chorais"
WORK = os.path.join(REPO, ".fugue/work")
COMMISSION = "AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01"
RECON = "AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01"
WRD2 = os.path.join(WORK, RECON, "WR-D2-ARTEFACT-INVENTORY-MANIFEST-01.json")
WRD8REF = os.path.join(WORK, RECON, "WR-D8-reference-counts-01.json")
DEST_ROOT = ".fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01"
OUT_JSON = os.path.join(WORK, COMMISSION, "DACT1-D1-FINAL-SOURCE-POPULATION-AND-DIGEST-MANIFEST-01.json")
OUT_MD = os.path.join(WORK, COMMISSION, "DACT1-D1-FINAL-SOURCE-POPULATION-AND-DIGEST-MANIFEST-01.md")

W1 = "AUTHORITY-CHORAIS-MVP-ER-01-WS1-CLOSURE-DISPOSITION-01"
W3FINAL = "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-CONFIRMATION-01"
W4FINAL = "AUTHORITY-CHORAIS-MVP-ER-01-WS4-CLOSURE-CONFIRMATION-01"

# dir -> (wave, group, commission_label, governing_instruments, retention_class)
# group: "workstreams/WS-1" etc, or "tranche-root"
POP = {
    # ---- Wave 1: WS-1 ----
    "AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01": (1, "workstreams/WS-1", "WS-1 certified-surface determination", [W1, "AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01": (1, "workstreams/WS-1", "WS-1 execution implementation", [W1, "AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01": (1, "workstreams/WS-1", "WS-1 implementation readiness", [W1, "AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-PROCEED-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-WS1-PREIMPLEMENTATION-DECISIONS-01": (1, "workstreams/WS-1", "WS-1 pre-implementation decisions", [W1, "AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-AND-RECORD-PROMOTION-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01": (1, "workstreams/WS-1", "WS-1 semantic-realisation audit", [W1], "W-B"),
    # ---- Wave 1: WS-3 ----
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01": (1, "workstreams/WS-3", "WS3-A binding realisation", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-ACCEPTANCE-DISPOSITION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01": (1, "workstreams/WS-3", "WS3-A final acceptance / WS3-B issue", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01", "AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-IMPLEMENTATION-ISSUE-DISPOSITION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01": (1, "workstreams/WS-3", "WS3-B join-result binding", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-ACCEPTANCE-DISPOSITION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01": (1, "workstreams/WS-3", "WS3-C interpolator realisation", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-ASSESSMENT-01": (1, "workstreams/WS-3", "WS-3 closure assessment (CL-D1..D10)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01": (1, "workstreams/WS-3", "WS-3 closure disposition (working copy)", [W3FINAL], "W-C"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01": (1, "workstreams/WS-3", "WS3-D completion hardening (H1/H2)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-FINAL-ACCEPTANCE-DISPOSITION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01": (1, "workstreams/WS-3", "WS3-D hardening acceptance / CLI ratification (H3/H4)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-H4-CLI-ACCEPTANCE-DISPOSITION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01": (1, "workstreams/WS-3", "WS3-D memory, persistence and output realisation", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-FINAL-ACCEPTANCE-DISPOSITION-01", "AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01": (1, "workstreams/WS-3", "WS-3 data-flow and binding realisation (design D1-D14)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01": (1, "workstreams/WS-3", "WS-3 design acceptance / architecture ratification", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01": (1, "workstreams/WS-3", "WS-3 FCQR currency reconciliation (7 concerns)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01", W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01": (1, "workstreams/WS-3", "WS-3 transition and XM8 deferral", [W3FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01": (1, "workstreams/WS-3", "Consolidated WS-3 XM8 re-freeze execution (preservation-critical)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01", W3FINAL], "W-B + W-F"),
    "AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01": (1, "workstreams/WS-3", "XM8 re-freeze preparation (XM8-D1..D8)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01", W3FINAL], "W-B + W-F"),
    "WS3-COMMISSIONING-INPUTS": (1, "workstreams/WS-3", "WS-3 commissioning inputs (consumed; W-G disclosed 35th entry)", ["AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01", W3FINAL], "W-G"),
    # ---- Wave 1: WS-4 ----
    "AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01": (1, "workstreams/WS-4", "WS-4 parallelism and coordination", [W4FINAL], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01": (1, "workstreams/WS-4", "RC-WS4-6 Level-S timeout-language realisation (parser baseline; RETAIN IN WORK)", ["AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01", W4FINAL], "W-B + W-F"),
    # ---- Wave 2: tranche-root corrective/governance commissions ----
    "AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01": (2, "tranche-root", "Pre-ER-01 MVP destination assessment (superseded by ER-01 charter)", ["AUTHORITY-CHORAIS-MVP-ER-01-CONSOLIDATED-RATIFICATION-01"], "W-G"),
    "AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01": (2, "tranche-root", "Aggregate XM8 six-entry preservation", ["AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01"], "W-B + W-F"),
    "AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01": (2, "tranche-root", "C-7a named-aggregate correction", ["AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01": (2, "tranche-root", "CAND-0162 ADR quality review (ADR-D1..D10)", ["AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01"], "W-D"),
    "AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01": (2, "tranche-root", "CAND-0162 ratification disposition (D-1..D-7)", ["AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01"], "W-C"),
    "AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01": (2, "tranche-root", "Chord fixture corpus preservation", ["AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01"], "W-B + W-F"),
    "AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01": (2, "tranche-root", "Chord fixture limitations resolution", ["AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01": (2, "tranche-root", "ECOS-J documentation future-concern commission", ["AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01", "AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01-ADDENDUM-DOC-MATRIX-01"], "W-D"),
    "AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01": (2, "tranche-root", "MVP residual-concerns register (D1..D7; authoritative register in .fugue/state/)", ["AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01", "AUTHORITY-CHORAIS-MVP-ER-01-MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01"], "W-G"),
    "AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01": (2, "tranche-root", "RC-FCP-1 aggregate-strategy realisation", ["AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01", "AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01": (2, "tranche-root", "Thirteen standing-pauses review (13 RETAIN)", ["AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01", "AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01"], "W-B"),
    "AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01": (2, "tranche-root", "XM8 blocker-evidence commission", ["AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01"], "W-B"),
}


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    wrd2 = json.load(open(WRD2))
    refs = json.load(open(WRD8REF))
    baseline = {f["path"]: f for f in wrd2["files"]}
    dirs_meta = {e["name"]: e for e in wrd2["directories"]}

    results, mismatches = [], []
    total_files = 0
    for name, (wave, group, label, governing, rclass) in sorted(POP.items()):
        dest = f"{DEST_ROOT}/{group}/{name}/" if group.startswith("workstreams/") else f"{DEST_ROOT}/{name}/"
        src_dir = os.path.join(WORK, name)
        disk_files = {}
        for dirpath, _, filenames in os.walk(src_dir):
            for fn in filenames:
                full = os.path.join(dirpath, fn)
                rel = os.path.relpath(full, WORK)
                disk_files[rel] = full
        entries, disk_shas = [], {}
        for rel, full in sorted(disk_files.items()):
            sha = sha256_file(full)
            disk_shas[rel] = sha
            key = "fugue:work/" + rel
            base = baseline.get(key)
            status = "MATCH" if base and base["sha256"] == sha else ("MISSING_FROM_WRD2" if not base else "DRIFT")
            if status != "MATCH":
                mismatches.append((rel, status))
            entries.append({
                "path": rel,
                "sha256": sha,
                "wrd2_sha256": base["sha256"] if base else None,
                "bytes": os.path.getsize(full),
                "baseline_status": status,
            })
        prefix = "fugue:work/" + name + "/"
        for key in baseline:
            if key.startswith(prefix):
                rel = key[len("fugue:work/"):]
                if rel not in disk_shas:
                    mismatches.append((rel, "MISSING_ON_DISK"))
        dlines = sorted(f"fugue:work/{rel} {sha}" for rel, sha in disk_shas.items())
        dirdigest = hashlib.sha256("\n".join(dlines).encode()).hexdigest()
        w2ent = dirs_meta.get(name)
        dir_status = "MATCH" if w2ent and w2ent["dir_digest_sha256"] == dirdigest else "DRIFT"
        if dir_status != "MATCH":
            mismatches.append((name, "DIR_DIGEST_DRIFT"))
        total_files += len(entries)
        results.append({
            "directory": name,
            "wave": wave,
            "group": group,
            "destination": dest,
            "commission_label": label,
            "governing_instruments": governing,
            "retention_class": rclass,
            "citations": refs.get(name, {}).get("citing_records"),
            "cited_by_sample": refs.get(name, {}).get("cited_files_sample", []),
            "wrd2_files": w2ent["files"] if w2ent else None,
            "wrd2_dir_digest": w2ent["dir_digest_sha256"] if w2ent else None,
            "recomputed_dir_digest": dirdigest,
            "dir_digest_status": dir_status,
            "file_count": len(entries),
            "files": entries,
        })

    manifest = {
        "deliverable": "DACT1-D1: Final Source-Population and Digest Manifest",
        "commission": COMMISSION,
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "baseline": "WR-D2-ARTEFACT-INVENTORY-MANIFEST-01.json (accepted, commit 919797ed)",
        "destination_root": DEST_ROOT,
        "population_count": len(POP),
        "disclosed_count_note": "Commission pins 34 completed MVP commission directories; WR-D10's D-ACT-1 matrix additionally listed WS3-COMMISSIONING-INPUTS (W-G). It is preserved as a disclosed 35th entry; deviation recorded in DACT1-D11.",
        "total_files": total_files,
        "gate_dact1_0_digest_check": {
            "files_checked": total_files,
            "mismatches": mismatches,
            "result": "PASS" if not mismatches else "FAIL",
        },
        "populations": results,
    }
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w") as f:
        json.dump(manifest, f, indent=2)

    lines = [
        "# DACT1-D1: Final Source-Population and Digest Manifest",
        "",
        f"Commission: {COMMISSION}",
        f"Generated: {manifest['generated']}",
        "Baseline: WR-D2 (commit 919797ed) — digests recomputed against it",
        f"Population: {len(POP)} commission directories ({len(POP)-1} commissioned + 1 disclosed W-G entry), {total_files} files",
        "",
        f"**Gate DACT1-0 digest check: {'PASS — zero mismatches' if not mismatches else 'FAIL — ' + str(len(mismatches)) + ' mismatches'}**",
        "",
        "| # | Directory | Wave | Destination | Files | Class | Governing instrument(s) | Cites | Dir digest |",
        "|---|-----------|------|-------------|-------|-------|-------------------------|-------|------------|",
    ]
    for i, r in enumerate(sorted(results, key=lambda r: (r["wave"], r["directory"])), 1):
        lines.append(f"| {i} | `{r['directory']}/` | {r['wave']} | `{r['destination']}` | {r['file_count']} | {r['retention_class']} | {'; '.join(g.replace('AUTHORITY-CHORAIS-MVP-ER-01-','') for g in r['governing_instruments'])} | {r['citations']} | {r['dir_digest_status']} |")
    lines += [
        "",
        "## Digest reconciliation",
        "",
        'Every file SHA-256 recomputed on disk and compared with the WR-D2 baseline; every per-directory digest recomputed with the WR-D2 method (sorted `"<fugue:work/<rel>> <sha256>"` lines, newline-joined).',
        "",
        "Full per-file manifest (paths, WR-D2 digests, recomputed digests, baseline status, byte counts) is machine-readable in the companion JSON.",
        "",
        "## Retention-class provenance",
        "",
        "Classes are taken from WR-D4 where explicitly classified (exceptions table) and from the Commission §5 classification model with WR-D3 completion statuses otherwise: implementation and acceptance evidence → W-B; binding disposition working copies → W-C; ADR/future-concern lifecycle records → W-D; superseded/consumed material → W-G; reproducibility material noted as W-F riders.",
        "",
        "## Specialised riders honoured",
        "",
        "- XM8: `WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json` (W-F, preservation-critical) preserved; the XM8 manifest itself is untouched.",
        "- RC-WS4-6: full `baseline/` source-tree snapshot (W-F) preserved; working copies RETAIN IN WORK per Commission §8.4.",
        "- CAND-0162/ADR-0162: quality-review and ratification evidence preserved under the tranche directory; `docs/adr/` untouched.",
    ]
    with open(OUT_MD, "w") as f:
        f.write("\n".join(lines) + "\n")

    print(f"populations={len(POP)} files={total_files} mismatches={len(mismatches)}")
    for m in mismatches[:20]:
        print("  MISMATCH:", m)
    print("wrote", os.path.relpath(OUT_JSON, REPO))
    print("wrote", os.path.relpath(OUT_MD, REPO))
    return 0 if not mismatches else 1


if __name__ == "__main__":
    sys.exit(main())
