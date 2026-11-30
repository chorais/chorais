# ECOS-F:9:5 — D-5: Understanding Integration Realisation

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01
> (EFFECTUAL UPON ISSUE, received verbatim 2026-11-27, filed
> unmodified in this directory). Deliverable D-5. Executor: Fugue
> agent · 2026-11-27. REALISATION CANDIDATE grade — PROPOSED, not
> ratified, binding nothing until Authority review.

## 1. Scope of realisation

Implements the governing Understanding integration contracts adopted
by AUTHORITY-ECOS-F-9-3-REVIEW-01 (AD-5):

- **UCC-9-1 .. UCC-9-7** — Understanding consumption contracts.
- **LIC-9-1 .. LIC-9-6** — lifecycle input contracts.
- **BPC-9-1 .. BPC-9-6** — boundary preservation contracts.
- **UIO-9-1 .. UIO-9-4** — integration outcome contracts.

The implementation consumes Understanding artefacts as re-evaluation
inputs but **alters no Understanding doctrine** (commission D-5
constraint).

## 2. Realised surfaces

### 2.1 Request construction (`integration.go`)

`BuildRequest(trigger reeval.Reference, inputs []reeval.Reference,
scope map[string]any) (reeval.Request, error)` — constructs a
certified `reeval.Request` that **pins** the typed inputs:

- **RI-1 Understanding artefacts** — accepted F:8 understanding
  artefacts as pinned inputs (CLI seeds three understanding
  artefacts via `testULID`; request declares pinned inputs).
- **RI-4 lifecycle events** — now representable at the engine: this
  work unit added `ClassLifecycleRef = "ECOS-LIFECYCLE"` to the
  reeval closed input-class set and the corresponding `classifyInput`
  RI-4 mapping (CR-9 ΔR-5; the :9:4 noted divergence is thereby
  completed as designed).

### 2.2 Scope conformity (`integration.go` `conformScope`)

Implements **BPC-9-3**: every machinery carriage scope is scanned
before admission for:

- **trust vocabulary** (BPC trust scan — SA-9-3 posture at the
  machinery carriage);
- **machinery vocabulary** — scheduler / stimulus-engine /
  projection-engine tokens excluded from carriage scopes
  (CR-9 ΔR-7: those scans live in the reeval engine scope scans;
  machinery scopes are kept clean by construction, machine-built
  scopes use safe keys such as `stimulus-class` / `handling`);
- **pause vocabulary** (A-7 pauseMarkers, verbatim from the accepted
  estate).

Violations are typed refusals — the offending scope is never
persisted.

### 2.3 No Understanding construction (LIC-9-6)

No `gen.Understanding` value is ever constructed by the lifecycle
package. Understanding artefacts appear only as **pinned input
references**; nothing in the machinery fabricates, derives or
re-classifies Understanding content. (`grep -c 'gen.Understanding{'
internal/lifecycle/` → 0.)

### 2.4 RI-5 posture

Stimulus events (RI-5) remain **unrepresentable** in the closed typed
target estate and fail closed through typed refusal — the same
documented honest posture accepted at :9:4 (RF-5 of
AUTHORITY-ECOS-F-9-4-REVIEW-01), now recorded at the machinery grade
(ΔR-6).

## 3. Trust separation (FF-10)

Trust enters the system **only inside the engine's certified trust
gate**. The machinery performs a direct engine evaluation first in
the CLI demonstration: `REFUSE: trust denial at the use point; FF-10
typed refusal; nothing persisted`. On refusal:

- nothing persists at the engine;
- the review remains **open** with pre-use lineage (REVIEW-INSTANCE +
  INPUTS-ASSEMBLED persist before the gate — the INV-9-L8 posture,
  ΔR-13);
- no closure transition follows a refusal.

## 4. Test anchors

- **T-GOLD-2** Understanding golden corpus — UCC/LIC/BPC/UIO happy
  paths using accepted Understanding artefacts
  (`TestGoldTwoUnderstandingGolden`).
- **T-INT-2** Understanding integration — accepted contract behaviour
  (`TestIntTwoUnderstandingIntegration`).
- **T-DARK-4** Trust violation corpus — machinery trust separation
  (`TestDarkFourTrustViolation`).
- **T-DARK-5** Boundary corpus — BPC violations fail
  (`TestDarkFiveBoundaryViolation`).

## 5. Findings

**F-9-5-D5-1 — Integration is consumption-by-reference only.** The
machinery's entire relationship to Understanding is: pin accepted
artefacts as re-evaluation inputs, scan carriage scopes, never
construct Understanding content, never persist trust. This satisfies
the S-3 mandate while leaving the F:8 estate untouched — no
Understanding file, contract or doctrine was modified
(commission Explicit Non-Objectives honoured).

*End of D-5.*
