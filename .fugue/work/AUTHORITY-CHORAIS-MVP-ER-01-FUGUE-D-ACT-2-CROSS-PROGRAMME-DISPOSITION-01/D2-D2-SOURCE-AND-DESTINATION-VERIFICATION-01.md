# D2-D2: Source and Destination Verification

Commission: AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-2-CROSS-PROGRAMME-DISPOSITION-01
Deliverable: D2-D2 (§7)
Status: ASSESSMENT ONLY — NO TRANSFER EXECUTED · Verified 2026-12-15

## 1. Source verification

Source populations and digest baselines are taken from WR-D2 (`.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01/WR-D2-ARTEFACT-INVENTORY-MANIFEST-01.json`), per the governing reconciliation disposition. Digest verification at execution time (if ever authorised) SHALL recompute per WR-D2 methodology (per-dir sha256 over sorted `"<fugue:work/<relpath>> <file-sha256>"` lines, newline-joined, no trailing newline).

| Population | Files (WR-D2) | Source path | Verified present 2026-12-15 |
|---|---|---|---|
| REGISTRY-ARCHITECTURE/ | 50 | `.fugue/work/REGISTRY-ARCHITECTURE/` (incl. `RA-TAX-2-COMMISSION-01.draft.md`, `REAL-CHO-01..04`, `REAL-LAT-01..04`, `RVR-REAL-CHO-01`, …) | YES |
| adr-extraction/ | 11 | `.fugue/work/adr-extraction/` (`ECOS-F-01..09` reports, `README.md`, `canonical-contract-register.md`) | YES |
| tranche-candidates/ECOS-F-15/ | part of 361 | `.fugue/work/tranche-candidates/ECOS-F-15/` | YES |
| tranche-candidates/ECOS-F-16/ | part of 361 | `.fugue/work/tranche-candidates/ECOS-F-16/` | YES |
| tranche-candidates/ECOS-F-17/ | part of 361 | `.fugue/work/tranche-candidates/ECOS-F-17/` | YES — **RETAIN IN WORK (active)** |
| semantic-matrix-capture.txt | 1 | `.fugue/work/semantic-matrix-capture.txt` | YES |
| DEMO-AL-MINI-1 | 1 | `.fugue/work/tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md` | YES — **HELD FOR OWNER CONFIRMATION** |

Scope notes:
- The three `tranche-candidates/` sub-populations are subsets of the 361-file tranche-candidates directory; per-population file counts and digests SHALL be derived from WR-D2 at any future execution, not reconstructed from directory listing.
- D-ACT-3 has already retired `tmp-wsb5-preserve/` (verified in the reconciliation directory); it is not part of the D-ACT-2 population.
- ECOS-F-17 material is explicitly excluded (disposition §2, §5): active ECOS-F working state stays under ECOS governance.

## 2. Destination verification (assessed, not confirmed)

| Population | Candidate destination | Destination status |
|---|---|---|
| REGISTRY-ARCHITECTURE/ | `.fugue/history/REGISTRY-ARCHITECTURE/` — exists, contains `programme-charter.md`, `programme-completion-model.md`, `ECOS-F-RESTART-BRIEFING-01.md`, `PRR-01/`, `RA-ADR-1/`, `RA-API-4/`, `RA-CORE-1/`, `RA-FED-5/`, `RA-REL-3/`, `RA-TAX-2/` | Structurally suitable; **confirmation requires owner-governance act** because the programme is closed |
| adr-extraction/ | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` (Tranche-1..9 records) | Destination exists; tranche-level placement TBD by ECOS owner |
| ECOS-F-15/ | ECOS-F Tranche-15 records | Destination exists (F:15 CLOSED); placement TBD by ECOS owner |
| ECOS-F-16/ | ECOS-F Tranche-16 records | Destination exists (F:16 CLOSED); placement TBD by ECOS owner |
| semantic-matrix-capture.txt | ECOS-F Tranche-5 reproducibility records | Destination exists (F:5 closed); must preserve digest + reproducibility citation |

## 3. Verification gates

- D2-G4 (source digests verified): baselines exist in WR-D2; final verification SHALL occur at execution, only after D2-G2 is satisfied.
- D2-G3 (historical destination authorised): structurally identified, but NOT yet Authority-confirmed by any receiving programme — remains open.

**Conclusion: sources verified as present and baselined; destinations identified but unauthorised; no execution.**
