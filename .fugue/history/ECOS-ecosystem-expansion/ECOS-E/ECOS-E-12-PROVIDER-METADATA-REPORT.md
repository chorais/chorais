# ECOS-E:12 — Provider Metadata Report

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E12-4 Provider Metadata Model. Machine-readable metadata describing
provider identity, kind, version, capabilities, conditions, configuration
requirements and provenance.

## Implementation

Module: `chorais/memory/governance_surface.py`

- `ProviderProvenance` — provenance facts: `origin` (default
  `runtime projection`), optional `declared_at`, `projection_version`
  (E-S `chorais/memory/governance_surface.py:673`).
- `ProviderDescriptor` — the full provider metadata model: `provider_id`,
  `provider_kind`, `provider_version`, `capabilities`
  (`CapabilityProjection`), `continuity`, `durability`,
  `configuration_requirements` (keys only), `conditions`, `provenance`
  (E-S `:715`).
- `describe_provider()` — the builder (E-S `:799`).

## Determinations

1. **Identity, kind and version are first-class.** The descriptor stamps
   provider identity, kind (e.g. `durable` / `ephemeral` / `vector`) and
   version. Registry-projected descriptors record the registry's kind via
   `backend_kind` and the registry entry version (E-T
   `tests/memory/test_governance_surface.py::
   TestMemoryRegistryProjection::test_projection_over_registry_is_read_only_and_derivative`
   asserts `provider_kind == "durable"` and `provider_version == "1.0.0"`).

2. **Configuration requirements are keys only.** Requirement names are
   surfaced; values are never carried — consistent with the redaction
   discipline already applied at registry admission (FC-003B G-1,
   `MemoryRegistry._validate_configuration_requirements`). Demonstrated by
   `configuration_requirements=("root_dir",)` (E-T
   `...::TestCapabilityConditions::test_durability_conditions_surfaced_from_provider_declarations`).

3. **Provenance is supported and extensible.** `ProviderProvenance` records
   where a descriptor was produced and when the underlying declaration was
   made; the default stamps the runtime projection origin and schema
   version. Round-trip preserved (E-T
   `...::TestProviderMetadataPersistence::test_provider_descriptor_persists_and_recovers_from_json_file`).

4. **Metadata is surfaced for governance consumption.**
   `GovernanceMetadata.capability_facts` / `condition_facts` /
   `continuity_facts` expose the descriptor content as flat fact mappings
   (E-T `...::TestGovernanceMetadata::test_governance_metadata_is_facts_not_verdicts`).

5. **Persistence + recovery demonstrated.** A full provider descriptor
   serialises to a JSON file and recovers with equality across the
   serialisation boundary (E-T
   `...::test_provider_descriptor_persists_and_recovers_from_json_file`).

## Evidence

- E-S `chorais/memory/governance_surface.py:673-877` (provenance + provider descriptor).
- E-T `tests/memory/test_governance_surface.py` — 6 provider metadata tests, all passing.

## Acceptance Mapping

- PM-1 Provider descriptors implemented — `ProviderDescriptor`.
- PM-2 Provider metadata surfaced — `describe_provider()` + governance metadata facts.
- PM-3 Provider provenance supported — `ProviderProvenance`.
- PM-4 Metadata tests pass — 6/6.
- PM-5 Provider report produced — this report.
