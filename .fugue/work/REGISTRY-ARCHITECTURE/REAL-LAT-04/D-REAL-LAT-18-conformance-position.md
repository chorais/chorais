# D-REAL-LAT-18 — Conformance Position

**Deliverable:** D-REAL-LAT-18
**Commission:** REAL-LAT-04 (PL-5 "Registry Seam Activation")
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-04 (PL-5 Registry Seam Activation)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; nothing committed)
**Register revision:** 14
**Date:** 2026-11-26

This document states the conformance position of REAL-LAT-04 against the commission's acceptance criteria (AC-RLAT4-1..AC-RLAT4-12), the honoured exclusions, and the Authority-routed questions. Evidence cites are real paths and symbols verified in the working tree; validation commands and outcomes are recorded in D-REAL-LAT-17; the behavioural delta ledger is D-REAL-LAT-15.

---

## 1. Acceptance-criteria mapping

### AC-RLAT4-1 — Seam implemented — **MET**

The Registry Seam exists as executable runtime machinery (M-L3), activated from the L-11 fail-closed stub.

| Aspect | Evidence |
|---|---|
| Seam package | `internal/registryseam/seam.go`: `Seam`, `New(src)` (fail-closed construction), `Resolve`, `Arbitrate`, `Declared`/`Modes`/`ModeAuthority`/`Revision`. |
| Ownership | ALL FROM-target resolution delegated: query's `classScheme`/`familyPrefix`/`registrySchemes` logic removed; `internal/query/request.go` `resolveFromTarget` is a four-line seam adapter. |
| Register-declared | `contracts/register.yaml` `registry_seam:` (revision 14): regime RG-1, designation rule, modes + authorities, `failure_classes: [FF-4]`, six bounds; generated as `gen.DeclaredRegistrySeam()` / `gen.RegistryModes()` / `gen.RegistryModeAuthority()`. |
| Construction guards | Nil source, revision pin (`registryseam.RegisterRevision = 14`), declaration conformance, mode drift vs generated data, duplicate schemes, mode/scheme collisions (`TestSeamConstructionFailsClosed`). |

### AC-RLAT4-2 — Resolution contracts implemented — **MET**

The five runtime resolution contracts (D-REAL-LAT-14 §4): total delegation (query never re-resolves), verbatim failure surfacing (`store.ET1("query", f.Rule, f.Target, f.Detail)`), pinned-revision binding (`Outcome.Revision`), determinism (`TestSeamResolutionIsDeterministic`), construction-guaranteed invariants. Contracts are enforced structurally — the consumer has no alternative resolution path to take.

### AC-RLAT4-3 — Typed failures implemented — **MET**

`registryseam.Failure{Kind, FFClass, Rule, Target, Detail}` with the closed kind set `FailureInvalidTarget` / `FailureNoAuthority` / `FailureUnresolved`; resolution failures FF-4-classed, grammar failures E-classified (earliest-applicable-layer precedence); no ambiguity kind (structurally eliminated at construction). `Resolve` never returns an untyped error. Evidence: `TestSeamTypedFailures`, `TestSeamTypedFailureEmission`, `TestSeamTypedFailureEmission` at query level via `TestQueryRegistrySurfaceFailClosed` (`store.ViolationRule == "FF-4"`).

### AC-RLAT4-4 — Fail-closed behaviour implemented — **MET**

Previously ambiguous → typed failure; previously accepted-through-fallback → refused; previously implicit → explicit `Outcome`; previously silent → governed resolution verdict. `TestSeamFailClosedNoSilentFallback` (RV-5): registry miss, no-authority mode and case-folded designations refuse typed; no fallback, no synthesised outcomes. Refusals remain ET-1 execution errors at query level (fail-closed posture preserved from the L-11 stub).

### AC-RLAT4-5 — Behavioural deltas fully accounted for — **MET**

D-REAL-LAT-15 is the mandatory delta artefact: ledger D-1..D-7 (registry exact-designation activation; typed FF-4 reclassification of both registry modes; behaviourgen re-anchor; register pins; corpus index pins; generated-fixture regeneration ripple), each with before/after/why/evidence; the complete test-change ledger with justification; the preservation table.

### AC-RLAT4-6 — No unexplained behavioural changes — **MET**

Grounded in two closures: (a) the seam owns all FROM-target resolution, and its complete post-stage surface is enumerated (D-REAL-LAT-14 §3.2) — every row is either byte-identical to pre-stage or a documented delta D-1..D-3; (b) outside FROM resolution and register-revision regeneration, no behavioural code path changed (delta classes D-4..D-7 are re-derivation/regeneration events). `go test ./...` green (26 packages, 0 failures) with only the D-REAL-LAT-15 §2 test changes.

### AC-RLAT4-7 — Identity semantics preserved — **MET**

`internal/identity` untouched; the seam consumes register-derived identity and never redefines it: `TestSeamIdentityPreservation` (RV-6) — `gen.IdentityOf(seam-resolved class, revision)` equals direct derivation (`FA/ASSERTION@14`); identity suite green.

### AC-RLAT4-8 — Addressability semantics preserved — **MET**

Locator/designation layers untouched; the designation grammar's non-registry failure surfaces byte-identical: `TestSeamAddressabilityPreservation` (RV-7) asserts the exact legacy rule + detail strings (`E-UNKNOWN-FIELD` "FROM target … is not a register class"; "knowledge FROM scheme … resolves to no register class"; `E-MALFORMED-VALUE` "knowledge FROM path must be ** or * …"); cross-provider failure equality unchanged (`TestQueryProviderMalformedEquivalence`); `tests/addressability_test.go` green.

### AC-RLAT4-9 — Admission semantics preserved — **MET**

`internal/store/admission` and the Layer A gate placement untouched; registry-mode query execution runs the unmodified pipeline and persists nothing: `TestSeamAdmissionAndTrustPreservation` (RV-8) proves store-population invariance over every register class; admission suites green.

### AC-RLAT4-10 — Trust semantics preserved — **MET**

`internal/authoritytrust` and `internal/provenance` untouched (no behaviour change this stage); B-6 trust at use and B-7 visibility at access consumed per execution, unchanged; the seam `Outcome` struct admits exactly six surfaces and no trust/admission/capability surface (type-level guarantee, asserted exactly in RV-9); `tests/trust_layer_test.go` green.

### AC-RLAT4-11 — Operational validation completed — **MET**

D-REAL-LAT-17 records all validation requirements against real commands: registergen GENERATION OK + `-verify` PASS (empty diff); behaviourgen GENERATION OK + `-verify` PASS (empty diff, 0 orphans); `go test ./...` 26 packages ok / 0 failures; the RVR-REAL-LAT-04 harness RV-1..RV-9 all PASS with log evidence; corpus conformance green including the new §16 positive registry fixture.

### AC-RLAT4-12 — PL-5 complete — **MET**

All commissioned scope realised and gated green: registry-mode resolution (chorais exact-designation consultation; plugins typed no-authority); resolution arbitration (total construction-guaranteed partition); typed failure surfaces (FF-4 taxonomy); fail-closed behaviour (typed, loud, never fallback); runtime resolution contracts; operational validation. Governing questions answered structurally: RLQ-10/11/13 (D-REAL-LAT-13), RLQ-12 (D-REAL-LAT-14), RLQ-14 (D-REAL-LAT-15). Prior pathway doctrine honoured: typed ET failures with the estate's ET taxonomy (ET-1 with FF-4 rule), register pinning, scope non-widening, RG-analogues explicit (RG-1 realised; RG-2..RG-5 not declared, doctrine-compliant).

## 2. Hard authority constraints — compliance position

| Constraint | Position |
|---|---|
| Identity/addressability/admission/trust semantics SHALL NOT change | Preserved (AC-RLAT4-7..10); the seam consumes those surfaces and redefines none — evidence table D-REAL-LAT-15 §3. |
| The seam may consume PL-1..PL-4 surfaces but not redefine them | Consumption only: identity via register-derived class data; addressability via the designation grammar; admission/trust untouched and upstream/downstream of resolution (D-REAL-LAT-13 §5). |
| No federation runtime / family constructs / cross-domain resolution / new trust layer / provenance rework / registry consultation subsystem / discovery runtime | None introduced. Register bound 1 declares the exclusion; no such code path exists; `internal/registryseam` imports only `contract/gen` and `registergen`. |
| Registry consultation is local only | The only consulted authority is the pinned Canonical Contract Register (`canonical-contract-register`, register-declared); no remote path exists (RQ-RLAT4-2). |
| Contract changes via the register workflow | `contracts/register.yaml` amendment (13→14) + `cmd/registergen` / `cmd/behaviourgen` regeneration + `-verify` gates PASS. Generated artefacts never hand-edited (D-REAL-LAT-16 §8). |
| Doctrine unmodified | No file under `docs/adr/` or any doctrine record touched. Nothing committed; unrelated dirty files untouched. |

## 3. Residual position

**Four Authority-routed questions** were answered with conservative fail-closed interpretations, each disclosed, register-declared where applicable, and test-anchored (D-REAL-LAT-13 §9):

| ID | Subject | Choice taken |
|---|---|---|
| RQ-RLAT4-1 | What does `chorais://` resolve? | Exact register class-ID designation only, RG-1, pinned revision (blanket refusal rejected as vacuating the commissioned activation). |
| RQ-RLAT4-2 | Which authorities are consultable? | Exactly one: `canonical-contract-register`; every other declared mode authority → FF-4. |
| RQ-RLAT4-3 | Is FF-3 reachable? | No — authority verification is construction-time (pin + drift check); register declares `failure_classes: [FF-4]`. |
| RQ-RLAT4-4 | Resolution ambiguity handling | Structurally eliminated at construction (no ambiguity failure kind). |

No acceptance criterion is partially met; no validation is outstanding. REAL-LAT-04 is complete on the working tree (uncommitted by commission instruction).
