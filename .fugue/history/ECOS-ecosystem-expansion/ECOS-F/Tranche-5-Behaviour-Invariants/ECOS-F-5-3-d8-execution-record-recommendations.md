# ECOS-F:5:3 D-8 — Execution Record & Recommendations

Work unit ECOS-F:5:3 Trust & Visibility Behaviours. Deliverable D-8 per
the commission. Status: Submitted for Authority Disposition Review (no
self-acceptance).

## 1. Acceptance Criteria Disposition (AC-1..AC-39)

**Executable artefacts**

| AC | Criterion | Disposition |
|---|---|---|
| AC-1 | Executable runtime code exists for B-6 | MET — `trust.go` (338 lines) |
| AC-2 | Executable runtime code exists for B-7 | MET — `visibility.go` (241 lines) |
| AC-3 | Executable runtime code exists for X-12 consumption | MET — `estate.go` (150 lines) + shared `consumeEstatePolicyHook` |
| AC-4 | Runtime entry points identified | MET — six entry points (D-6 §2) |
| AC-5 | Invocation paths identified | MET — all bound in `handlers`; dispatched via `Runtime.Evaluate` |
| AC-6 | Repository artefacts identified and cross-referenced | MET — D-6 §1/§4 |
| AC-7 | No specification-only implementation | MET — every surface is code (FBR-1..FBR-5, D-6 §5) |
| AC-8 | No test-only implementation | MET — production code is the executed surface; tests exercise it |
| AC-9 | No contract-only implementation | MET — behaviour outcomes are runtime evaluation, not contract artefacts |

**Behaviour execution**

| AC | Criterion | Disposition |
|---|---|---|
| AC-10 | Trust evaluation executes | MET — T-1 tests; integration ASSESS pass |
| AC-11 | Trust fail-closed behaviour executes | MET — suspended/terminated/lineage-unavailable/missing-parties/missing-target branches tested |
| AC-12 | Trust no-cache behaviour demonstrated | MET — `TestTrustNoCache` (None → Strong → None) |
| AC-13 | Visibility evaluation executes | MET — assertion and collection ACCESS tests |
| AC-14 | Visibility propagation executes | MET — narrowing/ghost/forbidden-class/half-path branches tested |
| AC-15 | Visibility-at-access behaviour demonstrated | MET — VIS-EVAL-AT-ACCESS asserted on both surfaces |
| AC-16 | Visibility-path caching absent | MET — no path state held; per-path per-event evaluation; `TestVisibilityAssertionNoCache` |
| AC-17 | X-12 policy consumption executes | MET — five estate tests + hook test |
| AC-18 | Behaviour outputs evidenced | MET — deterministic YAML evidence battery-wide |
| AC-19 | Runtime traceability demonstrated | MET — Surface/Rule/Disposition/OwningADR on every outcome; crosswalk D-6 §4 |

**Testing**

| AC | Criterion | Disposition |
|---|---|---|
| AC-20 | Positive tests implemented and passing | MET — T-9 set |
| AC-21 | Negative tests implemented and passing | MET — T-10 set |
| AC-22 | Failure-path tests passing | MET — fail-closed branches asserted with `Held()==false` |
| AC-23 | Boundary-condition tests passing | MET — Mesh, duplicate marker, Restricted lifecycle, Partial lineage |
| AC-24 | Integration tests passing | MET — `TestIntegrationFiveThreeBehaviourContinuity`; extended whole-corpus suite |
| AC-25 | Determinism demonstrated | MET — double-pass byte-identical; `TestEstatePolicyDeterminism` |
| AC-26 | Direct tests added when DI-4 applies | MET — DI-4 not triggered; basis recorded (§2) |

**Boundaries**

| AC | Criterion | Disposition |
|---|---|---|
| AC-27 | Register Revision 11 unchanged | MET — registergen empty diff |
| AC-28 | Layer-1 unchanged | MET — no file outside `internal/behaviour/` touched |
| AC-29 | G-7 posture preserved | MET — layer-2 evaluates; layer-1 admission untouched; ghost posture honoured (VIS-PROPAGATION-GHOST) |
| AC-30 | ADR-0140 boundary preserved | MET — Schema ≠ Governance; no semantic authority entered layer-1 |
| AC-31 | No governance authority created | MET — proposals only; no governance outcome kind exists |
| AC-32 | No standing pause impacted | MET — no pause surface touched |
| AC-33 | Trust never cached | MET — no trust state held between evaluations; tested |
| AC-34 | Visibility evaluated at access | MET — no visibility outcome cached; tested |

**Repository truth**

| AC | Criterion | Disposition |
|---|---|---|
| AC-35 | Every behavioural claim maps to executable code | MET — D-6 §2/§4 |
| AC-36 | Every behavioural claim maps to executable tests | MET — D-6 §4 (24 direct, 2 disclosed shielded branches) |
| AC-37 | Every behavioural claim survives repository-truth inspection | MET — working-tree inspection 2026-11-20 (D-6 §1) |
| AC-38 | No narrative-only implementation claims | MET — FBR-1..FBR-5 verified |

**Completion**

| AC | Criterion | Disposition |
|---|---|---|
| AC-39 | Completion statement demonstrably true | ASSERTED — see execution record; determination remains the Authority's |

## 2. DI-4 Basis Record

DI-4 (OBS-V-01-F): if `internal/contract/gen` or `internal/store` are
modified, direct tests become mandatory. Neither package was created,
modified or imported-through by 5:3 (the behaviour package consumes
layer-1 verdicts through the `gen.ValidateLatticeDocument` gate only —
its public surface — and never touches generator or store internals).
Trigger condition NOT MET; no direct-test obligation arose. The
indirect-coverage observation itself remains positioned, unaltered.

## 3. Commission Exclusion Compliance

The commission's governance boundary preservation (S-5) was held:
trust/visibility evaluation assess, recommend, evaluate and propose
only; neither grants trust nor visibility; Engines Propose, Governance
Decides is structural (outcome taxonomy + proposal-only outputs).
Explicit commission prohibitions (dead code, isolated implementations,
disconnected modules, unused execution paths) were verified absent
(D-4 §4). No standing pause was lifted; no opening or execution
authority beyond the commission was exercised.

## 4. Disclosures for Authority Review

1. **Ambiguity branch reachability (layer-1 duplicate-key posture).**
   Layer-1 conformance preserves duplicate keys, so the B-7
   VIS-CLASS-AMBIGUITY branch is reachable over layer-1-valid payloads;
   it is fail-closed tested and disclosed (D-2 §3). This is a recorded
   observation of the layer-1/layer-2 seam, not a defect claim against
   layer-1 admission policy — no correction was made and none was
   authorised.
2. **Shielded branches.** TR-LEVEL non-enum, VIS-CLASS-PRESENCE missing
   marker and VIS-COLLECTION-LIFECYCLE non-enum are layer-1-shielded
   defence-in-depth; disclosed in D-6 §4 with their shielding gates
   identified (consistent with the ECOS-F:5:2 F-5 posture on
   malformed-reference branches).
3. **Coverage-gap closure.** Two initially unasserted rule branches
   (TR-CONFIDENCE-THRESHOLD, TR-DIRECTION) were closed by direct test
   before submission (D-6 §6; 5:2 posture applied).
4. **Fixture mutation discipline.** All test inputs are in-memory
   mutations of accepted positive fixtures; no fixture file or index
   was added or modified (regen and behaviourgen empty diffs).
5. **Registration-free ownership citation.** Estate outcomes carry
   OwningADR "X-12 disposition (ECOS-F:5:3)" per the accepted
   disposition (no ADR number exists for X-12); the ADR-0138 D-1
   absence doctrine is cited in detail text where it governs.

## 5. Recommendations for the Authority

- **REC-1.** Carry the no-cache verification pattern
  (`TestTrustNoCache` / `TestVisibilityAssertionNoCache`) forward as a
  mandatory CP-2 evidence obligation for any future behaviour surface
  that evaluates "at use" or "at access".
- **REC-2.** The layer-1 duplicate-key posture (ambiguity reachable at
  layer 2) may merit a future observation record (OBS-class) for
  ECOS-F:5 closure; no action was taken — disposition authority is the
  Authority's.
- **REC-3.** ECOS-F:5:4 (remaining B-6/B-7-adjacent acceptance work or
  CP-2 preparation units per the charter's work-unit structure) is not
  commissioned here; serial commissioning governs. The behaviour
  inventory baseline (ECOS-F:5:0 D-1) remains the execution baseline
  for destination checks.

## 6. Constraints Verification (C-1..C-9)

- C-1 Register Revision 11 authoritative — untouched.
- C-2 CP-1 floor — battery re-executed PASS (D-7 §2).
- C-3 CP-2 target — progressed, not executed.
- C-4 thirteen standing pauses unlifted — none touched.
- C-5 Schema ≠ Governance — no semantic authority entered layer-1.
- C-6 Engines Propose, Governance Decides — proposals only, structural.
- C-7 trust evaluation never grants trust — no trust-granting outcome
  exists; fail-closed branches emit no proposal.
- C-8 visibility evaluation never grants visibility — same posture.
- C-9 repository truth supersedes implementation narrative — D-6
  inventory and crosswalk verified against the working tree.
