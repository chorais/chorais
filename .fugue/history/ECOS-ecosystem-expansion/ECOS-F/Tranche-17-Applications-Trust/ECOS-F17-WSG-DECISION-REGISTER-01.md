# ECOS-F17-WSG-DECISION-REGISTER-01

**Instrument:** AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01 (Instrument C)
**Deliverable:** EF-D3 — WSG-C11, G10 and AD-DP decision register
**Authority:** figurativelycthulhu · **Executor:** Zed (FM-M7 Fugue-Fast)
**Status:** EVIDENCE-ONLY · VERIFIED AGAINST RECORDED PROGRAMME CORPUS
**Date:** 2026-12-24

This register reconciles the governing WS-G governance decisions individually against the recorded corpus. No decision is re-litigated; each row records the authoritative disposition of record, its evidence location, and its current binding effect.

## 1. WSG-C11 — Final Closure Recommendation

| Field | Disposition |
|---|---|
| Artefact | WSG-C11 Final Closure Recommendation (inside `WSG-CL01-ALL_DELIVERABLES.md`) |
| Content | WS-G Closure Assessment recommendation of **OUTCOME B: CONDITIONALLY READY FOR CLOSURE**, conditional on post-baseline preservation (WSG-CLOSE-P1) |
| Acceptance state | **ACCEPTED** by AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01-DISPOSITION-01 (§9) |
| Current effect | The condition WSG-CLOSE-P1 has been **DISCHARGED** by the executed three-repository preservation act (WSG-PRES-D1: chorais `48e16ba0` + `5ddbb88c`, lattice `d50c2f8`, website `583d458`, annotated tag `ecos-f17-wsg-accepted-preservation-baseline`, pushed and remote-verified). WS-G gate WSG-G10 has moved from CONDITIONAL to PASS |
| Binding effect | WS-G is **CLOSE-READY OF RECORD** — final closure requires an Authority closure act; the executor has not self-closed WS-G |

## 2. G10 — Preservation Governance Gate

| Field | Disposition |
|---|---|
| Gate | WSG-G10 (Preservation Governance) — initially CONDITIONAL |
| Resolution | DISCHARGED through AUTHORITY-ECOS-F-17-WS-G-POST-BASELINE-PRESERVATION-01 execution |
| Evidence | PRES-G1..G10 = 10/10 PASS; WSG-CLOSE-P1 DISCHARGED; all three commits + annotated tags pushed and remote-verified; WSG-N1..N10 = 10/10 negative checks PASS |
| Binding effect | No accepted WS-G work remains uncommitted; the accepted post-baseline state is preserved and pushed |

## 3. AD-DP-1..AD-DP-4 — Corrective Directions

| Direction | Subject | Disposition of record | Evidence |
|---|---|---|---|
| AD-DP-1 | Recovery Scope Clarification (LRV refusal-retry vs Iceberg preservation/rehydration/reconstruction/governed restoration; retired-chain prohibition preserved) | **ACCEPTED · COMPLETE** — corrected recovery-scope statement accepted; website deployed and verified | CLOSURE-ASSESSMENT-DISPOSITION-01 §4 AD-DP-1; WSG-C12; DP-D5; website commit `583d458` |
| AD-DP-2 | Federation Trust Classification (Layer-A Admission Gate REALISED ≠ Federated Trust REALISED; source corrected, regenerated through sanctioned pipeline) | **ACCEPTED · COMPLETE** — unsupported federation-trust implementation claim removed; WS-S Trust Fabric ownership unaltered | CLOSURE-ASSESSMENT-DISPOSITION-01 §4 AD-DP-2; WSG-C12; corrected `website/lattice/generated/trust.html` source classification |
| AD-DP-3 | Structural Absence / Exchange Plane reconciliation (Governed Exchange REALISED; Autonomous Federation NOT REALISED; Mesh NOT REALISED; LD/MD citations corrected; historical wording routed to FUTURE-DOC-DP-4, not treated as current doctrine) | **ACCEPTED · COMPLETE** — source-level reconciliation accepted; historical documents preserved under non-rewrite discipline | CLOSURE-ASSESSMENT-DISPOSITION-01 §4 AD-DP-3; WSG-C12; corrected structural-absence sources |
| AD-DP-4 | Implementation Register Exchange Plane reconciliation (Exchange Plane accurately represented within existing taxonomy; no unrelated changes) | **ACCEPTED · COMPLETE** — `go run ./cmd/registergen -verify` executed successfully with no verification differences; register entry of record verified live at `docs/contracts/implementation-register.md` | CLOSURE-ASSESSMENT-DISPOSITION-01 §4 AD-DP-4; WSG-C12; live registergen verification (re-confirmed 2026-12-24: REGENERATION GATE PASS, empty diff) |

## 4. Standing, Routed and Reserved DECOR Items

| Item | Category | Disposition of record | Current binding effect |
|---|---|---|---|
| CF-WSG-4 | Stewardship Naming Guidance | **STANDING CONSTRAINT** | Binding on all naming surfaces; unchanged |
| CF-WSG-5 | Invocation Guidance | **STANDING CONSTRAINT** | Binding on invocation surfaces; unchanged |
| CF-LRV2-1..3 | Future LRV2 Scope | **ROUTED** | Future LRV2 scope decisions remain reserved; no LRV2 scope change executed |
| CF-PFR-1 | Pathfinder follow-up | **ROUTED → WS-S** | Consumed when WS-S realises the relevant capability (ECOS-F:18) |
| ISR-1..5 | Iceberg security requirements | **ROUTED → WS-S** | Recorded Iceberg→WS-S dependency set; consumed in ECOS-F:18 |
| DR-1..10 | Distributed Registry requirements | **ROUTED → WS-I** | Consumed under the ratified WS-I charter (session-log §51–54); not WS-S, not ECOS-I |
| X-7 | Reserved | **RESERVED** | Reserved for future Authority confirmation |
| WSF-D1-OD1 | Reserved | **RESERVED** | Reserved for future Authority confirmation |
| SB-8 | Reserved | **RESERVED** | Reserved for future Authority confirmation |
| X-5 | Executor-proposed | **PRESERVED · RESERVED FOR FUTURE AUTHORITY CONFIRMATION** (CLOSURE-ASSESSMENT-DISPOSITION-01 §6.1) | Registration and routing confirmed; underlying substance NOT approved; shall not block WS-G closure |
| X-6 | Executor-proposed | **PRESERVED · RESERVED FOR FUTURE AUTHORITY CONFIRMATION** (CLOSURE-ASSESSMENT-DISPOSITION-01 §6.1) | As X-5 |
| G1 | Executor-proposed | **PRESERVED · RESERVED FOR FUTURE AUTHORITY CONFIRMATION** (CLOSURE-ASSESSMENT-DISPOSITION-01 §6.1) | As X-5 |

## 5. Thirteen Standing Pauses

All thirteen standing pauses remain **UNLIFTED**. No pause is affected by Instrument C (evidence-only assessment). Verified against `.fugue/state/ecos/active-tranche.md` standing-pause block (:59–64 at receipt) and the resumption record (§70), which lifted only the D-5 sequencing pause, and only for governance/assessment/commissioning.

## 6. Register Conclusion

Every reconciled item possesses an explicit disposition of record with locating evidence. No WS-G governance item is silently unclassified. The single open WS-G matter is **the final Authority closure act itself** — a governance recording matter, not an implementation matter (see EF-D2 conclusion and EF-D6 classification).
