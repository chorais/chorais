# WS3-D D14 — Documentation Designator Matrix Updates (Gate WS3-D10)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01

## 1. Determination

**Gate WS3-D10: SATISFIED.** All three additive designator matrices updated; no
complete tutorial generation; the future docs-examples skill remains unimplemented;
ECOS-J remains the future documentation owner.

## 2. Updates (all additive)

### docs/examples-matrix.md — DOC-EX-041..049 (new WS3-D family section)

| Designator | Content | Fixture / evidence | Status |
|---|---|---|---|
| DOC-EX-041 | Memory write / slot-pairing (fd06) | fd06 | READY-FOR-GENERATION |
| DOC-EX-042 | Cross-execution retrieval (fd07 + `test_sqlite_scope_backend_d3.py`) | fd07 | READY-FOR-GENERATION |
| DOC-EX-043 | Missing-value negative (fd10 + fd08) | fd10, fd08 | READY-FOR-GENERATION |
| DOC-EX-044 | `default` on missing (fd08) | fd08 | READY-FOR-GENERATION |
| DOC-EX-045 | `exists` (fd09) | fd09 | READY-FOR-GENERATION |
| DOC-EX-046 | Declared output: literal / multiple / structured (fd01–fd03) | fd01–fd03 | READY-FOR-GENERATION |
| DOC-EX-047 | Transformed + join-selected output (fd04/fd05) | fd04, fd05 | READY-FOR-GENERATION |
| DOC-EX-048 | CLI OUTPUTS block (OB gates) | reporter + envelope surfaces | READY-FOR-GENERATION |
| DOC-EX-049 | Governance-refusal-at-output negative | **fixture reference explicitly UNRECORDED** — refusal evidence is executor-level; RC-WS3A-2 notes there is no authored governance syntax; flagged for generation time, not fabricated | EVIDENCE-PENDING |

Index rows, cross-reference rows (WS3-D family line; WT/TUT consumption lines) and the
Summary (48 READY-FOR-GENERATION / 1 EVIDENCE-PENDING / 49 total) and corpus-status line
(sanity 138/138, 2026-12-15 WS3-D gate; unit 10,499/12/0) updated.

### docs/walkthrough-matrix.md

- **DOC-WT-005 promoted** from EVIDENCE-PENDING placeholder to R4 READY-FOR-GENERATION
  (full record rewritten with realised evidence; retains the warning that
  `tests/fixtures/scena/memory.chord` predates WS3-D).
- **DOC-WT-008** added (publishing declared outputs) and **DOC-WT-009** added (memory
  persistence workflow) after WT-007.
- Index, cross-refs, Summary (7 READY-FOR-GENERATION / 1 EVIDENCE-PENDING / 9 total),
  corpus line updated.

### docs/tutorials-matrix.md

- **DOC-TUT-006 promoted** from EVIDENCE-PENDING to R4 READY-FOR-GENERATION (full record
  rewritten).
- **DOC-TUT-011** added (memory/persistence/output developer journey) after TUT-010.
- DM-D6 header note updated (WS3-D placeholders promoted additively; remaining
  EVIDENCE-PENDING: WS-5, WS-6/Lattice, MCP); cross-refs and Summary (9 READY-FOR-GENERATION
  / 2 EVIDENCE-PENDING / 11 total) updated.

## 3. Record reconciliation

Verified record counts: 49 EX / 9 WT / 11 TUT; index tables reconcile with body records
(EX 57 = 49 index + 8 cross-ref; WT 17; TUT 21). Existing designators were not renumbered;
all earlier WS3-C designators preserved.
