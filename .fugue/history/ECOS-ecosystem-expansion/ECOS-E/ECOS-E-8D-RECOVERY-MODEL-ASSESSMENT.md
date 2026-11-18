# ECOS-E:8D — Recovery Model Assessment

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Recovery Model Assessment (D-5; PER-3)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107 (layer separation), ADR-0110 (boundary owns
Restoration), ADR-0111 (identity carriage; unattributed records cannot
be scoped), E:8C topology, code evidence: the only durable sources in
the system are Family B substrates themselves (SQLite file — survives
restart by re-open, `memory/backends/sqlite_memory.py` L18–22, L87;
Redis server — `capabilities()` reports persistence "configurable",
`redis_memory.py` L131; Qdrant server — "durable", `qdrant_memory.py`
L160); no recovery/restore path reads persisted memory anywhere
(repo-wide negative evidence); the closest recovery-shaped artefacts
are the lineage envelope (metadata hashes) and trace artefacts
(`outputs/traces/`, trace-hash-verified, `cli/cognition_integration.py`
L361–380) — neither carries memory record contents.

---

## What can be recovered (D-5)

| Memory surface | Recoverable? | Source |
|---|---|---|
| Provider records (SQLite/Redis/Qdrant, attributed) | **Yes** — via boundary restoration | The substrate holding the record, within its declared space (L-2/L-1 resolution) |
| Provider records (unattributed, co-tenant) | Only as disclosed co-tenancy — readable, not attributable, not selectively recoverable | Substrate co-tenancy (E:8C transitional reality) |
| Archived records (once the archived state is implemented) | Yes — via explicit archival restore | Archive surface per D-7 |
| Family A scope stores / `memory_state` buffer | **Only if execution persistence was invoked** (Execution Persistence Report) | Execution-private persisted facility; otherwise unrecoverable |
| Ephemeral Family B backends (`in_memory`, `faiss`) | **No** — volatile by construction | — |
| Deleted records | **No** (see Revocation & Deletion Report; deletion-event provenance attests the fact, not the content) | — |

## What cannot be recovered — and why

1. **Never-persisted state**: execution buffers and Family A scope
   stores die with the execution unless the execution persistence
   facility persisted them; no code today persists them (negative
   evidence).
2. **Unattributed records cannot be *selectively* recovered**: without
   ADR-0111 carriage, a record cannot be proven to belong to a given
   execution, run-lineage, or space — recovery of "this execution's
   memory" is undefined for unattributed records. They remain ambient
   co-tenant data.
3. **Redacted/sensitive values**: redaction precedes persistence (see
   Execution Persistence Report); the redacted form is what persists,
   and the cleartext is not recoverable from memory surfaces.
4. **Deleted records**: deletion destroys the record and its stored
   attribution (today even literally — SQLite `delete_json` removes
   the `memory_kv` row including `metadata_json`,
   `sqlite_memory.py` L152–158); no tombstone or content-retaining
   audit exists.

## The recovery source and authority

- **Provider Memory is the sole authoritative recovery source.** Family
  A is never authoritative: its stores are volatile working state, and
  its persisted forms (execution-private facilities) are themselves
  recovered *from* provider substrates through the boundary (AP-10:
  persistent execution memory remains an Execution Memory facility
  that persists *through* Provider Memory).
- **Trace/provenance artefacts are evidence about operations, not
  recovery sources for record contents.** Run traces
  (`outputs/traces/`, hash-verified) and trace events attest that
  operations occurred; they do not carry retrievable memory payloads
  and do not substitute for substrate recovery.
- **The boundary owns restoration** (ADR-0110): recovery is performed
  by the boundary resolving namespace/space, retrieving records, and
  re-populating the target view — never by providers reaching into
  execution state, and never by executions mounting provider internals
  (C-3, C-4).

## When recovery is valid

Recovery of a record set is valid only when **all** of the following
hold:

1. **Attribution** — records carry ADR-0111 identity carriage, or the
   recovery is explicitly declared as co-tenant (unattributed) access
   within a granted space.
2. **Governance** — restored state re-enters through governance
   re-validation (restoration grants no amnesty; visibility and
   operation-time controls apply as for any read).
3. **Space validity** — the target space declaration still exists
   (revocation of the space declaration ends recoverability through
   that space; see Revocation & Deletion Report).
4. **Substrate availability** — the substrate partition (L-1) is
   reachable; deployment-stability of the partition is a continuity
   property (see Continuity Classes Report).

## Honest findings

1. **No recovery path exists in code today**; this model defines the
   target semantics that boundary implementation (E:8E) and the
   post-E:8D implementation planning will realise.
2. **Redis server-restart durability is substrate-configuration
   dependent** and deliberately unassessed at provider level
   (`redis_memory.py` L21–25 defers to E:8D): this model classifies
   Redis as Restart-Survivable *conditional on substrate
   configuration* — a continuity distinction, not a semantic one (see
   Continuity Classes Report).
3. The E:8A-validated restart durability of SQLite (new backend
   instance over the same file, `tests/unit/test_ecose8a_reference_memory_providers.py`
   L458–475) is the only restart-survival behaviour demonstrated end
   to date.

## Disposition

| Acceptance | Outcome |
|---|---|
| LIF-4 Recovery model assessed | Recovery sources, authority, validity conditions, and unrecoverable classes determined |
| PER-3 Recovery behaviour assessed | Provider Memory sole authoritative source; boundary-owned restoration; governance re-validation on restore |
