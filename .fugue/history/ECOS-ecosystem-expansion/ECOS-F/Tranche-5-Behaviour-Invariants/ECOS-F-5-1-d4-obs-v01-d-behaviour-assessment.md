# ECOS-F:5:1 — D-4 OBS-V-01-D Behaviour Assessment (with DI-1..DI-4 Carriage)

## Status

Submitted for Authority Acceptance Review (Commission S-4; AC-8; AC-14
DI-4 applicability). Also records the explicit carriage of the four
design-input obligations (DI-1..DI-4) required by the commission.

## 1. OBS-V-01-D — Ghost-Identifier Review

### 1.1 Inherited posture

ECOS-F:4:V-01 recorded the ghost-identifier admission boundary: layer-1
may admit structurally valid but unresolved typed references. The G-7
Layer-2 Validation Posture Amendment (A-3) adopted that posture as the
starting point: layer-2 may evaluate such conditions; no specific
semantic outcome was mandated; future ECOS-F:5 work determines
behaviour through normal tranche execution.

### 1.2 Determined behaviour (within authorised scope)

The commission authorised behaviour implementation (S-4) without
altering layer-1 admission policy. The engine's behaviour:

```text
Typed-reference detection  only declared RecordReference /
                           RecordReferenceSet fields are scanned;
                           untyped surfaces are not reclassified
                           (DI-2 discipline)
With a supplied CorpusView unresolved target id -> OBSERVATION outcome
                           (disposition OBSERVATION), evidence note
                           citing "Engines Propose, Governance
                           Decides; G-7 A-3"
Resolved target            -> no ghost outcome emitted
No view supplied           -> ghost evaluation skipped; zero counts;
                           no ghost evidence is fabricated
```

The engine grants no resolution decision: an unresolved ghost is a
recorded observation for governance review, not a rejection, a
mutation or a status change.

### 1.3 Failure behaviour and evidence obligations

- Failure path: the observation path never masks a violation —
  violations from direct evaluators are unaffected by ghost handling;
  aggregate summaries record observation counts separately.
- Evidence: ghost observations appear in per-record evaluation
  summaries and are exercised by dedicated fixtures (D-5:
  `fa-assertion-ghost-unresolved`, `fa-assertion-ghost-resolved`,
  `fa-assertion-ghost-target`) and tests (`TestGhostWithoutViewIsSkipped`,
  `TestGhostObservationAgainstEmptyView`,
  `TestGhostResolvedAgainstPopulatedView`).
- Determinism: ghost evaluation is deterministic over the supplied
  view (T-5 discipline).

### 1.4 CP-2 implications

- C-2 (semantic evaluation correctness): ghost behaviour is now
  evidence-covered (positive/empty-view/nil-view paths).
- C-7 (runtime-governance evidence): the observation-only outcome is
  direct evidence of the propose/observe vs decide boundary.
- C-1: ghost fixtures carry inventory INV-B-1 provenance.

### 1.5 Layer-1 boundary (AC-8 hold)

Layer-1 admission policy unchanged: ghosts remain admissible at
layer-1; the CP-1 corpus gate is untouched and PASS (D-6). The FA
positive fixture carries exactly 4 typed-reference fields (Evidence /
Derived From / Supersedes / Contradictions → `asrt-evidence-000`),
exercised by the ghost fixtures.

## 2. Design-Input Carriage (mandatory, explicit)

### DI-1 — OBS-V-01-A (graph separation)

Acknowledged, not resolved. The engine makes no whole-graph
assumptions: per-record evaluation is document-scoped; the only
cross-document evaluator (CORPUS-COMPOSITE-UNIQUENESS) evaluates
strictly against the explicitly supplied CorpusView and is skipped
(view-count 0) without one. Component-separation characteristics of
the composition graph remain with Derivation Authority Review; no
posture changed.

### DI-2 — OBS-V-01-B (untyped reference surfaces)

Acknowledged, not reclassified. Typed-reference scanning is restricted
to register-declared typed fields. Untyped reference surfaces are not
inferred, promoted or reclassified by the engine; their governance
implications remain recorded (Derivation Authority Review).

### DI-3 — OBS-V-01-C (multiplicity shape)

Honoured. Field traversal follows register-declared multiplicity and
field order; no multiplicity cap, widening or reinterpretation is
introduced. The accepted effective-multiplicity-cap posture is
untouched.

### DI-4 — OBS-V-01-F (indirect generator/store coverage)

**Not triggered.** The implementation did not modify
`lattice:internal/contract/gen` or `lattice:internal/store` — verified
by the working-tree file inventory: the only new/changed files are
`internal/semantic/*`, `internal/behaviourgen/*`,
`cmd/behaviourgen`, `cmd/semantic-matrix` and the behavioural corpus
under `tests/fixtures/generated/behaviour/`. The mandatory direct-test
requirement (T-8) therefore does not apply to this work unit; had
those surfaces been touched, direct tests would have been mandatory
and are expected at any future work unit that does touch them.

## 3. Disposition

**OBS-V-01-D — REVIEWED; BEHAVIOUR ESTABLISHED WITHIN SCOPE.**
DI-1..DI-4 — CARRIED EXPLICITLY (DI-4 not triggered). No posture
resolved or reclassified beyond the commissioned authority; layer-1
admission policy unchanged; all behaviour evidenced by dedicated tests
and fixtures.
