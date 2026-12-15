# D1 — Existing Concern Inventory

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-MVP-RESIDUAL-CONCERNS-REGISTER-01
**Executor:** Zed · **Date:** 2026-12-14 · **Classification:** read-only inventory, no implementation

## Method

Every concern in the commission §4 population was traced to its authoritative
record by grep across `.fugue/history/CHORAIS-MVP-ER/programme-history/`,
`.fugue/state/CHORAIS-MVP-ER/`, `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-*/`
and `.fugue/future/`. Supersession order was derived from instrument dates and
the session log (`active-tranche.md`). Later instruments supersede earlier
ones; no identifier was invented where an authoritative identifier exists.

## Inventory (19 concerns)

| # | Identifier | Authoritative underlying record | Status (latest, 2026-12-14) | Last governing instrument |
|---|---|---|---|---|
| 1 | RC-I11-1 | `WS1-I11-ACCEPTANCE-DISPOSITION-01` §4; WS-1 closure §5/§8 | OPEN, deferred to ECOS-J | WS-1 closure chain + 2026-12-14 reaffirmations (SEQUENCING-REALIGNMENT, C7A D7) |
| 2 | RC-P4-1 | `WS1-PHASE4-ACCEPTANCE-DISPOSITION-01` §5.5/§7; WS-1 closure §5/§8 | OPEN, deferred to ECOS-J / bridge diagnostics | WS-1 closure chain + 2026-12-14 reaffirmations |
| 3 | RC-WS4-1 | `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (underlying), FCQR Stream G row | OPEN, DEFERRED | WS4 acceptance §5 (2026-12-13); RC-WS4-6 acceptance §10 reaffirms deferred |
| 4 | RC-WS4-4 | `WS4-RESIDUAL-CONCERNS-REGISTER-01.md`, FCQR Stream G row | OPEN, DEFERRED WITH ACCEPTANCE GATE (R4 realised; R5 blocked) | WS4 acceptance §5; WS4-CLOSURE-CONFIRMATION-01 |
| 5 | RC-WS4-5 | `WS4-D9-REPLAY-ASSESSMENT-01.md`; WS4 register; FCQR Stream G row | OPEN, DEFERRED | WS4 acceptance §5 |
| 6 | RC-WS4-6 | `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` + RC-WS4-6 language commission D1–D13; FCQR Stream G row | OPEN — implementation accepted, five-surface re-freeze executed green; final closure Authority-reserved | `RC-WS4-6-IMPLEMENTATION-ACCEPTANCE-01` D-7; FCQR addendum (re-freeze green) |
| 7 | RC-FCP-1A | `RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01` D1–D16; FCQR Stream G `RC-FCP-1` row (split) | TECHNICAL IMPLEMENTATION ACCEPTED, PRESERVATION CARRIED (R4 with limitations) | `WS3-TRANSITION-AND-XM8-DEFERRAL-01` §8.1/§12 |
| 8 | RC-FCP-1B | Same underlying record as RC-FCP-1; D13 scope evidence | OPEN, DEFERRED | `WS3-TRANSITION-AND-XM8-DEFERRAL-01` §8.2/§12 |
| 9 | C-7b | RC-FCP-1A commission D7 §5 / D16; `C7A D7-CONSOLIDATED-FUTURE-CONCERN-LEDGER.md` | OPEN, DEFERRED (FCQR Stream G catalogue position; no Stream G row — see D5) | `C7A-CLOSURE-DISPOSITION-01` table |
| 10 | C-8a | C7A `D5-C8A-WS3-ROUTING-RECORD.md`; FCQR Stream G row | IMPLEMENTATION ACCEPTED, FINAL CLOSURE CONDITIONAL (fixture gate satisfied) | `WS3-A-ACCEPTANCE-DISPOSITION-01` §3/§9 |
| 11 | C-8b | C7A `D6-C8B-WS3-ROUTING-RECORD.md`; FCQR Stream G row | OPEN, owned by WS3-B (commission recorded DRAFT FOR ISSUE) | `WS3-A-ACCEPTANCE-DISPOSITION-01` §8; WS3-B commission |
| 12 | RC-WS3A-1 | `WS3-A-D11-RESIDUAL-CONCERNS-AND-SUCCESSOR-DEPENDENCIES-01.md` | OPEN, routed to WS3-B | `WS3-A-ACCEPTANCE-DISPOSITION-01` §5/§9 |
| 13 | RC-WS3A-2 | `WS3-A-D11-...-01.md`; FA-07 disclosure | OPEN, routed to MVP-GOV1-01 | `WS3-A-ACCEPTANCE-DISPOSITION-01` §5/§9 |
| 14 | RC-WS3A-5 | `WS3-A-D11-...-01.md` → converted to mandatory gate by acceptance §4 | EXECUTED AND SATISFIED; CLOSURE-ELIGIBLE; closure Authority-reserved | `WS3-A-FIXTURE-COMPLETION-REPORT-01.md` §7; active-tranche |
| 15 | MVP-GOV1-01 | `MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01.md` + identifier-mapping record | OPEN — enforcement locus ADJUDICATED (APPROVE WITH CONDITIONS, GC1–GC8, GOV1-01..10); closes only on accepted GOV1 evidence (Authority-reserved) | Locus determination (2026-12-14); pre-issue safeguard PASSED |
| 16 | Aggregate-body invocation (no formal ID) | RC-FCP-1A D16 residual 7; C7A D6 §6/D7; WS3-TRANSITION §8.3 | OPEN as a concern; boundary design question DETERMINED (AD-6 Alternative 2 ratified) | Design ratification AD-6; WS3-B commission B-4 |
| 17 | Level-S participant work (no formal ID) | RC-FCP-1A D16 residual 6; C7A D7 ledger; C7A-CLOSURE §6 | OPEN | `C7A-CLOSURE-DISPOSITION-01` §6; MVP register §4 (WS-5 dependency review) |
| 18 | Tree-sitter aggregate strategy (no formal ID) | RC-FCP-1A D16 residual 1; C7A D7 ledger; C7A-CLOSURE §6 | OPEN — tree-sitter-chord still lacks the aggregate-strategy clause (RC-WS4-6 timeout alignment did NOT mirror it) | `C7A-CLOSURE-DISPOSITION-01` §6; RC-WS4-6 D7 tree-sitter report |
| 19 | L-4 / RC-FCP-1 (parent) | `RC-FCP-1-LEVEL-S-STRATEGY-AUTHORABILITY-RECORD-01.md`; FCQR Stream G row | OPEN, split-dispositioned (1A consumed/accepted-pending-recording; 1B deferred) | `WS3-TRANSITION-AND-XM8-DEFERRAL-01` §8; FCQR split addendum |

## Notes

- RC-WS4-2 and RC-WS4-3 (siblings in the same WS-4 register) are **CLOSED**
  (2026-12-13) and deliberately hold no FCQR rows; they are inventoried here
  only to confirm they are not part of the §4 population.
- ECOS-J ("Plugin Formalisation") is itself **NOT OPENED** and has no record
  anywhere in `.fugue/future/`; concerns 1–2 await "ECOS-J scheduling".
- Two distinct tree-sitter alignment concerns exist and must not be conflated:
  the **timeout** alignment (RC-WS4-6, accepted 2026-12-14) and the
  **aggregate-strategy** alignment (concern 18, still open).

End of D1.
