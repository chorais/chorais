# State Preservation Manifest — ECOS-F:16

**Created:** 2026-12-10 by `fugue-tranche-closure` v1.1 Phase 2 under
AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01 (§2 Commission).
**Purpose:** preserve Fugue's operational history for ECOS-F:16 as
byte-exact closure-entry snapshots. These copies are immutable tranche
records (Historical State Evidence).

## Preserved Artefacts (SHA-256, closure-entry state)

| Artefact | SHA-256 | Lines |
|---|---|---|
| `active-tranche.md` | `449ee7cd55b0656d37ab7de8fd029df1394976b2eee4deae4367a87d762f9a67` | 111 |
| `initial-decor.md` | `8451dd037bc439e3ba80b70c23b183cb21f37aef0d36a3a5f35ffc8b3b356363` | 106 |
| `startup-report.md` | `24b08cbc8cffd7476d5d46a4c24e7b445a9d7dbd0dae67c35a667bde569dedc8` | 103 |
| `tranche-decor.md` | `0b9cc44e055048534af9a32972e729f71adc97a31fad1dc79e0f8b58ec0e0fcc` | 1,276 |
| `tranche-map.md` | `04e6e6adea8ae25fbd3d9f8062f3d462742131b7462b8fadb36cc843075e8370` | 11,975 |
| `tranche-open-report.md` | `1de95cb5bdeca419b4d40a6cb7dd9a89281f73aa939c653fa5f1c87e53c96ef7` | 171 |

Source domain: `.fugue/state/ecos/` (live working state at closure entry,
2026-12-10, registry posture refresh 450 — PRESERVATION-02 write point).

## Preservation Rules Applied

- Byte-exact copies; no edits, no synthesis, no normalisation, no
  rewriting.
- `tranche-map.md` is preserved here as a closure-entry snapshot; the
  live file continues to exist and receives the closure entry (Phase 13)
  — the live file, not this snapshot, is the continuing programme
  continuity record.

## Disclosures

1. **`tranche-reconcile-report.md` absent** — ECOS-F:16 never ran
   `fugue-reconcile`; no such file existed in `.fugue/state/ecos/` at
   preservation time. Reconciliation evidence of record is the authority
   disposition chain (see `reconciliation-record.md`). Absence documented
   here per the F:15 precedent (disclosure, not backfill).
2. **`initial-decor.md` / `startup-report.md` regenerated** 2026-12-09 by
   `fugue-startup` v1.3 — the prior (F:15-era) copies were retired with
   ECOS-F:15 closure state and preserved at
   `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/`
   (`initial-decor-ECOS-F-15-closed.md`,
   `startup-report-ECOS-F-15-closed.md`). Regeneration is disclosed in
   both files' headers; no F:16-era history is lost.
3. **`tranche-decor.md` staging mirror** — `.fugue/state/ecos/tranche-decor.md`
   is the staging mirror of the authoritative tranche DECOR at
   `Tranche-16-Operationalisation-Validation/DECOR.md` (kept in sync
   throughout the tranche, header-only differences asserted at each
   paired edit). Both copies are preserved evidence; the authoritative
   promoted copy is the tranche-directory `DECOR.md`.
4. **`prior-tranche.md` (F:15-era) not copied here** — it is tranche-span
   continuity state, not F:16-local state; it is preserved by the Phase
   13 retirement as `prior-tranche-ECOS-F-15-superseded.md` under
   `ECOS-F/state/` (programme precedent).
