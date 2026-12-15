# WR-D9 — Reproducibility and Retirement Candidate Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§10)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Mandatory condition applied (§10):** no artefact retired merely because it appears temporary. Each candidate below was checked against accepted evidence, open future concerns, regression baselines, ADRs, preservation obligations and historical Authority records.

## 1. RETAIN — reproducibility material (non-negotiable)

| Artefact | Dependency established | Retention basis |
|---|---|---|
| `WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json` | Cited by the re-freeze act's §6 execution-authority conditions | Recoverable pre-edit manifest copy — the rollback anchor of the XM8 preservation act |
| `WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/` digest matrices | XM8-D1..D8 authoritative evidence | Digest reconciliation chain |
| `RC-WS4-6-.../baseline/` full source-tree snapshot | WS-4 regression baseline | Reproducing accepted WS-4 results |
| Parser baselines / fixture corpora in fixture-corpus dirs | Chord sanity (141/141) evidence | Regression baselines |
| Sanity logs, probe outputs in WS3-D realisation dirs | System Probe execution evidence | Evidence reproduction |
| `semantic-matrix-capture.txt` | ECOS-F:5:1 invariant corpus (rev 11) | Reproducibility corpus cited by ECOS records |
| `adr-candidates/` scripts and evidence | CM lifecycle | Specialised lifecycle |
| `tranche-candidates/ECOS-F-17/` scripts (map-fix-452.py, registry-refresh-452.py) | **ACTIVE ECOS-F:17** working material | No retirement while the tranche is live |
| `README.md` (work surface governance) | AS-T2-D1 / PWA rules | Governance source |
| `.fugue/work.txt` (repo-level) | Commission §4 inventory baseline | Historical snapshot; untouched |

## 2. Retirement candidates — individually justified

| Candidate | Check against §10 obligations | Justification | Risk if retired | Required act |
|---|---|---|---|---|
| `WS3-D-MEMORY-.../probes/__pycache__/` (2 bytecode files, excluded from WR-D2 per-file population) | Not cited by any accepted evidence, concern, baseline, ADR or record | Regenerable CPython bytecode caches; excluded from the inventory by generation rule | None — regenerated on next interpreter run | Retirement act (D-ACT-3); even this requires explicit Authority permission per PWA-6 |
| `.DS_Store` (work root, 49,156 bytes) | Not cited anywhere | macOS Finder artefact; no governance or evidence content | None | Retirement act (D-ACT-3) |
| `tmp-wsb5-preserve/propagate.py` (1 citation) | Single citation located and reviewed; WS-B-5 PRESERVED 2026-12-04 with its own preservation package | Helper superseded by the executed WS-B-5 preservation package | Low — the preserved package is the authoritative record | Retirement act (D-ACT-3), routed with ECOS owner notification |
| `REGISTRY-ARCHITECTURE/RA-TAX-2-COMMISSION-01.draft.md` | Draft superseded by programme's formal closure | Superseded draft (W-G); sibling 49 files remain preserve-class | Low — closure record supersedes it | Not proposed for deletion — proposed for **archive with mapping** under D-ACT-2; deletion would require a separate determination |

## 3. §10 checklist verification per candidate

| Candidate | Accepted-evidence dependency | Open-concern dependency | Regression baseline | ADR dependency | Preservation obligation | Historical record |
|---|---|---|---|---|---|---|
| `__pycache__/` ×2 | none | none | none | none | none | none |
| `.DS_Store` | none | none | none | none | none | none |
| `tmp-wsb5-preserve/` | superseded | none | none | none | superseded by executed package | single legacy citation documented |
| RA-TAX-2 draft | superseded | none | none | none | closure record authoritative | draft retained via archive-mapping proposal |

## 4. Reconstructible-output screening

Other generated-looking material (probe outputs, sanity logs, capture files) was screened and **retained**: each is cited by an accepted-evidence chain or constitutes the only recorded capture of an execution (e.g. semantic-matrix-capture.txt rev 11). None qualifies as "duplicate generated files" or "unreferenced cache artefacts".

## 5. Conclusions

- RR-1: Exactly **three** retirement candidates exist, each individually justified; none may be retired without the explicit retirement act (D-ACT-3).
- RR-2: The estate's reproducibility spine (XM8 pre-edit copy, baselines, fixture corpora, invariant corpus) is fully identified and will be explicitly protected in any archival act.
- RR-3: Total retirement opportunity is ~62 KB of the 14,484,273-byte estate — this assessment is about governance clarity, not space recovery.
