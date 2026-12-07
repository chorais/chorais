# E2-R-D3 — Replay & Retention Review (Section E)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §7, deliverable E2-R-D3 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-2 Handler Framework & Registration
- **Scope:** Section E — Replay Guarantee Enforcement (WS-E2-D5) and Retention Enforcement · Review questions E2-RQ-3, E2-RQ-4, E2-RQ-5 (RL-1, RL-2)
- **Ground truth:** `lattice/internal/stimulus/behaviour/policy.go` (`RetentionPolicy`, `Effective`, `Validate`), `family/replay.go` (`CheckFloor`), `ledger.go` (`validateLineage`, `MemoryLedger.Record`), `behaviour_test.go` (RAT-E2-G5, RAT-E2-F2, RAT-E2-F3, RAT-E2-D1..D4)

---

## 1. Provider split — as adopted

`policy.go` encodes RETENTION-DISPOSITION-01 §8 exactly:

- **Doctrine** (family package) owns replay guarantees and their floors (`Family.Replay`, `CheckFloor`).
- **Deployment** (`RetentionPolicy`) owns retention behaviour (`ByFamily` declarations only; `Effective` resolves deployment-over-doctrine).
- **Providers** (`DispatchLedger`) own storage mechanisms (WS-E-2 ships MemoryLedger; store-backed persistence later behind the same interface).

The policy declares retention behaviour **only** — it has no outcome-class surface and cannot reclassify outcomes ("Retention determines retention", §4).

## 2. E2-RQ-3 / E2-RQ-4 — Can replay guarantees and retention floors be enforced? **YES**

`RetentionPolicy.Validate(reg)` walks every registered family and floor-checks the **effective** retention class (deployment declaration when present, doctrine declaration otherwise) against the family's replay guarantee under its satisfaction mechanism. Enforcement points:

1. **Construction** — `NewRuntime` refuses the runtime outright on any family undershoot (`runtime.go` L124–126). Executable evidence: `TestRATE2G5ReplayFloorEnforcement` — F-5's HISTORICAL guarantee at policy RET-2 is refused as a typed ET-1 naming **RL-2**; the excess posture (F-5 at RET-4) is accepted; the floor-equality default constructs.
2. **Handler registration** — the contract's own replay requirement is floor-checked against the family floor by `ValidateContract` (`TestRATE2F2ReplayFloorUndershoot`, handler level).
3. **Verification** — `Verify` re-runs `policy.Validate` over the current registry (defense in depth, AC-E2-5/AC-E2-9 re-checked at any time).

`TestRATE2F2ReplayFloorUndershoot` also proves the RT-4 strict-superset doctrine executably: F-3's AUTHORITATIVE guarantee **cannot** be honoured at policy RET-3 by direct persistence (RT-4 ⊃ RT-3) — refused as ET-1 `RL-2`.

## 3. E2-RQ-5 — Do RL-1 and RL-2 work as implemented? **YES — through executable evidence, not assertion**

**RL-1 (Durable Witness)** is enforced at three independent points, each with a refusal or an assertion:

| Point | Mechanism | Evidence |
|---|---|---|
| Ledger provider | `MemoryLedger.Record` refuses any record lacking SignalID, EventID, Source or Subjects (`validateLineage`) — never persisted incomplete | `TestRATE2F3DurableMissingLineage` (provider-level ET-1 `RL-1`) |
| Runtime recording | `recordFor` re-validates lineage before surfacing the record — dispatch evidence can never silently lose a record it is required to carry | `runtime.go` L291–297 |
| Dead-letter handler | the escalation envelope's lineage is validated by the sink itself | E2-R-D5 §2 |
| Assertion side | G3 and D4 assert the record embeds the envelope's RL-1 identifiers verbatim (`reflect.DeepEqual` on Subjects) | `TestRATE2G3DispatchLedgerRecordsOutcome`, `TestRATE2D4GovernedFamilyRT4Outputs` |

**RL-2 (Replay Guarantee Floor Constraint)** — see §2: undershoot is a typed ET-1 Conformance Failure at construction, at registration and at verification; excess is accepted (G5); deployment can never be the instrument of an undershoot.

## 4. Retention classification through the runtime

Delivered records take the owning family's per-outcome retention (`Family.RetentionFor`) — the adopted matrices land executably:

| Dark test | Family posture | Recorded retention |
|---|---|---|
| RAT-E2-D1 | F-5 Observational trace | **RET-1 Transient** (lineage fields legitimately absent — non-durable contract registers without them) |
| RAT-E2-D2 | F-2 HISTORICAL-by-derivation; contract bound at exactly the family floor | accepted |
| RAT-E2-D3 | F-1 aggregate-only | **RET-2 Aggregated** |
| RAT-E2-D4 | F-6 Governed | **RET-4 Authoritative** with full RL-1 lineage asserted |
| RAT-E2-G2 | F-1 Observational | **RET-2 Aggregated** |
| RAT-E2-G3 | F-2/F-4 Candidate | **RET-4 Authoritative** (the Candidate durable floor raises RET-2 carriage) |
| G4 / runtime dispositions | F-5 runtime facts (Unrouted/Failed/DeadLettered) | **RET-3 Historical** |

The Candidate-at-RET-4 result in G3 is the F-2 adopted declaration ("Candidate records → RET-4") executed by code, and the D2 derivation-family posture shows the satisfaction mechanism distinguishing direct persistence from derivation-derived replay exactly as doctrine requires.

## 5. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D3-F1 | WS-E-2 ships no store-backed retention provider | **DISCLOSED ACCEPTABLE DIFFERENCE** | The DispatchLedger interface is the provider seam; MemoryLedger is append-only and replayable by enumeration with an injectable deterministic clock. Retention *mechanics* (compaction, expiry, persistence) belong to later providers behind the same interface (RETENTION-DISPOSITION-01 §8 — providers own storage mechanisms). No replay or retention guarantee is undershot by this posture; every declared floor is enforced against the effective class regardless of provider. |
