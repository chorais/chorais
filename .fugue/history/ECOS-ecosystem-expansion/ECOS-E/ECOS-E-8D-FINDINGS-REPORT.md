# ECOS-E:8D — Findings Report

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Final Determination (all acceptance matrices; INV-8D-1; INV-8D-3)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Consumes: Lifecycle Taxonomy Report; Retention Model Report; Execution
Persistence Report; Replay Model Assessment; Recovery Model Assessment;
Revocation & Deletion Report; Expiration & Reclamation Report;
Continuity Classes Report; ADR Impact Assessment; the ratified record
(APS-MEM-001, PF-MEM-001/002, ADR-0107…0111, E:8C topology model);
code evidence cited per report.

---

## Final Determination

Within the ratified memory architecture and topology model, memory
persists, recovers, replays, hibernates, expires and is reclaimed as
follows (advisory, for authority ratification via the recommended
ADR-0113):

1. **Lifecycle taxonomy:** four record states — Ephemeral, Persistent,
   Archived (reserved), Deleted — plus **Hibernated** admissible only
   as an Execution Memory facility state (AP-10). Transient rejected
   as an alias; Recovered/Restored are transitions, not states.
   Promotion, recovery, archival restore, and reclamation are
   boundary-owned transitions (ADR-0110); providers never initiate
   semantic transitions.
2. **Retention:** owner-declared per space (singular ownership, E:8C);
   S-1 long / S-2 scena-lifecycle / S-3 assembly-lifecycle / S-4
   explicit-only / S-5 long-or-permanent defaults; record-level
   `retention_hint` resolves within owner bounds (the inert declared
   surface becomes the carrier); boundary evaluates policy,
   substrates enact mechanics.
3. **Execution persistence (INV-8D-2): adopted.** Snapshots, recovery,
   hibernation, and PersistentExecutionMemory become first-class
   concepts as an Execution Memory facility persisted *through*
   Provider Memory; memory-facing state only; execution-private
   namespaces key on execution-unique identity outside L-2; restored
   state re-enters through governance; implementation routed to
   post-E:8D planning and E:8E realisation.
4. **Replay:** deterministic reconstruction by *selection*, never
   state duplication or private-state resume; replay-deterministic
   identity drives replay; execution-unique identity marks the
   replayed run as a new execution; memory replay is contingent on
   ADR-0111 carriage population (consumer E:8E); today's replay
   (envelope metadata reconstruction) is unchanged and excludes
   memory.
5. **Recovery:** Provider Memory is the sole authoritative source;
   restoration is boundary-owned; recovery is valid only with
   attribution + governance re-validation + valid space declaration +
   reachable substrate; never-persisted, unattributed (selectively),
   redacted, and deleted state is unrecoverable.
6. **Revocation ≠ Deletion ≠ Expiration.** Revocation withdraws access
   (operation-time governance enforcement; records persist);
   deletion destroys records with a deletion-*fact* provenance
   (attribution dies with the record; no content tombstone);
   expiration is automatic policy maturation (Persistent → Deleted or
   Archived). Reclamation is storage-level purge of policy-matured
   records with no semantic visibility.
7. **Expiry:** policy at the boundary, mechanics at the substrate;
   TTL is a mechanism, never a semantic model; no ambient TTL,
   eviction, permanence, or reclamation of live records; expiry
   inherits from the space by default, overridable within owner
   bounds; lifecycle policies are space-specific by default.
8. **Continuity classes (five, adopted as a derivation lattice):**
   Execution-Only ⊂ Restart-Survivable ⊂ Deployment-Survivable ⊆
   Permanent, with Replay-Survivable orthogonal (identity-carriage
   property). **No recognised surface is currently
   Replay-Survivable** — the class requires ADR-0111 carriage
   population, which no producer performs today.

## INV-8D-1 — What Survives (definitive matrix)

Current behaviour (today) and target behaviour (under the adopted
model, contingent on implementation):

| Memory surface | Execution End | Process Restart | Deployment Restart | Replay | Recovery | Archival Restore |
|---|---|---|---|---|---|---|
| `memory_state` entries buffer | lost | lost | lost | not reconstructed (execution-private, AP-4) | unrecoverable (never persisted) | n/a |
| `persistent_queue` stub | lost (never drained) | lost | lost | n/a | unrecoverable | n/a |
| Family A scope stores (short_term/long_term/persona/session) | lost (per-run backend, `run_chord.py` L666) | lost | lost | not reconstructed | today unrecoverable; **recoverable via execution-private facility once implemented** | n/a |
| SQLite provider records | survive | **survive** (demonstrated, E:8A EXE-4) | survive if `db_path` deployment-stable | not auto-replayed; selectable by deterministic identity once carriage populated | recoverable (attributed) / co-tenant (unattributed) | recoverable via archival restore |
| Redis provider records | survive | **conditional on server configuration** (capabilities: "configurable") | survive if endpoint stable | same as SQLite | same as SQLite | per declared expiry/eviction policy |
| Qdrant provider records | survive | **survive** (server-side durable) | survive if endpoint/collection stable | same as SQLite | same as SQLite | same as SQLite |
| Family B `in_memory` / `faiss` backends | lost | lost | lost | no | unrecoverable | n/a |
| Trace/provenance artefacts (`outputs/traces/`, trace events) | persist as run artefacts (hash-verified) | survive as artefacts | survive as artefacts | replay validates via envelope hashes | evidence about operations, **not** record contents | n/a |

**Every recognised memory surface is classified** (LIF-1…LIF-5, PER-1…PER-4,
DEL-1…DEL-4 satisfied across the deliverable set).

## INV-8D-3 — Replay Identity Semantics (full allocation)

Per ADR-0111's dual-identity model, E:8D allocates each identity to its
semantic purpose:

| Purpose | Governing identity | Rationale |
|---|---|---|
| **Restore** (execution-private facility resume) | Execution-unique (`request_id`) | The persisted facility belongs to one execution; resumption is execution-distinct (ADR-0111 semantic rule) |
| **Replay** (equivalent-run memory reconstruction) | Replay-deterministic (`correlation_id`) | Designed collisions are intended behaviour; selection is by lineage equivalence |
| **Attribution** (who produced this record) | Execution-unique; deterministic identity co-attributes the logical run-lineage | Distinguishes runs; supports lineage-scoped analysis |
| **Deletion** | Execution-unique for point deletion; deterministic identity enables lineage-scoped deletion (owner/governance-gated) | Both surfaces are valid; lineage deletion must be explicitly declared and governed |

Implementation notes recorded: the two live deterministic derivations
(builder content-derived uuid5, `runtime/context.py` L1112–1127;
bootstrap scena-derived `corr:{scena_id}`, `run_chord.py` L478–493)
are both valid but must be documented distinctly; `request_id` remains
excluded from the determinism-contract context-scan whitelist
(`determinism_contract.py` L485–490) by design — carriage travels via
ADR-0111 metadata, never context scans.

## Acceptance matrix

| Area | Items | Outcome |
|---|---|---|
| Lifecycle | LIF-1…LIF-5 | ✅ all determined (Lifecycle Taxonomy, Retention Model, Recovery Model, Replay Model Assessment) |
| Persistence | PER-1…PER-5 | ✅ all determined (Execution Persistence Report, Continuity Classes Report, Recovery Model Assessment; PER-5 recommendation = adopt boundary-owned execution persistence facility) |
| Deletion | DEL-1…DEL-5 | ✅ all determined (Revocation & Deletion Report, Expiration & Reclamation Report; DEL-5 recommendation = the revocation/deletion/expiration distinction with deletion-fact provenance) |
| Investigations | INV-1…INV-3 | ✅ all completed (survive matrix above; execution persistence report; identity allocation above) |
| ADR Impact | ADR-1…ADR-5 | ✅ all determined (ADR Impact Assessment; ADR-0113 recommended, candidate generation awaits authorisation) |

## Explicit non-scope honoured

No boundary implementation, protocol repair, provider modification,
F-8A-1 repair, or payload conversion (consumer E:8E); no topology,
taxonomy, ownership, visibility, or sharing changes (governed by
ADR-0112 / E:8C findings); no architecture reopening (governed by
ADR-0107…0111). No ADRs were modified. No code was changed.

## Honest findings

1. **The lifecycle model is design, not reality.** No TTL, eviction,
   expiry, retention enforcement, reclamation, snapshot, hibernation,
   recovery, restore, resume, tombstone, or deletion-audit machinery
   exists anywhere in the memory surfaces (repo-wide negative
   evidence). The model defines the target for post-E:8D
   implementation planning and E:8E realisation.
2. **Deletion machinery is the deepest present gap:** the canonical
   protocol has no delete; Redis/Qdrant have no deletion at all;
   `MemoryRuntime.delete_json` silently no-ops on backends lacking
   `delete_json` (`memory/memory_runtime.py` L379–383); SQLite
   `delete_json` deletes only the `memory_kv` twin while the
   provenance-rich `memory_entries` twin survives — divergence-on-
   delete recorded as an implementation constraint (consumer E:8E).
3. **Family A scope names over-claim.** `short_term`/`long_term`/
   `persona`/`session` imply distinct lifetimes; code gives all four
   identical execution-lifetime storage with no expiry
   (`runtime/memory_adapter.py` L68–113). Honest correction to earlier
   programme descriptions: the backend is constructed **per
   `run_chord_source` call** (function-local, `run_chord.py` L666),
   not process-global — within one run it is shared across stages;
   across runs it is fresh. This *strengthens* AP-4 isolation findings.
4. **Replay excludes memory entirely today.** The deterministic-
   selection replay model is contingent on ADR-0111 carriage being
   populated at promotion (consumer E:8E); until then replayed
   executions see only ambient co-tenant records (disclosed
   co-tenancy, E:8C).
5. **`retention_hint` and `persistent_queue` dispositions:** the inert
   `retention_hint (short|medium|long)` surface is confirmed as
   consume-as-carrier in this design; the never-drained
   `persistent_queue` stub is superseded by the boundary-owned
   execution persistence facility. Both dispositions route to
   implementation; neither is repaired here (non-scope).
6. **`datetime.now()` writeback timestamps are nondeterministic**
   (`memory/runtime.py` L136) — excluded from determinism and
   expiry-policy evaluation roles; attribution metadata only.
7. No tests were run and no new code was executed (design work unit);
   evidence is record synthesis plus code verification (paths/lines
   cited per report).

## Successor inheritance

- **ECOS-E:8E** inherits: the lifecycle semantics as implementation
  constraints for boundary realisation (promotion with retention-class
  resolution, restoration with governance re-validation, deletion-fact
  provenance, deletion machinery completion incl. the silent-no-op and
  SQLite divergence constraints, ADR-0111 carriage population enabling
  Replay-Survivable class, `retention_hint` carrier realisation,
  `persistent_queue` stub replacement); the F-8A-1 and payload-divergence
  repair constraints unchanged (boundary translation, metadata
  carriage, providers never execution-aware).
- **ECOS-E:9** inherits: continuity classes as negotiable substrate
  capabilities (Restart-Survivable conditional classifications — e.g.
  Redis server configuration — become capability negotiation facts).
- **ECOS-E:10** inherits: continuity classes and the policy/mechanics
  split as substrate versioning/evolution constraints (substrate
  upgrades must preserve declared retention classes and identity
  carriage).
- **Post-E:8D implementation planning** (per the E:8C disposition
  deferral order) receives the complete lifecycle model as its primary
  input, alongside the ratified topology (ADR-0112) and architecture
  (ADR-0107…0111).
- **ADR-0113** (recommended) receives the unified lifecycle model upon
  authority authorisation of candidate generation.

## Contract state

Unchanged: CED-15/17 Remain Open; AE-7 Remain Open (consumer E:8E);
PR-2 escalation candidate retained; F-8A-1 RECORDED (consumer E:8E);
CR-002/CR-005 ROUTED. Awaiting: E:8D authority closure; ADR-0113
candidate production decision (if authorised); **ECOS-E:8E commission**
(next in sequence) — not self-created.
