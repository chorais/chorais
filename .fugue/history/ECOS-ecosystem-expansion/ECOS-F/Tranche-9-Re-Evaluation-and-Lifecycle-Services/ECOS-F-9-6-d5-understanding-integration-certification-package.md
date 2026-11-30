# ECOS-F:9:6 — D-5: Understanding Integration Certification Package

> Work unit: ECOS-F:9:6 — Certification Assembly. Commission:
> AUTHORITY-ECOS-F-9-6-COMMISSION-01, deliverable D-5. Executor: Fugue
> agent · 2026-11-27. ASSEMBLY grade — packages the accepted S-3
> integration estate; assembles only, implements nothing.

## 1. Package scope

S-3 Understanding Integration accepted COMPLETE · ACCEPTED by
AUTHORITY-ECOS-F-9-5-REVIEW-01 (RF-4/AD-11): accepted Understanding
artefacts integrated into the lifecycle machinery **without
modification of the Understanding estate**.

## 2. Understanding consumption evidence (UCC-9-1..7)

- Accepted F:8 Understanding artefacts consumed as pinned RI-1
  re-evaluation inputs via `BuildRequest` (CLI seeds three
  understanding artefacts; request declares pinned inputs).
- RI-4 lifecycle-event carriage completed at :9:5
  (`ClassLifecycleRef`/`classifyInput` — accepted :9:5 RF-7).
- Evidence: EV-9-B-5 (understanding-integration executions);
  tests T-GOLD-2, T-INT-2.
- RI-5 stimulus events remain unrepresentable → typed fail-closed —
  consistent with accepted admissibility doctrine (:9:5 RF-7).

## 3. Boundary preservation evidence (BPC-9-1..6)

- `conformScope` enforces BPC-9-3 trust / machinery / pause scans on
  every machinery carriage scope (`integration.go`).
- Machinery-vocabulary adaptation accepted (:9:5 AD-6 — machinery
  markers, origin stitching, DerivedFrom lineage, pause markers,
  TriggerOrigin carriage).
- Boundary violation corpus T-DARK-5: SR/BX-9 violations all fail.
- Zero-grant posture across machinery records: EV-9-X-2.
- Zero-prohibited-crossing / refusal-path evidence: EV-9-X-1 (typed
  refusal codes + counts), EV-9-X-3 (monotonic progression), EV-9-X-4
  (:9:4 zero-grant verification).

## 4. Contract compliance evidence (LIC-9 / UIO-9)

- LIC-9-6: **no `gen.Understanding` is ever constructed** by the
  lifecycle package (consumption-by-reference only) — verified by
  construction and by the accepted :9:5 review.
- UIO-9 outcomes flow through the closed review chain; no lifecycle
  surface emits outcomes outside RO-1..RO-5.
- Trust separation: FF-10 use-point trust; trust refusal during open
  review leaves the review open with pre-use lineage (REVIEW-INSTANCE
  + INPUTS-ASSEMBLED persist before the gate; nothing persists at the
  engine) — accepted :9:5 AD-7 as consistent with the Evaluate At Use
  model. Evidence: EV-9-C-2; tests T-DARK-4, T-INT-1.

## 5. AppendOnlyLineage preservation evidence (CR-5)

- T-INT-4 (lifecycle): CR-5 AppendOnlyLineage preserved across the
  review chain.
- T-INT-4 (reeval, :9:4): provenance integration corpus on the engine
  side.
- Review-instance origin stitching (DerivedFrom the lifecycle origin
  when `origin.Class == ECOS-LIFECYCLE`) gives the stimulus → review
  chain a single appendable lineage (accepted :9:5 AD-6).
- Audit reconstruction consumes no out-of-band state (T-PROG-1;
  EV-9-C-3).

## 6. Finding

**F-9-6-D5-1.** The Understanding integration certification package
is complete: consumption, boundary preservation, contract compliance
and lineage preservation each carry accepted evidence, tests and
ratifying determinations, with the Understanding estate itself
untouched. AC-9-6-6 served.

*End of D-5.*
