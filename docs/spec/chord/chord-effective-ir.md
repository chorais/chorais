# Chord Effective IR

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.3
Status: Frozen Contract

## Purpose
Define how validated Chord IR is transformed into Effective IR, including governance envelope resolution, deterministic stage ordering, and runtime-facing shape constraints.

## Mermaid Diagram: EffectiveIR Construction Flow
```mermaid
flowchart TD
    A[Input ChordFileIR] --> B[Resolve Profiles]
    B --> C[Resolve Posture]
    C --> D[Merge Governance Blocks]
    D --> E[Apply Defaults]
    E --> F[Validate Requires and Forbids]
    F --> G[Construct Governance Envelope]
    G --> H[Build Effective Entity]
```

## Mermaid Diagram: Default Profile Injection Flow
```mermaid
flowchart TD
    A[Entity profile_refs empty] --> B{Scena overlay default exists?}
    B -- yes --> C[Use scena default profile]
    B -- no --> D{Workspace overlay default exists?}
    D -- yes --> E[Use workspace default profile]
    D -- no --> F[Use stdlib default chorais@1.0]
    C --> G[Validate profile and posture]
    E --> G
    F --> G
    G --> H[Proceed to governance merge]
```

## Frozen Effective IR Rules
- Effective builders operate on validated file IR inputs.
- `ScenaIR` stages are projected to `StageIR` within `ScenaEffectiveIR` with deterministic ID and order behavior.
- Invocation and transition lists are sorted by source order with stable tie-breakers.
- Governing envelopes are resolved and attached per governed entity.
- Artifact allow/deny patterns are normalized and filtered deterministically.
- Resource categories use canonical fixed ordering with sorted fallback for custom categories.
- Registry overlay merge output is sorted by key.

## Entity Construction Contracts
`build_chorus_effective_ir`:
- resolves profile refs
- resolves governance envelope
- carries deterministic `use_profile`

`build_scena_effective_ir`:
- validates stage graph constraints
- computes deterministic entry stage
- applies governance/profile/posture envelope and diagnostics
- bridges governance metadata for governed entities
- applies deterministic artifact filter and dependency/run-target enforcement

## Diagnostics Contract
Effective IR construction can raise/emit diagnostics for:
- governance envelope errors
- posture validation failures
- stage graph integrity issues
- unresolved profile/posture references

Diagnostics are canonicalized before bridge wrapping.

## Cross-Links
- Profiles and postures: `fugue_docs/specs/chord/chord-profiles-and-postures.md`
- Governance blocks: `fugue_docs/specs/chord/chord-governance-blocks.md`
- IR semantic contract: `fugue_docs/specs/chord/chord-ir-semantic-contract-frozen-xm3.md`
- Scena semantic contract: `fugue_docs/specs/chord/chord-scena-semantic-contract-frozen-xm3.md`
- Lowering contract: `fugue_docs/specs/chord/chord-lowering-contract-frozen-xm3.md`
- Governance and metadata contract: `fugue_docs/specs/chord/chord-governance-metadata-contract-frozen-xm3.md`
- Drift report: `fugue_docs/specs/chord/chord-ir-scena-drift-report-xm3.md`

## Reserved Diagnostic Codes

**`governance.merge.non_deterministic`** (reserved):
- Status: Declared but not implemented
- Purpose: Detect non-deterministic merge conflicts when multiple profiles define overlapping keys with different values
- Target implementation: X.5.8+ (if deterministic merge order cannot be established via overlay or profile application order)
- Note: Current model enforces strict overlay precedence (scena > workspace > stdlib) which guarantees determinism; this code is reserved for future merge policies that may allow more flexible overlaps

## Notes
The reserved code remains documented as reserved and is not activated by X.M.1 freeze work.

## X.M.3 Freeze Decision
- No IR dataclass changes required.
- No effective IR shape changes required.
- No approval gate hold triggered.

## Canonical Lowering Example
```text
Chord IR
    -> resolve profile/posture/governance envelope
    -> copy deterministic resources/providers/memory/safety/registry overlays
    -> build ScenaEffectiveIR
```

Example contract:
- profile refs resolve before inline governance merge
- posture defaults apply before requires/forbids validation
- effective resource and registry maps are copied with deterministic key ordering
