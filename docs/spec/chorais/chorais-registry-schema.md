# Chorais Registry Schema

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Architecture](../../design/architecture/README.md)
Version: X.6.1
Status: Final Reference

## Purpose
Define the canonical registry schema for runtime categories, registry entries, and overlay precedence.

## Cross-Links
- Default profile injection: [docs/specs/chord/chord-default-profile-injection.md](../chord/chord-default-profile-injection.md)
- Governance model: [docs/specs/chorais/chorais-governance-model.md](chorais-governance-model.md)
- Execution model: [docs/specs/chorais/chorais-execution-model.md](chorais-execution-model.md)
- Publication bundle: [docs/specs/chord/chord-documentation-publication-bundle-xm6.md](../chord/chord-documentation-publication-bundle-xm6.md)

## Registry Categories
The runtime registry hub exposes canonical category registries for:
- provider
- memory
- safety
- persona
- cluster
- ingress
- governor
- scena

The registry protocol is satisfied by category registries that implement `get()`, `list()`, and `capabilities()`.

## Registry Entry Schema
Canonical registry entries carry:
- `category`
- `key`
- `value`
- `source`
- `boundary`
- provenance metadata
- diagnostic metadata

Registry entries are normalized before they are admitted into the hub so that category lookup, provenance tracking, and replay checks remain deterministic.

## Overlay Precedence
Overlay layers are merged in this order:
1. `standard_library`
2. `plugins`
3. `workspace`
4. `scena`

Later layers override earlier layers for the same key.

Mutation semantics:
- `replace_registry_overlay()` swaps one layer atomically.
- `merge_registry_overlay()` applies deterministic key-wise overlay updates.
- Failed overlay operations roll back to the previous layer snapshot.

## Determinism Contract
- Layer traversal is stable and key-sorted.
- Merged registry views are emitted in canonical key order.
- Registry collisions are resolved by declared layer precedence, not insertion order.
