# ECOS-F:5:3 D-2 — Visibility Behaviour Implementation Report

Work unit ECOS-F:5:3 Trust & Visibility Behaviours; scope S-2 (B-7
Visibility Evaluation). Deliverable D-2 per the commission. Status:
Submitted for Authority Disposition Review (no self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Behaviour | B-7 Visibility Evaluation & Propagation |
| Register classes | FA-ASSERTION, FA-COLLECTION (Register Revision 11) |
| Owning ADR | ADR-0133 Visibility Model |
| Implementation | `lattice/internal/behaviour/visibility.go` (241 lines, new) |
| Binding | `behaviour.go` handlers: FA-ASSERTION ACCESS / FA-COLLECTION ACCESS |
| Disposition | DISP-VISIBILITY-EVALUATION (`VISIBILITY-EVALUATION`) |
| Surface | `visibility/assertion-access`, `visibility/collection-access` |
| Tests | `visibility_test.go` (212 lines, new); 10 tests, all PASS |

## 2. Executable Runtime Artefacts (FBR-1..FBR-5)

- **FBR-1** executable source code — two runtime entry points bound in
  `handlers`, dispatched through `Runtime.Evaluate`.
- **FBR-2** invocation paths — `Action{Kind: "ACCESS"}` over both owning
  classes; exercised by unit tests and by
  `TestIntegrationFiveThreeBehaviourContinuity` over the accepted fixture
  population.
- **FBR-3** observable outcomes — typed `semantic.Outcome` on surfaces
  `visibility/*` with rule ids `VIS-*`, OwningADR `ADR-0133`.
- **FBR-4** tests execute the implementation — 10 visibility tests PASS.
- **FBR-5** repository truth — crosswalk in D-6 §4.

## 3. Assertion Access (`assertionVisibilityAccess`)

Deterministic resolution order:

1. **VIS-EVAL-AT-ACCESS** (PASS) — evaluated at access time under the
   current governance state; the outcome binds to the event and is never
   cached past it (ADR-0133 D-3).
2. **VIS-CLASS-PRESENCE** — marker absent → FAIL-CLOSED + VIS-RESOLUTION
   FAIL-CLOSED (defence-in-depth: layer-1 exactly-one admission shields
   the branch; ADR-0133 D-9 missing-determination deny).
3. **VIS-CLASS-AMBIGUITY** — duplicate marker keys → FAIL-CLOSED +
   resolution FAIL-CLOSED + hook + return. **Reachability note
   (disclosed):** layer-1 conformance preserves duplicate keys
   (`gen.ValidateLatticeDocument` records presence, not uniqueness), so
   this branch is reachable over layer-1-valid payloads and is directly
   tested (`TestVisibilityAssertionDuplicateClassification`).
4. **VIS-CLASS-MESH** — value `Mesh` → FAIL-CLOSED + resolution
   FAIL-CLOSED (Mesh reserved and inactive, ADR-0136 D-5 /
   CAND-0135-NQ2); directly tested.
5. **VIS-CLASS-DETERMINATION** (NOT-EVALUABLE) — the marker is recorded;
   access-policy membership is governance-configured, never resolved by
   the runtime.
6. **VISIBILITY-ACCESS-DECISION** proposal (`governance: true`) +
   **VIS-RESOLUTION** (PASS — evaluation completed; determination is
   governance's) + X-12 hook.

## 4. Collection Access (`collectionVisibilityAccess`)

Deterministic resolution order:

1. **VIS-EVAL-AT-ACCESS** (PASS) — as above.
2. **VIS-POLICY-EXPRESSION** (NOT-EVALUABLE) — the visibility policy's
   expression form is not enumerated (ADR-0125 D-3); the instrument-owned
   expression is never resolved by the runtime.
3. **VIS-COLLECTION-LIFECYCLE** (OBSERVATION) — the register D-7 state
   meaning is carried at access time (Draft not-yet-admitting; Active
   admitting; Restricted constrained access; Archived retained read-only
   no longer admitting; Retired concluded); non-enum values →
   NOT-EVALUABLE (defence-in-depth). Directly tested for Draft and
   Restricted.
4. **Propagation** (params `member_class`, `member_id`):
   - both absent → **VIS-PROPAGATION-SCOPE** OBSERVATION (propagation is
     evaluated per access path; no path cached).
   - exactly one present → **VIS-PROPAGATION-TARGET** FAIL-CLOSED (typed
     reference path discipline).
   - non-member class → **VIS-PROPAGATION-CLASS** VIOLATION (ADR-0125
     member discipline; closed member set FA-ASSERTION /
     FA-RELATIONSHIP / FA-ENGRAM — register truth transcribed).
   - resolvable member → **VIS-PROPAGATION-NARROWING** PASS (monotonic
     narrowing along the path; never widens; no rescue; ADR-0133 D-4).
   - unresolved member → **VIS-PROPAGATION-GHOST** OBSERVATION (ghost
     posture G-7 A-3; visibility never widens to rescue the path).
5. **VIS-RESOLUTION** (NOT-EVALUABLE) — the collection access
   determination is governance's + **VISIBILITY-ACCESS-DECISION**
   proposal (`governance: true`) + X-12 hook.

## 5. Governance Posture

No visibility outcome grants visibility. The only governance-bound
outputs are the VISIBILITY-ACCESS-DECISION proposals
(`governance: true`); fail-closed branches emit no proposal (tested:
denied access produces zero proposals).

## 6. Doctrine Carriage

- Visibility Evaluated At Access — no cached outcomes; every access
  re-evaluates (`TestVisibilityAssertionNoCache`: Standard → Mesh →
  Standard on one runtime).
- No Visibility Path Caching — propagation evaluated per path per event;
  scope surface records the posture.
- Fail-closed uniformly (ADR-0133 D-9) — ambiguous, reserved-class,
  half-supplied-path and (defence-in-depth) missing-marker branches all
  deny with content-free resolution detail.

## 7. Scope Boundary

No layer-1 admission policy altered; no register content modified; no
governance authority created. Visibility evaluation assesses, evaluates
and proposes only.
