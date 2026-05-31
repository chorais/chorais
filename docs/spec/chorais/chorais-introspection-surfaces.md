# Chorais Introspection Surfaces

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Architecture](../../design/architecture/README.md)
Version: X.6.1
Status: Final Reference

## Purpose
Document the canonical governance introspection report and related presentation surfaces.

## Cross-Links
- Chord Effective IR: [docs/specs/chord/chord-effective-ir.md](../chord/chord-effective-ir.md)
- Governance model: [docs/specs/chorais/chorais-governance-model.md](chorais-governance-model.md)
- Runtime admissibility: [docs/specs/runtime/runtime-admissibility.md](../runtime/runtime-admissibility.md)
- Publication bundle: [docs/specs/chord/chord-documentation-publication-bundle-xm6.md](../chord/chord-documentation-publication-bundle-xm6.md)

## Canonical Introspection Contracts
The runtime introspection surface centers on:
- `GovernanceIntrospectionReport`
- `PolicySourceInfo`
- `PolicyOverrideInfo`
- `PolicyConflictInfo`

These structures provide:
- the governing profile identifier
- effective policy material after resolution
- precedence chains for each effective key
- recorded overrides with source-chain provenance
- deterministic conflict summaries
- diagnostics describing the merge state

## Presentation Contract
- Introspection payloads are deterministic and key-sorted.
- Precedence chains preserve the order in which layers were applied.
- Conflict resolution is reported as highest-precedence-wins.
- Trace renderers should preserve the canonical report structure instead of inventing alternate shapes.
