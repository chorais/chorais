# WR-D4 — Completed, Active and Deferred Work Classification

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01 (§5, §7)
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-15
**Classification model:** Commission §5 (W-A…W-I). Labels are **assessment labels only**, not new Fugue lifecycle states. Method: populations were inspected via WR-D2 inventory + WR-D3 ownership verification + targeted file inspection; no file was classified from its filename alone.

## 1. Population-level classification (43 top-level entries)

| Entry | Class | Rationale (verified) |
|---|---|---|
| `README.md` (root) | **W-C** | Governance source document of the work surface itself (AS-T2-D1); authoritative in place |
| `.DS_Store` (root) | **W-H** | macOS artefact; no governance or evidence value |
| 30 × `AUTHORITY-CHORAIS-MVP-ER-01-*` commission dirs | **W-B** | Completed, accepted execution/verification evidence of closed commissions (WS-1, WS-3, WS-4 all CLOSED; per-commission detail WR-D3 §2) |
| `AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01/` | **W-G** | Pre-ER-01 authority-side assessment, superseded by the ER-01 charter; 3 citations retain historical value |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01/` | **W-C** | Binding Authority disposition (working copy); authoritative copy in programme history |
| `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/` | **W-D** | ADR-lifecycle record — candidate review/revision history that ADR-0162 ratification required be preserved (CM lifecycle) |
| `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01/` | **W-D** | Future-concern lifecycle deliverables (ECOS-J destination preserved) |
| `AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01/` | **W-G** | Commission deliverables D1..D7 only; authoritative register lives in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01/` | **W-C** | Binding closure disposition (working copy) |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01/` | **W-B** | Completed transition/deferral record |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/` | **W-B + W-F** | Executed re-freeze record; contains `manifest-pre-edit-copy-01.json` — preservation-critical reproducibility material |
| `AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/` | **W-B + W-F** | Preparation evidence XM8-D1..D8 with digest-matrix data |
| `AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01/` | **W-B + W-F** | Realisation evidence; `baseline/` holds a full source-tree snapshot |
| `WS3-COMMISSIONING-INPUTS/` | **W-G** | Commissioning inputs consumed by the now-closed WS-3; 1 citation |
| `REGISTRY-ARCHITECTURE/` | **W-E** (+ W-G exception, §2) | Material of a FORMALLY CLOSED programme; owner-governance transfer required |
| `adr-candidates/` | **W-D** | Specialised ADR lifecycle surface (CM-1..CM-5); project-owned, active population |
| `adr-extraction/` | **W-E** | ECOS-F-01..09 extraction material |
| `tranche-candidates/ECOS-F-15/` | **W-E** | ECOS-F:15 (closed) candidate/working material |
| `tranche-candidates/ECOS-F-16/` | **W-E** | ECOS-F:16 (closed) candidate/working material |
| `tranche-candidates/ECOS-F-17/` | **W-A / W-E** | Material adjacent to the **ACTIVE** ECOS-F:17 tranche — retain; classification finalisation belongs to ECOS owner |
| `tranche-candidates/DEMO-AL-MINI-1-chord-visualise-mermaid.md` | **W-E / W-I** | DEMO-ALIGNMENT mini-tranche candidate; owner verification pending |
| `semantic-matrix-capture.txt` | **W-E + W-F** | ECOS-F:5:1 registry invariant corpus (rev 11) — reproducibility material |
| `tmp-wsb5-preserve/` | **W-H** (ECOS-owned) | WS-B-5 helper script; WS-B-5 PRESERVED 2026-12-04; single citation |
| `THIS COMMISSION DIR` (`AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-WORK-STATE-RECONCILIATION-01/`) | **W-A** | Open commission deliverables (this package) |

## 2. Per-file exceptions within classified populations

| File / sub-path | Class | Rationale |
|---|---|---|
| `REGISTRY-ARCHITECTURE/RA-TAX-2-COMMISSION-01.draft.md` | **W-G** | Draft superseded by the programme's formal closure; 49 sibling files remain W-E |
| `WS3-D-MEMORY-.../probes/__pycache__/` (2 bytecode files) | **W-H** | Regenerable bytecode; no evidence value |
| `tmp-wsb5-preserve/propagate.py` | **W-H** | ECOS-F:13 helper; superseded by the executed WS-B-5 preservation package |
| `WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json` | **W-F** (within W-B dir) | Pre-edit manifest copy cited by the re-freeze act — must never be retired |
| `RC-WS4-6-.../baseline/` (full source-tree snapshot) | **W-F** (within W-B dir) | Regression baseline snapshot — retain under any archival act |

## 3. Population totals by class (top-level entries)

| Class | Count | Meaning |
|---|---|---|
| W-A ACTIVE WORK | 1 | This commission's deliverables (+ ECOS-F-17 material co-classed) |
| W-B COMPLETED EXECUTION EVIDENCE | 33 | Closed MVP commissions |
| W-C AUTHORITY/GOVERNANCE RECORD | 3 | README + two binding dispositions (working copies) |
| W-D SPECIALISED LIFECYCLE RECORD | 4 | adr-candidates, CAND-0162 review, ECOS-J concern, (XM8 W-F subsets) |
| W-E CROSS-PROGRAMME MATERIAL | 8 | REGISTRY-ARCHITECTURE, adr-extraction, tranche-candidates ×3, DEMO candidate, semantic corpus, tmp-wsb5 |
| W-F REPRODUCIBILITY MATERIAL | — | Sub-classes inside W-B dirs (see §2) |
| W-G DUPLICATED/SUPERSEDED | 3 | destination-assessment, MVP-register commission copy, WS3-COMMISSIONING-INPUTS, RA draft |
| W-H RETIREMENT CANDIDATE | 3 | .DS_Store, __pycache__, tmp-wsb5-preserve |
| W-I OWNERSHIP UNRESOLVED | 1 | DEMO-AL-MINI-1 (owner verification pending) |

## 4. Deferred classifications

- **DEMO-AL-MINI-1** (W-I): proposed owner DEMO-ALIGNMENT state domain exists; final owner confirmation held for the cross-programme act (WR-D11 D-ACT-2).
- **ECOS-F-17** (W-A/W-E): ECOS-F:17 is live; this assessment records RETAIN IN WORK and defers final disposition to ECOS owner governance (no retirement proposed).
