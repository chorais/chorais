# Memory Pack v1 - Design Specification (Frozen for Beta)
version: 1.0-beta

## 1. Memory API Contract (Frozen Beta Interface)

### Freeze Statement
This Memory API is frozen for Beta. No field removals, type changes, semantic changes, or error-code changes are allowed after freeze. Only additive, optional metadata fields are allowed post-freeze.

### Stable API Surface
- read(request) -> MemoryReadResponse or typed memory error
- write(request) -> MemoryWriteResponse or typed memory error
- search(request) -> MemorySearchResponse or typed memory error
- delete(request) -> MemoryDeleteResponse or typed memory error
- list_keys(request) -> MemoryListKeysResponse or typed memory error
- get_stats(request) -> MemoryStatsResponse or typed memory error

### Common Request Envelope
- version: string, required, fixed at 1.0 for Beta
- request_id: string, required
- timestamp: string RFC3339, required
- backend_name: string, required
- backend_kind: in_memory, sqlite, faiss_vector
- persona_namespace: string, required
- metadata: object, optional, JSON-serializable only

### read Request Schema
- key: string, required
- required: boolean, optional, default false

read Response Schema:
- request_id: string
- backend_name: string
- persona_namespace: string
- key: string
- value: JSON value or null
- found: boolean
- provenance: object
- snapshot_ref: object

### write Request Schema
- key: string, required
- value: JSON value, required
- upsert: boolean, optional, default true

write Response Schema:
- request_id: string
- backend_name: string
- persona_namespace: string
- key: string
- written: boolean
- value_hash: string
- provenance: object
- snapshot_ref: object

### search Request Schema
- query: string, required
- top_k: integer, optional, default 3
- min_score: number, optional
- filters: object, optional

search Response Schema:
- request_id: string
- backend_name: string
- persona_namespace: string
- results: array of SearchResult
- provenance: object
- snapshot_ref: object

SearchResult schema:
- key: string
- value: JSON value
- score: number
- rank: integer

### delete Request Schema
- key: string, required
- required: boolean, optional, default false

delete Response Schema:
- request_id: string
- backend_name: string
- persona_namespace: string
- key: string
- deleted: boolean
- provenance: object
- snapshot_ref: object

### list_keys Request Schema
- prefix: string, optional
- limit: integer, optional, default 100

list_keys Response Schema:
- request_id: string
- backend_name: string
- persona_namespace: string
- keys: array of string
- provenance: object
- snapshot_ref: object

### get_stats Request Schema
- include_storage_details: boolean, optional, default false

get_stats Response Schema:
- request_id: string
- backend_name: string
- persona_namespace: string
- key_count: integer
- read_count: integer
- write_count: integer
- delete_count: integer
- search_count: integer
- backend_details: object, optional
- provenance: object
- snapshot_ref: object

### Typed Memory Error Surfaces (X.12.1 Aligned)
- TypedMemoryError
- TypedMemoryWriteError
- TypedMemoryReadError
- TypedMemoryMissingKeyError
- TypedMemoryIntegrityError

### Persona-Scoping Rules
- All operations require persona_namespace.
- persona_namespace is derived deterministically from persona identity and scope.
- Cross-persona access is denied by default.

### JSON-Serializability Guarantees
- Request payloads must be canonical JSON-serializable.
- Stored values must remain JSON-serializable across all backends.
- Responses, diagnostics, provenance, and errors must be JSON-serializable.

## 2. Memory Node Design (Read/Write/Search/Delete)

### Node Kinds
- memory-read
- memory-write
- memory-search
- memory-delete

### Node Input Schema
- node_id: string, required
- kind: string, required
- backend_name: string, required
- persona_id: string, required
- scope: string, optional, default default
- key: string, required for read, write, delete
- value: JSON value, required for write
- query: string, required for search
- top_k: integer, optional for search
- required: boolean, optional for read and delete
- output_name: string, optional
- metadata: object, optional

### Node Output Schema
- status: success or failed
- operation: read, write, search, delete
- backend_name: string
- persona_namespace: string
- payload: JSON value or array
- provenance: object
- snapshot_ref: object
- diagnostics: array of object

### Provenance Events
- stage_execution_start with node_id, operation
- memory_operation_start with backend_name and persona_namespace
- memory_operation_end with counts and status
- stage_execution_end with node status

### Snapshot References
- Node pre and post references must be hub-issued snapshot identifiers.
- No fallback snapshot generation.
- Missing authority is treated as typed snapshot failure path.

### Typed Error Propagation
- Backend-level failures map to typed memory errors.
- Node failures emit deterministic payloads with error_code and error_type.
- No substring-based classification.

### Deterministic Execution Semantics
- Same inputs produce same outputs for deterministic fixtures.
- search ordering is deterministic by score then key tie-break.
- list_keys ordering is deterministic and stable.

### Persona-Scoped Behavior
- persona_id is required and resolved into persona_namespace.
- Node access is scoped to persona_namespace.
- Cross-persona key resolution is denied unless explicit governed extension is enabled.

## 3. FAISS Deterministic Fixture Spec

### Deterministic Embedding Vectors
- Embedding fixture function maps identical input strings to identical numeric vectors.
- Embedding dimensions are fixed for Beta.
- No randomness and no external model calls.

### Deterministic Index Construction
- Insert order is normalized during index materialization.
- Index rebuild from same inputs yields same internal ordering.

### Deterministic Top-k Ordering
- Primary sort: descending score.
- Tie-break: ascending key lexicographic order.
- Returned rank values are stable and zero-based.

### Forced Failure Modes
- vector_index_corrupted -> TypedMemoryIntegrityError or TypedMemoryReadError with vector integrity details
- malformed_embedding_vector -> TypedMemoryIntegrityError
- invalid_query_payload -> TypedMemoryReadError

### Fixture Runtime Rules
- Zero randomness.
- Zero external network calls.
- Fixed latency markers for deterministic diagnostics.

## 4. SQLite Schema + Typed Error Model

### Table Definitions
memory_kv:
- persona_namespace TEXT NOT NULL
- key TEXT NOT NULL
- value_json TEXT NOT NULL
- metadata_json TEXT NOT NULL
- created_at TEXT NOT NULL
- updated_at TEXT NOT NULL
- PRIMARY KEY(persona_namespace, key)

memory_events:
- event_id TEXT PRIMARY KEY
- persona_namespace TEXT NOT NULL
- operation TEXT NOT NULL
- key TEXT
- status TEXT NOT NULL
- timestamp TEXT NOT NULL
- details_json TEXT NOT NULL

### Indices
- INDEX idx_memory_kv_namespace ON memory_kv(persona_namespace)
- INDEX idx_memory_events_namespace_time ON memory_events(persona_namespace, timestamp)

### Constraints
- value_json must be valid JSON text.
- metadata_json must be valid JSON text.
- persona_namespace and key are non-empty.

### Persona Scoping
- Primary key includes persona_namespace.
- Queries must include persona_namespace predicates.

### Transaction Semantics
- write and delete operations run in atomic transactions.
- read is non-mutating and does not alter ordering semantics.
- event append and kv mutation commit together for deterministic auditability.

### Typed Error Model
- TypedMemoryWriteError
  - write transaction failure, lock failure, invalid write payload
- TypedMemoryReadError
  - query failure, invalid read payload
- TypedMemoryMissingKeyError
  - required read or required delete on absent key
- TypedMemoryIntegrityError
  - schema violation, invalid JSON storage record, corrupted index metadata

### Snapshot Authority Integration
- Memory operation outputs and typed errors include snapshot_ref only when hub-issued.
- No local snapshot fabrication is allowed.
- Missing authority is surfaced as typed snapshot failure path, not masked memory success.

## 5. Persona-Scoped Memory Namespace Model

### Namespace Rules
Canonical namespace format:
- persona:{persona_id}:{scope}

Backends:
- in-memory backend stores buckets by persona_namespace.
- sqlite backend partitions rows by persona_namespace.
- faiss backend partitions vector index segments by persona_namespace.

### Persona Isolation Guarantees
- Reads and searches are constrained to caller persona_namespace.
- Writes and deletes cannot mutate keys outside caller namespace.

### Cross-Persona Access Rules
- Denied by default.
- Optional explicit governed bridge may permit read-only federation in future phases.
- Any bridge must preserve deterministic ordering and typed errors.

### Deterministic Key Derivation
- key is caller-provided and normalized by stable rules.
- composite key_id may be derived as persona_namespace plus key.
- normalization forbids empty keys and non-string keys.

### Optional Cluster-Scoped Extension
- Future extension may define namespace persona:{persona_id}:cluster:{cluster_id}:{scope}.
- This extension is non-Beta and additive-only.

## 6. Alignment with Beta Readiness Plan

- X.12.1 typed errors: memory errors are typed with stable error_code and error_type.
- X.12.2 snapshot authority: snapshot_ref is hub-issued only, with no fallback generation.
- X.12.3 stress and cascade determinism: mixed failure sequences remain deterministic and JSON-serializable.
- X.13.2 memory boundaries: durable sqlite, vector faiss, and ephemeral in-memory contracts are clearly bounded and frozen for Beta.
- Determinism principle is upheld across request handling, indexing, top-k ordering, and diagnostics.

## 7. Governance Notes

- Memory API contract is frozen for Beta.
- No runtime behavior changes are required by this specification.
- No governance evaluator logic changes are required by this specification.
- No scena lifecycle logic changes are required by this specification.
- No hub evaluator logic changes are required by this specification.
- No DAG mechanic changes are required by this specification.
- Post-Beta extensions must be additive-only and preserve typed error, snapshot authority, and determinism guarantees.
