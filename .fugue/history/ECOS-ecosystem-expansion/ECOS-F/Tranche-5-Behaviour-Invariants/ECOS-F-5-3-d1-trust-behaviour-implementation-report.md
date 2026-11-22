# ECOS-F:5:3 D-1 — Trust Behaviour Implementation Report

Work unit ECOS-F:5:3 Trust & Visibility Behaviours; scope S-1 (B-6 Trust
Evaluation). Deliverable D-1 per the commission. Status: Submitted for
Authority Disposition Review (no self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Behaviour | B-6 Trust Evaluation |
| Register class | FB-TRUST-POSTURE-RECORD (Register Revision 11) |
| Owning ADR | ADR-0134 Federation Trust and Governance Alignment Model |
| Implementation | `lattice/internal/behaviour/trust.go` (338 lines, new) |
| Binding | `behaviour.go` handlers: ASSESS / INHERIT / BOUNDARY |
| Disposition | DISP-TRUST-EVALUATION (`TRUST-EVALUATION`) |
| Surface | `trust/assessment`, `trust/inheritance`, `trust/boundary` |
| Tests | `trust_test.go` (270 lines, new); 15 tests, all PASS |

## 2. Executable Runtime Artefacts (FBR-1..FBR-5)

- **FBR-1 executable source code exists** — `trust.go` implements three
  runtime entry points bound in the `handlers` registry and dispatched
  through `Runtime.Evaluate` (the same gate chain as ECOS-F:5:1/5:2).
- **FBR-2 runtime invocation paths exist** — `Action{Kind: "ASSESS"|"INHERIT"|"BOUNDARY"}`
  against class `FB-TRUST-POSTURE-RECORD`; verified by tests and by
  `TestIntegrationFiveThreeBehaviourContinuity` over the accepted fixture
  population.
- **FBR-3 behavioural outcomes observable** — every rule branch emits a
  typed `semantic.Outcome` on surfaces `trust/*` with rule ids `TR-*`,
  OwningADR `ADR-0134`, rendered into deterministic YAML evidence.
- **FBR-4 tests execute the implementation** — 15 trust tests, 116/116
  behaviour tests PASS (`go test ./internal/behaviour/`).
- **FBR-5 repository truth confirms** — rule→code→test crosswalk in D-6 §4.

## 3. Evaluation Order (deterministic)

`trustAssess` resolution order (fixed; no map iteration reaches evaluation):

1. **TR-EVAL-AT-USE** (PASS) — evaluation-at-use discipline; outcome binds
   to the event, never cached (ADR-0134 D-4).
2. **TR-POSTURE-STATUS** — Active → PASS; Suspended → FAIL-CLOSED +
   TR-RESOLUTION FAIL-CLOSED ("resolves None") + X-12 hook + return;
   Terminated → FAIL-CLOSED (terminal; INV-3) + return; unknown →
   NOT-EVALUABLE + return.
3. **TR-LEVEL** — non-enum → NOT-EVALUABLE (defence-in-depth: layer-1
   enum membership shields this branch); None → PASS ("lawful None
   posture") + TR-RESOLUTION PASS ("resolves None; no capability decision
   proposed") + hook + return; positive level → PASS.
4. **TR-CONFIDENCE-THRESHOLD** (NOT-EVALUABLE) — governance-configured;
   never resolved.
5. **TR-DIRECTION** (OBSERVATION) — directed Holder → Subject; symmetric
   and transitive inference prohibited.
6. **TR-LINEAGE** — availability class via `lineageAvailabilityClass`
   (walks the Lineage mapping keys+scalars; most-restrictive precedence
   Unavailable > Partial > Full under divergence): Full → PASS;
   Partial → NOT-EVALUABLE + TR-RESOLUTION NOT-EVALUABLE + return;
   Unavailable → FAIL-CLOSED + TR-RESOLUTION FAIL-CLOSED + return;
   class not recorded → FAIL-CLOSED + return (INV-2 fail-closed).
7. **TR-RESOLUTION** (PASS) — posture usable at use; capability decision
   proposed with `governance: true` (TRUST-USE-DECISION).
8. X-12 hook (`consumeEstatePolicyHook`) — an `estate_policy` action
   parameter records X12-CONSUMED (OBSERVATION, event-bound).

`trustInherit` (params `from`, `to`): missing parties → FAIL-CLOSED
(TR-INHERIT-PARTIES); (Subject → Holder) claim → VIOLATION
(TR-INHERIT-SYMMETRY — the named ADR-0134 D-4 failure); (Holder → Subject)
claim → OBSERVATION (TR-INHERIT-DIRECT — direct use directed to ASSESS);
any other pair → VIOLATION (TR-INHERIT-TRANSITIVITY — ADR-0134 D-2
not-transitive property).

`trustBoundary` (param `target`): missing → FAIL-CLOSED
(TR-BOUNDARY-TARGET); any target → VIOLATION (TR-BOUNDARY-TRANSFER —
trust is not transferable across a bridge; No Trust Transfer) +
OBSERVATION (TR-BOUNDARY-SCOPE — estate-scoped, connectivity is never
trust, cross-organisational exchange default-deny).

## 4. Governance Posture

Engines Propose, Governance Decides is structural: the only
governance-bound outcome is the TRUST-USE-DECISION proposal
(`governance: true`); no outcome kind grants trust. Fail-closed
resolution (Suspended/Terminated/lineage unavailable/unevaluable)
resolves as None, never as a positive — no proposal is emitted on any
fail-closed branch (tested).

## 5. Doctrine Carriage

- Trust Never Cached — the runtime holds no trust state between
  evaluations; every assessment re-reads the record
  (`TestTrustNoCache`: None → Strong → None on one runtime).
- Symmetric inference prohibited — `TestTrustInheritSymmetryProhibited`.
- Transitive inference prohibited — `TestTrustInheritTransitivityProhibited`.
- Fail-closed at use — `TestTrustAssessSuspended`, `TestTrustAssessTerminated`,
  `TestTrustAssessLineageUnavailable`.

## 6. Scope Boundary

No layer-1 admission policy was altered; no register content modified;
no governance authority created. Trust evaluation assesses, recommends
and proposes only.
