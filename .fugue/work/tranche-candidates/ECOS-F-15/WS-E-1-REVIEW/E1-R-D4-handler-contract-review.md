# E1-R-D4 — Handler Contract Review (Section E)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-1-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §5, deliverable D4 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-1 Signal Family Contracts
- **Scope:** Section E — Handler Contract Registry (WS-E-1-D5) · Review questions E1-RQ-4, E1-RQ-5, E1-RQ-6 (handler dimension)
- **Ground truth:** `lattice/internal/stimulus/family/handler.go` (`HandlerClass`, `HandlerContract`, `ContractDispatcher.Register`), `family_test.go` (RAT-E1-G5, F1, F3, F5 and the 14-contract fixture set), `chorais/.fugue/work/tranche-candidates/ECOS-F-15/WS-E-1/WS-E-1-D5-handler-contract-registry.md`

---

## 1. Handler classes and contract surface (E1-RQ-4)

The registry realises the five handler classes adopted by ADDENDUM-01 §9 D4 — `Observer`, `Router`, `CandidateProducer`, `GovernanceNotifier`, `DeadLetter` (`ParseHandlerClass` refuses anything else, ET-1). Every contract is validated at registration against family rules:

1. **Family-relative legality:** the contract's `OutcomeClass` must be Permitted in *every* served family's matrix (AC-E1-5; multi-family handlers such as the F-2/F-4 dissonance pair are legal exactly because both matrices permit their class). RAT-E1-F1 proves the refusal fires; RAT-E1-G5 proves conforming registration is accepted.
2. **Routing resolvability:** every declared signal type must be owned by a served family (`FamilyForType`), and a contract declaring no types is legal only when every served family owns no code-level types (the F-3 SIF-9 case — E1-R-D1 finding A-1).
3. **Classified outputs only:** unknown outcome classes refuse before matrix evaluation (RAT-E1-F4), so no handler can register against a non-class.
4. **Durable producers are floored:** RL-1 lineage superset and RL-2 replay floor both gate durable contracts (E1-R-D3 §3).
5. **No silent termination:** `ExplicitFailure` is mandatory (HR-1); RAT-E1-F5 proves the refusal.

Handler validation against family rules is therefore executable end-to-end: `ContractDispatcher.Register` refuses every non-conformant contract with a typed ET-1 naming the violated doctrine, and conformant registrations delegate delivery unchanged to the WS-B-4 Stimulus Surface (delivery, isolation and ordering semantics remain WS-B-4's — a clean boundary).

## 2. HR-1..HR-8 enforcement map (WS-E-1-D5 §3, verified against code)

| HR | Requirement | Enforcement status at WS-E-1 |
|---|---|---|
| HR-1 | Closed handling — one recorded classified outcome or typed failure; never silent | **Enforced:** `ExplicitFailure` mandatory (RAT-E1-F5); outcome class mandatory and matrixed |
| HR-2 | Cloned immutable input | Surface guarantee, delegated unchanged — contract layer adds no mutation path |
| HR-3 | Classified outcomes only, per family matrix | **Enforced:** AC-E1-1 matrix refusal (RAT-E1-F1); unknown classes refused (RAT-E1-F4) |
| HR-4 | Mandatory lineage propagation | **Enforced:** RL-1 superset check on durable contracts (RAT-E1-F3) |
| HR-5 | Attribution preserved | **Declared + verified:** non-empty `Attribution` mandatory; verified as DOCUMENTATION_DEFECT finding, not an ET-1 refusal |
| HR-6 | Idempotent replay | **Declared + verified:** non-empty `ReplaySemantics`; durable contracts declare collapse keys |
| HR-7 | Context honesty | Surface guarantee (CXL-1..3, SRP-3/CONC-1), delegated unchanged |
| HR-8 | Escalation discipline — never self-elevate; cross-family escalation by new Stimulus | **Declared + verified:** non-empty `Escalation`; every fixture declares the F-5 (or permitting-family) emission route; DEAD-LETTER disposition is a recorded operational act |

Enforceable requirements are ET-1 refusals; declaration-only requirements (HR-5/6/8) are verification findings. The split is principled: what can be checked structurally at registration is refused, what requires textual judgement is verified deterministically in the WS-E-1-D6 report — both paths are deterministic and replayable (double-run determinism asserted in test).

## 3. Escalation and dead-letter discipline (HR-8)

- No handler may self-elevate its outcome class — the class is fixed by the contract and checked against the matrix; elevation is only reachable by emitting a **new Stimulus** into a family that permits the target class.
- The `DeadLetter` class is the explicit failure sink: unroutable signals never vanish; disposition is a recorded Operational act; resurrection is by new stimulus. This makes HR-8 the bridge to the WS-E-2 dead-letter routing and bounded escalation hop (WS-E-2-D4) without any doctrine change.
- Runtime-failure handling is doctrine-ready: F-5 declares `HandlerFailed` / `DispatchUnrouted` types, giving the escalation envelope a family-legal carrier for WS-E-2.

## 4. Findings

| # | Classification | Finding | Disposition |
|---|---|---|---|
| E-1 | **CONFORMANCE DEFECT** (minor) | `ContractDispatcher.Register` does not refuse duplicate handler-contract `Name`s. The contract registry of record (D5) is therefore traceable only by list position: two contracts could share a stable identity, and audit references to a contract name would be ambiguous even though runtime delivery remains unambiguous via per-type dispatcher binding ("type#n") | **Remediation carried into WS-E-2 D1 as Condition C-1:** the runtime registration framework refuses duplicate contract names at registration (deterministic ET-1 refusal, covered by a dedicated test). The frozen WS-E-1 estate is not retrofitted — the defect is a registry hygiene gap, not a behavioural-safety gap: no illegal outcome, undershoot or lineage loss can result from it |
| E-2 | DISCLOSED ACCEPTABLE DIFFERENCE | F-3 trio contracts are contract-only (nil handler) — legal solely because F-3 declares no code-level types (E1-R-D1 A-1) | Carried forward; type routing realised when ST-9 machinery emission is commissioned (tracked, non-blocking) |

**Section E verdict:** handler contracts are complete and conformance-validated against family rules with one minor registry-hygiene defect (E-1), remediated under Condition C-1 in WS-E-2.

*End of E1-R-D4.*
