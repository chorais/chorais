# ECOS-F:10:1 — D-4: M8 Acceptance Model

> Deliverable of ECOS-F:10:1 — Boundary Ratification
> (commission AUTHORITY-ECOS-F-10-1-COMMISSION-01 §4 D-4; ratification
> scope only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission obligations served: BQ-7 (AC-10-1-5); §4 mandatory attention
> to M8-11 / M8-12.
> Status: proposed final acceptance model — authoritative upon
> Authority ratification with the D-3 wording at
> AUTHORITY-ECOS-F-10-1-REVIEW-01.

## 1. Disposition summary

| ID | Condition (refined :10:0 D-7 §3 form) | Verdict |
|---|---|---|
| M8-1 | A deployable, reproducibly built and verifiably distributable platform package exists for the validated estate, passing the REGENERATION GATE empty-diff at build time (OC-3, PB-12). | **RATIFY** |
| M8-2 | Platform configuration is schema-formalised, validated, deny-by-default on out-of-schema values, and provenance-recorded (who/what/when/under which authority record) (PB-8, OC-2). | **RATIFY** |
| M8-3 | Secrets handling is defined and validated with evidenced absence-of-persistence across lineage, provenance, evidence, replay-digest and configuration records (OC-4). | **RATIFY** |
| M8-4 | Authentication boundaries are defined and validated as operator-legitimacy only — authentication ≠ identity, and no authentication artefact is a trust input (PB-3). | **RATIFY** |
| M8-5 | Operational controls preserve governance doctrine — no operator action creates a governance-equivalent record (OB-1, PB-4). | **RATIFY** |
| M8-6 | Operational controls preserve trust doctrine — trust remains use-time only; no secret, credential or configuration value is a trust evaluator (PB-2). | **RATIFY** |
| M8-7 | Operational controls preserve replay doctrine — pinned replay (REQ-9-08) survives packaging, distribution, deployment and restart unchanged (PB-6). | **RATIFY** |
| M8-8 | Operational controls preserve AppendOnlyLineage and provenance — no operational event appends to or recomputes capability lineage (PB-6, PB-11). | **RATIFY** |
| M8-9 | Platform deployment does not require bypassing certified surfaces — every surface need either is satisfied within the certified estate or is routed as a finding (PB-5, OB-5). | **RATIFY** |
| M8-10 | Independent validation confirms operational readiness (M7-10-pattern condition — Implemented ≠ Validated until :10:V-01). | **RATIFY** |
| **M8-11** | Zero grant propagation on the platform plane — no surface, configuration or operator action produces `executed=true`, `grants=true` or any equivalent authority mutation (PB-9). | **RATIFY — mandatory** |
| **M8-12** | Class-X dark-test estate passes — all X-1..X-9 prohibited interactions fail closed under adversarial test. | **RATIFY — mandatory** |

Verdict totals: **12 RATIFY · 0 AMEND · 0 MERGE · 0 REMOVE.** The
refined :10:0 forms are adopted without further modification — the
refinement pass already happened at :10:0 (RETAIN/AMEND evaluation,
D-7 §3) and was accepted in direction at review (AD-9); a second
amendment pass at :10:1 would double-refine without new information.

## 2. Mandatory-topic analysis — M8-11 Zero Grant Propagation

**Question:** should M8-11 become a mandatory milestone condition?

**Determination: YES — mandatory.** Four grounds:

1. **Doctrine completeness.** REQ-9-05 (zero grant paths) was validated
   on the engine estate (F:9 VT-1). The platform plane is a new
   interaction surface over the same doctrine: if REQ-9-05 did not
   extend to it, the zero-grant guarantee would have an unguarded
   flank — exactly the risk the F:9 validation posture exists to
   prevent. PB-9 already binds the constraint; M8-11 makes the
   constraint *demonstrable*.
2. **Cornerstone alignment.** M8-11 is the acceptance-condition form of
   PB-9, which sits in the PB-2..PB-5 cornerstone constellation's
   authority-protection flank (PB-4 adjacent). Leaving the flank
   unconditioned would weaken the cornerstones.
3. **Testability.** The condition has a crisp falsification form
   (any path to `executed=true`/`grants=true`/authority mutation) and a
   designated dark-test surface (X-1) plus validator target VT-10-1 —
   the same pattern that made F:9's VT-1 load-bearing.
4. **Anti-retrofit.** Adding the condition after realisation would be
   the certification-scale form of F10-R-1 (creep). Binding it now, at
   boundary ratification, costs nothing and forecloses the retrofit.

No MERGE candidate exists (M8-5 covers governance-equivalent records,
not authority mutation; the two are distinct failure modes — X-4 vs
X-1). No REMOVE case exists.

## 3. Mandatory-topic analysis — M8-12 Class-X Dark-Test Estate

**Question:** should M8-12 become a mandatory milestone condition?

**Determination: YES — mandatory.** Four grounds:

1. **Load-bearing precedent.** The F:9 estate demonstrated that negative
   verification is the load-bearing evidence class (T-DARK-1..T-DARK-5
   corpus; F:9 VT-3/VT-5/VT-6 all exercised dark surfaces). A ratified
   X-1..X-9 catalogue without a pass/fail condition would be advisory
   — and advisory boundaries decay.
2. **Fail-closed by construction.** The X-catalogue is ratified as
   normative (D-1 §5): a Class-X interaction is a violation, not a
   design option. A mandatory M8-12 is the only acceptance form
   consistent with that normativity.
3. **Coverage.** M8-12 is the aggregate gate over the individual
   dark-tested conditions (M8-3 via X-3, M8-4 via X-7, M8-5 via X-4,
   M8-8 via X-1/X-6, M8-9 via X-9); it guarantees no catalogue entry
   silently drops out of the verification estate.
4. **Validation readiness.** VT-10-7-pattern adversarial validation
   (F:9 V-01 posture) requires a named, pass/fail negative estate to
   attack; M8-12 names it.

No MERGE candidate exists (its members are individually required by
their own conditions; the aggregate adds the "all-nine" guarantee). No
REMOVE case exists.

## 4. Resulting acceptance model

**M8-1..M8-12 — twelve conditions, all binding**, with:

- **Mandatory core:** all twelve (the model has no advisory tier —
  every condition is a milestone condition).
- **Load-bearing additions confirmed mandatory:** M8-11, M8-12 (§2, §3).
- **Validation-gated completion:** M8-10 — the model's Implemented-vs-
  Validated gate; M-8 as a whole remains UNACHIEVED until :10:V-01.
- **Evidence mapping:** each condition's required evidence class is
  carried from :10:0 D-7 §4 and refined in D-5 §4 (this work unit's
  evidence architecture) — no condition is left without a named
  producer and evidence class.

## 5. Consistency checks

- Every M8 condition traces to at least one ratified binding constraint
  (PB-1..PB-12) or operator boundary (OB-1..OB-6) — verified
  condition-by-condition in §1.
- No condition conflicts with the ratified risk register (F10-R-1..R-10):
  each risk's defence chain terminates in at least one condition
  (F10-R-5→M8-1/M8-7; F10-R-6→M8-2; F10-R-7→M8-3; F10-R-8→PB-11/M8-8
  + SP-4; F10-R-9→M8-7; F10-R-10→PB-7 posture).
- No condition creates capability semantics: all conditions are
  platform-plane demonstrations over the unchanged validated estates
  (PB-1) — the Understanding/Re-Evaluation/Lifecycle estates are
  consumed, never redefined.
- CP-4 continuity: no condition modifies the certification floor; the
  certification estate at :10:5 re-demonstrates CP4-C1..C8 on the
  platform plane (:10:0 D-8 §5 posture, unchanged).

*End of D-4.*
