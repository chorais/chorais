# WS-E-2-D2 — Family Conformance Engine

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 (COMMISSIONED) §4, deliverable D2 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-2 Handler Framework & Registration
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/family/handler.go` — exported `ValidateContract(reg, c, h)` wrapping the private `validateContractRegistration` (the sole WS-E-1 family-estate change, authorised as an additive export); consumed by `lattice/internal/stimulus/behaviour/runtime.go` (`Register`)
- **Architectural basis:** WS-E-1 contract estate (`WS-E-1-D1..D6`); WS-E-ARCHITECTURE-ADOPTION-01 §§3–7; WS-E-1-REVIEW-01 E1-R-D5 (AC-E1-1..10 SATISFIED)

---

## 1. Engine of record

WS-E-1 defined conformance as declarations; WS-E-2 makes it a gate. `family.ValidateContract` is the family conformance engine (D2): it re-executes the full WS-E-1 contract validation over the adopted registry and refuses any non-conforming registration **before activation**. It is called by `Runtime.Register` as step 2 of registration (after duplicate-name refusal, before dispatcher binding); the `ContractDispatcher` then validates again independently — no registration path reaches the surface unvalidated.

Refusal classes enforced (each a typed ET-1 on refusal):

| Refusal | Rule | Doctrine |
|---|---|---|
| Outcome class unknown / not in the family's permitted space | `AC-E1-9` / `AC-E1-1` | WS-E-1-D2 Family Outcome Matrix |
| Handler contract for a family it does not declare | family routing | WS-E-1-D1 §2 |
| Durable contract without the RL-1 lineage declaration | `RL-1` | RETENTION-DISPOSITION-01 §5 |
| Replay requirement below the served families' guarantees | `RL-2` | RETENTION-DISPOSITION-01 §6; ADOPTION-01 §7 |
| Contract without an explicit typed failure path | `HR-1` | WS-E-1-D5 §3 |
| Incomplete declaration set (attribution, replay semantics, escalation) | WS-E-1-D5 contract requirements | WS-E-1-D5 §3 |
| Illegal handler class for the family / signal types on a contract-only family | `AC-E1-1`, SIF-9 disclosure | WS-E-1-D1 §4 |

The engine is pure validation: it holds no state, mutates nothing, and is read-only over declarations — the stratification boundary of WS-E-1-D1 §5 is preserved.

## 2. Outcome-space enforcement (adopted classification model)

Per ADOPTION-01 §3, all handler outputs belong to exactly one of the four adopted classes. The engine enforces the contract's declared class against the **family outcome matrix of record** (WS-E-1-D2):

- F-5 prohibits `Candidate` and `Governed` — a runtime family contract declaring either is refused (`TestRATE2F5IllegalFamilyOutcome`, refused on `AC-E1-1`).
- F-4's required outcome is `Candidate`; F-3's operational-failure carve-outs and per-outcome retentions are as adopted in the WS-E-1 matrices (never re-derived here).
- Unknown outcome classes are refused outright (`TestRATE2F1UnknownOutcomeClass`, refused on `AC-E1-9`) — no silent reclassification exists (AC-E1-9 carried into WS-E-2).

## 3. RL-1 / RL-2 as registration gates

- **RL-1** — a contract declaring `DurableOutcomes` must declare the full minimum identifier set (`family.RL1MinimumIdentifiers`: SignalID, EventID, Source, Subjects). A durable contract missing any identifier is refused (`TestRATE2F3DurableMissingLineage`, refused on `RL-1`).
- **RL-2** — a contract's `ReplayRequirement` must satisfy **every** family it serves. The floor check uses the family's replay guarantee and satisfaction mechanism (`family.CheckFloor`): AUTHORITATIVE = RET-4 + Persisted alone (derivation cannot stand in); HISTORICAL = RET-3+ or Derivation; SUMMARY = RET-2+ or Aggregate/Derivation. Evidence: `TestRATE2F2ReplayFloorUndershoot` (handler-level undershoot refused on `RL-2`; deployment-policy F-3→RET-3 undershoot also refused), `TestRATE2D2HistoricalByDerivationFamily` (floor-equality derivation binding accepted).

The per-outcome retention-below-family-default posture of the WS-E-1 matrices (F-3/F-5/F-8) remains legal — no downward retention check is reintroduced at registration; the durable floor (RL-1) and the explicit `ReplayRetention` are the only constraints, exactly as reviewed.

## 4. Checklist disposition (commission §4, D2)

- [x] Family conformance operational — `family.ValidateContract` gate at every registration (AC-E2-2)
- [x] Outcome-class enforcement — declared class validated against family matrix (§2)
- [x] RL-1 lineage declaration gate (§3)
- [x] RL-2 replay floor gate — handler level and deployment level (§3)
- [x] HR-1 explicit-failure gate (§1 table)
- [x] Frozen WS-E-1 estate preserved — additive export only; no doctrine change

## 5. Test evidence

`go test ./internal/stimulus/family/` — 15/15 PASS (estate unchanged, additive export only). `go test ./internal/stimulus/behaviour/` — TestRATE2F1, TestRATE2F2, TestRATE2F3, TestRATE2F5, TestRATE2D2 PASS. Full `go test ./...` green.

*End of WS-E-2-D2.*
