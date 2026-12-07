# WS-E-2-D1 — Handler Registration Framework

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-2-COMMISSION-01 (COMMISSIONED) §4, deliverable D1 -->
<!-- Review Condition C-1 remediation: AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 E1-R-D4 finding E-1 / E1-R-D6 condition C-1 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-2 Handler Framework & Registration
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour` (module `github.com/chorais/lattice`) — `runtime.go` (`Runtime`, `NewRuntime`, `Register`, `Option`/`WithRegistry`/`WithDispatcher`/`WithLedger`/`WithPolicy`)
- **Architectural basis:** WS-E-ARCHITECTURE-ADOPTION-01 §§2–9 (adopted); WS-E-RETENTION-DISPOSITION-01 §§2–9 (adopted); WS-E-1 contract estate (`WS-E-1-D1..D6`, APPROVED/IMPLEMENTATION-READY); WS-E-1-REVIEW-01 Condition C-1

---

## 1. Framework of record

The `Runtime` is the executable realisation of the WS-E-1 contract estate. It owns, and nothing more (commission §3): signal/handler registration, contract validation, outcome classification enforcement, the Dispatch Ledger and dead-letter routing. Re-evaluation, maturity, discovery logic and governance decisions remain future WS-E milestones — the package enforces the boundary by containing no code path that proposes candidates, governs, or evolves.

Construction (`NewRuntime`):

| Step | Behaviour | Doctrine |
|---|---|---|
| Defaults | `AdoptedRegistry()` (WS-E-1 F-1..F-8), serial dispatcher (`DeliverySerial`, deterministic evidence), `MemoryLedger`, `DefaultRetentionPolicy()` (defers every family to doctrine) | WS-E-1-D1; CONC-2 determinism |
| Policy floor check | Refuses any `RetentionPolicy` undershooting a family replay guarantee | RL-2 (§5 of this pack; D5 pack) |
| Dead-letter self-registration | The runtime-owned dead-letter contract + handler register through the **same** conformance-gated `Register` path as every other handler | HR-8; commission §5 |

`Register(c family.HandlerContract, h stimulus.SignalHandler)` refuses, in order:

1. **Duplicate contract name** — typed ET-1, rule `WS-E2-C1` (§3 below).
2. **Family conformance** — `family.ValidateContract` (the WS-E-2-D2 export): outcome class legality against the family matrix, family routing, RL-1 lineage declaration, RL-2 replay floor, explicit-failure declaration (HR-1), closure of declarations.
3. **Dispatcher binding** — `ContractDispatcher.Register` binds each declared signal type on the underlying Stimulus Surface (the unchanged WS-B-4 dispatcher; delivery identities remain `type#n`).

Conformant registrations are appended to the runtime contract registry of record (`Runtime.Contracts()`, in registration order) and to the per-type mirror used for outcome classification (§4).

## 2. Outcome classification enforcement

Every dispatch produces an explicitly classified, recorded ledger outcome (`Runtime.Dispatch` → `recordFor`; AC-E2-3, AC-E2-7 — no silent outcome path):

- **Delivered** — classified to the bound contract's declared `OutcomeClass`, at the owning family's effective retention for that class (`fam.RetentionFor`). Delivery identity `"type#n"` resolves through the runtime's per-type contract mirror; an unresolvable identity (foreign pre-registered handler — a documented limitation) degrades to the Operational fallback rather than a guess.
- **Failed / Unrouted** — Operational runtime facts at F-5's RET-3 Historical retention (F-5 prohibits candidacy and governance).
- **DeadLettered** — a delivery resolved to the dead-letter contract records `DispositionDeadLettered` (D4 pack).

All four adopted outcome classes are representable and enforced; coverage of all four is itself a verification finding when absent (AC-E2-8, `verify.go` §Coverage).

## 3. Review Condition C-1 remediation

WS-E-1-REVIEW-01 (E1-R-D4, finding E-1 — CONFORMANCE DEFECT minor) recorded that `ContractDispatcher.Register` does not refuse duplicate contract names. Remediation is carried into WS-E-2 D1 as Condition C-1, and is **implemented at the runtime registration seam**:

- `Runtime.Register` refuses a duplicate contract name with typed ET-1 rule **`WS-E2-C1`** — *the contract name is the registry identity of record; ambiguity in it would make the D5 Handler Contract Registry unauditable*.
- The refusal is independent defense-in-depth: `Verify` (D6) re-checks for duplicates at report time (`verify.go`, SectionRuntime, rule `WS-E2-C1`).
- The runtime's own dead-letter contract is named `RUNTIME-DEAD-LETTER`, deliberately distinct from any review fixture name — the runtime never relies on name shadowing.
- Evidence: `TestWSEReviewC1DuplicateContractNameRefused` (PASS).

No frozen WS-E-1 family-estate code was modified for this remediation (the sole WS-E-1 change remains the D2 `ValidateContract` export).

## 4. Registration state (type#n mirror)

`typeContracts` maps each signal type to the contracts bound through this runtime in registration order — the runtime's mirror of the dispatcher's per-type handler indices. This is the classification of record for delivered outcomes. Documented limitation (carried to D6): a dispatcher pre-loaded with foreign handlers on a later-bound type degrades classification to the Operational fallback; the sanctioned path is that every handler bound to a type registers through the runtime.

## 5. RL-2 enforcement at construction

`NewRuntime` refuses construction on any policy undershoot (`policy.Validate` → `family.CheckFloor` per family): deployment may exceed, never undershoot; undershoot is a Conformance Failure, not a deployment choice. Evidence: `TestRATE2G5ReplayFloorEnforcement` (undershoot refused RL-2; excess accepted; floor-equality default accepted). Full enforcement detail is D5.

## 6. Checklist disposition (commission §4, §5)

- [x] Handler registration operational — `Runtime.Register` + `NewRuntime` self-registration (AC-E2-1)
- [x] Every registered handler declares Handler Class, Outcome Class, Family, Retention Class, Replay Guarantee — enforced by `family.ValidateContract` at registration, before activation (commission §5)
- [x] Conformance validation before activation — no registration path bypasses `family.ValidateContract`, including the runtime's own dead-letter contract
- [x] Runtime ownership boundary — no re-evaluation, maturity, discovery or governance code exists in the package (commission §3)
- [x] Duplicate-name refusal — Condition C-1 remediated (§3)
- [x] Deterministic evidence — serial dispatch default, injectable ledger clock (`TestRuntimeEvidenceDeterministic`, AC-E2-10)

## 7. Test evidence

`go test ./internal/stimulus/behaviour/` — RAT-E2-G1 (registration + activation) PASS; TestWSEReviewC1DuplicateContractNameRefused PASS; TestRATE2F1/F5 (registration refusals) PASS; TestRuntimeEvidenceDeterministic PASS. Full `go build ./... && go test ./...` green (no regressions; family suite untouched).

*End of WS-E-2-D1.*
