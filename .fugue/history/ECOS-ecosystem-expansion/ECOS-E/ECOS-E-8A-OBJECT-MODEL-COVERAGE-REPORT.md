# ECOS-E:8A — Object Model Coverage Report

Assessment area A-6 of the ECOS-E:8A commission: which Memory Provider
Object Model v1 concepts are demonstrated by each validated reference
provider. Evidence basis: the E:8A validation suite (20/20 PASS) and live
service validation (2026-11-05).

Legend — **Demonstrated**: executed with recorded evidence this session;
**Represented**: carried by declaration/structure but not behaviourally
exercised (successor stage owns the behaviour); **Unexercised**: slot not
touched (successor stage owns it).

## Identity & Origin

| Slot element | SQLite | Redis | Qdrant |
|---|---|---|---|
| Provider = Registry Identity | Demonstrated (registered via memory registry; addressable identity) | Demonstrated | Demonstrated |
| Store = Provider Declaration | Demonstrated (db_path as construction-channel requirement) | Demonstrated (host/port/prefix) | Demonstrated (endpoint/collection) |
| Space = Provider Declaration | Represented (db file as implicit space) | Represented (prefix partitioning) | Represented (collection partitioning) |
| Content = Observation Subject | Demonstrated (entries written/read with preserved ids, sources, timestamps) | Demonstrated | Demonstrated |
| Origin preservation | Demonstrated (source field round-trips and is filterable) | Demonstrated | Demonstrated |

Consistent with AE-6 (RESOLVED WITHIN BASELINE / RETIRED): no new identity
machinery was required anywhere; registry identity + declaration content
consumed all identity needs truthfully.

## Storage Targets

| Provider | Target | Consumption category observed |
|---|---|---|
| SQLite | File-backed database (physical on-disk file) | Provider Declaration content, Deployment-owned value, Admission-validated |
| Redis | Server keyspace via prefix (`{prefix}:entry:{id}` + `{prefix}:index`) | Same — behaves as declaration/configuration, **not** as Identity, Capability, or Trait |
| Qdrant | Collection (`chorais-e8a-validation`) | Same |
| Composite Storage | Not exercised (no provider composed multiple targets) — E:8C composition scope |

Finding (evidence-based): Storage Targets behave as **Provider Declaration
content** consumed through the configuration pathway. No target required
new identity machinery or a new baseline category.

## Spaces

| Provider | Space mechanism demonstrated | Scope/Visibility/Tenancy/Lifecycle |
|---|---|---|
| SQLite | Database file scope | Represented only |
| Redis | Key prefix partitioning (shared-state behaviour documented in blueprint) | Represented only |
| Qdrant | Collection partitioning (dedicated fixture collection) | Represented only |

Namespaces/Collections/Partitions/Buckets/User-Scopes as semantic Spaces
(tenancy, visibility, lifecycle policy) were **not** behaviourally
exercised — explicitly commissioned to ECOS-E:8B (Memory Scope &
Segmentation). No space machinery was invented here.

## Capabilities & Conditions

- Demonstrated for all three: `capabilities()` truthfully reports
  storage/filter/embedding/vector-search posture
  (`supports_vector_search` true only for Qdrant); `MemoryCapabilities`
  contracts recorded on registry entries (`register_vector_backend` for
  Qdrant, durable for the others).

## Traits (Persistence)

| Provider | Persistence trait observed |
|---|---|
| SQLite | Durable (file reopen proven) |
| Redis | Configurable (connection-restart durable; server-restart depends on server config — documented, E:8D) |
| Qdrant | Durable (fresh-client read-back proven) |

Loss bounds / durability / recovery characteristics: not assessed
(E:8D scope, consuming M-D1 / CED-13).

## Embedding Participation

- Demonstrated: all three providers produce deterministic hash embeddings
  (identical algorithm across the family); embeddings round-trip through
  storage; Qdrant **consumes** embeddings as the retrieval substrate
  (Posture A/B/C ownership question untouched — CR-002 remains ROUTED;
  nothing resolved here).

## Composition

- Unexercised: every validated provider is a single storage target with no
  composition of storage/memory/embedding sub-systems. Composition slot
  (mem0-style multiplicity) is commissioned to ECOS-E:8C. The platform
  required no composition machinery to host the three providers
  individually — consistent with ECOS-E:7 MA-M9 (BASELINE SUFFICIENT WITH
  GUIDANCE).

## Mutation & Retrieval (supplementary coverage)

- Mutation: demonstrated for all three (idempotent upsert overwrite).
  TTL/Expiry/Policy expiration/Version-ordered dedup: unexercised (E:8D,
  consuming M-D3 / CED-16).
- Retrieval: demonstrated for all three (recency-ordered for SQLite/Redis;
  similarity-ordered for Qdrant). Fidelity conditions (exact/approximate/
  hybrid) remain representable-not-consumed — AE-7 pressure reproduced as
  an E:8E review input (Remain Open).

## Coverage Summary

| Object Model slot | Coverage posture |
|---|---|
| Identity & Origin | Demonstrated |
| Storage Targets | Demonstrated (as declaration content) |
| Spaces | Represented (behaviour → E:8B) |
| Capabilities & Conditions | Demonstrated |
| Traits — Persistence | Demonstrated at reconnect level (semantics → E:8D) |
| Embedding Participation | Demonstrated (CR-002 untouched) |
| Composition | Unexercised (→ E:8C) |
| Mutation | Demonstrated (lifecycle semantics → E:8D) |
| Retrieval | Demonstrated (fidelity conditions → AE-7/E:8E) |
