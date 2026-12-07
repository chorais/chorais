# WS-E-SR-D7 — Recommended WS-E Scope

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §§12–13 -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- AMENDED 2026-12-07: scope additions applied per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §9 (Core WS-E additions, Future Concerns, retention architecture). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** AMENDED — approved change register applied (RETENTION-DISPOSITION-01 §9): §1 additions; §2 note; §3 retention boundary
- **Parent review:** `WS-E-SR-review-report.md` §7 (summary — this pack enumerates), §8 (conflicts/risks)
- **Scope boundary inputs:** WS-E opening scope (Engram Maturity · Derived Assertions · Re-Evaluation · Confidence-Aware Retrieval · Interpretive Discovery); SC-15-E..H; A-5 entry criteria (corpus changes only via COND-DS-C; LS-1..LS-7 / G-1..G-10 untouched); implementation checklist Phase 4 items

---

## 1. Capability classification (commission §13)

| Capability | Classification | Basis |
|---|---|---|
| Signal Family Inventory + handler-contract formalisation (D1, D4 §1) | **Core WS-E** | The derivation contract the commission §15 asks to be adopted; prerequisite for every handler |
| Production handler set — `MATURITY-EVIDENCE`, `REEVAL-CANDIDATE`, `GOVERNANCE-OBSERVER`, `REPLAY-AUDIT`, `LIFECYCLE-ROUTER`, `DISSONANCE-CANDIDATE` (D4 §3) | **Core WS-E** | Zero handlers registered today (gap #3); WS-E is the first inhabitant of the ratified surface |
| Evolution candidate machinery (Transition Candidates, Re-Evaluation Candidates, Review Candidates bound to handlers) | **Core WS-E** | Dormant-but-contracted `internal/evolution`; D5 hybrid ownership requires the candidacy stage to be executable |
| Re-evaluation end-to-end (signal → candidate → governance decision → `internal/reeval` execution) | **Core WS-E** | SD-5; DP-R9; existing engine (F:9:4) needs only binding (gap: no dispatch→runtime bridge) |
| Governance decision surfaces (RS-16 promotion-path tooling; decision intake for candidates) | **Core WS-E** | DP-DA-C (promotion governed); DG-10 RS-16; without it candidates have no disposition path |
| Replay-execution surface assigning RO-1..RO-5 | **Core WS-E** | Gap #1; D6 §4; implementation-checklist acceptance item |
| Confidence-aware retrieval (T-2) | **Core WS-E** | WS-E opening scope item; WS-B-1-D1/D2 thresholds realised, retrieval consumption outstanding |
| Behaviour audit trail (per D6 RA-1..RA-8) | **Core WS-E** | Commission §11 mandatory |
| Dissonance machinery expansion (beyond candidate emission) | **Future WS-E** | Candidate emission is Core; full dissonance realisation exceeds the reviewed candidate set |
| Discovery telemetry family activation (F-7) | **Future WS-E** | Telemetry formality deferred (F12-FC2); machinery exists, emission not commissioned |
| Stimulus persistence (post FC-R1 review) | **Future WS-E** | ADDENDUM-07 FC-R1 schedules the re-review at WS-E start — run the review first; persistence only after disposition |
| Behaviour outcomes surfaced through services/surfaces; withholding disclosures (C-4) | **WS-F Consumer** | WS-B creates, WS-F exposes (DG-10 runtime-mapping partition) |
| Scenario corpus exercising behaviour end-to-end | **WS-S Consumer** | Corpus changes only via COND-DS-C reviewable act; LS-1..LS-7 / G-1..G-10 untouched (A-5) |
| Memory telemetry formality (F12-FC2) | **Future Concern** | Deferred by ratified deferral |
| Synaptic derived-knowledge term reconciliation (DP-DA-F) | **Future Concern** | Terminology, not behaviour |
| C-2 confidence review pass | **Future Concern** | Scheduled review posture |
| F5-FC1 memory reinforcement | **Future Concern** | Deferred reinforcement surface |
| Outcome classification formalisation (four classes + Recording/Closure invariants) | **Core WS-E** | RETENTION-DISPOSITION-01 §3 — adopted taxonomy |
| Family outcome matrices (Permitted/Required/Prohibited per family) | **Core WS-E** | AC-D3 §2, adopted; WS-E-1 conformance input |
| Retention/replay declarations per family (RT-1..RT-4; NONE/SUMMARY/HISTORICAL/AUTHORITATIVE) | **Core WS-E** | WS-E-RT-D2/D5, adopted substantially as submitted |
| `DEAD-LETTER` handler + `DISPATCH-LEDGER` provider | **Core WS-E** | AC-D6 §3; WS-E-RT-D3 §3; formalises the realised closed outcome space |
| RL-1 (durable witness) + RL-2 (replay floor) conformance checks | **Core WS-E** | RETENTION-DISPOSITION-01 §§5–6, ADOPTED |
| Derivation-based replay verification (envelopes re-derived from Events) | **Core WS-E** | WS-E-RT-D5 §5 (executed at WS-E-6) |
| Security monitoring / security watches | **Future Concern** | Corpus SILENT (AC-D1 CX-11); needs an explicit durable-retention ruling if ever commissioned |
| Dedicated alerting surface | **Future Concern** | Alert outcome class is Operational; a delivery surface is corpus SILENT — WS-F consumer concern until commissioned |

## 2. Inherited open surfaces (all scoped above)

1. **No replay-execution outcome assignment** (gap #1) → Core WS-E (replay surface).
2. **No dispatch→RS-1 bridge** — no signal enters the runtime today (gap #2) → Core WS-E (re-evaluation end-to-end + handler set).
3. **No production handlers registered** (gap #3) → Core WS-E (handler set).
4. **`Failed` Event lifecycle disclosed but uncommissioned** (F-MB44-A) → typed-failure handling in Core handlers; full commissioning remains with its owning gate posture — WS-E records failures, does not commission the lifecycle.
5. **Unroutable/dead signals recorded but unledgered** → resolved in scope: `DEAD-LETTER` handler + `DISPATCH-LEDGER` provider (Core WS-E, §1).

## 3. Prohibited scope (review-rejected, for the record)

- Any decay, promotion or re-evaluation **execution** outside governance decisions (SR-5; DP-3=B; MUT-5; DP-DA-C; ADR-0136 D1).
- A confidence **formula** — corpus SILENT (WS-B-1-D3); only T-channel plumbing is in scope.
- A tenth knowledge surface or a SIGNAL record class (ADR-0128; SIG-2; DP-UE-C).
- Analytics feedback into admissibility (ADR-0131; DP-2=A).
- Unification of the five ratified stimulus/signal strata (SIG-1).
- Retention behaviour that undershoots a family's declared Replay Guarantee (RL-2 — a conformance failure), or any retention/discard act over the no-removal record domain (MUT-1..8; WS-E-RT-D1 §3).
- New governance authorities or surfaces beyond the RS-16 decision-path tooling above (DG-10 D7).

## 4. Boundary statement

WS-E **realises and inhabits** ratified behaviour doctrine; it does **not** redefine it. Every Core item above binds existing doctrine and existing code; nothing in Core requires new record classes, new gates, or new authority. Any item that would require one belongs to Future Concern until the Authority grants it by a reviewable act.

## 5. Acceptance contribution

Satisfies commission §§12–13 (deliverable D7; required-outcome classification) and is sequenced in D8.

*End of WS-E-SR-D7.*
