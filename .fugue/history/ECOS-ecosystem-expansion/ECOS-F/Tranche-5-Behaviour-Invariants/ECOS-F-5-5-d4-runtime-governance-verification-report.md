# ECOS-F:5:5 D-4 — Runtime-Governance Verification Report

Work unit ECOS-F:5:5. Deliverable D-4 per the commission: CP-2 C-7
(Engines Propose / Governance Decides across fact-status, trust,
visibility, lifecycle and relationship behaviour; no governance
authority inside runtime execution). Status: Submitted for Authority
Disposition Review (no self-acceptance).

## 1. Method

Structural inspection of the runtime code (non-sampled read of the
behaviour and semantic packages) combined with fresh execution of the
tests that exercise the governance partition. Documentation was never
accepted as evidence; every claim below names the code or test that
carries it.

## 2. Engines Propose, Governance Decides

The partition is encoded structurally in the behaviour outcome model:
outcome records carry a governance flag whose meaning is "this outcome
is a proposal for governance determination", and no runtime path grants
or enacts a governance outcome. Representative evidence (all in the
freshly executed battery):

- `internal/behaviour/relationship.go` — retirement proposed for
  governance determination (retirement is a state, never deletion,
  ADR-0118 D-8); stage transitions proposed; acceptance evolution
  proposed; challenge recorded with review outcome declared a governance
  determination. Every such outcome is marked as a governance-partition
  proposal.
- Fact-status ladder (B-2): ladder evaluation computes proposal
  semantics only; promotion/demotion outcomes are evaluations, not
  grants.
- Lifecycle state machines (B-5): transitions are enforced and invalid
  transitions rejected deterministically; the machines produce
  behavioural outcomes, not governance acts.

No counter-evidence found: a full read of `internal/behaviour/` and
`internal/semantic/` (production files) identified no code path that
grants trust, grants visibility, enacts a lifecycle transition as a
governance act, or computes a governance outcome.

## 3. Trust Boundaries (Trust Never Cached)

Executable evidence, all PASS in the fresh battery:

- `TestTrustNoCache` — runtime state changes between evaluations;
  evaluation occurs at use, no cached trust surface exists.
- `TestTrustInheritFailClosed` — inheritance fails closed.
- `TestTrustInheritSymmetryProhibited` — symmetric trust inference
  prohibited (ADR-defined failure protection).
- `TestTrustInheritTransitivityProhibited` — transitive trust inference
  prohibited.
- `TestTrustBoundaryNotTransferable`, `TestTrustBoundaryMissingTarget` —
  boundary enforcement.
- `TestTrustAssessConfidenceThresholdAndDirection` — confidence/direction
  gates (ECOS-F:5:3 coverage-gap closure, re-verified).

Trust evaluation assesses, recommends, proposes and evaluates; it does
not grant trust. Doctrine implemented and re-verified.

## 4. Visibility Boundaries (Visibility Evaluated At Access)

Executable evidence, all PASS in the fresh battery:

- `TestVisibilityAssertionNoCache` — evaluation at access; no visibility
  path caching.
- `TestVisibilityAssertionAccessStandard`, `TestVisibilityAssertionMeshReserved`,
  `TestVisibilityAssertionDuplicateClassification` — access evaluation
  incl. the executable `VIS-CLASS-AMBIGUITY` path (reachable through the
  layer-1 duplicate-key posture; treated as observation per ECOS-F:5:3).
- `TestVisibilityCollectionAccessNoParams`,
  `TestVisibilityCollectionAccessRestrictedLifecycle`,
  `TestVisibilityCollectionPropagationNarrowing`,
  `TestVisibilityCollectionPropagationGhost`,
  `TestVisibilityCollectionPropagationForbiddenClass`,
  `TestVisibilityPropagationMissingTargetID` — propagation, boundary and
  fail-closed evaluation.

Visibility behaviour may assess, recommend and evaluate; it does not
grant visibility. Doctrine implemented and re-verified.

## 5. B-12 Non-Mutation Boundary

No runtime path mutates Register Revision 11 or layer-1 surfaces:

- `go run ./cmd/registergen -verify` → `REGENERATION GATE: PASS (empty
  diff)` — no information outside the Register.
- `go run ./cmd/certify` → `DRIFT: PASS — no information outside the
  Register`.
- `internal/contract/gen` and `internal/store` untouched during
  ECOS-F:5:5 (D-5 §3); DI-4 trigger NOT MET.

## 6. Layer Boundary Integrity (CP-2 C-4 corroboration)

- Schema ≠ Governance holds: the schema layer defines structure; the
  behaviour layer proposes; neither grants governance outcomes.
- ADR-0140 D-5 preserved: layer-2 consumes realised records and
  invariant definitions; evaluation outcomes are proposals.
- G-7 posture preserved: layer-1 admission policy unmodified; layer-2
  evaluation strictly downstream of admission.

Determination: CP-2 C-7 — COMPLETE; runtime-governance boundaries
verified structurally and by fresh execution.
