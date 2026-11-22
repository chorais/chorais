# ECOS-F:4:6 — D-5 Closing Repository Truth Inspection Report

## Status

Submitted for Authority Acceptance Review.

## 1. Inspection Method

Full non-sampled inspection (AC-27) of every tranche surface, performed programmatically where counts allow and exhaustively otherwise. No sampling was used anywhere. No implementation work was performed during inspection (AC-40); every mutation-capable gate (certification without `-report`, regeneration `-verify`) is non-mutating, and repeat generator runs reproduced byte-identical output (D-3).

## 2. Surface-by-Surface Findings

### 2.1 Register (`contracts/register.yaml` + `contracts/families/*.yaml`)

- Revision 11; `supported_revisions: [1..11]`; revision-11 provenance comment present.
- 43 classes: 42 `field-level-implemented`, 1 `determined-no-derivation` (FABRIC-FF-A), 0 derived, 0 staged.
- Per-class field/invariant census parsed and reconciled against generated artefacts: 426/426 fields, 259/259 invariants, 0 mismatches (D-2 §3).

### 2.2 Generated contracts (`internal/contract/gen/latticecontracts_gen.go`)

- 1756 lines; 46 struct types (42 class + 4 infrastructure); 42 registry entries; registry set == register implemented set (exact).
- `supportedRevisions` envelope data present and enforced.
- FABRIC-FF-A absent.

### 2.3 Fixtures (`tests/fixtures/generated/`)

- Corpus: 401 fixture files + index (`index_gen.yaml`) = 402 files; INDEX gate: 401 entries complete, no orphans (AC-17, AC-18).
- 42 positives (one per implemented class); 359 negatives; per-family reconciliation complete (D-1 §4).
- 42 version-violation negatives (one per class, revision 99) evidence out-of-envelope rejection.
- 0 orphaned fixtures; 0 unindexed files.

### 2.4 Documentation surfaces (`docs/contracts/generated/`)

- 44 generated files: 42 class pages + crosswalk + manifest.
- Crosswalk: 43 class rows; FF-A row `deferred | CCR-STAGE-40`; label-disclosure preamble intact.
- Manifest: 42 implemented class entries; derivation-status line `42/0/0/1`.
- Per-class invariant sections reconcile exactly with register invariants (259/259).
- Documentation nowhere treated as implementation: implementation claims are evidenced by the generated Go surface, registry, fixtures and certification runs (AC-28).

### 2.5 Certification outputs (fresh, this unit)

- Build exit 0; vet exit 0; test exit 0 (all packages).
- `cmd/certify`: REGISTER LINKAGE, INDEX, REGENERATION, ERROR TAXONOMY, PATH, DRIFT all PASS; 401/401 fixtures; CERTIFICATION: PASS.

### 2.6 Restart-validation evidence (fresh, this unit)

- Filesystem: 42/42 + 359/359 + probes 3/3, `RESTART VALIDATION: PASS`, report sha256 `cba02757…e6e6e6`.
- SQLite: 42/42 + 359/359 + probes 3/3, `RESTART VALIDATION: PASS`, report sha256 `e601ec8a…8458f`.
- Compare: `RESTART EQUIVALENCE: PASS`, sha256 `5c3adeb2…c92b` (byte-identical to the 4:5 compare report).

## 3. Architectural Substitution & Shadow Implementations (AC-29, AC-6)

- Shadow-implementation search across all Go sources outside `internal/contract/gen/` and `internal/registergen/`: **0 hits** for realised class type names.
- All implementation claims resolve to the single generated surface; no hand-written parallel model, no architectural substitution, no duplicated store semantics outside the certified providers.

## 4. FABRIC-FF-A Closing Position (AC-7, AC-32)

- Register: `determined-no-derivation`; generation inactive; CCR-STAGE-40.
- Generated surface: absent (registry, structs, docs, fixtures, manifest class list).
- Guard: active and test-evidenced since ECOS-F:4:0 (`generate.go:1221` rejects any determined class marked generation-active; guard tests present).
- Crosswalk: single deferred row, unchanged.

## 5. Non-Sampled Declaration

Every check in this report was executed across the complete population (43 register classes; 42 generated entries; 401 fixtures; 44 generated docs; all certification gates). No class, fixture or surface was sampled, skipped or assumed.

## 6. Disposition

**Closing Truth Inspection — COMPLETE AND PASS.** Repository truth and record truth agree at every reconciled level, with one disclosed rollup transcription finding (OBS-4:6-A, D-6 §3) that does not affect any authoritative total.
