# ECOS-F:5:5 D-3 — Corpus Certification Report

Work unit ECOS-F:5:5. Deliverable D-3 per the commission: CP-2 C-3
(behaviour corpus certification — fixture completeness, behavioural
declarations, index integrity, orphan absence, traceability
completeness). Status: Submitted for Authority Disposition Review
(no self-acceptance).

## 1. Corpus Gate (fresh execution, VB-5)

```
go run ./cmd/behaviourgen -verify
BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)
```

The gate verifies the corpus against its generation discipline: the
regenerated corpus is byte-identical to the repository corpus (empty
diff) and no fixture is unindexed (0 orphans). This certifies, at
closing, that the corpus prepared and expanded by ECOS-F:5:0 (strategy)
and ECOS-F:5:4 (expansion to certification grade) has not drifted and
remains reproducible.

## 2. Corpus Population (non-sampled census)

- Location: `tests/fixtures/generated/behaviour/`.
- Population: 29 fixtures + 1 index file (30 files total).
- Runtime-declared fixtures: 22 (first-class `runtime_action`,
  `runtime_params`, `runtime_expected` certification artefacts
  established by ECOS-F:5:4).
- Coverage spans every chartered behaviour surface: relationship
  behaviour, collection behaviour, lifecycle behaviour, trust behaviour,
  visibility behaviour, estate (X-12) behaviour, governance boundaries,
  positive/negative/boundary/dark-path classes per the ECOS-F:5:4
  coverage doctrine (CD-1..CD-5), unchanged since its acceptance.

## 3. Index Integrity & Orphan Absence

Certified mechanically by the corpus gate (0 orphans; single index
validated). No fixture exists outside the index; no index entry lacks a
fixture.

## 4. Traceability Completeness

The Rule → Code → Test → Fixture → Expected Outcome matrix produced by
ECOS-F:5:4 remains intact at closing: the empty regeneration diff
certifies the corpus is exactly the certified estate, and the fresh
behaviour battery (VB-4, 116/116 PASS) executed the behavioural
declarations against the current implementation, confirming the fixture
→ outcome chain still holds against repository truth.

## 5. Determinism

Corpus generation is deterministic (empty diff on regeneration); runtime
evidence is deterministic (behaviour battery re-executed with identical
outcomes); no fixture content was modified during ECOS-F:5:5 (no
implementation authority; byte stability preserved).

Determination: CP-2 C-3 — COMPLETE; corpus certified.
