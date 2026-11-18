# ECOS-E:12 — Registry Projection Report

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E12-6 Registry Projection Realisation. Projection surfaces supporting
capability discovery, capability inspection, catalogue views and provider
inspection — without creating a second registry authority (ADR-0093).

## Implementation

Module: `chorais/memory/governance_surface.py`

- `GovernanceCatalogue` — a derivative snapshot catalogue:
  `catalogue()` (deterministic views sorted by provider id),
  `find_by_capability(name)` (discovery over projected declarations),
  `inspect(provider_id)` (provider inspection, loud on absence)
  (E-S `chorais/memory/governance_surface.py:1059`; methods at `:1072`,
  `:1092`, `:1105`).
- `MemoryRegistryProjection` — a **read-only** projection surface over
  `MemoryRegistry` (E-S `:1198`): reads `list_backends()`,
  `get_capabilities()`, `backend_kind()` and `get_entry()`; projects full
  descriptors where the adapter exposes a context-free `capabilities()`;
  builds registry-metadata-only descriptors otherwise
  (`_descriptor_from_registry_metadata`, E-S `:1129`).

## Determinations

1. **Derivative only — no second registry authority.** The catalogue
   stores a snapshot of projected descriptors; it accepts no independent
   declarations and offers no write path. `MemoryRegistryProjection` has no
   `register` / `unregister` / `remove` surface — asserted by test (E-T
   `tests/memory/test_governance_surface.py::
   TestMemoryRegistryProjection::test_projection_over_registry_is_read_only_and_derivative`).

2. **Projection does not mutate the registry.** Registry listing and
   capability state are asserted identical before and after projection
   (same E-T; E-S `:1244-1300` reads only).

3. **capabilities() remains the source of truth.** For adapters exposing
   `capabilities()`, descriptors are projected via
   `project_capabilities()` (ADR-0114 Determination 2). Registry-recorded
   `backend_kind` is appended as a derivative descriptor with source
   `registry metadata projection` when the provider does not declare it
   itself (E-S `:1259-1275`).

4. **Registry-metadata fallback is explicitly derivative.** Adapters
   without `capabilities()` are projected from `MemoryCapabilities` flags
   (`supports_embedding` / `supports_persistence` / `supports_retrieval`,
   `backend_kind`) with every descriptor stamped
   `source="registry metadata projection"` (E-T
   `...::test_registry_metadata_only_projection_for_opaque_adapter`).

5. **Discovery and inspection are deterministic and loud.** Catalogue
   views are stable across calls; discovery returns sorted provider ids;
   inspection of an absent provider raises `GovernanceSurfaceError`
   (E-T `...::TestGovernanceCatalogue::test_catalogue_discovery_and_inspection_are_deterministic`).

6. **Catalogue is serialisable.** `GovernanceCatalogue.to_dict()` /
   `from_dict()` round-trip, stamped `derivative: true` (E-T
   `...::test_registry_projection_is_serialisable`).

## Evidence

- E-S `chorais/memory/governance_surface.py:1059-1300` (catalogue + registry projection).
- E-T `tests/memory/test_governance_surface.py` — 3 registry projection tests + 2 catalogue tests, all passing.
- E-R Projection exercised over a live `MemoryRegistry` with registered
  durable and ephemeral adapters in the test suite.

## Acceptance Mapping

Registry projection is realised through `GovernanceCatalogue` +
`MemoryRegistryProjection` while registry ownership remains unchanged:

- Discovery — `GovernanceCatalogue.find_by_capability()`.
- Inspection — `GovernanceCatalogue.inspect()` / `GovernanceSurface.inspect()`.
- Catalogue views — `GovernanceCatalogue.catalogue()`.
- Provider inspection — `MemoryRegistryProjection.project()` per registered provider.
