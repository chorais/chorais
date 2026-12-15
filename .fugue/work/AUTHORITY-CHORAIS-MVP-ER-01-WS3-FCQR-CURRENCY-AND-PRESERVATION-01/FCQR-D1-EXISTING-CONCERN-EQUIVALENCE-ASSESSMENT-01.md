# FCQR-D1 — Existing Concern Equivalence Assessment

**Authority act:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-FCQR-CURRENCY-AND-PRESERVATION-01
**Executor:** Zed · 2026-12-15 · Recording authority only (act §1: "complete ownership and traceability, not automatic concern closure")

## Method

Searched `.fugue/future/` (all subdirectories: `fcqr/`, `ecos/`, `gov/`, `dx/`, `rc/`, `post-1.0/`, `unestablished/`, `future-concern-register.md`, `programme-mapping-register.md`) for identifiers and content equivalent to the seven reported missing dedicated FCQR entries, and checked the existing FCQR INDEX Stream G population for duplicates.

## Findings

| Concern | Equivalent existing record? | Evidence |
|---|---|---|
| RC-WS3D-1 | NONE — no dedicated FCQR row or `.fugue/future/` record exists. Register R-24 is the single authoritative record; the CAND-0162 ratification register addendum explicitly recorded "No FCQR row created" pending the destination-establishing act | grep across `.fugue/future/`: only narrative mentions in `FCQR-CURRENT-STATE.md` addenda |
| RC-WS3C-2 | NONE — register R-22 records "Fugue reference: NONE FOUND… aligned with RC-WS4-1's FCQR Stream G lineage (R-03) — no duplicate record created" | grep: no row, no record |
| RC-WS3C-3 | NONE — register R-23 records "Fugue reference: NONE FOUND" | grep: no row, no record |
| RC-SUTARTI-1 | NONE — the Q6 register addendum performed a duplicate check: "no existing Sutarti CLI output-option concern (only transport/federation entries ED-09 … and a federation-evaluator runtime reference)"; those are unrelated | grep: no row, no record |
| RC-CLI-A16-1 | NONE — register R-26 first recorded the concern; no FCQR row exists | grep: no row, no record |
| RC-I11-1 | NONE — register R-01 records "Fugue reference: NONE FOUND (no FCQR row; no `.fugue/future/` record…)" | grep: no row, no record; the ECOS developer-documentation future-concern file mentions RC-I11-1 only to state its routing is additive and not replaced |
| RC-P4-1 | NONE — register R-02 records the same absence as RC-I11-1 | grep: no row, no record |

## Duplicate check against existing Stream G rows

Existing Stream G rows (8): RC-WS4-1, RC-WS4-4, RC-WS4-5, RC-WS4-6, RC-FCP-1, C-8a, C-8b, C-7b.
None of the seven concerns duplicates an existing row: RC-WS3C-2 shares only a *destination family*
with RC-WS4-1 (Chord language/contract evolution) and is recorded **by-reference** in its Destination
cell, not as a duplicate row; RC-WS3D-1 is unrelated to any existing row; RC-I11-1 and RC-P4-1 are
distinct from the ED federation entries.

## Conclusion

Seven dedicated rows are required and no equivalent row or record exists. **No duplicate concern will
be created; no existing identifier is superseded.**
