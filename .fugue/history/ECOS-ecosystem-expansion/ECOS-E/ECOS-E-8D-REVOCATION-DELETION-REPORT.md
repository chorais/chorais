# ECOS-E:8D — Revocation & Deletion Report

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Revocation & Deletion Report (D-6; DEL-1, DEL-2)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: E:8C determination that runtime revocation/eviction is
lifecycle-owned (E:8C Findings successor inheritance); E:8C sharing
model (explicit, owner-declared, grant-based, revocable by declaration
revision); ADR-0111 (attribution via metadata carriage), code evidence:
no grant/revoke/ACL machinery on any memory surface (repo-wide
negative evidence); delete exists only as governed scope/key deletion
on Family A (`runtime/stage_executor.py` L679–699,
`runtime/memory_adapter.py` L221–243) and as an off-protocol
duck-typed `delete_json` on sqlite/in_memory/faiss
(`memory/memory_runtime.py` L366–403 silently no-ops on backends
lacking it); Redis and Qdrant have no deletion at all; no tombstones,
no delete audit, no soft-delete anywhere.

---

## The three acts distinguished (D-6)

**Revocation, deletion, and expiration are distinct acts and must not
be conflated:**

| Act | Meaning | What changes | Who may act |
|---|---|---|---|
| **Revocation** | Withdrawal of *access* — a grant is removed | The record persists unchanged; principals lose the ability to access it; future operations fail governance | Space owner, by declaration revision (E:8C sharing model) |
| **Deletion** | Destruction of a *record* | The record and its stored attribution are removed from the surface; a deletion fact enters provenance | Owner (directly); granted principals within grant scope, governance-checked |
| **Expiration** | Policy-driven *automatic* transition | Persistent → Deleted (or Persistent → Archived) when the declared retention policy matures | No actor — the declared policy matures; evaluated at the boundary, mechanics at the substrate (D-7) |

**Runtime meaning of revocation (E:8C-inherited, now determined):**
revocation is enforced at **operation time** — a revoked principal's
subsequent reads/writes fail governance with the accepted FC-004 error
vocabulary; already-observable historical operations are not rewritten.
Revocation never deletes records; deleting a grant is not deleting
memory. This closes the E:8C hand-off: revocation's runtime meaning is
operation-time governance enforcement, and its *policy* lifecycle
(creation/withdrawal of grants) remains declaration-time (E:8C).

## Can records be reclaimed?

**Yes — reclamation is the storage-level consequence of deletion,
expiration, or archival policy** (see Expiration & Reclamation Report
for the mechanics split). Reclamation purges storage occupied by
Deleted/Expired/Archived-per-policy records; it has no semantic
visibility and confers no access. Reclamation is performed by
substrate mechanics or boundary-orchestrated policy, never by ambient
substrate initiative on semantically-live records — an ambient reclaim
of a live Persistent record would violate the owner's declared
retention class.

## Can attribution survive deletion?

**No — attribution does not survive as a queryable record.** Today's
deletion is a hard row removal destroying `metadata_json` (including
provenance) with the record (`sqlite_memory.py` L152–158), with no
tombstone or audit anywhere (negative evidence). The adopted model:

1. **Deleted records take their attribution with them.** There is no
   post-deletion record surface; a deleted record is deleted.
2. **A deletion *fact* survives** in provenance surfaces: the adopted
   design requires a deletion-event provenance entry (actor identity,
   target record identity per ADR-0111 carriage, timestamp, operation
   surface) recorded outside the record — attesting that deletion
   occurred, never reconstructing content. This is tombstone-lite:
   deletion accountability without undeleted data.
3. **Operation-level provenance already exists** as the pattern to
   extend (trace events `stage_executor.py` L819–826;
   `MemoryRuntime._provenance` on delete results,
   `memory/memory_runtime.py` L397–403) — but both are transient
   in-flight surfaces today, not durable deletion ledgers.

## Delete machinery reality (implementation gap recorded)

- The canonical `MemoryBackend` protocol has **no delete** — only
  `embed/retrieve/score/write/capabilities` (`memory/backend.py`
  L57–183); conformance checks five methods (`backend.py` L189–206).
- Redis and Qdrant implement **no deletion of any kind**;
  `MemoryRuntime.delete_json` silently reports `deleted = False` on
  backends lacking `delete_json` (`memory/memory_runtime.py` L379–383)
  — a silent no-op that this model classifies as a defect surface
  against the adopted deletion semantics (routing: implementation,
  consumer E:8E; not repaired here per non-scope).
- SQLite `delete_json` deletes only the `memory_kv` twin; the
  provenance-rich `memory_entries` row survives — a divergence-on-
  delete between the two storage records of one backend
  (`sqlite_memory.py` L152–158 vs L160–171). Recorded as an
  implementation constraint for E:8E.
- Family A deletion is complete end-to-end and governance-checked
  (`memory_governance.py` L89–90 requires non-empty key; operation
  permissions and rate limits apply to delete) — the strongest existing
  deletion surface, but it deletes volatile scope-store entries only.

## Disposition

| Acceptance | Outcome |
|---|---|
| DEL-1 Revocation model assessed | Revocation = access withdrawal, operation-time enforced, declaration-time policy; never deletes records |
| DEL-2 Deletion model assessed | Record destruction with deletion-fact provenance; attribution dies with the record; machinery gaps recorded for E:8E |
