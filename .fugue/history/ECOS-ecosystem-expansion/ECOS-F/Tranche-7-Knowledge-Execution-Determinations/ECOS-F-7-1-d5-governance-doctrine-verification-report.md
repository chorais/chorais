# ECOS-F:7:1
# D-5 Governance Doctrine Verification Report (S-6; DV-1..DV-5)

## Status

Deliverable of ECOS-F:7:1 B-11 Assessment Runtime, commissioned under the
approved ECOS-F:7 charter (S-6: Governance Doctrine Enforcement; M-5
active; CP-4 active target). This report verifies the charter's mandatory
doctrine set DV-1..DV-5 through executable evidence, and discharges the
CA-2 charter-approval condition binding (doctrine evidence forms). No
governance authority was created; E-1..E-10 held throughout.

## DV-1 — Assessment Never Grants

The central doctrine of the first governance-adjacent tranche, verified
three ways:

1. **Zero grant paths** — production code in `internal/assessment/`
   contains zero `Persist` calls (grep-verified); execution is read-only
   over the store. `TestDeterminismAndZeroGrantPaths` additionally
   performs a full-register enumeration sweep before and after
   assessment execution and asserts the register is unchanged — the
   runtime cannot have written anything.
2. **Proposal-only authority posture** — every proposal is emitted with
   `governance: true` and carries the closing doctrine line
   "Assessment never grants; the runtime proposes, governance decides".
   The outcome provenance block records the authority discipline; the
   outcome carries no decision, approval or applied-change field.
3. **Fail-closed surfaces** — visibility refusal denies content-free
   (never partially assesses); semantic violations are recorded as
   observational evidence, never as consequences applied by the engine.

Evidence: T-11 (`TestDeterminismAndZeroGrantPaths`), T-12
(`TestAllProposalsGovernanceBound`, `TestVisibilityDeniedContentFree`),
T-1..T-3 assertions on the governance closing line.

## DV-2 — Trust Never Cached

Trust is evaluated per execution at use, through the query-certified
posture (ADR-0134 D-4). `TestTrustNoCacheTriPhase` executes three
assessments through the same executor against stores whose trust estates
differ (None → Strong → None); the resolution tracks the current state
at every execution, proving nothing is memoised in the executor, the
outcome or the runtime. Detail in D-4.

## DV-3 — Visibility Evaluated At Access

Visibility is evaluated **at the access event** through the behaviour
runtime (`Action{Kind: "ACCESS"}`), bound to that evaluation in the
outcome — never resolved from stored posture, never cached (ADR-0133
D-3). The gate applies exactly where ratified B-7 ACCESS surfaces exist
(`FA-ASSERTION`, `FA-COLLECTION`); subjects of classes with a
governance-configured access posture (`FA-RELATIONSHIP`,
`FA-ENGRAM`) are recorded as unevaluated — never resolved runtime-side —
which is what keeps maturity and dissonance assessment live rather than
dead. A refused evaluation denies the assessment uniformly and
content-free: the denial outcome carries the request echo, the
governance provenance and the denial reason — never partial results,
never denied content (ADR-0126; ADR-0133 D-9).

Evidence: `TestVisibilityDeniedContentFree` (T-12 — content-free denial
posture asserted against a mesh-visibility-denied subject), provider
tests exercising both denial postures (T-13..T-16, D-6).

## DV-4 — Engines Propose / Governance Decides

The runtime only ever proposes:

- Assessment surfaces emit proposals (`governance: true`), never
  determinations.
- The B-6 trust evaluations and the B-7 access evaluation execute as
  governance evaluation events; the outcome tallies their emitted
  proposals in `governance_proposals` — mirroring the certified query
  outcome discipline (B-6/B-7 evaluation-proposal tally). Assessment
  proposals are counted separately in the outcome's `proposals`
  sequence.
- The semantic layer-2 evaluation (stage 5) is observational evidence
  only: the engine never excludes records and never applies
  consequences; violations and observations are carried into the
  outcome as recorded context.

Evidence: T-9/T-10 (`TestAllProposalsGovernanceBound` — every emitted
proposal governance-bound with provenance), T-1..T-3 (proposal shape),
T-4 boundary tests (fail-closed paths propose nothing).

## DV-5 — Schema ≠ Governance

All assessment authority boundaries are register-derived, never
runtime-authored:

- Subject-class gates derive from the typed-target sets of
  FF-EVOLUTION-STATE / FF-MATURITY-EVIDENCE / FF-DISSONANCE-EVIDENCE at
  executor construction (D-1). A subject class outside the ratified set
  fails closed with ET-1 `E-REF-TYPING`; no runtime path can widen the
  gate.
- Basis classes and their verbatim basis fields derive from the
  register; the runtime carries them, never grades them.
- The runtime creates no schema, no class, no field and no governance
  record; Register Revision 11 is unchanged (regeneration gates PASS
  with empty diff).

Evidence: ET-1 subject-class-gate case in the provider tests
(T-13..T-16); `TestUnknownAssessmentKind` (closed assessment enum);
register/behaviour regeneration gates (T-20/T-21).

## CA-2 Discharge Evidence

The charter-approval condition CA-2 required doctrine evidence forms to
be explicitly bound. The following executable evidence forms now exist
and are reusable as CP4-C3 (trust consumption) and CP4-C4
(governance-boundary verification) certification evidence:

```text
Trust no-cache tests              TestTrustNoCacheTriPhase (T-7)
Visibility no-cache / at-access   TestVisibilityDeniedContentFree (T-12)
Zero grant-path searches          TestDeterminismAndZeroGrantPaths (T-11)
Proposal provenance verification  TestAllProposalsGovernanceBound (T-9/T-10)
Assessment-never-grants evidence  T-11 + T-12 + zero-Persist posture
```

## Exclusions Held

No governance grant path (E-5/E-6), no determination persistence (E-1),
no record-status mutation (E-3/E-4), no registry mode (E-8), no
repository operations (E-9), Register Revision 11 unchanged (E-10). The
doctrines were enforced as runtime constraints, not documented
intentions.
