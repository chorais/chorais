# WS4-CD6 — Residual Concern Register Update

**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Authoritative register:** `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` (updated in place; this report is the update record)

---

## 1. Register deltas (2026-12-13, corrective phase)

| Concern | Previous status | New status | Record |
|---|---|---|---|
| RC-WS4-2 | OPEN, PRE-CLOSURE CORRECTIVE GATE | **Corrective executed — RESOLVED, CLOSURE RECOMMENDED** | Register dated entry; CD1 |
| RC-WS4-3 | OPEN, PRE-CLOSURE CORRECTIVE GATE | **Corrective executed — RESOLVED, CLOSURE RECOMMENDED** | Register dated entry; CD2 |
| RC-WS4-1 | OPEN, DEFERRED | unchanged (future-concern routed, Stream G) | — |
| RC-WS4-4 | OPEN, DEFERRED WITH ACCEPTANCE GATE | unchanged (blocks R5 concurrency claims only) | — |
| RC-WS4-5 | OPEN, DEFERRED | unchanged (replay/conformance successor) | — |
| RC-I11-1 | OPEN (ECOS-J routing) | **unchanged — preserved untouched** | WS-1 register |
| RC-P4-1 | OPEN (ECOS-J routing) | **unchanged — preserved untouched** | WS-1 register |

- The Executor recommends resolution of RC-WS4-2 and RC-WS4-3; **neither concern is closed** — closure is reserved to the Authority.
- Both remain visible as gates in every WS-4 report until Authority disposition (acceptance disposition §10).
- No future-concern record has been created or modified for either concern: they are retained within CHORAIS-MVP-ER-01 / WS-4 per the acceptance disposition §6.2 and were never FCQR-routed.
- No existing concern was reassigned, reopened or silently absorbed.

## 2. New finding recorded (not a new RC identifier)

**Level-S timeout authoring gap** — `ScenaWaitQualifier`/`ScenaAggregateQualifier` carry no `TimeoutClause` production, so a Level-S join stage cannot author a timeout in Chord (Level-I `> parallel timeout …` is fully authorable). Level-S timeout runtime consumption is fully realised (T3-09/T3-14 via injected config); this is a language-surface gap only. Routed to the **language-evolution destination alongside RC-WS4-1** (same FCQR Stream G lineage); recorded in D11 Addendum 3 and the session Grammar Blast-Radius Report. No WS4-PC-6 request is made; no grammar change was implemented.

Also recorded (runtime rule, not a concern): **entry-stage selection** = declared entry → metadata hint → unique graph root → lexicographic-min root (deterministic tie-break).

## 3. WS-4 closure posture after this update

Remaining pre-closure conditions (acceptance disposition §10):

1. ~~RC-WS4-2 disposition~~ → corrective executed; Authority determination outstanding.
2. ~~RC-WS4-3 disposition~~ → corrective executed; Authority determination outstanding.
3. ~~Completion of the Fugue future-concern routing ledger~~ → completed at acceptance (`WS4-FUTURE-CONCERN-ROUTING-LEDGER-01.md`); unchanged.
4. **XM8 preservation reconciliation and authorised re-freeze** → preparation complete (CD7 companion); execution is a separate Authority act.
5. ~~Final regression evidence~~ → complete (CD5).
6. Confirmation that WS4-A..WS4-M remain satisfied → CD4 §2/§3 (zero silent carriage; zero language modification).
7. **Explicit Authority closure determination** → outstanding (CD7 recommendation submitted).
