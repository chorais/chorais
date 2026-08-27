# Sutarti Registry Projection

## Purpose

The registry projection subsystem provides a single deterministic distributed view of registry entries delegated from Chorais authoritative registries.

Design goals:

- Read-only delegation to Chorais local authority.
- No local recomputation of identity, governance, sealing, compatibility, or provenance contracts.
- Public/export-only projection for cross-instance visibility.
- Strict fail-closed behavior when delegation is required and unavailable.
- Deterministic canonical projection output for sync and replay workflows.

## Families

Supported families and Chorais category mapping:

- personas -> personas
- scenas -> scenas
- pipes -> pipes
- pipe_chains -> pipe_chains
- workspace -> workspace
- providers -> providers
- memory_providers -> memory
- ingress_providers -> ingress
- governor_providers -> governors
- clusters -> clusters
- safety -> safety

## Public/Export Gate

Projection only publishes claims where visibility metadata resolves to:

- mode == public
- exported == true

Visibility is resolved in this order:

1. metadata_extensions.visibility
2. metadata_extensions.governance_contract.visibility
3. metadata_extensions.payload.visibility

Entries outside this gate remain local and are excluded from distributed projection payloads.

## Metadata Elevation

Projected claims include distributed metadata with deterministic shape:

- visibility: projection mode and export status
- projection: rules and determinism markers
- routing: cluster/node/routing strategy
- failover_retry: failover/retry strategy and attempts
- envelope: projection schema marker
- lineage: source and instance markers

Remote distributed claims are accepted only when:

- claim_hash is present
- signature is present
- signer_id is present
- claim_hash matches canonical claim projection
- signature is a keyed detached signature verified against claim_hash + signer_id
- metadata includes distributed domains only (`distributed`, `integrity`)

Canonical Chorais contracts are copied (not recomputed):

- only integrity presence markers and identity hash are exposed
- raw local governance/security/identity/provenance payloads are not projected

## Strict Delegation

Delegation behavior is controlled by delegation mode:

- strict: delegation failures raise fail envelopes and stop resolution.
- permissive: delegation failures emit diagnostics and warn; remote projection candidates may still resolve.

## Runtime Integration

Runtime integration points:

- RegistryHubRuntime delegates lookup/sync/load to UnifiedRegistryProjection.
- RegistryProjectionLoader can materialize a merged view of local delegated projection + remote projection claims.
- ExecutionEnvelopeBuilder accepts distributed_metadata for projection-aware execution envelopes.

## Determinism

Determinism controls:

- Sorted family traversal and canonicalized mappings.
- No wall-clock values injected by projection.
- Stable conflict winner selection using authoritative rank, version, instance id, and entry id.
