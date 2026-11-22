# ECOS-F:4:5 — D-2 Generated Artefact Inventory

## Status

Submitted for Authority Acceptance Review.

## 1. Generated Types (executable Go surfaces)

`internal/contract/gen/latticecontracts_gen.go` — register revision 11 provenance header.

| Type | Class | Staging ref | Fields | Identity |
|------|-------|-------------|--------|----------|
| `EvolutionState` | FF-EVOLUTION-STATE | CCR-STAGE-33 | 9 | `Id` (registry `IdentityField`) |
| `EvolutionEvidence` | FF-EVOLUTION-EVIDENCE | CCR-STAGE-34 | 7 | `Id` |
| `EvolutionCandidate` | FF-EVOLUTION-CANDIDATE | CCR-STAGE-35 | 7 | `Id` |
| `MaturityEvidence` | FF-MATURITY-EVIDENCE | CCR-STAGE-36 | 11 | `Id` |
| `MaturityCandidate` | FF-MATURITY-CANDIDATE | CCR-STAGE-37 | 8 | `Id` |
| `DissonanceEvidence` | FF-DISSONANCE-EVIDENCE | CCR-STAGE-38 | 11 | `Id` |
| `DissonanceCandidate` | FF-DISSONANCE-CANDIDATE | CCR-STAGE-39 | 8 | `Id` |

- Gen file: 1549 → 1756 lines (+207).
- Diff vs baseline: 3 replaced header lines (revision; derivation summary; `supportedRevisions` [1..11]) + additive-only blocks.
- No plural-widening: no `EvolutionCandidates`/`MaturityCandidates`/`DissonanceCandidates` types exist (AC-13/AC-14; IC2-3).
- Total struct types in gen file after realisation: 46; total registry classes: 43 (42 implemented + 1 determined FABRIC-FF-A).

## 2. Validator Surfaces

Layer-1 validation engine (emitted from the engine template) covering, for each FF class: YAML profile, envelope conformance (unknown keys/revisions rejected), known-field enforcement, required presence, cardinality, reference typing (IR-1..IR-8), closed-set membership (none contracted for FF) and value shape — including the corrected `TemporalInterval` scalar-shape admission (OBS-4:5-A).

## 3. Fixture Surfaces

68 new files under `tests/fixtures/generated/` (7 positive + 61 negative) plus index growth. Full inventory in D-4.

## 4. Documentation Surfaces

7 new class pages under `docs/contracts/generated/`:

`FF-EVOLUTION-STATE.md`, `FF-EVOLUTION-EVIDENCE.md`, `FF-EVOLUTION-CANDIDATE.md`, `FF-MATURITY-EVIDENCE.md`, `FF-MATURITY-CANDIDATE.md`, `FF-DISSONANCE-EVIDENCE.md`, `FF-DISSONANCE-CANDIDATE.md`

Each carries: owning ADR, owning determination, derivation source (verbatim, including the OBS-FF-1 IA-07 ownership disclosure and the OBS-FF-2 singular-grant disclosure), interchange envelope, field contracts with closed-set/typed-target columns and open-value-rule notes, and the invariant list with owning-record citations.

## 5. Crosswalk & Manifest

- `docs/contracts/generated/crosswalk.md` — revision 11; all 7 FF rows advanced `deferred` → `active` with CCR-STAGE-33..39 refs preserved; "Derived classes" section emptied (Total derived classes: 0); FABRIC-FF-A row unchanged (deferred, CCR-STAGE-40).
- `docs/contracts/generated/manifest.md` — revision 11; 7 FF implemented-class entries added with full fixture tables; status line: **42 field-level implemented, 0 field-level derived, 0 class-level staged, 1 determined as owing no field-level derivation**.

## 6. Register Surfaces

- `contracts/register.yaml` — revision 11, `supported_revisions: [1..11]`, Revision 11 provenance comment.
- `contracts/families/ff-evolution-maturity-dissonance.yaml` — 7 status/generation pairs promoted; line-exact diff; derivation content untouched.

## 7. Traceability

Every FF class links: register entry (status/generation) → staging ref (CCR-STAGE-33..39) → owning determination (ACA-09 D-3/D-4/D-5; ADR-0140 D-6) → generated type → validator → fixtures → documentation → crosswalk → manifest. No generated artefact was hand-edited.
