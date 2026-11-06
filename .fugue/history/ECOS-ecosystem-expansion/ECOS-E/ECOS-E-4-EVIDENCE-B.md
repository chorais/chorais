# ECOS-E:4 Evidence — Memory Provider Landscape (Part B)

Scope: discovery evidence for **shared/durable stores** (PostgreSQL + pgvector,
S3-class object storage), **dedicated vector systems** (Qdrant), and a
**knowledge-memory composite** (mem0). Discovery questions DQ-M1 (identity),
DQ-M2 (persistence), DQ-M3 (visibility & scope), DQ-M4 (storage behaviour),
DQ-M5 (retrieval), DQ-M6 (mutation), DQ-M7 (observation & lifecycle) are
covered per source. Cross-cutting DQ-M1 identity-ladder and DQ-M8 embedding-
boundary evidence is consolidated in §10 and §11.

Evidence discipline: every factual claim carries a citation. In-repo claims
cite file paths and line-verified content (observed 2026-11-05 in this
repository). External claims cite primary sources fetched **2026-11-05**.
Facts not verifiable this session are marked **UNKNOWN**; facts from
training-data memory rather than a fetched primary source are marked
**UNVERIFIED-FROM-MEMORY**. Absence of documentation is recorded as UNKNOWN,
not as absence of capability.

---

## 5. PostgreSQL + pgvector — relational store with a vector extension (hybrid class)

Sources: PostgreSQL MVCC documentation chapter
(postgresql.org/docs/current/mvcc.html, fetched 2026-11-05 — chapter table of
contents only; detail beyond the TOC is **UNKNOWN** this session) and the
pgvector README (github.com/pgvector/pgvector, fetched 2026-11-05).

### DQ-M2 Persistence

- PostgreSQL is a persistent relational store; the MVCC chapter documents
  isolation levels **Read Committed, Repeatable Read, Serializable**
  (postgresql.org/docs/current/mvcc.html, fetched 2026-11-05). Transactional
  and crash-durability detail is **UNKNOWN** this session (not fetched).
- pgvector records that **WAL enables replication and point-in-time recovery
  (PITR)** (pgvector README, fetched 2026-11-05). This is a second
  independent observation of *replay-as-recovery*: the write log is the
  reconstruction mechanism, mirroring Redis AOF replay (Evidence Pack A §2)
  and extending it to institutional backup/restore practice.

### DQ-M5 Retrieval — exact vs approximate, and condition-bearing fidelity

Central evidence for the whole tranche:

- pgvector supports **exact distance search** and **approximate nearest
  neighbour (ANN)** via HNSW and IVFFlat index types (README, fetched
  2026-11-05).
- The README states verbatim: **"different results for queries after adding
  an approximate index"** (fetched 2026-11-05). Result composition is a
  function of index state, not only of query and data.
- **Filtering is applied after the index scan**, and **iterative scans**
  exist to compensate (README, fetched 2026-11-05) — i.e. filtered retrieval
  over ANN has recall-dependent behaviour that the implementation itself
  documents as needing workarounds.
- Platform tension (first-party): `chorais/memory/backend.py` requires
  `retrieve`/`score` to be **deterministic — "identical inputs must produce
  identical results"** (observed in-repo 2026-11-05), and the first-party
  faiss backend enforces deterministic tie-breaking `(-score, key)`
  (Evidence Pack A §1.4). A provider whose result sets shift with index
  state does not violate determinism *at a fixed configuration*, but
  retrieval **fidelity becomes condition-bearing** (exact vs ANN, index
  build state, scan strategy) in a way the current protocol has no
  vocabulary to express. Recorded as evidence; routed to the ledger (see
  report §11). Not resolved here.

### DQ-M3 Visibility & Scope — shared-index recall interference

- pgvector documents **multitenancy via partitioning**, and records that a
  **shared index affects other tenants' recall** (README, fetched
  2026-11-05). Tenant isolation in a shared ANN index is therefore
  *approximate, not absolute*: one tenant's data distribution can
  measurably change another tenant's retrieval results.
- Observation: the shared-understanding Visibility traits (local / shared /
  mesh-available) have no vocabulary for *fidelity consequences of
  sharing*. Evidence only; classification position developed in the report.

### DQ-M5 / DQ-M4 — retrieval-mechanism diversity

- pgvector provides **hybrid search combining vector and full-text search**
  (README, fetched 2026-11-05). A single memory provider may therefore
  expose *multiple retrieval mechanisms with different semantics* —
  lexical match and similarity — over the same stored content. Recorded as
  storage/retrieval-diversity evidence (DQ-M4/DQ-M5).

### DQ-M1 Identity

- Identity surfaces observed: the PostgreSQL instance (store), schema/table
  (space), row (content). With pgvector partitioning, the partition becomes
  an additional declared space level used for tenancy (README, fetched
  2026-11-05). Feed into the identity ladder, §10.

---

## 6. S3-class object stores — durable, per-key atomic, versioned (object-store class)

Source: AWS S3 documentation, "Welcome" page
(docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html, fetched
2026-11-05). MinIO was **not fetched this session**; its S3-API
compatibility is recorded **UNVERIFIED-FROM-MEMORY**. Azure Blob and GCP
Object Storage were **not fetched**; listed as unassessed candidates (§9).

### DQ-M2 Persistence

- S3 provides **strong read-after-write consistency in all regions**
  (fetched 2026-11-05) — a durability/consistency posture qualitatively
  different from the restart-persistent class: consistency is a
  *service-level guarantee*, not a configuration choice.
- Versioning is a per-bucket feature (fetched 2026-11-05): writes may
  produce multiple retained versions rather than in-place overwrites. This
  is a **persistence model** distinction (overwrite-in-place vs
  append-of-versions) the current trait vocabulary does not name.

### DQ-M6 Mutation — lifecycle and expiry

- **Lifecycle expiration** is a first-class S3 feature (fetched
  2026-11-05): deletion is rule-driven and metadata-driven, not an explicit
  per-object operation only. Extends Evidence Pack A's mutation–persistence
  interaction finding (Redis TTL): lifecycle can be *policy-declared at the
  space level* rather than attached per content item.
- Concurrency semantics are documented explicitly: writes are **per-key
  atomic**, concurrent writes resolve **last-writer-wins**, there is **no
  locking** and **no cross-key atomicity** (fetched 2026-11-05). Memory
  mutation has documented conflict semantics the platform does not yet
  represent.

### DQ-M3 Visibility & Scope

- Buckets are private by default; access is IAM-governed (fetched
  2026-11-05). Visibility is an *access-control posture* declared at the
  store/space level — governance-carrier evidence for the report, recorded
  without redefining governance (R4 discipline).
- **Replication** across locations is a supported feature (fetched
  2026-11-05) — geographic visibility replication exists as provider
  behaviour.

### DQ-M4 Storage — vectors as a storage class

- S3 documents **vector buckets** and **table buckets** as distinct bucket
  types alongside general-purpose buckets (fetched 2026-11-05). The
  object-store class itself is evolving vector-native storage — direct
  evidence that **embedding storage crosses the family boundary** (feeds
  CR-002, §11; not resolved here).

### DQ-M7 Observation & lifecycle

- Storage classes (frequently/in-frequently accessed tiers) are a supported
  concept (fetched 2026-11-05) — cost/tier posture as declared, observable
  provider metadata. Detailed metrics/observability endpoints: **UNKNOWN**
  this session.

---

## 7. Qdrant — dedicated vector database (vector-memory class)

Source: Qdrant documentation, Storage page (qdrant.tech, fetched
2026-11-05).

### DQ-M2 / DQ-M5 Persistence and replay

- Writes go through a **WAL with two-stage writes** and **version-ordered
  deduplication**; recovery can **restore from the WAL** (fetched
  2026-11-05). Third independent observation of replay-based recovery, and
  the first where the recovery story includes **ordering-preserving
  dedup** — i.e. the replay model defines which of several writes to the
  same point *wins*, by version. Mutation ordering is part of the
  persistence contract.

### DQ-M4 Storage — tiered physical representation

- Vectors and payloads are stored in **segments**, which may be
  **appendable or non-appendable** (fetched 2026-11-05). Mutation behaviour
  (append vs rewrite) is a physical-storage property, invisible at the
  logical level but consequential for performance/consistency posture.
- **Memmap tiers: cached and cold** for both vectors and payloads (fetched
  2026-11-05). A single provider internally spans the ephemeral/persistent
  boundary via tiering — memory *temperature* is a real, declared,
  provider-side dimension. The shared-understanding persistence traits
  (ephemeral / restart-persistent / durable) describe the store; tiering
  describes *content within* the store. Evidence only.

### DQ-M4 Storage — secondary structure

- **Payload indexes** are a supported concept (fetched 2026-11-05):
  retrieval assistance is declared per payload field, i.e. retrieval
  behaviour is partially *declared configuration over stored content*, not
  fixed provider behaviour.

### DQ-M1 Identity

- Identity surfaces: the Qdrant instance (store), **collection** (space),
  **point** (content) — collection is a declared, first-class space level
  (fetched 2026-11-05, page-level observation). Feed into §10.

---

## 8. mem0 — knowledge-memory composite (composition class)

Source: mem0 open-source overview (GitHub README,
github.com/mem0ai/mem0, fetched 2026-11-05).

### DQ-M4 / DQ-M8 — memory as a composition of providers

- mem0 is documented as a **memory layer composed of an LLM + embedder +
  vector store + history store** (fetched 2026-11-05). Its documented
  default stack: **OpenAI text-embedding-3-small as the embedder, a local
  Qdrant at /tmp/qdrant as the vector store, and SQLite at
  ~/.mem0/history.db as the history store** (fetched 2026-11-05).
- Direct observations carried from this for the platform:
  1. **Embedding is a composed external service** (Posture C, §11) —
     embedding capability is *supplied by another provider* (an AI provider
     endpoint), not implemented by the memory system. CR-002 evidence;
     not resolved.
  2. **A memory provider can itself be a composition of memory providers**
     (SQLite history + Qdrant vectors) — the Implementation Multiplicity
     Principle in the shared understanding is evidenced in the wild, and
     the composition boundary is *visible and declared* (both stores are
     separately configurable).
  3. **Consolidation is an LLM-mediated behaviour**: memory is extracted/
     summarised by an LLM rather than stored raw (fetched 2026-11-05 — the
     add/search loop is documented around LLM extraction). The
     shared-understanding Reconstruction Traits (reconstructable vs
     requires-persistence) gain a real third case: content that is
     *derived-by-transformation at write time* — neither raw persistence
     nor deterministic reconstruction. Evidence only; classification
     position in the report.
- `/tmp/qdrant` as default vector location is itself persistence-trait
  evidence: a memory *composite* whose default deployment is ephemeral by
  location convention while its components are each persistent-capable.

### DQ-M3 Visibility & Scope — per-user scoping

- The self-hosted server exposes **per-user API keys** and a **request
  audit log** (fetched 2026-11-05). Scope is declared per *user* —
  identity-correlated memory scoping exists as real provider behaviour.
  Governance-adjacent evidence recorded only (R4 discipline: no governance
  redefinition, no trust-architecture entry).

### DQ-M7 Observation

- The audit log (fetched 2026-11-05) is a provider-side *behavioural
  observation surface* over memory operations — relevant to the shared
  understanding's Replay Principle (audit/investigation), recorded as
  evidence that audit trails are an offered memory capability, not only a
  platform-side concern.

---

## 9. Unassessed candidates (recorded, not assessed)

The following commissioned candidates were **not fetched or observed this
session** and are recorded as unassessed rather than classified:

```text
DuckDB        — not fetched; no first-party backend exists (UNVERIFIED-
                FROM-MEMORY: embedded analytical database). Unassessed.
MinIO         — not fetched. S3-API compatibility UNVERIFIED-FROM-MEMORY.
Azure Blob    — not fetched. Unassessed.
GCP Object Storage — not fetched. Unassessed.
```

Per Evidence Pack A conventions, inclusion as a candidate implies no
assessment claim. Any ECOS-E:5 or ECOS-E:6 consumption of these names must
first perform primary-source evidence gathering.

---

## 10. Cross-cutting evidence — DQ-M1: the identity ladder

Across all assessed sources, memory identity is consistently observable as
a **four-level ladder**, with every level independently named and declared
by real systems:

```text
Level    Real-system names observed                     Evidence
------   --------------------------------------------   -----------------------
L1 Provider     the system/provider itself              all sources
L2 Store        instance / bucket / deployment          S3 bucket; Qdrant
                                                        instance; PG instance;
                                                        /tmp/qdrant path (mem0)
L3 Space        namespace / collection / tenant         in-repo namespaces
                partition / user scope                  (Pack A §1); Qdrant
                                                        collection; pgvector
                                                        tenant partitions;
                                                        S3 keys-prefix scope
                                                        conventions; mem0
                                                        per-user scope
L4 Content      key / point / row / entry id / version  MemoryEntry.id (in-repo);
                                                        S3 key + version;
                                                        Qdrant point
```

Observations:

1. Every level is **independently addressable and declared** in the wild —
   this is not a modelling convenience; real systems expose all four.
2. The **L3 space level is where scope/visibility/tenancy are declared**
   (namespaces, collections, partitions, user scopes, key prefixes). The
   ECOS shared-understanding Scope Traits (invocation/session/persona/
   workflow/system) name *consumer-side* scopes, but no platform artefact
   currently names the *provider-side space* that carries them. Candidate
   pressure for ECOS-E:5 (memory object model); recorded, not designed.
3. The ladder is **orthogonal to family classification**: the same L1–L4
   structure appears in DB-backed, object-store, vector, and composite
   providers — supporting the shared understanding's position that memory
   is behaviour, not storage technology.

---

## 11. Cross-cutting evidence — DQ-M8: embedding boundary (CR-002 input)

CR-002 (ECOS-I-CR-002, Embedding Boundary) is a mandatory input to this
work unit. Evidence is recorded only. **The concern is NOT resolved here.**
Status remains ROUTED / Remain Open per ECOS-E:2 authority disposition.

Three embedding postures are observed across the assessed landscape:

```text
Posture                  Observed in                                   Evidence
-----------------------  --------------------------------------------  --------------
A Internal-              embed() is a method on the memory backend     backend.py
  Deterministic          protocol itself; same text + same model       (in-repo,
                         weights must produce the same vector          2026-11-05);
                         — embedding is implemented *inside* the       Pack A §1
                         memory provider
B Injected-Configured    faiss backend accepts an injectable           faiss_vector_
                         embedding_fn — the embedding function is      memory.py
                         a configuration dependency of the memory      (in-repo)
                         provider, not an external service
C External-Supplied      mem0 composes an external embedder            mem0 README
                         (OpenAI text-embedding-3-small) as a          (fetched
                         separate provider; pgvector stores vectors    2026-11-05)
                         supplied by the client — the memory system
                         consumes embeddings, produces none
```

Additional boundary evidence:

- **Storage-side drift**: S3 now offers vector buckets as a distinct
  storage class (§6) — the *storage* layer is acquiring embedding-native
  behaviour, independent of any AI provider.
- **Vector + payload co-storage**: Qdrant treats vectors and payloads as
  co-equal stored content with separate tiering (§7); in-repo faiss rows
  are vector + payload + metadata (Pack A §1.4). Embeddings are stored
  *alongside* non-embedding content in every vector-class provider.
- **Similarity as memory-side configuration**: in-repo backends declare/
  use cosine similarity (Pack A §1.2, §1.4); mem0's similarity behaviour is
  determined by its embedder + vector-store pairing (§8). The similarity
  metric belongs to the memory configuration, not to a shared
  cross-family contract — but no cross-family declaration vocabulary
  exists. Evidence only.
- **First-party protocol placement**: `embed()` sits on the
  `MemoryBackend` protocol today (in-repo, observed 2026-11-05) — i.e. the
  platform currently resolves the boundary *inside the memory family*.
  Whether that placement survives the cross-family question is exactly
  what CR-002 reserves. Recorded; not decided.

---

## 12. Cross-source observations from Part B (carried to the report)

1. **Retrieval fidelity is condition-bearing.** Exact vs ANN, index state,
   scan strategy, and filtering order produce documented, materially
   different result sets ("different results for queries after adding an
   approximate index" — pgvector). The platform protocol requires
   deterministic retrieval; the landscape offers determinism *per
   configuration state* with fidelity conditions attached. Mirrors the AI
   track's deployment-gated capability conditions; vocabulary gap recorded.
2. **Sharing has recall consequences.** Shared-index multitenancy
   measurably affects other tenants' recall (pgvector). Visibility traits
   need a fidelity dimension if they are to be truthful; recorded, not
   designed.
3. **Replay-as-recovery is convergent**: Redis AOF replay, SQLite ACID
   crash-safety, PostgreSQL WAL/PITR, Qdrant WAL restore — four
   independent systems implement the Replay Principle as *log-ordered
   reconstruction*, two of them with version-ordered dedup semantics that
   make mutation ordering part of the persistence contract.
4. **Lifecycle can be policy-declared at space level** (S3 lifecycle
   expiration) or item level (Redis TTL) — lifecycle metadata has at least
   two declared homes in the wild.
5. **Memory temperature/tiering is provider-internal and declared**
   (Qdrant memmap cached/cold; S3 storage classes) — content within one
   store spans persistence postures. Persistence traits describe the
   store; a content-tier dimension exists beneath them.
6. **Composition is real**: a memory provider composed of other memory
   providers plus an external embedder (mem0) is documented, deployable,
   and self-describing — the Implementation Multiplicity Principle holds
   in practice, and composition boundaries are visible configuration.
7. **The four-level identity ladder is universal** across all assessed
   families (§10) — strongest candidate finding for ECOS-E:5's object
   model work.