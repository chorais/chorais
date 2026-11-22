# ECOS-F:4:5 — D-1 FF Cohort Realisation Report

## Status

Submitted for Authority Acceptance Review. Not self-accepted.

## 1. Commission

ECOS-F:4:5 FF Cohort Realisation, commissioned by the Authority (commission act recorded at `ECOS-F-4-5-commission-authority-act.md`). Cohort: CCR-STAGE-33..39 (F-F Evolution, Maturity & Dissonance). Commissioned surface: 7 classes / 61 fields / 54 invariants. Acceptance boundary: AC-1..AC-44, E-1..E-22.

## 2. Executive Summary

The complete FF family has been realised as executable, traceable, certified and regenerable software artefacts at Register Revision 11. The realisation population required by M-2 is now complete: **42 field-level implemented · 0 derived · 0 staged · 1 determined (FABRIC-FF-A) = 43/43 dispositioned-or-better**.

Execution required exactly one implementation correction (OBS-4:5-A): the first-ever realised use of the abstract type `TemporalInterval` exposed a three-touch-point engine coverage gap in the generator's scalar-shape validation. The correction was made in generator source (`internal/registergen/generate.go`), regenerated through the pipeline, and is fully disclosed. No other source file in the repository changed.

All gates passed at the expanded population: build, vet, full test suite, regeneration (empty diff), determinism (byte-identical), certification (**401/401** — 42 accepted / 359 rejected), SD-1 restart validation on both certified providers with provider equivalence.

## 3. Independent Surface Verification

Reconciled directly from `contracts/families/ff-evolution-maturity-dissonance.yaml` during execution:

| Class | Staging ref | Owning determination | Fields | Invariants |
|-------|-------------|----------------------|--------|------------|
| FF-EVOLUTION-STATE | CCR-STAGE-33 | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | 9 | 7 |
| FF-EVOLUTION-EVIDENCE | CCR-STAGE-34 | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | 7 | 6 |
| FF-EVOLUTION-CANDIDATE | CCR-STAGE-35 | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-3 grant) | 7 | 8 |
| FF-MATURITY-EVIDENCE | CCR-STAGE-36 | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | 11 | 8 |
| FF-MATURITY-CANDIDATE | CCR-STAGE-37 | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-4 grant) | 8 | 8 |
| FF-DISSONANCE-EVIDENCE | CCR-STAGE-38 | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | 11 | 9 |
| FF-DISSONANCE-CANDIDATE | CCR-STAGE-39 | ADR-0140 D-6 enhancement (ECOS-F ACA-09 D-5 grant) | 8 | 8 |
| **Total** | | | **61** | **54** |

**Exact match to the commissioned surface (7 / 61 / 54).** Owning-ADR attribution is unchanged from the ratified derivation corpus (ACA-09 D-3/D-4/D-5 grants through ADR-0140 D-6 enhancement).

### Cardinality distribution

54 exactly-one + 5 zero-or-more (all set-form references, required) + 2 zero-or-one (FF-MATURITY-EVIDENCE `Supporting Aggregates`; FF-DISSONANCE-CANDIDATE `Generated At` — both required) = 61.

## 4. Register Amendment

- `contracts/register.yaml`: `revision: 10` → `revision: 11`; `supported_revisions` extended to `[1..11]`; Revision 11 provenance comment inserted (status/generation advancement, no derivation content change; FABRIC-FF-A remains determined-no-derivation and generation-prohibited; revisions 1–10 remain supported).
- `contracts/families/ff-evolution-maturity-dissonance.yaml`: 7 class pairs promoted — `status: field-level-derived` → `field-level-implemented`, `generation: deferred` → `active`. Diff is line-exact: 28 diff lines = 7 pairs × 2 lines. **No other line changed.**
- All six other family files: byte-identical to baseline.
- Family-header prose ("Generation: all classes deferred …") was **not mutated** — recorded as stale prose (OBS-4:5-B), consistent with the OBS-4:4-D discipline.

## 5. Cohort Realisation Content

Generated surfaces for the FF cohort:

- 7 executable Go types in `internal/contract/gen/latticecontracts_gen.go`: `EvolutionState`, `EvolutionEvidence`, `EvolutionCandidate`, `MaturityEvidence`, `MaturityCandidate`, `DissonanceEvidence`, `DissonanceCandidate`.
- 7 registry entries with register-driven identity (`IdentityField: "Id"` for all seven; the register-driven identity path accepted at OBS-4:1-A and OBS-4:3-A).
- 7 validator surfaces (per-class field/invariant enforcement through the layer-1 engine).
- 7 class documentation pages under `docs/contracts/generated/`.
- 7 positive fixtures + 61 negative fixtures (D-4).
- Crosswalk and manifest entries (D-3).

Gen-file growth: 1549 → 1756 lines (+207). Diff against baseline: exactly 3 replaced header lines (revision line; derivation-status summary "42 implemented / 1 determined"; `supportedRevisions` slice) plus additive-only type/registry blocks. All pre-existing type blocks byte-identical.

## 6. Typed-Reference Realisation

14 reference-bearing fields, all with declared typed targets — **zero unresolved targets**:

| Field surface | Type | Typed targets |
|---------------|------|---------------|
| `Subject` on all 7 classes | RecordReference (exactly-one) | FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM (Maturity/Dissonance classes: FA-ENGRAM only) |
| FF-EVOLUTION-EVIDENCE `Supporting State` | RecordReference (exactly-one) | FF-EVOLUTION-STATE |
| FF-EVOLUTION-CANDIDATE `Evidence` | RecordReference (exactly-one) | FF-EVOLUTION-EVIDENCE |
| FF-MATURITY-EVIDENCE `Supporting Evolution Evidence` | RecordReferenceSet (zero-or-more) | FF-EVOLUTION-EVIDENCE |
| FF-MATURITY-CANDIDATE `Supporting Evidence` | RecordReferenceSet (zero-or-more) | FF-MATURITY-EVIDENCE |
| FF-DISSONANCE-EVIDENCE `Supporting Evolution Evidence` | RecordReferenceSet (zero-or-more) | FF-EVOLUTION-EVIDENCE |
| FF-DISSONANCE-EVIDENCE `Supporting Engrams` | RecordReferenceSet (zero-or-more) | FA-ENGRAM |
| FF-DISSONANCE-CANDIDATE `Supporting Evidence` | RecordReferenceSet (zero-or-more) | FF-DISSONANCE-EVIDENCE |

Notable first-use surfaces:

- **First FF-family realisation** — the final unrealised derivable family.
- **First intra-family evidence chains across three classes**: MATURITY-EVIDENCE → EVOLUTION-EVIDENCE → (its own `Supporting State` →) EVOLUTION-STATE; DISSONANCE-EVIDENCE likewise binds to Evolution Evidence and Engrams.
- **Return of `ref-null` negatives**: FF singular references are exactly-one by register authority (unlike the FD/FE cohort, where every cohort singular reference was zero-or-more — OBS-4:4-B), so all seven classes emit exactly-one reference-null negatives (OBS-4:5-C).
- Set-form reference triples (untyped / wrong-type / embedding) on all four set-form classes.
- First realisation of `TemporalInterval` fields (Evaluation Window, both Evidence classes) — the engine correction of OBS-4:5-A.

## 7. Recorded-Not-Enumerated Posture (FF-G-3)

The FF cohort contains **zero enum-typed fields**. Eight fields carry explicitly open value rules recorded in the register (`Change Type`; `Evidence Type` on both Evidence classes; `Current Assessment` and `Proposed Assessment` on both Candidate classes; `Reason` on FF-EVOLUTION-EVIDENCE), each stating that no closed enumeration is ratified and that minting one would exceed enumeration authority (ACA-10 discipline; ADR-0140 D-6).

Consequently: no closed enumeration was fabricated; no enum-violation negative fixtures exist for FF (none are contracted); the generator emitted no closed-set surfaces for any FF field. Recorded-not-enumerated posture preserved and evidenced.

## 8. Scope-Relevant Corrections

Exactly one (OBS-4:5-A, disclosed in §2 above and in D-8 §8):

- `internal/registergen/generate.go` — three additive touch-points admitting `TemporalInterval` to the scalar-shape validation case list, the scalar mutation-type table, and the positive-fixture scalar value derivation. Diff against baseline is exactly 3 added lines. This is a generator-engine correction, regenerated through the pipeline (the emitted validator changed accordingly); no generated artefact was hand-edited.

No other source change anywhere in the repository: `cmd/`, `tests/`, all other `internal/` packages byte-identical to baseline.

## 9. Acceptance Boundary Status

All AC-1..AC-44 satisfied on the evidence of this package and D-2..D-8; full disposition in D-8. Evidence matrix E-1..E-22 satisfied; full mapping in D-8 §7.

## 10. Posture

Submitted, not self-accepted. ECOS-F:4:6 remains uncommissioned. CP-1 and M-2 remain the binding tranche targets. FABRIC-FF-A remains determined-no-derivation and generation-prohibited. All thirteen standing pauses remain unlifted. Serial commissioning remains intact.
