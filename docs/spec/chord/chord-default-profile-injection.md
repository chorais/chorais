# Chord Default Profile Injection

Category: [Specifications](../README.md)
Related: [Scena Overview](../../scena/overview.md) | [Scena IR](../../scena/ir.md) | [Effective IR](../../scena/effective_ir.md)
Version: X.M.1
Status: Frozen Contract

## Purpose
Define effective-builder default profile injection semantics.

## Frozen Contract
Default profile reference:
- `chorais@1.0`

Injection rule:
- If a governed entity has no explicit profile refs, effective governance resolution injects `chorais@1.0` before merge.

Failure rule:
- If injected default profile is unresolved or invalid, effective IR build fails with governance diagnostics.

Non-goals:
- X.M.1 does not add multi-default fallback chains.
- X.M.1 does not change parser-level syntax for profile refs.

## Precedence Clarification
Profile injection is a pre-merge step and does not override explicit profile refs.

When explicit refs are present:
- no default is injected
- explicit refs are resolved in declared order

## Cross-Links
- Effective IR: `fugue_docs/specs/chord/chord-effective-ir.md`
- Profiles and postures: `fugue_docs/specs/chord/chord-profiles-and-postures.md`
- Governance blocks: `fugue_docs/specs/chord/chord-governance-blocks.md`
