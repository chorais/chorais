# ECOS-E:4 — Memory Provider Classification Report

## 1. Identification

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-E — Provider Expansion: Cognition & Memory |
| Stream | B — Memory Provider Discovery & Delivery |
| Work Unit | ECOS-E:4 — Memory Provider Landscape Assessment |
| Deliverable | Memory Provider Classification Report (REQUIRED) |
| Consumer | ECOS-E:5 (Memory Provider Object Model Discovery) |
| Status | COMPLETE — PENDING RECONCILIATION |
| DECOR Anchor | DECOR-ECOS.6 |
| Assessment Date | 2026-11-05 |
| Authority | figurativelycthulhu (Programme Authority / Tech Lead) |
| Implementation Authority | NONE (per commission) |
| Architecture Authority | NONE (per commission) |

---

## 2. Evidence Basis & Provenance

Full citation discipline is maintained in the evidence packs; every claim in
this report is traceable to one of the following:

| Origin | Artefacts | Notes |
|---|---|---|
| First-party (in-repo observation) | `chorais/memory/` package: `backend.py`, `backends/in_memory.py`, `backends/sqlite_memory.py`,
`backends/faiss_vector_memory.py` | Observed 2026-11-05; the platform's real, exercised memory surface |
| External primary sources | Redis persistence & EXPIRE pages; SQLite transactional page; PostgreSQL MVCC chapter TOC; pgvector README; AWS S3 Welcome page; Qdrant Storage page; mem0 overview | All fetched 2026-11-05 |
| Unassessed candidates | DuckDB, MinIO, Azure Blob, GCP Object Storage | Recorded as unassessed (§4.8); no classification claim made |

Evidence packs:

- `ECOS-E-4-EVIDENCE-A.md` — platform-internal surface; Redis; SQLite;
  cross-source observations.
- `ECOS-E-4-EVIDENCE-B.md` — PostgreSQL + pgvector; S3; Qdrant; mem0;
  identity ladder; embedding postures.

Markers: **UNKNOWN** for facts not verifiable this session;
**UNVERIFIED-FROM-MEMORY** for memory-derived claims (MinIO S3-API
compatibility; SQLite `:memory:` and WAL modes; Redis logical DBs/auth/data
types; PostgreSQL detail beyond the MVCC TOC). Gaps are never filled from
model memory.

---

## 3. Method

The commission's discipline — Observation → Classification → Validation →
Standardisation — was applied to Memory exactly as ECOS-E:1 applied it to
AI:

1. **Consume binding inputs** — the Memory Provider Model shared
   understanding (E-R10): behaviour-not-storage definition, persistence /
   visibility / scope trait vocabularies, Replay Principle, Reconstruction
   Traits, Implementation Multiplicity, Capability-Driven Selection.
2. **Observe real systems** — the platform's own memory surface first
   (first-party evidence), then external primary sources spanning the
   persistence, object-store, vector, and composite classes.
3. **Classify against the discovery questions** — DQ-M1…DQ-M8 as
   commissioned, without designing object models (non-goal) and without
   resolving routed concerns (R4).
4. **Record deficiencies, questions, risks, escalations, and ledger
   pressures** — nothing resolved, nothing standardised.

ECOS-I-CR-002 (Embedding Boundary) was consumed as a mandatory input; all
embedding-boundary evidence is recorded (Evidence B §11) and **the concern
is not resolved anywhere in this work unit**.

---

## 4. Provider Classification Summaries

### 4.1 Platform-internal surface — one protocol, three classes (first-party)

The platform already hosts a real memory surface: the `MemoryBackend`
protocol (`embed`, `retrieve`, `score`, `write`, `capabilities`) plus three
concrete backends — in-memory (ephemeral, namespaced, filter/sort
retrieval), SQLite (restart-persistent, per-write commit, two tables,
ON CONFLICT upsert, no TTL), and FAISS-backed vector memory (vector +
payload + metadata rows, cosine top-k, deterministic tie-break
`(-score, key)`, injectable `embedding_fn`). All three require
determinism; all three declare capabilities; all three use namespaces as
their space level. Notable internal observation: the in-memory backend
declares `supports_vector_search: False` while implementing cosine search
internally — a declared-vs-actual divergence inside the platform's own
surface (Evidence A §1.6).

Classification: this is a genuine **multi-class memory provider family**
already represented in one protocol — ephemeral, restart-persistent, and
vector classes share identity, entry model, and staging semantics
(candidates-then-scoring, scoring separated from retrieval).

### 4.2 Redis — in-memory data-structure store; persistence as configuration

Observed persistence range spans the entire trait spectrum by
configuration: none (cache) → RDB snapshots → AOF with quantified fsync
loss bounds (`always` / `everysec` ≤1s / `no`) → both — with durability
explicitly documented as "comparable to PostgreSQL" at the strongest
setting. Replay is a persistence model: AOF replay-to-rebuild is the
documented recovery path. Mutation–persistence interaction is strong and
documented: SET clears TTL while INCR/LPUSH/HSET preserve it; RENAME
transfers TTL; passive + active expiry; expired-key deletion is
synthesised into the AOF and replicated as events; key-space events
(`del`, `expired`) expose a subscription surface. Observability: INFO
persistence section. (Evidence A §2.)

### 4.3 SQLite — embedded file-backed store; ACID restart-persistence

Documented ACID including power failure and a crash-test harness.
Restart-persistent by file; `:memory:` variant UNVERIFIED-FROM-MEMORY.
Full SQL mutation/query surface; no TTL/expiry documented this session.
The platform's own SQLite backend mirrors the class: per-write commit,
upsert semantics, no lifecycle metadata. (Evidence A §3.)

### 4.4 PostgreSQL + pgvector — hybrid relational/vector; condition-bearing retrieval

Persistent relational store (isolation levels Read Committed / Repeatable
Read / Serializable cited from the MVCC chapter TOC; further detail
UNKNOWN). pgvector adds vector/halfvec/bit/sparsevec types; **exact** and
**ANN (HNSW, IVFFlat)** retrieval with the verbatim documented behaviour
*"different results for queries after adding an approximate index"*;
filtering applied after index scan with iterative-scan workarounds;
multitenancy via partitioning with documented **shared-index recall
interference across tenants**; WAL enabling replication and PITR; hybrid
vector + full-text search. (Evidence B §5.)

### 4.5 S3-class object stores — durable, per-key atomic, versioned, policy-driven lifecycle

Strong read-after-write consistency in all regions; per-key atomic writes;
last-writer-wins concurrency; **no locking, no cross-key atomicity** —
conflict semantics documented explicitly. Versioning (retained versions
per key), **lifecycle expiration** (rule-driven, space-level deletion
policy), replication, storage classes, private-by-default with IAM.
**Vector buckets and table buckets exist** as distinct storage classes —
the object-store layer itself is acquiring vector-native behaviour.
MinIO compatibility UNVERIFIED-FROM-MEMORY. (Evidence B §6.)

### 4.6 Qdrant — dedicated vector system; tiered, WAL-ordered

Writes via **WAL with two-stage writes and version-ordered dedup**;
restore-from-WAL recovery (mutation ordering is part of the persistence
contract). Vectors and payloads in **appendable / non-appendable
segments**; **memmap cached/cold tiers** for both — content temperature
is a declared provider-internal dimension spanning the ephemeral/
persistent boundary within one store. Payload indexes declared per field.
Instance → collection → point identity surfaces. (Evidence B §7.)

### 4.7 mem0 — knowledge-memory composite; memory composed of memory

Documented as a **memory layer composed of LLM + embedder + vector store +
history store**, defaulting to OpenAI text-embedding-3-small + local
Qdrant (`/tmp/qdrant`) + SQLite history (`~/.mem0/history.db`). Key
observations: (a) embedding is an **external composed provider** — the
memory system consumes embeddings, produces none; (b) a memory provider
can itself be a **composition of memory providers** with visible,
separately-configurable boundaries (Implementation Multiplicity evidenced
in the wild); (c) content is **LLM-derived at write time** — a third case
between raw persistence and deterministic reconstruction; (d) per-user
API keys and a request audit log scope memory by identity and expose
behavioural audit as a provider capability. (Evidence B §8.)

### 4.8 Unassessed candidates (recorded, not classified)

DuckDB, MinIO, Azure Blob, GCP Object Storage were not fetched or observed
this session. DuckDB and MinIO carry UNVERIFIED-FROM-MEMORY notes only
(Evidence B §9). Any ECOS-E:5/ECOS-E:6 consumption must first gather
primary-source evidence.

---

## 5. Classification Matrices

Legend: ● observed in a fetched primary source or in-repo; ○ evidence
suggests presence but not verified this session; — not observed. Matrices
record *observed* behaviour only; absence is not a deficiency claim.

### 5.1 Storage & Operations Matrix (DQ-M4, DQ-M5 core)

| System | Payload forms | Key/Value | Document/object | Vector | Write | Upsert | Delete/expire | Query/search | Similarity | Traversal |
|---|---|---|---|---|---|---|---|---|---|---|
| Platform: in-memory | MemoryEntry (text+metadata) | — | ● | ● (cosine) | ● | ● | ● (del query) | ● filter/sort | ● cosine | — |
| Platform: SQLite | rows (entries + kv) | ● (kv table) | ● | — | ● | ● ON CONFLICT | — | — | — | — |
| Platform: FAISS | vector+payload+metadata | — | ● | ● | ● | ● | — | ● top-k | ● cosine | — |
| Redis | data structures | ● | ○ | ○ | ● | ● | ● TTL/EXPIRE | ● key ops | — | — |
| SQLite | relational rows | ● | ● | — | ● | ● | — | ● SQL | — | — |
| PostgreSQL+pgvector | rows + vector types | ● | ● | ● | ● | ● | — | ● SQL+vector | ● exact/ANN | — |
| S3-class | objects/versions | ● (key) | ● | ● (vector buckets) | ● | ● (versioned) | ● lifecycle | — | — | — |
| Qdrant | points (vector+payload) | — | ● | ● | ● | ● (version dedup) | — | ● ANN | ● | — |
| mem0 | extracted memories | — | ● | ● | ● (LLM-derived) | ● | — | ● search | ● | — |

### 5.2 Persistence Matrix (DQ-M2) — condition-bearing, with loss bounds

| System | Ephemeral | Restart-persistent | Durable | Loss-bound semantics observed | Replay/recovery model |
|---|---|---|---|---|---|
| Platform: in-memory | ● (by construction) | — | — | loss expected by design | — |
| Platform: SQLite | — | ● | — | per-write commit | — |
| Platform: FAISS | ○ (file-backed; UNVERIFIED-FROM-MEMORY) | ● | — | — | — |
| Redis | ● (no persistence) | ● (RDB) | ● (AOF `always`/`everysec`, ~PG-grade) | ● explicit fsync loss bounds | ● AOF replay-to-rebuild |
| SQLite | ○ `:memory:` UNVERIFIED | ● | ● (ACID incl. power failure) | ● crash-tested | ● ACID journal recovery |
| PostgreSQL | — | ● | ● | UNKNOWN (TOC-level only) | ● WAL → replication + PITR |
| S3-class | — | ● | ● | strong read-after-write, all regions | service-level guarantee |
| Qdrant | ○ (in-memory mode UNKNOWN) | ● | ● | — | ● WAL restore, version-ordered dedup |
| mem0 (composite) | ● default (`/tmp/qdrant` convention) | ● (SQLite history) | ● (components capable) | per-component | per-component composition |

**Central finding:** persistence is a **deployment-condition-gated spectrum
with quantified loss bounds**, not a boolean trait. Redis alone spans
ephemeral → durable by configuration. This mirrors the AI track's
deployment-scoped capability conditions (Object Model v1 condition scopes)
and is the memory-side counterpart pressure — recorded, not standardised.

### 5.3 Visibility & Scope Matrix (DQ-M3)

| System | Space level declared | Tenancy | Sharing fidelity consequence observed |
|---|---|---|---|
| Platform backends | namespace | — | — |
| Redis | key prefix / logical DB ○ | — | — |
| PostgreSQL+pgvector | schema/table/partition | ● partitioning | ● shared index affects other tenants' recall |
| S3-class | bucket / key prefix | ● IAM, private-by-default | — |
| Qdrant | collection | ○ | UNKNOWN this session |
| mem0 | per-user scope | ● per-user API keys | — |
| mem0 composite | component-level configs | ● | — |

**Central finding:** the space level (Evidence B §10, L3) is where
visibility, tenancy, and lifecycle policy are declared in every assessed
family — and sharing can have *retrieval-fidelity consequences*
(pgvector shared-index recall interference), a dimension absent from the
current visibility vocabulary (local / shared / mesh-available).

### 5.4 Retrieval Fidelity Matrix (DQ-M5)

| System | Exact | Approximate | Fidelity conditions documented |
|---|---|---|---|
| Platform: in-memory | ● filter/sort | — | deterministic by construction |
| Platform: FAISS | — | ● cosine top-k | deterministic tie-break `(-score, key)` |
| PostgreSQL+pgvector | ● | ● HNSW/IVFFlat | ● "different results after adding an approximate index"; post-scan filtering; iterative scans |
| Qdrant | — | ● | ● segment/tier state affects behaviour |
| mem0 | — | ● (via components) | embedder+store pairing determines behaviour |
| Hybrid (pgvector) | ● full-text | ● vector | two retrieval mechanisms over one store |

**Central finding:** approximate retrieval is **condition-bearing** —
result sets are a function of index state, scan strategy, and tiering, not
only of query and data. The platform protocol mandates deterministic
retrieval; external systems offer determinism *per configuration state*
with fidelity conditions attached. Tension recorded (AE-7; CED-15); not
resolved.

### 5.5 Mutation & Lifecycle Matrix (DQ-M6)

| System | Explicit delete | Expiry/TTL | Policy-driven lifecycle | Metadata–mutation interaction | Ordering guarantees |
|---|---|---|---|---|---|
| Redis | ● | ● EXPIRE (NX/XX/GT/LT) | — | ● SET clears TTL; RENAME transfers; DEL synthesised on expiry | ● replicated events |
| S3-class | ● | — | ● lifecycle expiration rules | ● versioned overwrite | last-writer-wins, no cross-key atomicity |
| Qdrant | ● | — | — | — | ● version-ordered dedup in WAL |
| Platform backends | ● (in-memory del) | — | — | — | — |

### 5.6 Observation & Lifecycle Matrix (DQ-M7)

| System | Health/observability | Capacity/tier signals | Audit |
|---|---|---|---|
| Redis | ● INFO persistence | — | — |
| S3-class | — | ● storage classes | ○ UNKNOWN detail |
| Qdrant | — | ● memmap cached/cold tiers | — |
| mem0 | — | — | ● request audit log |
| Platform backends | ● capabilities() map | — | — |

---

## 6. Taxonomy — What Is a Memory Provider (evidence-derived)

The evidence supports a family classification by **declared behaviour**,
consistent with the shared understanding's behaviour-not-storage principle:

```text
Memory Provider Family (behaviour classes observed)
├── Volatile          exists only within an execution footprint
│                     (platform in-memory; Redis unpersisted)
├── Restart-Persistent survives process restart, single-host
│                     (platform SQLite; SQLite; Redis RDB)
├── Durable           survives system lifecycle events, with
│                     quantified loss bounds (Redis AOF; S3; PG)
├── Vector            similarity-first retrieval over vector+payload
│                     (platform FAISS; pgvector; Qdrant)
├── Composite         memory composed of memory providers and/or
│                     external embedders, with derived content
│                     (mem0)
└── Cross-Class Hybrids one implementation spanning classes
                      (Redis by configuration; S3 vector buckets;
                       Qdrant tiering)
```

Structural invariants observed across **every** class:

1. **Four-level identity ladder** — Provider → Store → Space → Content,
   every level independently named and addressable in the wild
   (Evidence B §10). The space level carries scope, visibility, tenancy,
   and lifecycle policy.
2. **Persistence as condition-gated spectrum** — with loss bounds, not
   booleans (§5.2).
3. **Replay-as-recovery convergence** — Redis AOF, SQLite ACID,
   PostgreSQL WAL/PITR, Qdrant WAL restore: four independent systems
   implement the shared understanding's Replay Principle as log-ordered
   reconstruction, two with version-ordered dedup (mutation ordering is
   part of the persistence contract).
4. **Embedding postures A/B/C** — internal-deterministic, injected-
   configured, external-supplied (Evidence B §11) — the CR-002 evidence
   base, recorded and routed, not resolved.
5. **Composition visibility** — composite providers declare their
   component boundaries as configuration (Implementation Multiplicity
   Principle holds in the wild).

**Answer to the central question:** a Memory Provider is a registry object
that declares *retention, retrieval, mutation, scope, and replay
behaviour* over named spaces of content — where those behaviours are
condition-gated (deployment configuration selects the point on the
persistence/fidelity spectrum), where the space level is the declared
carrier of scope and lifecycle policy, and where embeddings participate
through at least three distinct ownership postures. Storage technology is
an implementation detail; the same technology spans multiple classes
(Redis, S3) and the same class spans multiple technologies.

---

## 7. EBA-P & Accepted-Baseline Review

### 7.1 Sufficiency Assessment

No EBA-P mapping matrix was commissioned for ECOS-E:4 (that is the ECOS-E:5
object-model and subsequent engine-assessment task, mirroring the AI
track's :2/:3 sequence). Baseline-facing observations recorded:

- The shared understanding's trait vocabularies (persistence, visibility,
  scope) **described every observed system without contradiction** — no
  assessed system falsified the behaviour-first classification. Deficiency
  gaps are vocabulary *depth* gaps (below), not vocabulary *direction*
  failures.
- The platform's existing `MemoryBackend` protocol already represents
  three classes under one contract — consistent with EBA-P's
  declaration-consumption posture at first contact.
- The Replay Principle's real-world form (log-ordered reconstruction) is
  *more specific* than the platform's current determinism requirement;
  whether the contract needs fidelity/replay vocabulary is an ECOS-E:5
  modelling question.

### 7.2 Recorded Deficiencies (not resolved)

| ID | Deficiency | Evidence |
|---|---|---|
| **M-D1** | **Loss-bound durability vocabulary.** Persistence traits are currently categorical (ephemeral / restart-persistent / durable); observed systems expose quantified guarantees ("≤1s loss", "strong read-after-write", "power-failure safe"). Truthful representation needs loss-bound semantics. | §5.2; Evidence A §2, B §5–7 |
| **M-D2** | **Memory-space identity level.** The L3 space (namespace / collection / partition / bucket / user scope) is a real, declared identity level carrying scope and lifecycle policy, with no named home in the shared-understanding model. | §5.3, §6; Evidence B §10 |
| **M-D3** | **Mutation–lifecycle-metadata interaction.** TTL clearing/transfer, DEL synthesis, policy-driven expiration, versioned overwrite — lifecycle metadata is itself mutated by ordinary operations. No vocabulary represents this interaction. | §5.5; Evidence A §2 |
| **M-D4** | **Embedding postures.** Three ownership postures (A/B/C) are observable; `embed()` currently sits on the memory protocol itself (Posture A placement). Cross-family ownership remains reserved — CR-002 evidence only. | §6; Evidence B §11 |
| **M-D5** | **Retrieval fidelity conditions.** Exact vs ANN, index state, scan strategy, shared-index interference — result composition is condition-bearing. Determinism is required by the platform protocol but fidelity conditions have no vocabulary. | §5.4; Evidence B §5 |

---

## 8. Risk Area Findings (R1–R4)

### R1 — Premature Memory Architecture

Held. No object model, engine design, or storage selection was produced.
Classification was recorded against the shared understanding's existing
vocabularies; where they lacked depth (M-D1…M-D5) deficiencies were
recorded rather than models invented. The taxonomy (§6) is a *description
of observed behaviour*, not a platform proposal.

### R2 — AI-Centric Bias

Held. Memory systems were classified on their own observed behaviour:
persistence, mutation, ordering, identity, and audit were assessed without
reference to AI consumption. The AI connection appears only where the
systems themselves declare it (mem0's composed embedder; embedding
storage in vector systems) and is routed to CR-002 rather than resolved.

### R3 — Storage-Centric Bias

Held. The evidence itself forced beyond storage: mem0 is a *composite
behaviour* with LLM-derived content; Redis spans cache-to-durable by
configuration; Qdrant tiering spans persistence postures within one
store. The resulting taxonomy classifies by behaviour, and the report
explicitly rejects technology-as-definition (§6).

### R4 — Cross-Family Resolution (CR-002)

Held. All embedding-boundary observations are recorded as CR-002 evidence
(Evidence B §11): three postures, storage-side vector-native drift (S3
vector buckets), co-storage of vectors and payloads, similarity as
memory-side configuration, and the current first-party protocol placement
of `embed()`. **No resolution, no disposition change, no architecture
position.** CR-002 remains ROUTED / Remain Open with consumers Stream B
(this evidence), ECOS-F, ECOS-I.

---

## 9. Open Questions Register

| ID | Question | Raised by | Consumer |
|---|---|---|---|
| OQ-M-1 | Should the platform's memory contract express loss-bound durability, and at what granularity (store, space, content)? | M-D1 | ECOS-E:5 |
| OQ-M-2 | Does the L3 memory-space level require first-class representation (identity, scope carrier, lifecycle-policy carrier), and how does it relate to existing registry-object topology? | M-D2 | ECOS-E:5 |
| OQ-M-3 | Should mutation–lifecycle interaction (TTL transfer, DEL synthesis, policy expiration, versioned overwrite) be represented as capabilities, traits, or metadata? | M-D3 | ECOS-E:5 |
| OQ-M-4 | Does the memory protocol's determinism requirement need a fidelity/conditions vocabulary to truthfully host ANN-class providers? | M-D5, AE-7 | ECOS-E:5; ECOS-E:6 (engine) |
| OQ-M-5 | Where do the three embedding postures (A/B/C) sit in the object model — and does `embed()` remain a memory-protocol method? **Reserved — CR-002.** | M-D4 | CR-002 consumers: Stream B, ECOS-F, ECOS-I |
| OQ-M-6 | Is subscription/change-notification (Redis key events) a memory capability the platform should recognise, given its documented role in replay and replication? | §5.5 | ECOS-E:5 |
| OQ-M-7 | Should content temperature/tiering (Qdrant memmap tiers, S3 storage classes) be represented beneath persistence traits? | §5.2, §5.6 | ECOS-E:5 |
| OQ-M-8 | Do hybrid retrieval mechanisms (vector + full-text over one store) require multi-mechanism capability declarations? | §5.4 | ECOS-E:5 |
| OQ-M-9 | Unassessed candidates (DuckDB, MinIO, Azure Blob, GCP Object Storage): assess before any classification reliance. | §4.8 | ECOS-E:5/ECOS-E:6 (optional) |

---

## 10. Architecture Escalation Register (ECOS-I Candidates)

Per E-R8 and Authority Context §7 (capture, validate, route — do not
resolve). No pressure from ECOS-E:4 reached ARCHITECTURAL CONCERN.
Candidates are recorded with routes; escalation is an authority act.

| ID | Escalation Candidate | Trigger Evidence | Route |
|---|---|---|---|
| **AE-6** | **Memory-space identity level.** The four-level identity ladder is universal across all assessed families; the space level is the declared carrier of scope, tenancy, and lifecycle policy, but has no named home in the platform model. Strongest single finding of ECOS-E:4; expected to be absorbed as object-model content by ECOS-E:5 (mirroring how D-4 was absorbed by ECOS-E:2) — escalate only if ECOS-E:5 cannot position it within the accepted baseline. | §5.3, §6; Evidence B §10 | ECOS-E:5 first; ECOS-I only if unresolved there |
| **AE-7** | **Retrieval fidelity vs deterministic replay.** ANN-class providers expose condition-bearing result sets ("different results after adding an approximate index"; shared-index recall interference) while the platform protocol requires deterministic retrieval and the shared understanding makes replay/audit first-class. Whether fidelity conditions belong in the contract is a modelling question with possible architectural depth (replay determinism). Held for ECOS-E:5 validation; recorded here as the tranche's second-strongest candidate. | §5.4; Evidence B §5 | ECOS-E:5 validation first; ECOS-I routed candidate if strain emerges (mirrors PR-2 handling) |
| **(no new)** | Embedding postures extend CR-002's evidence base (three postures; storage-side drift; protocol placement). CR-002 already exists and remains ROUTED — **no new concern record created**; evidence delivered to its consumers. | Evidence B §11 | ECOS-I-CR-002 (existing record, updated evidence) |

---

## 11. Contract Evolution Delta Entries

Observed pressures proposed for the tranche-level Contract Evolution Delta
Ledger (E-R4; appended as §4.3 of
`ECOS-E/contract-evolution-delta-ledger.md`). These record *pressure*, not
decisions.

| ID | Observed Pressure | Type | Evidence |
|---|---|---|---|
| **CED-13** | Persistence is deployment-condition-gated with quantified loss bounds (Redis config-spanning ephemeral→durable; S3 strong read-after-write; Qdrant tiering) — exceeds the categorical ephemeral/restart-persistent/durable trait set | Missing traits | §5.2, M-D1 |
| **CED-14** | Memory-space identity level (namespace/collection/partition/bucket/user-scope) is a declared identity and scope carrier absent from the platform model | Missing metadata | §5.3, §6, M-D2, AE-6 |
| **CED-15** | Approximate retrieval produces condition-bearing result sets (index state, scan strategy, tenant interference) vs the platform protocol's determinism requirement and the Replay Principle | Missing capabilities | §5.4, M-D5, AE-7 |
| **CED-16** | Mutation–persistence metadata interaction (TTL clearing/transfer, DEL synthesis on expiry, policy-driven expiration, versioned overwrite) is observable provider behaviour with no representation | Missing metadata | §5.5, M-D3 |
| **CED-17** | Embedding ownership postures (internal-deterministic / injected-configured / external-supplied) plus storage-side vector-native drift cross the family boundary | Escalation (existing CR-002 evidence) | Evidence B §11, M-D4 |

---

## 12. Closure Determination

### Against the Commission's Success Criteria

| Criterion | Determination |
|---|---|
| A representative memory-provider landscape assessed | **Met** — first-party surface + Redis, SQLite, PostgreSQL/pgvector, S3, Qdrant, mem0 across six behaviour classes (§4); unassessed candidates explicitly recorded (§4.8) |
| Observed memory behaviours classified | **Met** — matrices §5.1–5.6 against DQ-M1…DQ-M8; taxonomy §6 |
| Open questions, risks, escalations, contract pressures recorded | **Met** — OQ-M-1…9; R1–R4 held; AE-6/AE-7 + CR-002 evidence update; CED-13…17 |
| Foundation exists for Memory Provider Object Model Discovery | **Met** — identity ladder, condition-bearing persistence, fidelity conditions, mutation-interaction, and embedding postures provide the evidence base ECOS-E:5 requires; deficiencies M-D1…M-D5 name the vocabulary gaps without resolving them |

Non-goal compliance: no engines designed, no architecture modified, no
ADRs touched, no governance/identity changes, no object model defined, no
providers implemented, CR-002 not resolved. Implementation authority and
architecture authority: **NONE exercised.**

### Closure Question

> What is a Memory Provider, and what observable behaviours must ECOS
> understand in order to discover and consume one?

**Answered from evidence** (§6): a Memory Provider is a registry object
declaring retention, retrieval, mutation, scope, and replay behaviour over
named spaces of content — with condition-gated persistence (loss bounds),
a declared space level carrying scope and lifecycle policy, replay as
log-ordered reconstruction, and embedding participation through at least
three observable ownership postures. The behaviours ECOS must understand
to discover and consume one are: the identity ladder, the persistence
spectrum and its loss bounds, retrieval fidelity conditions, mutation and
lifecycle semantics, visibility/tenancy declarations, and the embedding
posture in force.

The work unit is recommended for reconciliation and closure.