# D-REAL-LAT-12 — Conformance Position

**Deliverable:** D-REAL-LAT-12
**Commission:** AUTHORITY-REAL-LAT-03-COMMISSION-01 (REAL-LAT-03)
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-03 (PL-4 Trust Layer A And Provenance Chain)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; nothing committed)
**Register revision:** 13
**Date:** 2026-11-26

This document states the conformance position of REAL-LAT-03 against the commission's acceptance criteria (AC-RLAT3-1..AC-RLAT3-10), the honoured exclusions, and the Authority-routed questions. Evidence cites are real paths and symbols verified in the working tree; validation commands and outcomes are recorded in D-REAL-LAT-11.

---

## 1. Acceptance-criteria mapping

### AC-RLAT3-1 — Layer A implemented — **MET**

"May this authority claim be accepted?" exists as a distinct admission gate above the use-posture layer.

| Aspect | Evidence |
|---|---|
| Gate machinery | `internal/authoritytrust/gate.go`: `Evaluate(document) Verdict{Accepted, FailureClass, ElementID, Detail, InScope}`; `AdmitGate(ref, document) error` → typed `store.ET1`. |
| Admission point | `internal/store/admission/admission.go`: `Pipeline.AuthorityTrust` stage in `Run`, after Arbitrate, before Coerce; nil gate refused fail-closed (`admission: authority trust gate must be supplied`). |
| Provider wiring | `internal/store/{fs,sqlite,postgres}` pipelines constructed with `AuthorityTrustGate: authoritytrust.AdmitGate`. |
| Register-declared | `contracts/register.yaml` `authority_trust` (revision 13): purpose, claim surface, FF-3/FF-9, four bounds; generated as `gen.DeclaredAuthorityClaimSurface()` / `gen.AuthorityClaimClasses()`. |

### AC-RLAT3-2 — Layer A distinct from use evaluation — **MET**

| Aspect | Evidence |
|---|---|
| No code coupling | `internal/authoritytrust` imports only the contract generator, `internal/provenance`, and `internal/store`; nothing from `internal/behaviour` / `internal/assessment` (Layer B, L-21). |
| No use semantics | The gate never consults postures, never produces a use outcome (register `authority_trust.bounds`; gate body is one `provenance.Resolve` + mechanical refusal). |
| Layer B unchanged | `internal/behaviour/trust.go` changed documentation-only; ADR-0157 §16 equivalence tested: `TestLayerBOutcomeEquivalenceWithLayerAActive` (`tests/trust_layer_test.go`) — declared Strong/None resolve exactly as before with Layer A in the admission path. |
| Stage separation tested | `TestAuthorityTrustGateMustBeSupplied`, `TestAuthorityTrustStageOrdering` (`internal/store/admission/admission_test.go`). |

### AC-RLAT3-3 — PR-1..PR-6 implemented — **MET**

| Aspect | Evidence |
|---|---|
| Register declaration | `contracts/register.yaml` `provenance_chain` (revision 13): six elements with verbatim questions, must-answer carriage, surfaces, carriage_model. |
| Generated contract data | `gen.ProvenanceChainElement` / `gen.ProvenanceChain()` (defensive copy, canonical order) — regenerated, never hand-edited. |
| Mechanical resolver | `internal/provenance/chain.go`: `Resolve(document) (Chain, error)`, meaning-free determinacy predicate, PR-6 envelope-answered. |
| Verbatim + order tested | `TestDeclaredChainCanonical`, `TestResolvePositiveFixtures` (`internal/provenance/chain_test.go`). |

### AC-RLAT3-4 — Provenance persists correctly — **MET**

`TestLayerAAdmissionPathInstantiated` + `TestLayerARefusalFailClosed` (`tests/trust_layer_test.go`): authority-claim records persist through the gated provider; claims with unanswerable provenance are refused FF-3/FF-9 with nothing written (`st.Exists` false). Chain creation over documents verified at unit scope (`TestVacuousSurfaceIsIndeterminate` — vacuous-but-layer-1-valid surfaces produce no answers).

### AC-RLAT3-5 — Provenance retrieves correctly — **MET**

`TestProvenanceChainPersistenceRoundTrip`: `st.Retrieve(ref)` → `provenance.Resolve(persisted)` — 6/6 answerable, element-wise identical to the admitted document's chain (chain preservation), `RecordRef` matches.

### AC-RLAT3-6 — No trust propagation introduced — **MET**

| Aspect | Evidence |
|---|---|
| Conditions, never records | `Verdict` is in-process and unpersisted; register `authority_trust.outputs: conditions-never-records`; gate is stateless (tested `TestEvaluateDeterminism`). |
| No decision record type | No trust-decision record type exists; the only record carrying a trust value remains `FB-TRUST-POSTURE-RECORD` (declared state, LD-6). |
| Provenance never becomes trust | `internal/provenance` is read-only resolution; `Value` never interpreted (ADR-0157 D-6). |
| No remote-satisfies-local path | No federation runtime, no cross-domain exchange (exclusions honoured); local evaluation remains the only path to a trust decision (`resolveTrust`, `internal/assessment/assessment.go`). |

### AC-RLAT3-7 — LD-6 disposition correctly implemented — **MET**

Declared Trust Context is structurally distinct from Trust Decision:

| Disposition | Representation |
|---|---|
| Register (revision 13) | `declared_trust_context`: subject class, dispositions a–d verbatim, discipline text. |
| Generated contract data | `gen.DeclaredTrustContext` + `DeclaredTrustContextSubjectClass` + `DeclaredTrustContextOf` (fail-closed) + `DeclaredTrustContextDiscipline` const. |
| Runtime naming | `declaredTrustContext` / `enumerateDeclaredTrustContexts` (`internal/assessment/assess.go`, `assessment.go`); discipline block in `internal/behaviour/trust.go`. |
| No bypass | Consumption runs local evaluation (`e.runtime.Evaluate`) and fail-closes to None; declared level is input, never decision. Scope note: `internal/evolution/foundation.go` has its own separate already-local posture reading, deliberately untouched (D-REAL-LAT-10 §6, RQ-RLAT3-5). |

### AC-RLAT3-8 — No doctrine modified — **MET**

No file under `docs/adr/` or any doctrine record was touched. Contract change entered **only** via `contracts/register.yaml` amendment + regeneration (S-4; WP-04 directive A-1): the register gained machinery-level declarations only (no field or class contract change, no source record amended — ADR-0157 D-4); generated artefacts were produced by `cmd/registergen` and verified by the regeneration gate (PASS, empty diff). Nothing committed; unrelated dirty files untouched.

### AC-RLAT3-9 — Operational validation completed — **MET**

D-REAL-LAT-11 records every validation requirement against real commands: registergen (GENERATION: OK; -verify PASS), behaviourgen (GENERATION: OK; -verify PASS, 0 orphans), `go test ./...` (487 top-level tests, 0 failures), and the eight validation items (instantiation, creation, persistence, retrieval, chain preservation, identity preservation, §16 equivalence, operational evidence) — all PASS with test-symbol cites.

### AC-RLAT3-10 — PL-4 complete — **MET**

All three commissioned work items are realised and gated green: (1) Layer A authority trust (M-L5) additive and tightening over admission; (2) provenance chain PR-1..PR-6 as explicit implementation structures via the register→regen pipeline; (3) LD-6 (M-L6) represented as Declared Trust Context distinct from Trust Decision. Governing questions RLQ-5..RLQ-9 answered structurally (D-REAL-LAT-8 §2–4; D-REAL-LAT-9 §3, §5).

## 2. Hard authority constraints — compliance position

| Constraint | Position |
|---|---|
| Layer A is an admission concern only | Enforced by pipeline placement (admission stage) and register bounds; not authorisation, execution permission, capability grant, or federation — no such surface exists in the implementation. |
| Provenance may travel; trust remains local | Structural: only documents travel; verdicts are in-process and unpersisted; no remote-evaluation path exists (no federation runtime built). |
| No trust verdict propagation | No verdict record type, no verdict export, no verdict in any document surface. |
| Doctrine unmodified | AC-RLAT3-8 above. |
| Explicit exclusions | No federation runtime; no cross-domain exchange; no registry-seam activation (PL-5 separate); no family constructs; no addressability rework. No new failure classes (FF-3/FF-9 reused — ADR-0157 D-8); no new record types. |

## 3. Residual position

**Six Authority-routed questions** were answered with conservative fail-closed interpretations, each disclosed and test-anchored (full detail: D-REAL-LAT-8 §5, D-REAL-LAT-9 §4):

| ID | Subject | Choice taken |
|---|---|---|
| RQ-RLAT3-1 | Failure class for unresolvable documents at Layer A | FF-3/PR-1 (origin unestablishable); FF-9 was the defensible alternative. |
| RQ-RLAT3-2 | `FB-GOVERNANCE-RECORDS` claim scope | Out of scope (records authority acts, never exercises them; INV-4/INV-5). |
| RQ-RLAT3-3 | `InScope` on refusal verdicts | True for resolved known claim classes; false only where the class cannot be determined. |
| RQ-RLAT3-4 | PR-1/PR-2 share the single `Authority` surface | Disclosed substrate choice; separately amendment-gated. |
| RQ-RLAT3-5 | `internal/evolution/foundation.go` posture vocabulary | Deliberately untouched (separate already-local surface; foundation-mandate concern). |
| RQ-RLAT3-6 | PR-6 integrity mechanism | None adopted (D-11): change-detectability answered structurally via canonical envelope + PL-1 identity. |

No acceptance criterion is partially met; no validation is outstanding. REAL-LAT-03 is complete on the working tree (uncommitted by commission instruction).
