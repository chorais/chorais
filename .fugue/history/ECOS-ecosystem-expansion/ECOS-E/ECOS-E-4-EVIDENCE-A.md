# ECOS-E:4 Evidence — Memory Provider Landscape (Part A)

Scope: discovery evidence for the **platform-internal memory surface** (the
`chorais/memory/` package: protocol + three concrete backends) and for
**local/file-backed memory systems** (SQLite, Redis as an in-memory/cache-class
system with configurable persistence). Discovery questions DQ-M1 (identity),
DQ-M2 (persistence), DQ-M3 (visibility & scope), DQ-M4 (storage behaviour),
DQ-M5 (retrieval), DQ-M6 (mutation), DQ-M7 (observation & lifecycle) are
covered per source. DQ-M8 (embedding boundary) cross-cutting evidence is
recorded here and in Evidence Pack B.

Evidence discipline: every factual claim carries a citation. In-repo claims
cite file paths and line-verified content (observed 2026-11-05 in this
repository). External claims cite primary sources fetched **2026-11-05**.
Facts not verifiable this session are marked **UNKNOWN**; facts from
training-data memory rather than a fetched primary source are marked
**UNVERIFIED-FROM-MEMORY**. Absence of documentation is recorded as UNKNOWN,
not as absence of capability.

---

## 1. Platform-Internal Memory Surface (first-party, in-repo observation)

The platform already hosts a real, exercised memory surface. This is
*observed behaviour of real systems* under the commission's discipline —
recorded alongside external evidence, clearly separated by origin.

### 1.1 The MemoryBackend protocol (`chorais/memory/backend.py`)

| Observation | Evidence |
|---|---|
| Five mandatory methods per backend: `embed(text)`, `retrieve(query, top_k, filters)`, `score(query_embedding, entries)`, `write(entry)`, `capabilities()` | `backend.py` L58–94 (Protocol docstring: "All five methods must be implemented by every concrete backend") |
| **Retrieval is staged: candidates-then-scoring.** `retrieve()` returns *unscored* candidates; `score()` is a separate step; "the pipeline sorts them" | `backend.py` L71–80 |
| **Determinism is a protocol requirement**: embed, retrieve, score "must be deterministic for identical inputs"; embed must be deterministic "with the same model weights" | `backend.py` L66–80 |
| **Idempotent storage**: `write()` "must not raise exceptions for subsequent identical writes (idempotent storage)" | `backend.py` L82–84 |
| **Self-describing capability maps**: `capabilities()` returns a backend-specific mapping (examples: `supports_filters`, `max_top_k`, `model_name`); "must not raise" | `backend.py` L85–89 |
| **Embedding is a memory-protocol method** — `embed()` sits on the *memory backend surface*, not on an AI-provider surface | `backend.py` L92–94 |
| Filters are backend-interpreted key/value pairs (examples: `{"source": "persona"}`, `{"tags": ["faq"]}`) | `backend.py` L112–115 |
| One governance catch surface: the protocol is designed "so governance wrappers can catch the whole memory surface with one [exception type]" | `backend.py` L19 + `MemoryBackendConformanceError` L47 |

### 1.2 InMemoryMemoryBackend — ephemeral class (`chorais/memory/backends/in_memory.py`)

| DQ | Observation | Evidence |
|---|---|---|
| M2 Persistence | **Ephemeral — process-local**: state is plain dicts (`self._entries`, `self._kv`); no file, no flush; loss at process end is structural | `in_memory.py` L18–20 |
| M3 Scope/visibility | **Namespace scoping is first-class**: `namespace` filter in retrieve (L36, L42); persona namespace support stated in the class docstring (L16); content identity is `"{namespace}:{key}"` (L95–96) | `in_memory.py` |
| M4 Storage | **Dual representation**: JSON KV store (`write_json`: value + metadata + `updated_at`, L84–92) *and* a flat `MemoryEntry` ledger with text + embedding (L94–102) — the same content exists in two shapes concurrently | `in_memory.py` |
| M5 Retrieval | **Filter-based lookup, not similarity**: `retrieve()` explicitly discards the query (`del query`, L35) and sorts by timestamp/id recency (L48–49); but `search_json` performs cosine similarity over self-computed embeddings (L110–119) — the *same backend* offers both recency lookup and similarity search on different methods | `in_memory.py` |
| M5/M8 | Embeddings are **internally generated and deterministic**: 8-dim vectors derived from SHA-256 digest bytes (L22–26); declared `supports_vector_search: False` in capabilities despite cosine search in `search_json` — capability declaration vs behaviour mismatch *within one backend* | L75–82, L110–119 |
| M6 Mutation | Create/update via upsert semantics (`ns[key] = …`); delete returns existence (L121–127); **no expire, no TTL, no pruning mechanism exists** | `in_memory.py` |
| M7 Observation | Lifecycle introspection is limited to `capabilities()`; no health/capacity/retention signals exist | L75–82 |

### 1.3 SQLiteMemoryBackend — restart-persistent class (`chorais/memory/backends/sqlite_memory.py`)

| DQ | Observation | Evidence |
|---|---|---|
| M2 Persistence | **Restart-persistent via per-write commit**: `sqlite3.connect(self._db_path)` at construction (L18–20); every `write` and `write_json`/`delete_json` ends with `self._conn.commit()` (L87, L124, L157) — durability is *commit-boundary* semantics, delegated to SQLite's ACID guarantees | `sqlite_memory.py` |
| M4 Storage | **Two-table schema**: `memory_entries(id, text, source, timestamp, embedding_json, metadata_json)` and `memory_kv(namespace, key, value_json, metadata_json, updated_at)` (L160–185) — documents/entries and structured KV are *separate storage models in one provider* | `sqlite_memory.py` |
| M6 Mutation | **Upsert as first-class mutation**: `ON CONFLICT(id) DO UPDATE` (L67–77); `ON CONFLICT(namespace, key) DO UPDATE` (L115–123); delete returns rowcount (L152–158); no expire/prune | `sqlite_memory.py` |
| M5 Retrieval | Filter-then-order lookup: `WHERE source = ? ORDER BY timestamp DESC, id ASC LIMIT ?` (L44–56) — again `del query`: the natural-language query is not used for candidate selection; scoring is external cosine (L58–64); `search_json` does in-process cosine over all rows in a namespace (L135–150) — **full-scan similarity, not indexed** | `sqlite_memory.py` |
| M3 Scope | Namespace is a *primary key component* of the KV table (`PRIMARY KEY(namespace, key)`, L181) — scope is structural, not metadata | `sqlite_memory.py` |
| M7 Observation | `capabilities()` declares `"storage": "sqlite"` (L106) — storage technology as declared metadata, consistent with the shared understanding's "implementation multiplicity" principle | `sqlite_memory.py` |
| M8 | Embeddings are **stored as JSON columns** (`embedding_json`), generated internally by a deterministic 4-bucket character-frequency function (L24–31) — embeddings are ordinary persisted content | `sqlite_memory.py` |

### 1.4 FaissVectorMemoryBackend — vector-memory class (`chorais/memory/backends/faiss_vector_memory.py`)

| DQ | Observation | Evidence |
|---|---|---|
| M2/M3 | **In-memory with namespace health state**: `self._index: dict[namespace, dict[key, row]]`; a `_corrupted_namespaces` set makes corruption a *named, observable per-scope state* raising `TypedVectorIndexError` (L21–22, L83–88, L141–149) | `faiss_vector_memory.py` |
| M4 Storage | **Vector + payload + metadata per row**: each stored item is `{key, value, metadata, vector, timestamp}` (L92–99) — the canonical vector-store shape: *content never stored without its vector* (vector computed at write time, L91) | `faiss_vector_memory.py` |
| M5 Retrieval | Similarity-first: `retrieve()` routes through `search_json` (cosine top-k, L36, L116–130); deterministic tie-breaking by `(-score, key)` (L129) — **ranking is deterministic by construction, including ties** | `faiss_vector_memory.py` |
| M6 Mutation | Delete removes both vector-row and entry (L132–139); no update-without-rewrite (write re-embeds); no expire/prune | `faiss_vector_memory.py` |
| M7 | Declares `"index": "faiss-compatible"` in capabilities (L80) — *index family* as declared metadata; corruption is queryable only via raised errors, not via a health method | `faiss_vector_memory.py` |
| M8 | **Embedding function is injectable**: `__init__(self, embedding_fn=None)` — an external embedder can be supplied; a deterministic internal default exists otherwise (L18–19, L151–158). Embeddings are recomputed at write, never supplied pre-computed by callers | `faiss_vector_memory.py` |

### 1.5 MemoryEntry content model (`chorais/memory/models.py`, observed via constructors)

Content identity/shape observed across all backends: `MemoryEntry(id, text,
source, timestamp, embedding, metadata)` with `ScoredEntry(entry, score,
rank)`. Entries carry provenance-shaped fields (`source`), timestamps, an
embedding, and free-form metadata — **content identity is a string id, and in
all three backends ids are namespaced** (`"{namespace}:{key}"`).

### 1.6 First-party classification summary

The platform's own surface already exhibits the three persistence classes of
the shared understanding — **ephemeral** (in-memory), **restart-persistent**
(SQLite, commit-boundary), and **vector-memory** (FAISS-compatible, in-memory
index with durable-mismatch risk: the vector index itself is *not*
persisted) — plus a common protocol (staged retrieval, deterministic
scoring, idempotent writes, capability maps). Notably: **no first-party
backend implements expire, TTL, pruning, consolidation, replication, or
subscription** — these behaviours exist only in external systems.

---

## 2. Redis — in-memory data-structure store, cache/memory class

Primary source: redis.io docs, fetched 2026-11-05.

### DQ-M2 Persistence (central evidence)

Redis persistence is **a deployment-configuration choice among four modes**,
not a fixed product property:

| Mode | Semantics | Loss bound | Evidence |
|---|---|---|---|
| No persistence | "You can disable persistence completely. This is sometimes used when caching." | Total (process loss = data loss) | https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/ ("Redis provides a range of persistence options") |
| RDB snapshots | Point-in-time snapshots "every N seconds if there are at least M changes" (`save 60 1000`); fork + copy-on-write; binary `dump.rdb` | "you should be prepared to lose the latest minutes of data" | same page, "Snapshotting" / "RDB disadvantages" |
| AOF | Every write command appended and replayable at restart; multi-part AOF since Redis 7.0 (base + incremental files + manifest) | Bounded by fsync policy: `appendfsync always` (very safe), `everysec` (default; "you may lose 1 second of data"), `no` ("just put your data in the hands of the Operating System"; Linux typically flushes ~every 30s) | same page, "Append-only file", "How durable is the append only file?" |
| RDB + AOF | Combined; on restart AOF is used "since it is guaranteed to be the most complete" | ≤1s (AOF policy) | same page, "Interactions between AOF and RDB persistence" |

**Key observations:**

- **Durability is expressed as an explicit loss bound plus an fsync policy** —
  a graded spectrum, not a trait. The docs quantify the tradeoff per policy
  and even benchmark it against PostgreSQL: "if you want a degree of data
  safety comparable to what PostgreSQL can provide you" (use both methods).
- **AOF is itself a replay mechanism**: on restart Redis "will re-play the AOF
  to rebuild the state" — *deterministic replay of a write log is a real,
  first-class persistence model* in this landscape. AOF truncation/corruption
  recovery is documented (`aof-load-truncated`, `redis-check-aof --fix`).
- **Backups are first-class behaviours**: live-copy-safe RDB ("the RDB is
  never modified once produced… renamed… atomically using rename(2)"), AOF
  backup windows requiring rewrite suspension, and (Redis ≥ 8.10.0) a
  `BACKUP START/SEAL/LIST/CLEANUP` command family producing MP-AOF-compatible
  artifacts with `BACKUP STATUS`/`BACKUP ABORT`. Disaster recovery via
  snapshot transfer to S3/SCP is documented practice.

### DQ-M6 Mutation — expiry semantics (strong evidence)

From https://redis.io/docs/latest/commands/expire/ (fetched 2026-11-05):

- **Per-content TTL is a core mutation**: `EXPIRE key seconds [NX|XX|GT|LT]`;
  `PERSIST` clears it ("turning the key back into a persistent key"); `TTL`
  introspects remaining lifetime. Conditional variants (NX/XX/GT/LT) make
  *expiry-setting itself a conditional operation*.
- **Mutation interacts with persistence metadata**: overwriting a key with
  `SET` clears its expiry (demonstrated in the page's own examples:
  `SET` → `TTL` returns `-1`), while value-altering ops (`INCR`, `LPUSH`,
  `HSET`) "will leave the timeout untouched". `RENAME` transfers TTL to the
  new key; overwriting via RENAME inherits the source key's characteristics.
- **Expiry is implemented as deletion**: non-positive TTLs delete immediately
  ("the emitted key event will be `del`, not `expired`"); expiry timestamps
  are stored as absolute Unix milliseconds ("the time is flowing even when
  the Redis instance is not active" — clock dependence is documented);
  accuracy is 0–1 ms since Redis 2.6.
- **Expiry is passive + active**: passively on access; actively by periodic
  random sampling of volatile keys ("All the keys that are already expired
  are deleted from the keyspace").
- **Expiry propagates as a mutation event**: on expiry, "a `DEL` operation is
  synthesized in both the AOF file and [to] all the attached replicas nodes"
  — "the expiration process is centralized in the master instance, and there
  is no chance of consistency errors." Replicas do not expire independently;
  on promotion they can.
- **Key events exist**: the EXPIRE doc references emitted key events (`del`,
  `expired`) — direct evidence that **content-lifecycle event notification is
  a real retrieval-adjacent mechanism** in this landscape (subscription-class
  behaviour; Redis Search §"Key and field expiration behavior" is referenced
  for FT.SEARCH interaction with expiring keys).

### DQ-M4 / DQ-M1 (partial, from fetched pages)

- Data model is **keyed data structures**: the fetched pages show strings
  (`SET`), lists (`RPUSH`/`LPUSH`), hashes (`HSET`), counters (`INCR`),
  sorted-key operations — keyspace is generic (`@keyspace` ACL category,
  key-level RW specs). Full data-type enumeration: **not fetched this
  session** → the complete structure list is UNKNOWN (absence of fetch, not
  of documentation).
- Identity ladder: instance → keyspace/key; **no namespace/collection
  construct observed in fetched pages** beyond key naming — logical-db
  separation: UNVERIFIED-FROM-MEMORY.
- Access control: ACL categories exist on commands (`@keyspace`, `@write`,
  `@fast` — command-level authorisation surfaces); auth posture (users,
  passwords): UNVERIFIED-FROM-MEMORY.

### DQ-M7

- Persistence lifecycle is observable: `INFO persistence` fields
  (`aof_rewrite_in_progress`, `aof_rewrite_scheduled`,
  `aof_last_bgrewrite_status`) are documented as the way to wait for/verify
  rewrites and switches (persistence page, "How I can switch to AOF…").
- Backup lifecycle observability: `BACKUP STATUS`, `BACKUP LIST` (Redis
  ≥ 8.10.0). Capacity/retention telemetry: not fetched → UNKNOWN.

---

## 3. SQLite — embedded, file-backed, restart-persistent store

Primary source: sqlite.org, fetched 2026-11-05.

### DQ-M2

- **Full ACID, crash-tested durability**: "SQLite implements serializable
  transactions that are atomic, consistent, isolated, and durable, even if
  the transaction is interrupted by a program crash, an operating system
  crash, or a power failure"; the claim is "extensively checked… using a
  special test harness that simulates… operating system crashes and power
  failures" (https://www.sqlite.org/transactional.html). This is the
  landscape's strongest *per-transaction durability* statement, embedded in
  a library (no server process).
- Process/persistence profile: **restart-persistent by construction** — state
  lives in a single database file; the platform's own backend treats each
  write as a commit boundary (§1.3 above). Journal-mode spectrum (rollback vs
  WAL) and its durability/latency tradeoffs: not fetched this session →
  UNKNOWN; WAL mode existence: UNVERIFIED-FROM-MEMORY.

### DQ-M3 / DQ-M5 / DQ-M6

- Visibility: **local to the host process that opens the file** — no network
  visibility in the library itself; multi-process access and locking
  semantics: not fetched → UNKNOWN.
- Retrieval: the library exposes declarative query (SQL) — the platform
  backend demonstrates parameterised filtered lookup (`WHERE source = ?`,
  `ORDER BY … LIMIT ?`, §1.3). Full-text search extension: UNVERIFIED-FROM-
  MEMORY (not fetched).
- Mutation: transactional create/update/delete with upsert (observed in-repo);
  no native TTL/expire mechanism observed (expiry would be consumer-managed) —
  consistent with the platform's own SQLite backend which implements none.

### DQ-M4

- Storage model: **typed relational tables**; the platform backend stores
  JSON payloads as text columns plus structured metadata columns (§1.3) —
  demonstrating that "document memory" and "structured memory" coexist in one
  SQLite-backed provider. Binary/blob support: assumed by SQL type system —
  UNVERIFIED-FROM-MEMORY (not fetched).

---

## 4. Cross-source observations from Part A (carried to the report)

1. **The same technology spans persistence classes by configuration** — Redis
   explicitly ranges from no-persistence (cache) to ~PostgreSQL-grade
   durability (RDB+AOF); SQLite ranges from `:memory:` (UNVERIFIED-FROM-
   MEMORY) to file-backed ACID. Persistence is therefore observed to be
   **deployment-condition-gated**, not a fixed provider trait — mirroring the
   AI track's deployment-scoped capability conditions.
2. **Durability has loss bounds, not booleans**: "may lose 1 second" /
   "latest minutes" / "power failure safe" are quantified guarantees. Any
   truthful representation needs loss-bound semantics, not an
   ephemeral/persistent bit.
3. **Replay is a persistence model**: AOF replay-to-rebuild and crash-test
   ACID are both *replay-based recovery* stories; the shared understanding's
   "Replay Principle" is directly evidenced by real systems.
4. **Mutation and persistence metadata interact**: TTL-clearing on overwrite,
   TTL transfer on rename, DEL-synthesis on expiry — lifecycle metadata is
   itself mutated by ordinary operations and replicated as events.
5. **Embedding is already a memory-protocol concern** in the platform's own
   surface (`embed()` on the backend protocol; internal/injected embedders)
   — CR-002 cross-family evidence recorded in §1 and extended in Evidence B.