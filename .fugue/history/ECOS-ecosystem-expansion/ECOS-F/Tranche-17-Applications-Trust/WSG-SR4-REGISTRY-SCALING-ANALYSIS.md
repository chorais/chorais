# WSG-SR4 — Registry Scaling Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§9 scaling assessment SR-1..SR-4; §13 WSG-SR4)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Accepted-baseline rule: findings of WSG-D1 (service independence matrix) and WSG-D2 (storage & dissemination analysis) are authoritative and are not reopened; this document applies them to the RegistryHub service shape.
> Evidence discipline: Fact = verified; Inference = derived from accepted doctrine + realised posture; confidence HIGH (~86%).

## 1. Posture analysis (commission §9)

| Posture | Analysis of record |
|---|---|
| **Single Reader** | Trivially supported on every provider (Fact: filesystem is the CLI default; sqlite and postgres realised providers). A single reader needs no coordination, no cache, no dissemination. |
| **Many Readers** | The natural RegistryHub posture. The registry holds no mutable state and resolves against primary truth at read time (SI-1 single-node posture — `internal/registry/registry.go:60–63`); readers are stateless per operation and coordinate on nothing except the register revision they were built against (RM-1: RegisterRevision = 18, sourced never invented). Read scaling is therefore bounded only by store read concurrency (provider-dependent — WSG-SR5). |
| **Single Writer** | The accepted operational posture. All writes cross Registry Mode admission (RM-1 register-revision conformance, RM-2 declared class membership) at one authoritative boundary (F:10.3 mesh authority principle). Single-writer storage (sqlite) is adequate exactly here (WSG-D2 §1). |
| **Many Writers** | Requires multi-connection storage behind the single authoritative boundary (postgres — WSG-D2 §1 "RegistryHub canonical-definition store") **and** remains governance-gated: concurrency changes the storage shape, never the governance shape (WSG-D2 §2 particular-focus answer). Many-writers is a *storage* evolution, not a *governance* relaxation. |

## 2. SR-1 — Can RegistryHub scale to 10, 20, 50 readers without coordination?

**Yes — by construction, subject only to store read capacity.**

- **Fact:** every read operation resolves against primary repository truth at
  read time; the registry surface holds no mutable state (SI-1). Readers share
  nothing mutable, so no reader coordination exists to perform.
- **Fact:** all readers conform to the same register revision (RM-1), so
  reader-visible meaning is consistent without reader-to-reader communication.
- **Inference:** 10/20/50 readers on postgres are a connection-pool question,
  not a service question; on filesystem the same count is a file-descriptor/
  concurrency question. The service layer itself adds no serialisation point.
- **Caveat (Fact):** sqlite permits concurrent readers but a single writer;
  read fan-in is fine, and Phase 1 is read-plane, so sqlite serves reader scale
  until write concurrency appears (WSG-SR5 AR-2).

## 3. SR-2 — Do write operations require strong governance coupling?

**Yes — and this is accepted architecture, not overhead.**

- **Fact:** every admission crosses RM-1 (register-revision conformance) and
  RM-2 (declared class membership) gates before any admission effect (INV-11-5);
  a refused operation leaves the estate byte-identical.
- **Accepted doctrine (WSG-D2 WSG-Q3):** Tier-1 write planes require strong
  governance coupling; RegistryHub definition fan-in is named among the
  shared-persistence responsibilities (WSG-Q1: canonical definitions consumed
  fabric-wide).
- **Inference:** SR-2 is answered *by the doctrine of record*; the service
  pattern must preserve it — which is exactly why writes stay at the CLI steward
  surface in Phase 1 (WSG-SR3 §2 verdict 2).

## 4. SR-3 — Can registry reads be served from disseminated copies?

**Yes for the read plane — with two binding conditions.**

- **Accepted doctrine (WSG-D1 #6, WSG-D2 WSG-Q4):** canonical definitions are
  stable, cacheable, disseminable; the RegistryHub read plane scales
  horizontally via replication + caches + subscription delivery.
- **Fact:** `registry export` already produces a dissemination payload
  (tombstones included, register-revision-stamped — `RegistryExport` carries
  `RegisterRevision`).
- **Condition 1 — revision disclosure:** every disseminated copy discloses the
  register revision it was taken at; a copy whose revision trails the reader's
  RM-1 requirement is stale by definition and must not silently serve (RC-05
  silent-fallback-eliminated posture, applied to dissemination).
- **Condition 2 — copies never become authority:** WSG-SR6 §3.

## 5. SR-4 — Can caches participate without becoming authority?

**Yes — participation is governed promotion, never silent authority.**

- **Accepted doctrine (WSG-D2 §2, caching row):** caching is local operational
  storage for speed and "does not participate in authoritative knowledge
  governance"; promotion moves a cache into governed participation via placement
  policy — never silently.
- **Inference applied to RegistryHub:** a definition cache participating in a
  service response must (a) disclose its register revision, (b) remain
  subordinate to primary truth on any divergence (fail toward the authoritative
  answer or refuse — never prefer the cache), and (c) never accept a write.
  A cache that satisfied none of these would be a second registry — the
  commission §15 prohibited outcome.

## 6. Scaling verdict of record

| Question | Verdict |
|---|---|
| SR-1 readers without coordination | **Yes** — stateless read plane, register-revision-consistent by construction; bounded by store read capacity |
| SR-2 write governance coupling | **Yes — mandatory** (RM-1/RM-2 admission; accepted doctrine) |
| SR-3 reads from disseminated copies | **Yes, conditionally** — revision-disclosed copies; staleness refuses, never silently serves |
| SR-4 caches without authority | **Yes, conditionally** — governed promotion only; subordinate to primary truth; never a write path |

**Pattern of record for successor services (commission §16):** read plane scales
by stateless resolution + revision-disclosed dissemination; write plane stays
governance-gated at a single authoritative boundary; caches participate only
through disclosed, subordinate, read-only participation.
