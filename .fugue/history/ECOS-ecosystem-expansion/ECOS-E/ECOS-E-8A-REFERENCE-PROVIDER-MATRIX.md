# ECOS-E:8A — Reference Memory Provider Matrix

Commission matrix outcome per provider (evidence:
`tests/unit/test_ecose8a_reference_memory_providers.py`, 20/20 PASS,
2026-11-05; suite output in
`tests/results/ECOS/ECOS-E/ECOS-E-8A-reference-memory-provider-validation.log`).

## SQLite (`SQLiteMemoryBackend`)

| ID | Requirement | Result | Evidence |
|---|---|---|---|
| REG-1 | Registration succeeds | PASS | `register_durable_backend` (offline substrate) |
| REG-2 | Provider identity valid | PASS | entry addressable via `get_entry` / `list_backends` |
| REG-3 | Requirements exposed | PASS | `required: [db_path]` on entry metadata |
| REG-4 | Optional values exposed | PASS | `optional: [top_k]` (consumption test) |
| REG-5 | Governance metadata visible | PASS | security/provenance contracts + redacted admission domain |
| ADM-1 | Required values enforced | PASS | `db_path` satisfaction checked at admission |
| ADM-2 | Missing required rejects | PASS | `SQLiteMemoryBackend("")` → `MemoryMetadataError: missing required values: db_path`, entry not committed |
| ADM-3 | Malformed declarations reject | PASS | `parse_configuration_requirements` loud failures |
| ADM-4 | Unknown values warn | PASS | `X7A02` + `admitted_with_warnings` (provider-family seam; memory seam verified on Redis/Qdrant registrations) |
| ADM-5 | Admission outcome observable | PASS | redacted `configuration_admission`, values absent |
| CON-1 | Configuration reaches provider | PASS | declaration `top_k` → `memory_retrieve` → `retrieve(**config)` |
| CON-2 | Consumed key demonstrated | PASS | `top_k` |
| CON-3 | Behavioural change demonstrated | PASS | top_k=1 → 1 entry; top_k=3 → 3 entries (same store) |
| CON-4 | Provenance visible | PASS | `config_source=declaration:journal keys=['top_k']` |
| CON-5 | Consumed-or-disclosed honoured | PASS | `top_k` declared optional + disclosed in blueprint |
| EXE-1 | Write validated | PASS | entries written to durable file |
| EXE-2 | Read validated | PASS | payload round-trip via retrieve |
| EXE-3 | Retrieval validated | PASS | timestamp DESC ordering + `filters.source` |
| EXE-4 | Persistence validated | PASS | reopen store from disk — rewritten text observed |
| EXE-5 | Mutation validated | PASS | same-id upsert overwrite observed |
| DOC-1 | Blueprint completed | PASS | `docs/providers/memory_sqlite.md` (evidence updated for E:8A) |
| DOC-2 | Consumed keys documented | PASS | top_k / source / db_path |
| DOC-3 | Ignored keys documented | PASS | carried-not-filtered disclosure |
| DOC-4 | Defaults documented | PASS | top_k default 10 |
| DOC-5 | Validation evidence recorded | PASS | FC-003B + E:8A evidence lines |

## Redis (`RedisMemoryBackend`) — LIVE `localhost:6379`

| ID | Requirement | Result | Evidence |
|---|---|---|---|
| REG-1 | Registration succeeds | PASS | offline registration (lazy connection) |
| REG-2 | Provider identity valid | PASS | entry addressable |
| REG-3 | Requirements exposed | PASS | `required: [host]` |
| REG-4 | Optional values exposed | PASS | `optional: [port, prefix]` |
| REG-5 | Governance metadata visible | PASS | contracts + redacted admission domain |
| ADM-1 | Required values enforced | PASS | `host` satisfaction checked |
| ADM-2 | Missing required rejects | PASS | `RedisMemoryBackend("")` → `missing required values: host`, entry not committed |
| ADM-3 | Malformed declarations reject | PASS | loud parse failures |
| ADM-4 | Unknown values warn | PASS | `X7A02` + `admitted_with_warnings` (supplied public attr) |
| ADM-5 | Admission outcome observable | PASS | redacted domain; host value absent from serialized metadata |
| CON-1 | Configuration reaches provider | PASS | live declaration `top_k` consumption |
| CON-2 | Consumed key demonstrated | PASS | `top_k` |
| CON-3 | Behavioural change demonstrated | PASS | top_k=1 → 1 entry; top_k=3 → 3 entries (same live dataset) |
| CON-4 | Provenance visible | PASS | declaration-origin log line |
| CON-5 | Consumed-or-disclosed honoured | PASS | `top_k` declared optional + disclosed |
| EXE-1 | Write validated | PASS | live writes to `localhost:6379` (`chorais-e8a:entry:*`) |
| EXE-2 | Read validated | PASS | live read-back |
| EXE-3 | Retrieval validated | PASS | timestamp DESC ordering + `filters.source` |
| EXE-4 | Persistence validated | PASS | fresh connection (new instance) reads same dataset (connection-restart durability; server-restart = Configurable → E:8D) |
| EXE-5 | Mutation validated | PASS | same-id upsert overwrite |
| DOC-1 | Blueprint completed | PASS | `docs/providers/memory_redis.md` |
| DOC-2 | Consumed keys documented | PASS | host/port/prefix/socket_timeout/top_k/source |
| DOC-3 | Ignored keys documented | PASS | carried-not-filtered disclosure |
| DOC-4 | Defaults documented | PASS | port 6379, prefix `chorais-memory`, socket_timeout 5.0, top_k 10 |
| DOC-5 | Validation evidence recorded | PASS | E:8A live evidence |

## Qdrant (`QdrantMemoryBackend`) — LIVE `localhost:6333`

| ID | Requirement | Result | Evidence |
|---|---|---|---|
| REG-1 | Registration succeeds | PASS | `register_vector_backend` (offline registration) |
| REG-2 | Provider identity valid | PASS | entry addressable; capabilities_contract present |
| REG-3 | Requirements exposed | PASS | `required: [endpoint, collection]` |
| REG-4 | Optional values exposed | PASS | `optional: [vector_size]` |
| REG-5 | Governance metadata visible | PASS | contracts + redacted admission domain |
| ADM-1 | Required values enforced | PASS | endpoint/collection satisfaction checked |
| ADM-2 | Missing required rejects | PASS | empty collection → `missing required values: collection`, entry not committed |
| ADM-3 | Malformed declarations reject | PASS | loud parse failures |
| ADM-4 | Unknown values warn | PASS | family seam demonstrated (X7A02) |
| ADM-5 | Admission outcome observable | PASS | redacted domain; endpoint/collection values absent |
| CON-1 | Configuration reaches provider | PASS | live declaration `top_k` consumption |
| CON-2 | Consumed key demonstrated | PASS | `top_k` |
| CON-3 | Behavioural change demonstrated | PASS | top_k=1 → 1 entry; top_k=3 → 3 entries (same live collection) |
| CON-4 | Provenance visible | PASS | declaration-origin log line |
| CON-5 | Consumed-or-disclosed honoured | PASS | `top_k` declared optional + disclosed |
| EXE-1 | Write validated | PASS | live vector upsert; collection created on first write |
| EXE-2 | Read validated | PASS | payload round-trip |
| EXE-3 | Retrieval validated | PASS | real vector search — semantically nearest entry ranked first; `filters.source` server-side payload filter |
| EXE-4 | Persistence validated | PASS | fresh client reads same collection |
| EXE-5 | Mutation validated | PASS | same-id upsert overwrite |
| DOC-1 | Blueprint completed | PASS | `docs/providers/memory_qdrant.md` |
| DOC-2 | Consumed keys documented | PASS | endpoint/collection/vector_size/top_k/source |
| DOC-3 | Ignored keys documented | PASS | carried-not-filtered disclosure |
| DOC-4 | Defaults documented | PASS | vector_size 4, top_k 10 |
| DOC-5 | Validation evidence recorded | PASS | E:8A live evidence |

Result: **75/75 matrix cells PASS across the three reference providers.**
