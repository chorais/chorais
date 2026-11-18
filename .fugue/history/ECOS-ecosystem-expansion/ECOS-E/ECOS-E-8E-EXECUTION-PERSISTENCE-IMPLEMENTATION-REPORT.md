# ECOS-E:8E — Execution Persistence Implementation Report

Tranche: ECOS-E:8E — Area E8E-5 (Execution Persistence Facility) — PER-1…3, PER-5
Status: Advisory — awaiting authority closure
Normative authority: ADR-0108 (ExecutionMemoryAdapter); ADR-0110; ADR-0112/0113; AP-10

## 1. Current state (evidence)

- Nothing survives execution end: `ExecutionContext.memory_state` is a
  plain dict buffer (context.py L475), deep-copied on clone (L546), never
  flushed; `ExecutionContext` has no serialisation; the `persistent_queue`
  stub never drains (`memory/runtime.py` L143).
- Family A scope stores are function-local to `run_chord_source`
  (`run_chord.py` L661–672) — run-local, not even process-global (E:8D
  honest correction, accepted by authority).
- No snapshot/hibernate/recover/restore machinery exists repo-wide
  (E:8D negative evidence stands).

## 2. Determination (PER-1: execution persistence assessed — adopt)

**Adopt the E:8D-determined facility as an implementation target:**
`PersistentExecutionMemory` = snapshots + recovery + hibernation +
restoration, implemented as an **Execution Memory facility that persists
through Provider Memory** (C-7; ADR-0113 Principle 2). It is owned by the
runtime family, invoked via the Memory Boundary's persist/restore surface,
and never becomes a provider, registry participant, or space (C-8; ADR-0112
PF-MEM-002; AP-9).

## 3. What is persisted (PER-2: snapshot model assessed)

A snapshot is the execution's memory-facing state only (E:8D boundary):

1. **Family A scope stores** — the serialised `InMemoryBackend.data` dict
   (`runtime/memory_adapter.py` L68–113: scopes `short_term / long_term /
   persona / session`, each `{key: {key, value}}`).
2. **Execution buffer** — `ExecutionContext.memory_state` (`entries`,
   `defaults`; `persistent_queue` retired).
3. **Identity envelope** — `request_id` (snapshot identity), `scena_id`,
   persona identity, build counter (for trace continuity).
4. **Governance fingerprint** — the `governanceMetadata` memory policy
   surface active at snapshot time (scope permissions, retention flag,
   redaction map) so restore can re-validate against policy drift.

Explicitly excluded: provider-side state beyond what promotion already
persisted; observation/trace surfaces (they have their own machinery);
non-memory execution state (payloads, envelopes — replay machinery owns
those).

## 4. Where it is persisted

Through the boundary into an **execution-private L-1 substrate partition**
outside the L-2 shared space names (ADR-0113 Principle 2; ADR-0112
namespace model):

- Namespace derivation: `exec-privileged:{request_id}` — keyed on the
  execution-unique identity (execution-private, unshareable by
  construction; never an L-2 space).
- Storage mechanics: `MemoryRuntime.write_json(namespace, key, value)`
  (`memory_runtime.py` L209–250) against the declared durable provider
  (SQLite default; Redis/Qdrant per declaration) — provider mechanics
  (durability, keys, tables) remain provider-owned (C-6).
- One snapshot = one `write_json` record (`memory_state` + scope stores +
  identity envelope as the value document), keyed
  `{namespace}:{snapshot_key}`.

## 5. How it is restored (PER-3: recovery path assessed)

1. **Source:** the execution-private namespace records — the sole
   authoritative source for private-state restoration is the persisted
   snapshot itself; provider space records are the authoritative source for
   *shared* visibility (ADR-0113 Principle 4 — recovery validity requires
   attribution, governance validation, valid space, reachable substrate).
2. **Boundary-owned restoration:** `MemoryBoundary.restore_snapshot()`
   validates attribution (`chorais.request_id` present and matching the
   restoring execution or an authorised claimant), re-applies governance
   (the snapshot's governance fingerprint is re-validated against current
   `DefaultMemoryGovernanceEnforcer` policy — `runtime/memory_governance.py`
   L61–127 — including scope allow/deny and retention flag rules), checks
   substrate reachability, then rehydrates the scope stores and buffer.
3. **Failure posture:** restore failure is governance-surfaced
   (`runtime.policy.*` errors), never silent (contrast: today's
   `MemoryRuntime.delete_json` silent no-op, `memory_runtime.py` L379–383).
4. **Hibernation** = snapshot + execution-end without teardown; **restore**
   = rehydration into a fresh execution under a *new* `request_id` with the
   prior snapshot recorded as provenance — identity allocation per ADR-0113
   Principle 10: restore keys on execution-unique identity, and the restored
   execution is a new execution (replay identity rules do not apply to
   hibernation resume — that is reconstruction, not resurrection).

## 6. Persistence strategy (PER-5)

- Trigger points: explicit hibernate/restore API; optional checkpoint after
  stage completion (policy-gated, off by default).
- Retention: snapshot records are owner-declared retention
  (`retention_hint` stamped at persist; see Retention Enforcement report)
  — execution-private records are subject to reclamation like any record.
- Replay interaction: replay does NOT restore snapshots (ADR-0113 Principle
  3); replay uses deterministic-identity selection over promoted records.
  Snapshots serve recovery/hibernation only.
- Compliance: C-7 honoured (persists *through* Provider Memory); C-1
  honoured (execution-private namespace is unshareable); C-8 honoured (no
  provider is aware of executions; providers see JSON documents).
