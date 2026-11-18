# ECOS-E:8D — Replay Model Assessment

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Replay Model Assessment (D-4; LIF-5)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0111 (dual identity carriage; deterministic identity
accepts designed collisions; execution-unique identity distinguishes
runs), ADR-0110 (boundary owns Replay Support), E:8C namespace model
(L-2 space names replay-stable; execution-unique segments excluded from
shared space names), code evidence: replay today is lineage-envelope
metadata reconstruction — `hydrate_replay` reuses all metadata and
re-hydrates only ephemeral registry objects, and does **not**
re-execute stages or reconstruct memory (`cli/runtime_cli.py` L377–393;
`runtime/envelope.py` L430–520, `# REUSE`/`# NEW` annotations);
memory is absent from replay input and output; four further "replay"
surfaces (test-runner determinism hashing, debugger trace alignment,
Replay Inspector envelope comparison, IR replay_metadata RPL-1…8) all
exclude memory contents.

---

## What constitutes replay (D-4)

**Replay is deterministic reconstruction of an execution's
identity-equivalent state from declared and recorded determinism
surfaces** — not re-execution-with-recollection. The ratified replay
substrate (lineage envelope + eligibility hashes + `hydrate_replay`)
reconstructs envelope identity, determinism hashes, lineage, and
governance metadata, and re-hydrates ephemeral objects. This
determination extends, without altering, that meaning: **replay of
memory is reconstruction by deterministic selection, never by state
duplication or private-state resume.**

## What is reconstructed

- **Reconstructed today (existing behaviour, unchanged by E:8D):**
  envelope metadata, resolution/determinism hashes, lineage chain,
  governance posture; ephemeral registry objects (providers, persona,
  safety, resources).
- **Reconstructed under this model (design target, contingent on
  ADR-0111 carriage implementation — consumer E:8E):**
  execution-visible provider memory is reconstructed *by selection* —
  records carrying the replay-deterministic identity of the replayed
  run-lineage are re-associated into the replayed execution's view
  through the boundary. Provider records are not copied, restored into
  a private facility, or rewritten.

## What remains identical / what remains distinct

| Aspect | Identical across replay | Distinct per replay |
|---|---|---|
| Envelope metadata, determinism hashes, lineage | ✓ (REUSE semantics, `envelope.py` L486–518) | — |
| Declared configuration and L-2 space names | ✓ (replay-stable by E:8C derivation from declared construct identities) | — |
| Replay-deterministic identity | ✓ — designed collision is intended behaviour (ADR-0111) | — |
| Execution-unique identity | — | ✓ — each replayed run receives a fresh `request_id`; the replayed run is a *new* execution |
| In-context buffer state (`memory_state`) | — | ✓ — execution-private, never reconstructed (AP-4; execution persistence report) |
| Wall-clock timestamps | — | ✓ — `memory_writeback` stamps `datetime.now()` (`memory/runtime.py` L136); timestamps are attribution metadata, never determinism inputs |
| Attribution of the replayed run | — | ✓ — the replayed run attributes its own writes under its own execution-unique identity |

## Which identity governs replay (INV-8D-3, replay portion)

- **Replay-deterministic identity drives replay**: selection and
  reconstruction of equivalent-run memory are keyed on
  `correlation_id` (or the declared deterministic derivation). The two
  live derivations — builder content-derived uuid5
  (`runtime/context.py` L1112–1127) and bootstrap scena-derived
  `corr:{scena_id}` (`chord/bootstrap/run_chord.py` L478–493) — are
  both deterministic; their distinct derivations must be documented in
  the implementation so consumers know which lineage a record belongs
  to.
- **Execution-unique identity does not drive replay**: it distinguishes
  the replayed run as a new execution (attribution of the replayed
  run's own writes; isolation of its private facility).

## Replay–memory interaction rules

1. A replayed execution may **read** provider memory by
   deterministic-identity selection (governance-checked, per E:8C
   operation-time governance).
2. A replayed execution does **not** inherit, claim, or resume the
   original run's private memory state (AP-4; the original run's
   buffer died with it unless execution persistence was invoked — and
   even then, restoration keys on that run's execution-unique identity,
   not on replay).
3. Replay never mutates the records it reconstructs from; writes by the
   replayed run are new attributed records.
4. Record timestamps play no determinism role (see table above).

## Honest findings

1. **Replay today excludes memory entirely** — the deterministic
   selection model is a design target requiring ADR-0111 carriage to
   be populated at promotion (consumer E:8E). Until then, replayed
   executions see whatever co-tenant records the substrate returns
   (disclosed co-tenancy, E:8C) — unattributed and non-selectable.
2. **The test-runner "replay" surface is a determinism hash stub**
   (`chord/test_runner/replay_validator.py` L21–32, explicit TODO);
   no conflict with this model, but it is not a memory replay path.
3. No code was changed and no tests were run (design work unit).

## Disposition

| Acceptance | Outcome |
|---|---|
| LIF-5 Replay model assessed | Deterministic reconstruction by selection; identity allocation determined; interaction rules adopted |
| INV-8D-3 (replay portion) | Replay-deterministic identity drives replay; execution-unique identity distinguishes the replayed run |
