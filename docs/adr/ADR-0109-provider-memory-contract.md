ADR-0109
Provider Memory Contract (ProviderMemoryAdapter)

Status: Ratified
 Date: 2026-11-06
 Category: Memory Architecture
 Depends On: ADR-0107
 Blocks: None
 Source Candidate: .fugue/work/adr-candidates/CAND-0109-provider-memory-contract.md
 Ratification: FC-006 Authority Disposition (figurativelycthulhu, 2026-11-06)

Evidence basis (by reference):
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-APS-MEM-001-MEMORY-AUTHORITY-POSITION-STATEMENT.md` (AP-3, AP-6, AP-9)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-PROVIDER-MEMORY-ARCHITECTURE-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-005-PROVIDER-MEMORY-REPORT.md`
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-8A-REFERENCE-MEMORY-PROVIDER-VALIDATION-REPORT.md`
    - Code evidence: `chorais/memory/backend.py`, `chorais/memory/models.py`, `chorais/memory/registry.py` (L103/L124/L179/L316–361), `chorais/memory/adapter.py` (legacy ABC)
The listed references constitute the evidence basis.

## Status

Ratified (Active).

Ratified by authority disposition recorded in
`.fugue/history/ECOS-ecosystem-expansion/ECOS-E/ECOS-E-FC-006-AUTHORITY-DISPOSITION.md`
(Authority: figurativelycthulhu, 2026-11-06); promoted from candidate
CAND-0109.

Authority adoption (disposition, verbatim intent): ProviderMemoryAdapter
adopted as the canonical provider-memory contract. Provider Memory
remains: Context-Free, Registry-Managed, Persistence-Oriented, Shareable.
Provider protocols shall not become execution-aware.

## Context

The provider memory family is the registry-visible, declaration-configured
persistence layer: a uniform, context-free backend protocol
(`write(entry)` / `retrieve(query, *, top_k, filters)`) over a typed
storage record (`MemoryEntry`: id, text, source, timestamp, embedding,
metadata), implemented by three validated reference providers
(SQLite — local/durable; Redis — remote/hot/shared; Qdrant —
vector/similarity), resolved through registry registration that validates
declared configuration requirements and records admission outcomes in
machine-readable metadata, and configured at runtime through provider
declarations (declaration → admission → hydration → runtime consumption,
with provenance logging).

Two elements inside the provider package do not belong to this contract:
a legacy context-carrying adapter ABC (whose context parameter has never
had a consumer — verified by investigation) and a pair of
execution-context-receiving bridge functions. No architectural record
defines the provider contract, its valid and invalid concerns, or the
status of those legacy elements.

## Problem Statement

The provider family lacks a canonical contract record. Without one, the
context-free principle — the property that makes providers uniform,
testable, and safe to share across executions — rests on convention;
the legacy context-carrying ABC remains an apparent alternative contract;
and downstream work cannot distinguish valid provider concerns (storage,
retrieval, namespace partitioning) from invalid ones (execution-awareness,
lifecycle policy).

## Decision Drivers

1. Provider memory is a persistence concern; its concerns are persistence,
   retrieval, namespaces, sharing surface, durability, storage.
2. Provider protocols must remain context-free — execution contexts are
   not provider concerns, and no evidence supports execution-aware
   providers.
3. All three reference providers were validated through the context-free
   protocol, including configuration consumption and observation surfaces.
4. Namespace is declaration configuration (Redis prefix / Qdrant
   collection / SQLite db file) — the de-facto partition boundary.
5. Registry participation (requirements, admission metadata, capabilities)
   is established and machine-readable; documentation already aligns with
   it.

## Options Considered

1. **Formalise the existing context-free protocol as the canonical
   ProviderMemoryAdapter contract**, recording valid/invalid concerns and
   the legacy elements' status.
2. **Extend the provider contract with execution context** — context-aware
   providers.
3. **Introduce a second, richer provider contract** alongside the existing
   one.

## Decision

**Adopt Option 1.** The canonical Provider Memory contract is:

- **Surface:** context-free `write(MemoryEntry)` and
  `retrieve(query, *, top_k, filters)`.
- **Record:** `MemoryEntry` (id, text, source, timestamp, embedding,
  metadata); `metadata` is the sanctioned open carrier for attribution
  data supplied by callers.
- **Namespace:** partitioning via declaration configuration; the namespace
  identifies the space, not the writer.
- **Registry participation:** providers register with capabilities,
  `configuration_requirements`, and `configuration_admission` metadata;
  admission outcomes are observable.
- **Valid concerns:** storage semantics, retrieval, namespace
  partitioning, provenance labelling, substrate-owned durability.
- **Invalid concerns (prohibited):** consuming execution contexts in any
  signature or behaviour; execution lifecycle awareness; governance
  enforcement beyond admission; sharing/namespace policy definition;
  retention/eviction/TTL policy definition.
- **Legacy status:** the context-carrying adapter ABC in the provider
  package is outside the canonical contract (its context parameter has no
  consumer — investigated and recorded); the embedded bridge functions are
  boundary concerns misplaced in the provider package and belong to the
  boundary layer. Retirement/repair of both is implementation scope
  elsewhere; this ADR defines the target state, not the migration.

No code movement is required to adopt this contract; the protocol,
models, and registry surfaces already match.

## Consequences

- **Benefits:** context-freedom becomes an enforceable architectural rule;
  the provider surface stays uniform and independently testable; future
  provider families inherit a written contract (the family onboarding
  template already reflects it); machine-readable registry metadata and
  documentation remain the source of truth.
- **Costs / trade-offs:** the legacy ABC and misplaced bridge functions
  are now formally invalid, creating documented retirement obligations;
  callers must supply any attribution data themselves (providers will not
  infer it).
- **Risks:** pressure to add "convenient" context parameters to providers;
  mitigated by recording context-free as a decision, not a preference.

## Risks

- `metadata` as an open dict is flexible but unvalidated; abusive or
  oversized metadata is a substrate concern to be handled per provider.
- Until the legacy ABC is retired, two contract shapes coexist in the
  package; review must treat the canonical contract as authoritative.

## Alternatives Rejected

- **Context-aware providers (Option 2):** rejected — contradicts the
  adopted context-free principle; no consumer ever used the legacy
  context parameter; execution-awareness would couple substrate code to
  runtime lifetimes and break provider uniformity.
- **Second richer contract (Option 3):** rejected — two parallel provider
  contracts recreate the two-shapes-for-one-concept drift already recorded
  in the writeback path; a single contract with a sanctioned metadata
  carrier achieves the same flexibility without divergence.

## Follow-On Considerations

- Retirement of the legacy ABC and relocation of the bridge functions are
  implementation scope for the operational memory work unit, constrained
  by this contract and the boundary ADR (CAND-0110).
- Identity carriage into `metadata` is specified by CAND-0111.
- Future provider families onboard through the family onboarding template,
  which inherits this contract.
