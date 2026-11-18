# ECOS-E:8D — Execution Persistence Report (INV-8D-2)

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Execution Persistence Report (D-3; PER-1; INV-8D-2)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: AP-10 (persistent execution memory, if adopted, remains
Execution Memory facilities), ADR-0108 (ExecutionMemoryAdapter;
runtime-owned, execution-bound, private), ADR-0110 (boundary owns
persistence and restoration), ADR-0111 (dual identity carriage via
`MemoryEntry.metadata`), E:8C inheritance (execution-private
persistence namespaces key on execution-unique identity and remain
outside L-2 shared space names), code evidence: no serialization of
`ExecutionContext` (no `to_dict`/serialize/pickle in
`runtime/context.py`); `memory_state` never flushed anywhere
(`memory/runtime.py` L122–161; `persistent_queue` stub never drained,
L141–148); repo-wide negative evidence for hibernate/snapshot/
checkpoint/recover/restore/resume touching memory.

---

## Determination (D-3 / INV-8D-2)

**Persistent Execution Memory is adopted as a first-class architectural
concept — as an Execution Memory facility persisted through Provider
Memory substrates, never as Provider Memory itself** (AP-10; C-5).
Concretely, the adopted concept set is:

1. **Execution Snapshots** — point-in-time capture of an execution's
   memory-facing state (the `memory_state` entries buffer and Family A
   scope-store records), taken by the Memory Boundary.
2. **Execution Recovery / Restoration** — reconstruction of an
   execution's memory-facing state from a snapshot or from persisted
   execution records, via the boundary's restoration responsibility
   (ADR-0110).
3. **Execution Hibernation** — a governed suspension in which the
   execution's memory-facing state is fully persisted and the
   execution ceases to run; resumption restores state under the same
   execution-unique identity.
4. **PersistentExecutionMemory** — the named facility that implements
   the above; an Execution Memory facility (ADR-0108 contract),
   surfaced to providers only through the boundary.

## What is persisted

- The execution's **memory-facing state only**: the `memory_state`
  entries buffer (including the currently-stubbed
  `persistent_queue` contents, whose disposition this report
  supersedes) and the Family A scope-store records the execution owns.
- Identity carriage per ADR-0111: execution-unique identity
  (`request_id`) and replay-deterministic identity (`correlation_id`)
  in `MemoryEntry.metadata`, applied by the boundary at persist time.
- **Never persisted:** other executions' state (C-1 isolation);
  redacted or sensitive values (redaction precedes persistence — the
  governance enforcer's redaction model, `memory_governance.py`
  L141–153, applies at capture); governance metadata that would
  bypass re-validation (restored state re-enters through governance —
  restoration grants no governance amnesty); non-memory runtime
  objects (registry objects, personas, providers re-hydrate from
  declarations and the lineage envelope, consistent with the existing
  replay hydration model, `runtime/envelope.py` L430–520).

## How it is restored

- Restoration is boundary-owned (ADR-0110): the boundary resolves the
  execution-private namespace, retrieves persisted records, and
  re-populates the execution's memory-facing state.
- **Execution-private namespaces key on execution-unique identity and
  sit outside L-2 shared space names** (E:8C inheritance; namespace
  report L41–45) — an execution's persisted private memory is never a
  shareable space and never enters the S-1…S-5 hierarchy.
- Restored records pass governance re-validation before becoming
  operation-visible.

## Identities used

- **Execution-unique identity** keys the private facility: it names
  whose state this is, scopes isolation, and drives restoration of
  *that specific* execution (hibernate/resume semantics).
- **Replay-deterministic identity** is carried but does not key the
  private facility: it enables replay-scoped *selection* of
  equivalent-run memory from provider surfaces (Replay Model
  Assessment), not private-state restoration.
- This allocation satisfies ADR-0111's semantic rule: execution-distinct
  facilities (isolation, restore) key on the execution-unique identity;
  replay-scoped facilities key on the deterministic identity.

## What survives what

- **Process restart:** survives only if persisted (facility adopted and
  invoked); today nothing survives (negative evidence).
- **Deployment restart:** same, with the additional constraint that the
  execution-private namespace's substrate partition (L-1) must be
  deployment-stable.
- **Replay:** does not restore private state (replay reconstructs
  equivalent memory by deterministic selection, not private-state
  resume — see Replay Model Assessment).
- **Hibernation:** full memory-facing state, by definition of the
  facility.

## Honest findings

1. **This is design adoption, not implementation.** No snapshot,
   hibernation, recovery, restore, or resume machinery exists in the
   codebase (repo-wide negative evidence). Implementation belongs to
   the post-E:8D implementation planning commissioned by the E:8C
   disposition, and any implementation commission.
2. **The `persistent_queue` stub is superseded by this design.**
   `memory_state["persistent_queue"]` accumulates and is never drained
   (`memory/runtime.py` L141–148, "Persistent mode is intentionally
   stubbed for now"); its backend write is the F-8A-1 mismatch site.
   The boundary-owned execution persistence facility is the design
   successor; the stub's disposition routes to implementation.
3. `request_id` is deliberately absent from the determinism contract
   context-scan whitelist (`runtime/determinism_contract.py` L485–490);
   execution-unique identity travels via ADR-0111 metadata carriage,
   not via context scans — no conflict, but implementers must not
   "fix" this by whitelisting `request_id`.

## Disposition

| Acceptance | Outcome |
|---|---|
| PER-1 Execution persistence assessed | Adopted as first-class Execution Memory facility through Provider Memory substrates (AP-10-compliant) |
| INV-8D-2 PersistentExecutionMemory assessed | Persisted surface, restoration path, identity allocation, and exclusions determined above; implementation routed |
