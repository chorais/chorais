# LRV-TRACEABILITY-MATRIX-01 — RTM-INDEX Acceptance Recommendation

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-LRV-TRACEABILITY-MATRIX-01 (COMMISSIONED) -->
<!-- Executor session; no authority act created. The traceability determination remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 LRV
- **Status:** CANDIDATE — executed 2026-12-09
- **Deliverable set:** RTM-1..RTM-6 (six required matrices) at `[TC]/LRV/`:
  1. `LRV-TRACEABILITY-MATRIX-01-RTM1-capability-realisation-matrix.md`
  2. `LRV-TRACEABILITY-MATRIX-01-RTM2-journal-replay-trace-matrix.md`
  3. `LRV-TRACEABILITY-MATRIX-01-RTM3-canonical-example-matrix.md`
  4. `LRV-TRACEABILITY-MATRIX-01-RTM4-documentation-matrix.md`
  5. `LRV-TRACEABILITY-MATRIX-01-RTM5-coverage-gap-matrix.md`
  6. `LRV-TRACEABILITY-MATRIX-01-RTM6-user-journey-matrix.md`
- **Activation context:** `AUTHORITY-ECOS-F-15-LRV-S11-DISPOSITION-02.md` issued — S11 COMPLETE · ACCEPTED; EX-L1..L6 canonical; TRACEABILITY-MATRIX-01 activated as primary input into S12 Coverage Validation.

## 1. Coverage summary

| Matrix | Rows | Key result |
|---|---|---|
| RTM-1 Capability Realisation | 18 semantic/epistemic (A1..A18) + 19 runtime realisation (B1..B19) = **37 capabilities** | Every capability mapped to origin, acceptance act, canonical/corpus example, verification pack, journal family, replay family, harness, demonstration path. Seed: S11 L-M1 (12/12 trace) + RV-01/RV-02 |
| RTM-2 Journal & Replay Trace | 9 LRV estates + 4 cross-estate families | Every journal family mapped with live variant, replay twin, capture convention; two estates without replay twins disclosed with reasons of record |
| RTM-3 Canonical Example | **12 canonical examples** (CAN-1..6 of record + EX-L1..L6 newly designated, executor-numbered CAN-7..12) + 4 corroborating corpus groups | Every canonical example mapped to estate, journal family, replay family, demonstration path |
| RTM-4 Documentation | 22 documentation surfaces by audience | Architecture and governance orientation extracts, registers, acts, ADRs, programme state — audience-addressable |
| RTM-5 Coverage Gap | **17 classified items** (G1..G17), 0 uncategorised | No Architecture Risk rows; gaps are scope boundaries, disclosed differences, or filing actions destined for S13/WS-F/WS-S/LRV2 |
| RTM-6 User Journey | 8 commissioned journeys, all passing the integrity check | Every journey question answered with a direct canonical path + acceptance act + replay path |

## 2. Acceptance-criteria determination (executor assessment)

| Criterion | Status | Evidence |
|---|---|---|
| **AC-RTM-1** Every realised capability mapped | **SATISFIED** | RTM-1 §2/§3 (37 rows); no capability identified by L-M1/RV-01/RV-02 left unmapped |
| **AC-RTM-2** Every capability traceable to accepted evidence | **SATISFIED** | Every row cites an act or verification pack of record; the single hedged citation (A1 S5-R1 chain) is disclosed |
| **AC-RTM-3** Every canonical example mapped | **SATISFIED** | RTM-3 §1 (12/12) + §2 corroborating corpus |
| **AC-RTM-4** Every replay path identified | **SATISFIED** | RTM-2 §2 (replay twins per family) + §3 conventions + disclosed no-replay estates |
| **AC-RTM-5** Reviewer locates proof without programme-history review | **SATISFIED** | RTM-4 audience surfaces + RTM-6 journeys with named start points and acts |
| **AC-RTM-6** No realised capability lacks a trace path | **SATISFIED** | RTM-5: all 17 items are classified non-trace gaps; no missing trace for a realised capability |

## 3. Findings and disclosures of record

1. **Executor numbering CAN-7..CAN-12** applied to EX-L1..L6 for matrix completeness — the Authority may renumber or issue its own designators at disposition.
2. **A1 S5-R1 acceptance act** cited through the L-M1 seed and the `[ECOS-F]` LRV-S5/S6 act chain (no single disposition filename verified for the S5 corpus leg) — disclosed.
3. **RTM-1 §B column adaptation** — implementation capabilities demonstrated via Go verification estates and the LRV harness rather than canonical corpus examples — disclosed.
4. **WS-E-4-REVIEW estate location** unconfirmed in the candidates tree while its disposition is cited downstream — carried as G6 for Authority confirmation.
5. Documentation-filing gaps (G3–G7) concentrate ahead of **S13**; none blocks S12.
6. No inventory agent modified any file; all matrices are synthesised from read-only surveys of `[ECOS-F]`, `[TC]`, `[T15]` and the programme state of record.

## 4. Recommendation

**RECOMMEND ACCEPTANCE** of the TRACEABILITY-MATRIX-01 deliverable set (RTM-1..RTM-6 + this index) as the capability-traceability record of the ECOS-F:15 programme, and recommend the matrices be consumed as the primary input into:

- **S12 Coverage Validation** — RTM-5 is the coverage-ledger seed; RTM-1 is the capability ledger.
- **S13 Final Realisation Assessment** — RTM-5 items G3–G10 are the S13 filing/closure agenda.

On acceptance, the matrix estate fulfils the Authority's intent of record: a single artefact set functioning simultaneously as documentation, demonstration guide, audit aid, maintenance aid, onboarding aid and coverage evidence.
