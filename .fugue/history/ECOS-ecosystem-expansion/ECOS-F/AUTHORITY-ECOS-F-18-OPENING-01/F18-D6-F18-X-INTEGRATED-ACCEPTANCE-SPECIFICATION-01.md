# F18-D6 — F18-X Cross-Workstream Integrated Acceptance Specification (F18-0)

- **Deliverable of:** AUTHORITY-ECOS-F-18-OPENING-01 §3.4 — **Status:** COMPLETE (specification only; F18-X execution is F18-5, RESERVED)

## 1. Role of F18-X

F18-X is the mandatory cross-workstream integration acceptance gate. It verifies that WS-S, P5-R and WS-I operate together as one governed system. It is NOT a fourth implementation workstream. Its flagship scenario is a future implementation acceptance requirement — no part of it must pass during F18-0.

## 2. Flagship integration scenario (real components only)

A real reference client shall, end to end, against a real Lattice service with the real security evaluator (no fakes, no stubs, no test-mode bypass — R-18-2):

1. Connect to an actual Lattice service.
2. Authenticate through the accepted identity contract (MSS-02).
3. Request a governed knowledge operation.
4. Receive an explicit authorisation decision (governance-evaluated, default-deny).
5. Retrieve permitted knowledge.
6. Preserve actor and source provenance (MSS-06).
7. Receive an attributable governance refusal (MSS-03).
8. Exercise credential or trust revocation (MSS-04/07) and observe fail-closed behaviour.
9. Perform a bounded cross-node operation through the WS-I PoC Mesh (DR-AC-11).
10. Demonstrate safe partial-failure handling with typed failure attribution (MSS-08).

## 3. F18-X acceptance test matrix (proposed; classes per MSS-10 and OPENING-01 §8)

| Domain | Required cases (future implementation tests) |
|---|---|
| WS-S | Identity established · authority evaluated independently of authentication · governance refusal attributable · delegation validation · revocation · actor attribution · trust failure |
| P5-R | Real service startup · authenticated request · authorised knowledge retrieval · typed errors · controlled disclosure · version compatibility · restart and recovery · bounded resource use |
| WS-I | Two-node registration and discovery · authenticated cross-node calls · deterministic registry resolution · revoked trust · stale/conflicting records · partial network failure · replay/duplicate request handling |
| F18-X | Real reference-client execution · end-to-end governance · knowledge provenance · credential revocation mid-flow · cross-node execution · failure attribution · regression and protected-surface preservation |

Test classes: **golden** (happy paths above), **dark** (every refusal/revocation/ambiguous/unknown path), **integration** (real client/service/mesh), **regression** (P5-D wire contracts, CLI contracts, protected surfaces), **preservation** (thirteen pauses, protected surfaces, accepted knowledge models unchanged by realisation).

## 4. Binding acceptance conditions

- The flagship test must use the real service and real security evaluator — substituting either with a fake FAILS the gate.
- All constituent domain tests (SEC-01..16, DR-AC-01..16, TS-01..16, MSS-10 matrix) must pass before F18-X may pass.
- Protected-surface and standing-pause preservation is a precondition of F18-X acceptance, not a post-hoc check.
- F18-X acceptance requires the F18-5 Authority release; no automatic progression (R-18-8).
