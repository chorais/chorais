# E2-R-D2 — Family Conformance Review (Section B)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §7, deliverable E2-R-D2 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-2 Handler Framework & Registration
- **Scope:** Section B — Family Conformance Engine (WS-E-2-D2) · Review questions E2-RQ-2, E2-RQ-6
- **Ground truth:** `lattice/internal/stimulus/family/handler.go` (`ValidateContract`, `RL1MinimumIdentifiers`), `family.go` (`Family.RetentionFor`, `EffectiveReplayRetention`, outcome matrices), `behaviour_test.go` (failure tests F1, F2, F3, F5; family suite 15/15)

---

## 1. E2-RQ-2 — Can every signal family enforce its own contract? **YES**

`family.ValidateContract(reg, c, h)` is the WS-E-2-D2 conformance engine: one mechanical function through which **every** registration passes (runtime `Register` calls it before delegation to the contract dispatcher, which validates a second time). It enforces, per family, the contract surfaces the WS-E-1 estate declared:

| Enforcement | Family doctrine consumed | Evidence |
|---|---|---|
| Outcome class is one of the four adopted classes | `family.AllOutcomeClasses` | `TestRATE2F1UnknownOutcomeClass` → ET-1 rule `AC-E1-9` |
| Declared outcome class is legal for the family | Per-family Outcome Space Declaration (Permitted/Required/Prohibited, AC-E1-1) | `TestRATE2F5IllegalFamilyOutcome` — a Candidate producer bound to F-5 is refused (F-5 prohibits Candidate and Governed) → ET-1 rule `AC-E1-1` |
| Signal types route to a declared family | Family routing (type → family) | binding refused when a type is not routed |
| Durable outcomes declare the RL-1 lineage set | `family.RL1MinimumIdentifiers` {SignalID, EventID, Subjects, Source} | `TestRATE2F3DurableMissingLineage` — EventID dropped → ET-1 rule `RL-1` |
| Replay requirement honours the family floor | `family.CheckFloor(guarantee, retention, mechanism)` | `TestRATE2F2ReplayFloorUndershoot` — HISTORICAL requirement against F-6's AUTHORITATIVE floor → ET-1 rule `RL-2` |
| Explicit-failure declaration present | HR-1 (no silent outcomes) | `TestRATE2F4SilentOutcome` → ET-1 rule `HR-1` |

## 2. E2-RQ-6 — Can outcome-class violations be detected mechanically? **YES**

Two independent mechanical layers:

1. **Registration-time** — the outcome class is validated against the family outcome matrix before activation (`TestRATE2F5IllegalFamilyOutcome`); an unknown class never reaches the surface (`TestRATE2F1UnknownOutcomeClass`).
2. **Runtime-time classification** — the delivered record's class is resolved **only** from the bound contract's declared class (`recordFor`); a handler cannot self-classify. A delivery resolved to the dead-letter contract records `DeadLettered`; anything unresolved falls to the disclosed Operational fallback (E2-R-D1 F1). No code path can emit an outcome class outside the bound contract's declaration.

Additionally, `Verify` re-derives the family-layer report over the runtime's registry and contracts on demand — conformance is re-checkable at any time from the registry of record, not only at registration.

## 3. Estate discipline

The WS-E-2-D2 engine is the **sole change to the frozen WS-E-1 family estate**: an additive export (`ValidateContract`) exposing the validation already used internally by `ContractDispatcher`. No family declaration, matrix, routing or replay rule was modified. Evidence: family package suite 15/15 PASS (fresh `-count=1` run, 0.847s), stimulus package untouched, `go build ./...` clean.

## 4. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D2-F1 | F-3 routing disclosure carried from WS-E-1 | **DISCLOSED ACCEPTABLE DIFFERENCE** | The F-3 lifecycle trio remains contract-only (SIF-9 machinery carries no code-level signal types at WS-E-1; Condition C-2, RETAIN AS DISCLOSURE per WS-E-1-REVIEW-DISPOSITION-01 §4). The runtime accepts the F-3 trio's contracts through the conformance engine with nil handlers (`behaviourContracts()` L183–211); no machinery exists to dispatch to them — correctly, since none was commissioned. No implementation change required. |
