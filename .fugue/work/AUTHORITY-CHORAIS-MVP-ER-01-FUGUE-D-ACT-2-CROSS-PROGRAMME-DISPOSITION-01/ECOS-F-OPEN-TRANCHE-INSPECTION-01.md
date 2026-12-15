# ECOS-F Open-Tranche Inspection Record

Supporting evidence for AUTHORITY-CHORAIS-MVP-ER-01-ACTIVE-TRANCHE-STATUS-CONFIRMATION-01 §3.1 / §8 (acceptance criteria AT-05, AT-06)
Executor: Zed · Date: 2026-12-15 · Read-only inspection; no ECOS-F state modified

## Scope

Per the confirmation's recording direction: "Inspect the authoritative ECOS-F programme and tranche records. Confirm that every currently OPEN ECOS-F tranche retains its existing status. Record any discovered status discrepancy as an Authority decision input."

## Authoritative sources inspected

- `.fugue/state/ecos/active-tranche.md` — ECOS-F:17, OPEN · ACTIVE (opened 2026-12-10 under AUTHORITY-ECOS-F-17-OPENING-01 §15: "OPEN · ACTIVE · AUTHORISED TO COMMENCE").
- `.fugue/state/ecos/prior-tranche.md` — ECOS-F:16 CLOSED (2026-12-10, AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01); F:15 superseded entry.
- `.fugue/state/ecos/tranche-map.md` — registry row for :17 marked OPEN · ACTIVE-TRANCHE (per :17-registry-refresh-01); realignment instruments ratified 2026-12-11.
- `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/` — historical tranche ladder F:1..F:16.

## Inventory result (AT-05)

| Tranche | Status | Evidence |
|---|---|---|
| ECOS-F:1 .. ECOS-F:14 | CLOSED (historical ladder) | ECOS-F history records |
| ECOS-F:15 | CLOSED 2026-12-07 | prior-tranche / history |
| ECOS-F:16 | CLOSED 2026-12-10 | prior-tranche, AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01 |
| ECOS-F:17 | **OPEN · ACTIVE** | active-tranche.md, AUTHORITY-ECOS-F-17-OPENING-01 |

**ECOS-F:17 is the sole currently OPEN ECOS-F tranche.** ECOS programme status: ACTIVE.

## Status preservation (AT-06)

- No ECOS-F tranche was closed, suspended, reclassified as dormant, transferred, or otherwise state-modified by this inspection or by the confirmation act (confirmation §3.1 prohibitions respected).
- ECOS-F:17's OPEN · ACTIVE status is preserved exactly as recorded; its implementation authority and commissioning sequence are unchanged.
- Consistency with AUTHORITY-CHORAIS-MVP-ER-01-FUGUE-D-ACT-2-CROSS-PROGRAMME-DISPOSITION-01 §5: ECOS-F-17 working material in `.fugue/work/tranche-candidates/ECOS-F-17/` RETAIN IN WORK; no transfer.

## Discrepancies

**None discovered.** The authoritative ECOS-F tranche register is internally consistent: F:17 open and active; F:15/F:16 closed; F:1..14 historical. No Authority decision input is required beyond recording this clean inventory.
