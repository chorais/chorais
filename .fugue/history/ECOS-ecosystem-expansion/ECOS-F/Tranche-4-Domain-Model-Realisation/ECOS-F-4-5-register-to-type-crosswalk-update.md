# ECOS-F:4:5 — D-3 Register-to-Type Crosswalk Update

## Status

Submitted for Authority Acceptance Review.

## 1. Register-to-Type Mapping (complete, non-sampled)

| Register class | Staging ref | Owning ADR | Generated type | Registry IdentityField | Validator | Doc page | Crosswalk row |
|----------------|-------------|------------|----------------|------------------------|-----------|----------|---------------|
| FF-EVOLUTION-STATE | CCR-STAGE-33 | ADR-0140 D-6 enhancement (ACA-09 D-3) | `EvolutionState` | `Id` | layer-1 engine | `FF-EVOLUTION-STATE.md` | active |
| FF-EVOLUTION-EVIDENCE | CCR-STAGE-34 | ADR-0140 D-6 enhancement (ACA-09 D-3) | `EvolutionEvidence` | `Id` | layer-1 engine | `FF-EVOLUTION-EVIDENCE.md` | active |
| FF-EVOLUTION-CANDIDATE | CCR-STAGE-35 | ADR-0140 D-6 enhancement (ACA-09 D-3) | `EvolutionCandidate` | `Id` | layer-1 engine | `FF-EVOLUTION-CANDIDATE.md` | active |
| FF-MATURITY-EVIDENCE | CCR-STAGE-36 | ADR-0140 D-6 enhancement (ACA-09 D-4) | `MaturityEvidence` | `Id` | layer-1 engine | `FF-MATURITY-EVIDENCE.md` | active |
| FF-MATURITY-CANDIDATE | CCR-STAGE-37 | ADR-0140 D-6 enhancement (ACA-09 D-4) | `MaturityCandidate` | `Id` | layer-1 engine | `FF-MATURITY-CANDIDATE.md` | active |
| FF-DISSONANCE-EVIDENCE | CCR-STAGE-38 | ADR-0140 D-6 enhancement (ACA-09 D-5) | `DissonanceEvidence` | `Id` | layer-1 engine | `FF-DISSONANCE-EVIDENCE.md` | active |
| FF-DISSONANCE-CANDIDATE | CCR-STAGE-39 | ADR-0140 D-6 enhancement (ACA-09 D-5) | `DissonanceCandidate` | `Id` | layer-1 engine | `FF-DISSONANCE-CANDIDATE.md` | active |

## 2. Crosswalk Diff Character

`docs/contracts/generated/crosswalk.md` diff vs baseline:

- Header revision line 10 → 11.
- 7 FF table rows: `deferred` → `active` (all other columns byte-identical — owning ADR, owning determination, staging refs preserved verbatim).
- "Derived classes" section removed (its 7 entries are now implemented); "Total derived classes: 7" → section gone; staged remains 0.
- FABRIC-FF-A row and determined-class section unchanged (deferred, CCR-STAGE-40).
- Label-disclosure preamble unchanged (F-F vs FABRIC FF-A/B/C collision note).

## 3. Manifest Diff Character

`docs/contracts/generated/manifest.md` diff vs baseline:

- Header revision line 10 → 11.
- 7 implemented-class entries added with per-class fixture tables (positive + every negative rule file).
- Derivation status line: "35 field-level implemented, 7 field-level derived, 0 class-level staged, 1 determined" → "**42 field-level implemented, 0 field-level derived, 0 class-level staged, 1 determined**".

## 4. Governance-Fidelity Columns

The crosswalk's owning-record columns remain the ratified derivation content, untouched by execution:

- **IA-07 ownership (FF-G-1, IC2-2)**: Evolution-class derivation sources continue to name IA-07 as owning record with IA-09 §2.4/§13 mesh-participation surfaces and the OBS-FF-1 disclosure — verbatim.
- **Singular grant (FF-G-2, IC2-3)**: FF-EVOLUTION-CANDIDATE carries the singular form with the OBS-FF-2 plural-divergence disclosure — verbatim.

## 5. Coverage Statement

Every realised FF class appears in: register (implemented status), crosswalk (active row + staging ref), manifest (implemented entry + fixture table), gen-file registry (class ID + identity field), documentation (class page), fixture index (positive + negatives). Coverage complete at 42/42 implemented classes tranche-wide.
