# E2-R-D1 — Handler Framework Review (Section A)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-2-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §7, deliverable E2-R-D1 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-2 Handler Framework & Registration
- **Scope:** Section A — Handler Registration Framework (WS-E-2-D1) · Review questions E2-RQ-1, E2-RQ-8
- **Ground truth:** `lattice/internal/stimulus/behaviour/runtime.go` (Runtime, Register, Dispatch, recordFor, escalationEnvelope), `behaviour_test.go` (RAT-E2-G1/G2, RAT-E2-F4, TestWSEReviewC1, TestRuntimeEvidenceDeterministic)

---

## 1. E2-RQ-1 — Can every handler be validated mechanically? **YES**

Registration is a single conformance-gated path (`Runtime.Register`) whose refusals are typed ET-1s, never silent acceptance:

| Refusal | Rule | Mechanism | Executable evidence |
|---|---|---|---|
| Duplicate contract name | `WS-E2-C1` | pre-ValidateContract registry scan (`runtime.go` L148–153) | `TestWSEReviewC1DuplicateContractNameRefused` |
| Unknown outcome class | `AC-E1-9` | `family.ValidateContract` | `TestRATE2F1UnknownOutcomeClass` |
| Illegal family outcome | `AC-E1-1` | `family.ValidateContract` (family outcome matrix) | `TestRATE2F5IllegalFamilyOutcome` |
| Durable outcome without lineage fields | `RL-1` | `family.ValidateContract` | `TestRATE2F3DurableMissingLineage` (contract level) |
| Replay requirement below family floor | `RL-2` | `family.ValidateContract` + `family.CheckFloor` | `TestRATE2F2ReplayFloorUndershoot` (handler level) |
| Missing explicit-failure declaration | `HR-1` | `family.ValidateContract` | `TestRATE2F4SilentOutcome` |

Conformant registrations delegate to `family.ContractDispatcher`, which validates again and binds each declared signal type on the Stimulus Surface dispatcher — double-enforced, and the runtime keeps its own registry mirror (`typeContracts`) for outcome classification.

The runtime-owned dead-letter contract (`RUNTIME-DEAD-LETTER`) registers **through the same conformance-gated path** at construction (`NewRuntime` L127) — no privileged bypass. Evidence: `TestRATE2G1HandlerRegistration` asserts its presence in the registry of record.

## 2. E2-RQ-8 — Has behaviour become an executable contract? **YES**

`Dispatch` converts every envelope into an explicitly classified, durable ledger record — delivered, failed, unrouted and dead-lettered are all first-class `Disposition` values (AC-E2-7, CONC-2):

- **Delivered** — classified to the bound contract's declared outcome class at the owning family's effective retention for that class (`recordFor` → `contractForHandlerName` → `FamilyForType` → `RetentionFor`).
- **Failed / Unrouted** — Operational runtime facts at F-5's RET-3 Historical retention, carrying the typed error (`rec.Err`) where a handler failed.
- **DeadLettered** — the recorded disposition of an HR-8 escalation resolved to the dead-letter contract.

The silent-outcome claim is executable, not architectural: `TestRATE2F4SilentOutcome` proves both directions — a contract without a typed failure path is **refused at registration** (HR-1), and a runtime handler failure becomes an explicit Failed ledger record with the error carried.

## 3. Determinism and auditability

`TestRuntimeEvidenceDeterministic` builds two identical runtimes (injected evidence clock), dispatches the same four-envelope corpus (including one unrouted escalation), and asserts `reflect.DeepEqual` over both the full ledger and the verification findings — ledger evidence is bit-identical across identical runs (AC-E2-10). `Runtime.Contracts()` returns a defensive copy in registration order — the D5 handler contract registry of record is stable and auditable.

## 4. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D1-F1 | Foreign-handler classification degrades to the Operational fallback | **DISCLOSED ACCEPTABLE DIFFERENCE** | `contractForHandlerName` resolves only contracts bound through the runtime's sanctioned registration path. A dispatcher pre-loaded with foreign handlers on a later-bound type classifies deliveries to them as Operational/RET-3 rather than refusing. Documented in `runtime.go` (struct comment L35–42); the fallback posture is lineage-complete (the record still carries full RL-1 identifiers) and fails toward the most conservative legal class for F-5-recorded runtime facts, never toward a prohibited class. No conformance, replay, retention or ledger defect. |
| D1-F2 | Dispatch holds the runtime mutex across escalation dispatch | **DISCLOSED ACCEPTABLE DIFFERENCE** | The serial-deterministic posture (default dispatcher `DeliverySerial`; single-writer ledger recording) is what makes `TestRuntimeEvidenceDeterministic` bit-exact. Concurrent dispatch scaling is a future posture change behind the same contracts, not a defect of the adopted model. |
