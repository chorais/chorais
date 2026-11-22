# ECOS-F:5:3 D-4 — Behaviour Integration Report

Work unit ECOS-F:5:3 Trust & Visibility Behaviours; scope S-4 (Layer-2
Behaviour Integration). Deliverable D-4 per the commission. Status:
Submitted for Authority Disposition Review (no self-acceptance).

## 1. Integration Surface

The B-6, B-7 and X-12 behaviours execute through the single Layer-2
substrate established by ECOS-F:5:1 and extended by ECOS-F:5:2:

- **Same corpus** — `Runtime.corpus` is the semantic engine's realised
  corpus (Register Revision 11; 43 classes / 42 implemented / 1
  determined; 259 invariants). No parallel corpus exists.
- **Same gate chain** — every evaluation passes through
  `Runtime.Evaluate`: envelope gate → layer-1 conformance gate
  (`gen.ValidateLatticeDocument`; the runtime never weakens, substitutes
  or re-runs layer-1) → known-class gate → supported-action gate →
  class-scope gate → behaviour surface.
- **Same evidence machinery** — outcomes, proposals and summaries are
  the `Evaluation` structures of ECOS-F:5:1/5:2; evidence renders
  byte-identically for identical inputs.

No isolated, disconnected or dead execution surface was created: the
`handlers` registry is the sole dispatch path, and every new binding was
exercised through it.

## 2. Integration Tests

| Test | Verification |
|---|---|
| `TestIntegrationFiveThreeBehaviourContinuity` (new) | ASSESS over FB-TRUST-POSTURE-RECORD, ESTATE-POLICY over FE-HEALTH-RECORDS, ACCESS over FA-ASSERTION and FA-COLLECTION across the whole accepted fixture population: all evaluations held, zero violations over positive fixtures, every access produced a governance proposal, second pass byte-identical (T-13) |
| `TestIntegrationWholeCorpus` (extended) | `behaviourAction` now charts FB-TRUST-POSTURE-RECORD → ASSESS and FE-HEALTH-RECORDS → ESTATE-POLICY in addition to the unchanged ECOS-F:5:2 mappings; the class-presence assertion now covers six classes; zero violations over the accepted population |
| `TestIntegrationFiveOneRuntimeContinuity` (unchanged) | 5:1 substrate continuity: corpus stats, shared corpus instance, revision agreement, classification provenance |

## 3. Behaviour Reality Continuity (5:2 Commission Addendum Posture)

The ECOS-F:5:2 commission's runtime-verification posture (behaviour
surfaces exist as executable code, not solely framework definitions) was
applied to the 5:3 substrate: the invariant-evaluation foundation
delivered by ECOS-F:5:1 is the same code path the trust, visibility and
estate behaviours dispatch through (`Runtime.Evaluate` → `handlers` →
surface functions). Continuity between Invariant Evaluation and Family
Behaviour Evaluation, and now Trust/Visibility/Estate evaluation, is
structural, not narrative. **No discrepancy was reported.** No
self-remediation authority was exercised.

## 4. Dead-Code Posture

The commission refuses dead code and unused execution paths. Every rule
branch of the new surfaces is reachable or disclosed:

- Directly tested branches: 24 of 26 rule ids (crosswalk D-6 §4).
- Defence-in-depth branches (unreachable over layer-1-valid payloads,
  disclosed rather than silently present): TR-LEVEL non-enum,
  VIS-CLASS-PRESENCE missing-marker, VIS-COLLECTION-LIFECYCLE non-enum —
  each is shielded by a layer-1 gate (enum membership / exactly-one
  cardinality) whose rejection is itself tested in the layer-1 fixture
  battery.
- No stub, placeholder or unused path exists in `trust.go`,
  `visibility.go` or `estate.go` (`go vet` clean; every declared
  function is bound in `handlers` or is a helper invoked by a bound
  function).

## 5. Authority Boundaries at the Integration Seam

The integration preserves the layer architecture: layer-1 conformance is
a precondition gate only; behaviour outcomes never alter schema,
generated contracts, validator generation or register content; governance
remains decision (all governance-bound outputs are proposals).
