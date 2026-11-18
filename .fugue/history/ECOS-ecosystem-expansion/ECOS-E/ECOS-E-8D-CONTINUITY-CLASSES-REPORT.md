# ECOS-E:8D — Continuity Classes Report

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Continuity Classes Report (D-8; PER-4)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0111 (dual identity carriage), Lifecycle Taxonomy
(record states), Execution Persistence Report (execution-private
facility), Recovery Model Assessment (substrate as authoritative
source), code evidence: SQLite restart durability demonstrated
(`tests/unit/test_ecose8a_reference_memory_providers.py` L458–475);
Redis `capabilities()` persistence = "configurable"
(`redis_memory.py` L131); Qdrant "durable" (`qdrant_memory.py` L160);
`in_memory`/`faiss` volatile by construction; Family A stores volatile
per-run (`chord/bootstrap/run_chord.py` L666).

---

## Determination (D-8)

**The five candidate continuity classes are valid, and are adopted as a
classification lattice over records — not as new storage.** A record's
continuity class is *derived* from three declared/structural facts: its
substrate's durability, its identity carriage (ADR-0111), and its
retention declaration. No surface is *assigned* a class by fiat; class
follows from structure.

| Class | Meaning | Derivation condition |
|---|---|---|
| **Execution-Only** | Exists only within a live execution | Volatile surface + no persisted facility (`memory_state` buffer; Family A scope stores today) |
| **Restart-Survivable** | Record reachable after process restart | Durable substrate partition (L-1) re-openable across processes (SQLite file; Redis/Qdrant servers; execution-private facility once implemented) |
| **Replay-Survivable** | Record re-associable with a replay-equivalent run | Restart-Survivable **and** replay-deterministic identity present via ADR-0111 carriage |
| **Deployment-Survivable** | Record reachable after deployment transition | Restart-Survivable **and** substrate partition deployment-stable (externalised server endpoints, deployment-stable paths) |
| **Permanent** | Never expires by policy | Owner-declared permanent retention class (Retention Model Report; S-5 default candidate); no ambient permanence |

## Lattice relationships

- **Nesting:** Permanent ⊆ Deployment-Survivable ⊆
  Restart-Survivable (each is a subset of the prior — survival
  conditions accumulate).
- **Orthogonality:** Replay-Survivable is *not* nested in the survival
  chain — it is an identity-carriage property. A record can be
  Restart-Survivable but not Replay-Survivable (durable but
  unattributed — today's entire provider corpus), and the reverse
  combination is meaningless (replay requires the record to persist).
- **Execution-Only** is the base class of all volatile state.

## Classification of recognised surfaces (PER-4)

| Surface | Class today | Class under adopted model |
|---|---|---|
| `memory_state` entries buffer | Execution-Only | Execution-Only (upgradable to Restart-Survivable only via the execution persistence facility) |
| `persistent_queue` stub | Execution-Only (never drained) | Superseded by execution persistence facility |
| Family A scope stores (short_term/long_term/persona/session) | Execution-Only (per-run backend) | Execution-Only; Restart-Survivable via execution persistence facility (execution-private, outside L-2) |
| SQLite provider records | Restart-Survivable (demonstrated) | Restart-Survivable → Replay-Survivable once ADR-0111 carriage is populated |
| Redis provider records | Restart-Survivable *conditional on server configuration* (substrate-configurable durability) | Same conditional classification; the condition is a substrate capability fact, negotiable at E:9 (capability negotiation) |
| Qdrant provider records | Restart-Survivable / Deployment-Survivable when endpoint deployment-stable | Same |
| `in_memory` / `faiss` Family B backends | Execution-Only (volatile) | Execution-Only — durable-class substrates required for higher continuity |
| Trace/provenance artefacts (`outputs/traces/`) | Restart- and Deployment-Survivable (files) | Evidence surfaces, not memory records — excluded from memory continuity classification |

## Why continuity classes matter (downstream)

- **E:9 Capability Negotiation** consumes continuity classes as
  negotiable substrate capabilities: a consumer requiring
  Replay-Survivable memory selects substrates/declarations that
  satisfy the derivation conditions (durable substrate + identity
  carriage), not substrates that merely *claim* persistence.
- **Retention policy interacts with class:** Permanent is a retention
  declaration; Restart-Survivable is a substrate fact. A record's
  effective continuity is the conjunction — a Permanent declaration on
  a volatile substrate yields Execution-Only reality.
- **The E:8A comparison matrix's "Replay Support: TBD" entries** are
  resolved conceptually: replay support = Replay-Survivable class
  membership = durable substrate + ADR-0111 carriage. No provider
  currently attains it; all can, once carriage is populated at
  promotion (consumer E:8E).

## Honest findings

1. **No recognised surface is currently Replay-Survivable** — identity
   carriage is ratified but unpopulated (ADR-0111 implementation gap;
   negative evidence: no producer writes `request_id`/`correlation_id`
   into `MemoryEntry.metadata` today).
2. **Redis continuity is configuration-dependent** and deliberately
   unassessed at provider level (`redis_memory.py` L21–25 defers to
   E:8D): classified conditionally rather than provisionally; the
   condition is a deployment fact, not a code fact.
3. Design-only work unit; no code changed, no tests run.

## Disposition

| Acceptance | Outcome |
|---|---|
| PER-4 Continuity classes assessed | Five-class lattice adopted; derivation conditions determined; all recognised surfaces classified (today and target) |
