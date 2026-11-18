# ECOS-E:8E — Namespace Enforcement Report

Tranche: ECOS-E:8E — Area E8E-8 (Namespace & Composition Enforcement)
Status: Advisory — awaiting authority closure
Normative authority: ADR-0112 (three-layer namespace, Compose Never Conflate); ADR-0113 Principle 2

## 1. Current state (evidence)

- **One namespace convention exists:** `build_persona_namespace(persona_id,
  scope)` → `"persona:{persona_id}:{scoped}"` (`chorais/memory/adapter.py`
  L121–127), applied by `MemoryRuntime` JSON ops.
- **Backend partitioning is heterogeneous:**
  - InMemory / SQLite / FAISS: namespace as metadata field / column /
    dict bucket (SQLite: `memory_kv` composite PK `(namespace, key)`,
    `backends/sqlite_memory.py` L175–182; FAISS: per-namespace shards).
  - Redis: key-prefix partitioning only (`{prefix}:entry:{id}` +
    `{prefix}:index` zset, `redis_memory.py` L136–140) — no namespace
    column.
  - Qdrant: partitioning is per-collection only; no cross-collection
    namespace query (`qdrant_memory.py` L41–43, L120–149).
- **Namespace-filter gap:** SQLite/Redis/Qdrant `retrieve()` honour only a
  `source` filter — a `namespace` filter (used by the `read_json` fallback,
  `memory_runtime.py` L265–275) is **ignored** by those three backends.
  Namespace-scoped retrieval is therefore not enforced on the durable
  network/durable-SQL substrates today.
- **Entry-id conventions already trend toward namespace-scoping:**
  `MemoryRuntime._to_entry_for_write` builds `id=f"{namespace}:{key}"`
  (`memory_runtime.py` L426–443); FAISS reconstructs ids the same way.
  This is the E:8C-designated resolution direction for the P-B2
  cross-execution overwrite surface.
- **Declarations carry no namespace field:** entries are
  `{"provider": <name>, "config": <mapping>}` (`context.py` L409–413);
  `namespace="workspace"` is a registry admission parameter
  (`registry.py` L66–81).
- **Family A scope vocabulary is fixed:** `short_term / long_term / persona
  / session` seeded in `InMemoryBackend.__post_init__`
  (`runtime/memory_adapter.py` L74–79) — the L-3 layer, already enforced by
  `_check_scope` + governance scope permissions (`memory_governance.py`
  L74–85).

## 2. Determinations — the three layers

**L-1 Substrate Partition (declaration config).** Realised as today's
FC-003B declaration pathway: provider selection + hydrated config per alias
(`_memory_declaration_config`, `memory/runtime.py` L302–332). Recommendation
(implementation detail, not ADR change): declarations may optionally carry a
`namespace` key consumed by the boundary to pin the L-1 partition
(collection/prefix/table-scope). Absent → provider default.

**L-2 Memory Space (derived from declared construct identities).** Space
names derive deterministically from construct identity, extending the
existing `build_persona_namespace` pattern to the five ADR-0112 space kinds:

| Space | L-2 name derivation |
|---|---|
| S-1 Persona | `persona:{persona_id}` (existing convention) |
| S-2 Scena | `scena:{scena_id}` |
| S-3 Assembly | `assembly:{assembly_id}` |
| S-4 Shared Lane | `lane:{lane_name}@{owner}` |
| S-5 Global | `global:{deployment_scope}` |

Derivation inputs are registry-declared construct ids (uniqueness is what
makes L-2 collision-free — ADR-0112 risk note). Execution-unique segments
are **excluded** from L-2 (they live in the execution-private
`exec-privileged:{request_id}` partition — Execution Persistence report).

**L-3 Execution Scope (fixed Family A vocabulary).** Already implemented and
governed: scope permissions/denylists + per-scope operation permissions
(`memory_governance.py` L74–85). No change; L-3 never reaches providers
(ADR-0108 — scopes are Family A concepts; PF-MEM-002 — Execution Memory
contains scopes, not spaces).

**How namespace-scoped entry identifiers are enforced:** canonical entry ids
become `"{L2-space}:{key}"` (e.g. `persona:alice@1:preferences`), stamped by
the boundary at promotion and assumed by restore/delete/lineage operations.
This makes the P-B2 cross-execution overwrite surface structurally
unreachable for shared-space records (overwrites collide only within the
same space+key, never across executions in different identity segments) and
matches both existing id conventions.

## 3. Grants and composition

**How grants are evaluated:** visibility is declared and default-deny
(ADR-0112). Implementation: owner-declared grant lists attach to space
declarations (`grants: [{principal, access: read|write|observe}]`);
evaluation happens at the boundary (`restore`/`promote` consult the space's
grant table; ungoverned access remains prohibited). Family A-side, the
existing governance enforcer continues to gate scope operations; grant
resolution adds the Family B-side (provider-space) check the enforcer
cannot perform. Read/write remain operation-time; share/compose/declare are
declaration-time (E:8C governance determination).

**How composed views are materialised:** one-level composition (ADR-0112 —
spaces contain records, not spaces) is a declared view: a composition
declaration lists member spaces; materialisation is a **fan-in query** at
the boundary — per-member-space `retrieve` with the composition's filters,
results merged and attributed per source space (`metadata` carries the L-2
space name, so attribution survives composition). No nested storage; no
composition-of-composition (rejected, pending future evidence).

## 4. Backend enforcement repairs (required for L-2 to be real)

1. **Namespace filter honouring** — SQLite (`WHERE namespace = ?` via
   metadata), Redis (index entries carry namespace or keys embed it),
   Qdrant (payload FieldCondition on namespace): closes the gap where the
   `read_json` fallback's namespace filter is silently ignored.
2. **Redis namespace surface** — extend the index zset entries or a
   per-namespace set so namespace-scoped retrieval does not require scans.
3. **Qdrant space mapping** — one collection per L-2 space (or a mandatory
   namespace payload filter); deterministic mapping chosen at declaration
   admission.

## 5. Compliance

Compose Never Conflate honoured: L-1/L-2/L-3 remain distinct layers;
composition is a declared view over spaces; execution scopes never leak into
provider spaces; no ADR-0112 semantics are altered — this report implements
them.
