# ECOS-E:12 — Future GOV Integration Report (E12-7 Handoff Package)

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Purpose

The first formal governance integration package (E12-7). It identifies the
metadata, schemas, evidence, audit, trust and admissibility inputs that a
future Host-owned GOV programme requires from the Memory subsystem — and
records recommendations for future governance concerns.

**This package implements no governance.** It is the governance-facing
surface upon which future governance programmes may operate (commission,
Executive Intent; ECOS-E:10 Governance Integration Determination; ADR-0093).

## 1. Required Metadata (as implemented)

| Metadata | Realised by | Note |
|---|---|---|
| Capability declarations (classified A/B/C/D) | `CapabilityProjection`, `CapabilityDescriptor` | Projected from `capabilities()` — single source of truth |
| Capability conditions (expression-only) | `CapabilityCondition` / `CapabilityConditionKind` | No adjudication implemented |
| Continuity facts | `ContinuityDescriptor` | `continuity_class` parsed against ADR-0113 vocabulary |
| Durability facts | `DurabilityDescriptor` | Condition expressions verbatim |
| Provider identity / kind / version / provenance | `ProviderDescriptor`, `ProviderProvenance` | Configuration requirements keys-only |
| Boundary record facts | `MemoryBoundary.governance_facts()` via `GovernanceMetadata.record_facts` | Identity, lifecycle, replay, persistence observations |
| Misadvertisement diagnostics | `E12-CP-001`, `E12-CT-002` | Derived-property declarations surfaced as violations |
| Vocabulary diagnostics | `E12-CP-002`, `E12-CT-001` | Unclassified keys surfaced, never dropped |

## 2. Required Schemas

Machine-readable, JSON-serialisable, recoverable (all with `to_dict()` /
`from_dict()` round-trips demonstrated by test):

- `CapabilityDescriptor`, `CapabilityProjection`
- `CapabilityCondition`, `CapabilityConditionKind`
- `ContinuityDescriptor`, `DurabilityDescriptor`
- `ProviderDescriptor`, `ProviderProvenance`
- `GovernanceMetadata`, `GovernanceSurface`, `GovernanceCatalogue`

Commission aliases: `ProviderCapabilities` ≙ `CapabilityProjection`;
`ProviderConditions` ≙ `tuple[CapabilityCondition, ...]`.

## 3. Required Evidence Inputs (for future GOV)

Aligned with the ECOS-E:10 evidence classes:

- **E-S Source** — descriptor/projection source (`chorais/memory/governance_surface.py`).
- **E-T Test** — `tests/memory/test_governance_surface.py` (24 tests).
- **E-R Runtime** — projections over `FilePersistentMemoryProvider` and a
  live `MemoryRegistry`.
- **E-C Configuration** — `configuration_requirements` keys on descriptors.
- **E-D / E-O Deployment / Operational** — *not yet producible by Memory*;
  these must be supplied by future deployment/operations ownership before
  any capability can be elevated toward L4 (Verified) / L5 (Operational).

## 4. Required Audit Inputs

- Capability declarations vs controlled vocabulary (unclassified-key diagnostics).
- Derived-property declaration diagnostics (`E12-CP-001`, `E12-CT-002`).
- `protocol_floor` structural facts per provider.
- Registry-vs-declaration divergence (registry projection stamps its source).
- E:9 findings of record still outstanding: INV-9-5..INV-9-12 (Faiss
  misadvertisement, Qdrant durability unverified, namespace asymmetry,
  delete absent from protocol, etc.) — these remain the audit backlog.

## 5. Required Trust Inputs

- The E:10 verification vocabulary (V-D, V-B, V-Du, V-C; states
  Unverified → Verified / Misadvertised / Unsupported / Unverifiable).
- The E:10 maturity ladder (L1 Declared → L5 Operational) with
  Misadvertised / Unsupported / Unverifiable as valid non-promotional states.
- The E:10 evidence classes (E-S/E-T/E-R/E-C/E-D/E-O) and sufficiency rules.
- Capability trust audit baseline: `supports_write` trusted across
  recognised providers; **no provider currently holds L4/L5**.

## 6. Required Admissibility Inputs

- Provider admission remains registry-owned (`MemoryRegistry` admission
  validation, FC-003B G-1). Governance admissibility evaluation is a future
  Host-owned concern; the surface supplies structured facts it may evaluate.
- Security contract (`trust_level`) and provenance contract metadata domains
  already required at registry admission.
- Capability-mismatch behaviour: capability absence must remain explicit
  and fail loudly (ADR-0114 Determination 3) — admissibility rules should
  preserve this.

## 7. Recommendations (future concerns only — not implemented here)

1. **Capability Trust** — future GOV programme; consume `GovernanceMetadata`
   + trust inputs (§5); assign no trust within ECOS-E.
2. **Capability Verification** — define verification workflows that map
   E:10 verification classes to evidence packages; the projection supplies
   declaration-consistency (V-D) inputs today.
3. **Capability Maturity** — promotion/regression rules per E:10; no
   provider currently qualifies above L3 Demonstrated.
4. **Capability Compliance** — evaluate controlled-vocabulary conformance
   using the projection diagnostics; adjudication stays Host-owned.
5. **Capability Admissibility** — define admissibility predicates over
   descriptor facts; keep registry admission and governance admissibility
   distinct.
6. **Provider Certification** — certification requires E-D/E-O evidence
   classes that no current provider can produce; sequence after deployment
   ownership exists.
7. **Provider Governance** — provider evolution remains governed by
   ADR-0114 Determination 7 and the E:10 evolution model; certification and
   admission decisions must not be embedded in provider implementations.

## Exit Alignment

A future GOV programme can identify the required governance inputs from
this package without further Memory-architecture discovery: the metadata
(§1), schemas (§2) and inspection APIs
(`GovernanceSurface.inspect()`, `GovernanceCatalogue.catalogue()` /
`find_by_capability()` / `inspect()`) fully expose the provider facts.
