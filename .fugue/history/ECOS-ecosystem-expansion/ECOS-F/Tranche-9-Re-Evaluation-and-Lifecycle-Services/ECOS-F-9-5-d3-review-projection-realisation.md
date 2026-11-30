# ECOS-F:9:5 — D-3: Review and Projection Realisation

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01
> (EFFECTUAL UPON ISSUE, received verbatim 2026-11-27, filed
> unmodified in this directory). Deliverable D-3. Executor: Fugue
> agent · 2026-11-27. REALISATION CANDIDATE grade — PROPOSED, not
> ratified, binding nothing until Authority review.

## 1. Scope of realisation

Implements the governing review, projection and progression
specification adopted by AUTHORITY-ECOS-F-9-3-REVIEW-01 (AD-4):

- **RVW-9-1 .. RVW-9-6** — review instances: the review surface is
  the **sole lifecycle evaluation surface**.
- **RST-9-1 .. RST-9-5** — review state transitions: every element
  is an **appended record, never an authority effect** (RST-9-A).
- **PRJ-9-1 .. PRJ-9-6** — projections: maintenance-only views plus
  threshold observations (ST-9-2), never determinations.
- All review outcomes terminate in the accepted closed outcome space
  **RO-1 .. RO-5**; no progression path permits unsupervised
  determination.

## 2. Review surface (`internal/lifecycle/review.go`)

`NewReview(lifecycle *Path, engine *reeval.Engine)` binds the
machinery to the accepted engine. `Review.Open(subject, scope,
inputs, origin, startSequence, useInputs)` realises the canonical
review chain — every element an appended record:

1. **REVIEW-INSTANCE** — instance record; origin-stitched
   (DerivedFrom the lifecycle origin when `origin.Class ==
   ECOS-LIFECYCLE`; see CR-9 ΔR-12).
2. **INPUTS-ASSEMBLED** — pinned inputs assembled from the request
   and certified estate. This record persists **before** the engine's
   trust gate: if trust refuses, the instance + inputs-assembled
   remain as pre-use lineage and the review stays **open** (FF-10
   posture; ΔR-13 — no closure transition on refusal, nothing
   persists at the engine).
3. **EVALUATED** — engine evaluation outcome (typed).
4. **ROUTING-RESULT** — engine routing payload carried as a record
   (`governance.go` `machineryRouting`; data-only
   `destination/executed/grants/executes`).
5. **ROUTED** — routed transition record.
6. **CLOSED** — closure transition (CLI: `closure
   governance-routing-result`).

CLI transcript (closed RO-4 chain): instance
`lifecycle-dc01caad2820affa930db6329eb0`; outcome **RO-4**; routing
record `lifecycle-44718ec55788de019b6f0cebc61c`; closed transition
`lifecycle-c496f1467a6ed6584c11aeb08361`. Monotonicity enforced by
`assertMonotonic` over the closed state order (`kinds.go`
`stateOrder`, `checkKindConsistency`).

**Reconsideration remains a governance act** (:9:2 review AD-8): the
review emits routing data only — `grants:false executes:false
executed:false` — and no code path enacts reconsideration
(`governance.go` `routingDestination` reads destination only).

## 3. Projection surface (`internal/lifecycle/projection.go`)

`Project(def ProjectionDefinition, targetScope, sequence)`:

- Produces **maintenance-only projection records** (views over
  admitted records). CLI: `view 3 source record(s); maintenance
  lifecycle-16cbc909d18dea83baca432c507d`.
- Emits an **ST-9-2 observation stimulus** at configured threshold —
  an observation that enters the normal consumption pipeline, not a
  determination, not a review trigger bypass, not a pause action.
- Projections never mutate the estate; they are derived records with
  provenance to their sources.

## 4. Test anchors

- **T-GOLD-1/T-GOLD-3** — review happy paths and valid progression
  sequences through Open → closed.
- **T-DARK-3** Governance escape corpus — automatic reconsideration,
  automatic determination, automatic elevation, automatic approval:
  all attempts fail (`TestDarkThreeGovernanceEscape`).
- **T-DARK-4** Trust violation — trust caching/persistence/
  propagation/scheduler-driven trust all fail; nothing persisted at
  the engine (`TestDarkFourTrustViolation`).
- **T-INT-4** Provenance — CR-5 AppendOnlyLineage preserved across
  the review chain (`TestIntFourProvenanceIntegration`).
- **T-INT-5** Governance routing — proposal/routing/review generation
  without governance execution (`TestIntFiveGovernanceRouting`).

## 5. Findings

**F-9-5-D3-1 — The review is a record chain, not a decision
engine.** Every review element is an appended record with provenance;
the only evaluation authority exercised inside `Review.Open` is the
accepted engine's certified evaluation (which itself never grants).
The lineage Assessment Never Grants → Re-Evaluation Never Grants →
Governance Determines is preserved at the lifecycle grade: the
machinery ends at records; governance acts remain outside it.

*End of D-3.*
