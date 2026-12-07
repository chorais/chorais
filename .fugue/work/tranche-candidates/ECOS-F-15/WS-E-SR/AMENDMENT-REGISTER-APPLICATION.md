# WS-E-SR — Amendment Register Application Record

<!-- Application of approved changes per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §§9, 13 -->
<!-- Executor session record; the amendments themselves were authorised by the disposition, not created by this session -->

- **Authorising act:** AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 (DISPOSITION ISSUED · PASS)
- **Application date:** 2026-12-07
- **Scope:** the complete AC-D6 amendment set plus RT-D5 deltas, applied to the WS-E-SR architecture package (disposition §9; §13 directive)

## Applied changes

| Artefact | Change applied | Disposition basis |
|---|---|---|
| Review report | Amendment banner added: canonical chain superseded (§§1.1 Correction 1 stands for the specialised branch only) | §§2, 10, 13 |
| D1 Signal Family Inventory | Outcome Space Declarations (§6 added): per-family Permitted/Required/Prohibited + Retention Class + Replay Guarantee; RT-4 clarification recorded; §5 derivation authority extended; §7 prohibitions renumbered | §9 (D1) |
| D2 Behaviour Flow Matrix | Canonical chain replaced with `Stimulus → Signal → Handler → Outcome (recorded, classified, closed)`; evolution chain marked specialised; BF-11 dead-letter flow added | §9 (D2) |
| D3 Signal Type Catalogue | Outcome Class declarations added (§3A), including the orthogonality exemplar (`REPLAY_COMPLETED` = Observational class, RT-3 retained) | §9 (D3) |
| D4 Handler Catalogue | HR-1 retitled (recorded, classified outcome); HR-3 rewritten (classified outcomes per family matrix); HR-8 Escalation Discipline added; `DEAD-LETTER` handler added to production set | §9 (D4) |
| D5 Evolution Ownership Matrix | **Unchanged** (per register) | §9 (D5) |
| D6 Replay & Audit Requirements | §4 derivation-verification amendment; §7 Retention & Replay Guarantee Requirements added (RR-1..RR-6: Recording≠persisted; RL-1; RL-2; RT-4 superset; family declarations binding; derivation) | §9 (D6) |
| D7 Recommended Scope | 8 rows added to §1 (6 Core WS-E, 2 Future Concern); §2 gap #5 (dead-letter resolved in scope); §3 retention boundary prohibition | §9 (D7) |
| D8 Recommended Roadmap | Sequencing principle amended (recording throughout); WS-E-1 gains outcome classification, family outcome matrices, RL-1/RL-2 conformance; WS-E-2 gains `DEAD-LETTER` + `DISPATCH-LEDGER` (seven handlers); WS-E-6 gains derivation-replay verification | §§9, 11 |

## Not done here (for the record)

- No registry edits (R-2 discipline; rows change only with state-changing acts).
- No ratified-record edits; all amended artefacts remain candidates in the tranche-candidates tree.
- WS-E-1 preparation (authorised §11) not yet begun — available on request as the next step.
- Naming caution carried unresolved: RT-1..RT-4 (retention) vs RT-1..RT-9 (`lattice/internal/platform/` Repository Truth) — `RET-1..RET-4` alias recommended for code-side identifiers (WS-E-RT-D1 §5; D5 §6).

*End of amendment application record.*
