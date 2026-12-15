# DACT1-D6: Reproducibility and Active-Dependency Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-1-HISTORICAL-PRESERVATION-01
**Governing disposition:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-DISPOSITION-01
**Parent assessment:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (WR-D5, WR-D8, WR-D9)
**Executor:** Zed · **Authority:** figurativelycthulhu
**Status:** COMPLETE · **Authority:** READ-ONLY ASSESSMENT (no dependency is discharged by this document)

---

## 1. Purpose

Commission §8 (Specialised Preservation Riders) §8.4 and Phase B §10 (Working-Copy Retirement Assessment) require that, before any working copy is retired, the Executor establish whether it is required for reproducibility or consumed by an active obligation. This deliverable records that assessment for every preserved population.

The mandatory §10 checks applied per population:

1. Does an open commission still consume it?
2. Does a test or script reference the original path?
3. Does an ADR lifecycle require the working copy?
4. Does an open future concern depend on it?
5. Does XM8 preservation require it?
6. Is it needed for reproducibility?
7. Would removal invalidate an accepted citation?
8. Is the historical destination independently usable?

## 2. Reproducibility Assessment

### 2.1 Mandated retention — RC-WS4-6 parser baseline (Commission §8.4)

`AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01` contains the accepted RC-WS4-6 Level-S timeout-language realisation evidence including the parser-reproduction baseline. Commission §8.4 mandates:

> "The RC-WS4-6 parser baseline and other accepted reproduction artefacts SHALL be preserved in full. Their working copies SHALL remain until their continuing operational necessity has been separately determined."

**Disposition: RETAIN IN WORK.** Byte-faithful Phase A preservation exists, but §8.4 prohibits working-copy retirement until a separate determination. No further authority is exercised here.

### 2.2 Population-level reproducibility scan

All 35 source populations were scanned for script, baseline, digest-ledger and test-input artefacts:

| Population class | Content | Reproducibility exposure |
|---|---|---|
| WS-1 workstream population (`WS1-EXECUTION-IMPLEMENTATION-01`) | 18 execution records + 17 probe/fixture-generation scripts (`probe_*.py`, `gen_*.py`, `dump_onboarding_runtime.py`) | Scripts are one-off Phase-0..5 diagnostic/generation probes. Accepted runtime artefacts (fixtures, baselines, digests) live in `tests/`, `cmd/`, XM8 manifest — not in this directory. No test or script in `tests/`, `scripts/`, `cmd/` references the working directory paths (0 live-path hits). Classified HOLD FOR AUTHORITY (see D8) — the scripts are preserved in the historical destination and remain retrievable. |
| WS-3 workstream populations | Realisation records, conformance evidence, `investigation-*.md` documents; no scripts | Document-only; accepted reproducibility substrate (fixtures, golden tests, XM8 manifest) unchanged. |
| WS-4 workstream population | Coordination/parallelism records and deliverable compilations; no scripts | Document-only. |
| XM8 populations (SIX-ENTRY-PRESERVATION, CONSOLIDATED-REFREEZE, CONSOLIDATED-REFREEZE-PREPARATION, XM8-BLOCKER) | Freeze ledgers, re-freeze requests, execution records, pre-edit manifest copy, lockdown evidence | Commission §8.3 riders: all XM8 evidence preserved in historical destination incl. `manifest-pre-edit-copy-01.json` (DACT1-D5 verified). Live XM8 manifest untouched; freeze/re-freeze chain fully reconstructible from history. |
| CHORD-FIXTURE-CORPUS-PRESERVATION-01 | 12 documents + 3 sanity JSON + 4 sanity logs + 1 txt | `D9-FUTURE-PARSER-REBUILD-BASELINE-RECORD.md` is a **record about** a future parser-rebuild baseline — the baseline artefacts themselves live in the accepted test estate, not in this directory. All 8 log/json/txt files verified 0 references from `tests/` and `scripts/` (basename-level grep). Document/log evidence only. |
| RC-WS4-6 population | Parser-reproduction baseline + realisation evidence | **RETAIN IN WORK** per §8.4. |
| All remaining populations | Documents, records, manifests (`.md`, `.json`) | No script, baseline, digest, or test-input artefacts present. |

### 2.3 Accepted-reproduction substrate integrity

The accepted reproduction substrate for the MVP programme remains intact and is untouched by D-ACT-1:

- XM8 manifest (398 members, final digest `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`) — unchanged.
- `tests/`, `scripts/`, `cmd/`, `internal/` estates — unchanged (0 modifications by Phase A; verified in Phase A results).
- `docs/adr/` — clean (DACT1-D5 §2).
- `.fugue/future/` — clean (DACT1-D5 §3).

## 3. Active-Dependency Assessment

Live-record citation analysis (method: recursive grep of working-path strings and commission identifiers across `.fugue/programmes/`, `.fugue/state/`, `.fugue/future/`, `docs/`, `tests/`, `scripts/`, `cmd/`, `internal/`, `.agents/`):

### 3.1 Populations cited by live records (retirement blocked)

| Population | Live citation | Effect |
|---|---|---|
| `MVP-RESIDUAL-CONCERNS-REGISTER-01` | State register `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (self) | Working copy is the live register itself — RETAIN/HOLD. |
| Populations cited by `active-tranche.md`, FCQR current-state/index, or state register | Per-population detail in DACT1-D8 | §11 mandatory safeguard → HOLD FOR AUTHORITY (retirement requires additive citation migration in active records — Authority-visible). |

### 3.2 Populations with historical-only citations

Nine populations showed zero live-path and zero live-identifier citations requiring the working copy:

- Every originating instrument is PRESENT in `.fugue/history/CHORAIS-MVP-ER/programme-history/` for 5 of 9 (`CHORD-FIXTURE-CORPUS-PRESERVATION`, `STANDING-PAUSES-REVIEW`, `WS3-CLOSURE-ASSESSMENT`, `WS3-DATA-FLOW-AND-BINDING-REALISATION`, `XM8-BLOCKER-EVIDENCE-COMMISSION`); identifier citations in live records point to those instruments (e.g. `active-tranche.md` L366: "RECORDED VERBATIM at `.fugue/history/CHORAIS-MVP-ER/programme-history/`").
- `WS1-EXECUTION-IMPLEMENTATION-01` — instrument PRESENT in programme-history; 8 live unit tests cite the **instrument identifier** with § references (resolvable through programme history), but `.fugue/programmes/INDEX.md` L228 contains a live citation to the **working path** ("full text preserved byte-faithful at `.fugue/work/.../COMMISSION.md`") → §11 safeguard applies → **HOLD FOR AUTHORITY**.
- `WS1-IMPLEMENTATION-READINESS-01` — identifier cited in `INDEX.md` L229 as a commission Work Unit A within the CS-B ratification instrument (`WS1-CERTIFIED-SURFACE-RATIFICATION-01`, PRESENT in programme-history); no live-path citation. Identifiable without the working copy.
- `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01`, `WS1-PREIMPLEMENTATION-DECISIONS-01`, `WS1-SEMANTIC-REALISATION-AUDIT-01` — Executor deliverable packages (one document each), no Authority instrument and zero live citations; fully resolvable via their Phase A historical copies.

### 3.3 Cross-population references inside preserved work material

References from preserved evidence files to working paths (e.g. WS3/WS4 records citing WS1 paths; reconciliation WR-D2/D8; programme-history instruments citing `.fugue/work/` paths) are **historical records** — never rewritten per Commission §7/§13. All such citations remain resolvable through DACT1-D4 reference mapping and the byte-faithful historical copies.

## 4. Historical-Destination Usability

Each retired population's Phase A historical copy was verified byte-faithful (396/396 digests matched, `phase-a-preservation-results-01.json`). The historical destination is independently usable: commission identity, digests and governing-instrument references are preserved per DACT1-D4.

## 5. Determination

| Check | Result |
|---|---|
| RC-WS4-6 §8.4 retention honoured | PASS — RETAIN IN WORK |
| No accepted reproduction artefact resides solely in a retiring population | PASS — all 9 candidates document-only |
| XM8 reproduction chain reconstructible from history | PASS |
| Live-record dependencies identified for every population | PASS |
| Historical destination independently usable | PASS |

**REPRODUCIBILITY AND ACTIVE-DEPENDENCY ASSESSMENT: COMPLETE.**

---

*End of DACT1-D6.*
