# D3 — Fugue/FCQR Reconciliation Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01 · **Deliverable:** D3 (commission §7)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Executor:** Zed · **Date:** 2026-12-14
**Classification:** Reconciliation mapping only. **No FCQR record, row, or `.fugue/future/` file was created, edited, or deleted** (RC-AC-06, RC-AC-07). FCQR remains authoritative.

## 1. Reconciliation method

1. The MVP concern population (D1 inventory, 19 register entries R-01..R-19) was matched against the Fugue future-concern estate, principally:
   - `.fugue/future/fcqr/INDEX.md` — the Future-Concern Query Register, including the Stream G rows (lines ~131–140);
   - `.fugue/future/` subdirectories (including the historical `gov/` lineage GC-01..07, deliberately excluded from MVP scope);
   - `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` addenda.
2. The **by-reference rule** of the FCQR was applied: a Stream G row in `INDEX.md` is a *catalogue pointer* to an underlying record (e.g. `WS4-RESIDUAL-CONCERNS-REGISTER-01.md`, `RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`, the C7A routing records). Where a row and its underlying record diverge in freshness, **the underlying record is current** and the register records it as such.
3. Where no FCQR row and no `.fugue/future/` record exists for an MVP concern, the register records **NONE FOUND**. Per RC-AC-07, no duplicate future-concern record was created to fill the gap; per commission §5, "a concern routed to the future does not gain implementation authority".

## 2. Mapping matrix

| Register ID | Concern | Fugue/FCQR reference | Row type | Currency note |
|---|---|---|---|---|
| R-01 | RC-I11-1 | NONE FOUND | — | FCQR-CURRENT-STATE addenda note only "routing unchanged" (→ ECOS-J, not opened); no record exists |
| R-02 | RC-P4-1 | NONE FOUND | — | Same absence as R-01 |
| R-03 | RC-WS4-1 | FCQR Stream G row `RC-WS4-1` (`.fugue/future/fcqr/INDEX.md`), by-reference to `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` | By-reference row | Underlying record current |
| R-04 | RC-WS4-4 | FCQR Stream G row `RC-WS4-4`, by-reference to the WS-4 register | By-reference row | Underlying record current |
| R-05 | RC-WS4-5 | FCQR Stream G row `RC-WS4-5`, by-reference to the WS-4 register | By-reference row | Underlying record current |
| R-06 | RC-WS4-6 | FCQR Stream G row `RC-WS4-6`, by-reference + dated FCQR addenda (implementation acceptance; five-surface re-freeze green, 2026-12-14) | By-reference row + addenda | Row and addenda current |
| R-07 | RC-FCP-1A | FCQR Stream G row `RC-FCP-1` — **shared parent row** carrying the split disposition; underlying record `RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md` + split addendum | Shared by-reference row | Underlying record current; split recorded |
| R-08 | RC-FCP-1B | FCQR Stream G row `RC-FCP-1` — same shared parent row (by-reference) | Shared by-reference row | Underlying record current; 1B deferral recorded |
| R-09 | C-7b | NO dedicated FCQR Stream G row — see D5 §2 conflict note (routing language says "FCQR Stream G"; the row is absent; Disposition-Log mention only) | Mismatch | Flagged for Authority; no row created (RC-AC-07) |
| R-10 | C-8a | FCQR Stream G row `C-8a`, by-reference to the C7A routing record `D5-C8A-WS3-ROUTING-RECORD.md` | By-reference row | **Row is stale** (pre-dates WS3-A implementation acceptance 2026-12-14); underlying routing/acceptance records are current; by-reference rule resolves in favour of the records |
| R-11 | C-8b | FCQR Stream G row `C-8b`, by-reference to `D6-C8B-WS3-ROUTING-RECORD.md` | By-reference row | Row stale relative to the recorded WS3-B commission (DRAFT FOR ISSUE); underlying routing record current |
| R-12 | RC-WS3A-1 | NONE FOUND (WS3-A-internal concern; never catalogued) | — | Recorded in WS3-A D11 + acceptance disposition §5 |
| R-13 | RC-WS3A-2 | NONE FOUND (WS3-A-internal concern) | — | Recorded in WS3-A D11 + acceptance disposition §5 |
| R-14 | RC-WS3A-5 | NONE FOUND (WS3-A-internal concern) | — | Recorded in acceptance disposition §4 + fixture-completion report |
| R-15 | MVP-GOV1-01 | NONE FOUND in `.fugue/future/` — deliberately excluded from the historical `gov/` lineage (GC-01..07) by the designation instrument | — | Records live in `.fugue/history/CHORAIS-MVP-ER/programme-history/` (locus determination, identifier-mapping record) |
| R-16 | Aggregate-body invocation | NONE FOUND (no formal ID; carried in C7A D7, C7A-CLOSURE §6, WS3-TRANSITION §8.3) | — | Programme-history records current |
| R-17 | Level-S participant work | NONE FOUND (no formal ID; C7A D7 ledger, C7A-CLOSURE §6) | — | Programme-history records current |
| R-18 | Tree-sitter aggregate strategy | NONE FOUND (no formal ID; RC-FCP-1A D16 residual 1, C7A-CLOSURE §6) | — | Programme-history records current |
| R-19 | L-4 / RC-FCP-1 (parent) | FCQR Stream G row `RC-FCP-1` → underlying record `RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md` (preserved untouched by the split addendum) | By-reference row | Underlying record current; parent posture explicitly Authority-reserved |

## 3. Reconciliation outcomes

- **Dedicated FCQR Stream G rows exist for 7 concerns:** RC-WS4-1, RC-WS4-4, RC-WS4-5, RC-WS4-6, RC-FCP-1, C-8a, C-8b. Nine register entries (R-03..R-08, R-10, R-11, R-19) resolve through those seven rows, R-07/R-08 sharing the RC-FCP-1 parent row via the recorded split disposition.
- **NONE FOUND for 10 register entries:** R-01, R-02, R-09, R-12, R-13, R-14, R-15, R-16, R-17, R-18. Each already has authoritative records in programme history, work-dir deliverables, or the WS-4/WS3-A registers; none is lost by the absence of a FCQR row, and none was duplicated into FCQR.
- **Closed historical entries preserved:** RC-WS4-2 and RC-WS4-3 (CLOSED 2026-12-13) were inventoried in D1 for traceability; they carry no FCQR rows by design and remain untouched.
- **FCQR lag observed, not corrected:** the C-8a and C-8b rows reflect their routing-era state and do not yet record WS3-A acceptance or the WS3-B commission recording. Under the by-reference rule the underlying records govern, so this lag is documentary only. Correcting it is an FCQR-ownership act and was **not performed** (RC-AC-06).
- **No ownership overwritten:** no `.fugue/future/` file — including `INDEX.md`, `FCQR-CURRENT-STATE.md`, and the `gov/` lineage — was modified, and no FCQR row was re-titled, re-routed, or re-statused by this register (RC-AC-06).

## 4. Authority-relevant observations (decision inputs only, no self-action)

1. The C-7b routing/row mismatch (R-09 / D5 §2) is the only genuine reconciliation conflict found.
2. The FCQR rows for C-8a/C-8b/RC-FCP-1A lag their underlying records; whether the Authority wishes a FCQR currency pass is an Authority decision, not a register action.
3. The ten NONE FOUND concerns may or may not merit future FCQR catalogue entries; that decision belongs to FCQR ownership, not to this register.

End of D3.
