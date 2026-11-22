# ECOS-F:4:0 — D-6 Regeneration Determinism Report

Status: Execution Deliverable (D-6)
Work Unit: ECOS-F:4:0 Pipeline Extension & Regeneration Hardening

---

## 1. Purpose

Evidence for activity A-7: deterministic generation behaviour — repeatability, byte-identical repeat execution, empty-diff regeneration, and zero residual drift.

## 2. Method

Determinism was established against a **pre-extension baseline**: before any
generator change, the complete generated artefact population (16 files:
`latticecontracts_gen.go`, 3 contract documents, 11 fixtures + index) was
snapshotted from the certified WP-04 state. After the extension, artefacts
were regenerated and compared byte-for-byte against that baseline.

## 3. Results

### 3.1 Byte-identity against the WP-04 baseline

All 16 artefacts identical (`cmp`-verified):

`latticecontracts_gen.go`, `FA-ASSERTION.md`, `manifest.md`, `crosswalk.md`,
`assertion-positive-full.yaml`, `negative-unknown-field.yaml`,
`negative-missing-required.yaml`, `negative-cardinality.yaml`,
`negative-ref-untyped.yaml`, `negative-ref-wrong-type.yaml`,
`negative-ref-embedding.yaml`, `negative-enum-violation.yaml`,
`negative-malformed-value.yaml`, `negative-yaml-profile-alias.yaml`,
`negative-version-violation.yaml`, `index_gen.yaml`.

The extension changed generator code and generator tests only; every emitted byte is unchanged.

### 3.2 Repeat-run determinism (in-process)

`TestGenerationDeterministicAcrossRuns` (`internal/registergen/generate_test.go`): two `generateArtefacts()` executions in one process produce identical artefact paths, identical count, and byte-identical contents. PASS.

### 3.3 Repeat-run determinism (process-level)

`go run ./cmd/registergen` executed twice; each run followed by
`go run ./cmd/registergen -verify`:

```
GENERATION: OK
REGENERATION GATE: PASS (empty diff)
GENERATION: OK
REGENERATION GATE: PASS (empty diff)
```

Repeat execution produces byte-identical outputs (AC-23); regeneration against repository state diffs empty (AC-24, AC-25).

### 3.4 Structural determinism

- Artefact list is sorted by path before emission, eliminating map-iteration order dependence.
- No wall-clock timestamp appears in any generated artefact (recorded WP-04 determinism deviation preserved).

### 3.5 Residual drift

None. Certification independently corroborates: `REGENERATION: PASS — regenerated artefacts diff empty against the repository` and `DRIFT: PASS — no information outside the Register`.

## 4. Result

AC-22, AC-23, AC-24, AC-25 satisfied.
