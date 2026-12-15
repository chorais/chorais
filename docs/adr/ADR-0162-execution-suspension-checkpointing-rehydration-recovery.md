# Execution Suspension, Checkpointing, Rehydration and Recovery Model
## ADR-0162 (Execution Recovery Model)

**Status:** ACCEPTED / ARCHITECTURALLY RATIFIED — IMPLEMENTATION PENDING
**Date:** 2026-12-15
**Category:** Runtime architecture — execution recovery, checkpointing, rehydration
**Supersedes:** none
**Depends On:** ADR-0113 (memory lifecycle, persistence and recovery model — P2/P3/P4/P9 consumed); ADR-0110 (memory boundary layer — boundary realisation consumed)
**Blocks:** none (future Runtime Resilience implementation commissions consume this ADR by reference)
**Origin:** authority-act — RATIFIED WITH CONDITIONS by `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01` (figurativelycthulhu, 2026-12-15), promoted under ADDENDUM ADR-0162-GOVERNANCE-01 through the CM-2/CM-4 lifecycle; promoted from candidate CAND-0162 (drafted under AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 + ADDENDUM WS3-D-H1; quality review AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01, ADR-D1..D10, classification READY FOR RATIFICATION; in-place quality-review revisions recorded 2026-12-15); Programme: Chorais MVP Execution Realisation, Tranche CHORAIS-MVP-ER-01; evidence deliverables H1-D1..H1-D8 in `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/`; review deliverables ADR-D1..D10 in `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01/`

**Authority ratification determinations (D-1..D-7, binding — disposition §§3–9):**

- **D-1 ADOPTED:** Option A — stage-boundary checkpointing as the minimum viable recovery model. Exclusions: no arbitrary mid-operation suspension, no general operation-boundary checkpointing, no replay-based recovery, no unrestricted concurrent execution recovery. Options B and C remain future architectural alternatives.
- **D-2 ADOPTED:** Execution-private, durable Provider-Memory-backed checkpoint persistence (through Provider Memory as an Execution Memory facility per ADR-0113 P2; SHALL NOT become ordinary Provider Memory records; reuse the authorised durable backend — prefer the existing opt-in SQLite-class implementation; reject configurations without a suitable durable substrate; derive continuity classification; existing continuity classes remain authoritative — no new class adopted merely because persistence exists). Retention/lifecycle policy (creation, replacement, expiry, deletion, recovery eligibility, storage cleanup) is specified by the successor commission before implementation.
- **D-3 ADOPTED:** `ExecutionIdentity` wiring; stable execution lineage, fresh `run_id` for the recovered run, explicit recovery-event attribution, correlation with the originating execution, preserved provenance and replay anchors. The `play_id` contract SHALL NOT be extended to represent recovery; recovery and replay remain distinct operations; no recovered run may be represented as an uninterrupted continuation of the original process.
- **D-4 ADOPTED WITH CONDITIONS:** dual-mechanism side-effect protection — tool-boundary idempotency identity `(execution_id, stage_id, invocation_index)` plus a bounded invocation journal distinguishing completed / interrupted / previously observed external effects / reconciliation-required / unsafe-to-repeat invocations. An idempotency key does not establish that an external tool honours idempotency: without an accepted idempotency contract or an authorised reconciliation mechanism, recovery SHALL fail explicitly or require separately authorised intervention rather than automatically repeat a potentially non-idempotent external operation. Mandatory key support across the general tool contract remains a reserved separate Authority determination; no frozen tool surface is modified by this ADR.
- **D-5 ADOPTED (EXCLUSION):** concurrent recovery EXCLUDED from minimum viability — checkpoint creation SHALL be refused while deferred parallel participants remain outstanding; the refusal is attributable; no partial participant state is a valid checkpoint; no incomplete join is represented as completed. Deferred-participant queue journalling is the preferred first bounded extension, requiring separate commissioning (participant reconstruction, join eligibility, cancellation state, late-result exclusion, timeout/freeze semantics, governance reauthorisation).
- **D-6 ADOPTED:** current-governance reauthorisation mandatory — recovered execution re-enters through existing governance mechanisms; previously granted permissions do not automatically remain valid; current policy re-evaluated; prior attributable resource consumption remains recorded; cumulative usage is NOT silently reset; remaining allowances reconciled against current policy; recovery fails closed where prior usage cannot be reliably established. Precise budget accounting (consumed operations, current limits, remaining allowances, recovery-attributable operations, exhaustion) is an implementation-design gate of the successor commission. No stored budget allocation is an enduring grant of authority.
- **D-7 ADOPTED:** Chorais Runtime Resilience successor tranche is the future commissioning destination. Recovery SHALL NOT be absorbed into WS3-D, WS-5 Persona Execution, WS-6 Cluster Cognition or ECOS-J Plugin Formalisation. RC-WS3D-1 remains OPEN, DEFERRED TO RUNTIME RESILIENCE COMMISSIONING (register R-24). The destination is established; the successor tranche itself is NOT opened — identifier, implementation scope and schedule require separate Authority commissioning.

**Binding safety principles (disposition §11):** REC-P1 persistence is not checkpointing · REC-P2 replay is not recovery · REC-P3 restart does not imply idempotence · REC-P4 rehydrated state confers no execution authority · REC-P5 external side effects must not be repeated without an accepted safety or reconciliation contract · REC-P6 incompatible checkpoints fail closed · REC-P7 recovered execution preserves attributable provenance · REC-P8 concurrent recovery must preserve participant identity and join eligibility before it can be authorised.

**Future acceptance baseline (disposition §12):** the REC-01..REC-14 test family (§14 below) and the REC-G1..G12 gates are adopted as the minimum future conformance baseline, together with the additional mandatory controls: rejection of incompatible schema versions; rejection of mismatched execution-plan digests; refusal when required provenance is missing; refusal when prior resource consumption cannot be established; refusal of unsafe non-idempotent invocation repetition; refusal of checkpointing with outstanding deferred participants; no disclosure of restricted checkpoint contents; no bypass of current governance. **These tests are specified, not demonstrated.**

> **Scope note (ratified).** This ADR establishes architectural authority only. It grants no permission to modify runtime code: no recovery implementation may begin without a separate Runtime Resilience commission (disposition §§13, 14). All implementation-relevant statements below are the ratified architecture, not implemented behaviour.

---

## 1. Context and problem statement

The canonical Chorais runtime (`chorais/runtime/`) has **no execution-level suspension,
checkpoint, rehydration or mid-stage recovery machinery**. The runtime loop
(`DefaultRuntimeLoop.run`, `chorais/runtime/runtime_loop.py:198–778`) unconditionally
resets mutable execution state on every entry
(`state.current_stage_id = entry_stage_id; state.stage_counter = 0; state.logical_time
= 0; state.terminated = False`, `runtime_loop.py:274–277`); all execution state lives
in an in-memory, mutable `RuntimeState` dataclass
(`chorais/runtime/runtime_classes.py:468–490`) that nothing persists outside the
process. A crash, suspension or process death therefore loses the entire execution:
mid-stage work, deferred parallel participants (`deferred_stage_ids` is a local
variable, `runtime_loop.py:291`), completed-stage knowledge, and accumulated outputs.

What does exist: deterministic replay producing identical event-id sequences
(`test_abs_12_replay_identical_event_ids`,
`chorais/tests/unit/test_ws3d_memory_absence_realisation.py:422–430`), which is
re-execution rather than restoration and is codified as *not* a recovery model by the
ratified ADR-0113 (Principle 3); durable memory via boundary-routed backends (opt-in
`SQLiteMemoryBackend`, `chorais/memory/backends/sqlite_memory.py:15–22`); and an
unwired execution-identity primitive (`ExecutionIdentity`,
`chorais/natos/execution_identity.py:24–38`, `from_existing()` L91–107 motivated for
resume but consumed by no recovery path).

The problem this candidate addresses: **what model should govern future execution-level
suspension, checkpointing, rehydration and recovery** — such that recovery composes
with (a) the existing replay/provenance model, (b) the ratified memory-lifecycle
architecture (ADR-0113), and (c) the runtime's governance and admission boundaries —
without being implemented or claimed under the current commission.

## 2. Existing runtime evidence (capability baseline)

Full inventory: H1-D1 (capability classification) and H1-D2 (state enumeration) in the
hardening work dir. Summary, with file:line evidence:

- **Loop and state.** `DefaultRuntimeLoop.run` (`runtime_loop.py:198–778`) executes a
  frozen transition graph with published `stage_execution_start`/`stage_execution_end`
  events (~L447, ~L503) and `transition_router.route()` (L580). `RuntimeState`
  (`runtime_classes.py:468–490`): `current_stage_id`, `logical_time`, `stage_counter`,
  `tool_invocation_counter`, `recursion_depth`, `accumulated_outputs`,
  `memory_deltas`, `stage_locals`, `terminated`. Reserved `accumulated_outputs` keys
  (`stage_executor.py:75–84, 94`): `_policy_state`, `__last_error__`, `__memory_ops__`,
  `__binding_error__`, `__tool_call_count__`, `__ws4_join_evidence__`,
  `__ws3b_join_results__`. No persistence/checkpoint notion exists in the loop.
- **Parallelism.** WS-4 deferred participants fork per-participant `RuntimeState`
  (`runtime_loop.py:1040–1049`), join via `ParallelCoordinator().join()` (L1086), merge
  into `state.accumulated_outputs` (L1124–1125); the deferral queue is process-local
  (L291). Join eligibility derives exclusively from coordinator evidence
  (`merge_order` / `decision.winner`, `stage_executor.py:87–94`).
- **Memory and governance.** Every memory operation passes
  `DefaultMemoryGovernanceEnforcer.validate_request`
  (`chorais/runtime/memory_adapter.py:245–262`); policy comes from per-execution
  `context.governanceMetadata` (`chorais/runtime/memory_governance.py:74–98`) with a
  per-stage budget `state.stage_locals["__memory_ops__"]` (L100–106). Governance
  context is per-execution, not stored in `RuntimeState`; `_policy_state` in
  `accumulated_outputs` is circuit-breaker state only (`stage_executor.py:3243–3284`).
  Durable memory is opt-in (`SQLiteMemoryBackend`, `sqlite_memory.py:15–22`;
  commit-per-write L87, L125).
- **Identity.** `ExecutionIdentity` (`natos/execution_identity.py:24–38`): hash-derived
  replay-stable `execution_id`, UUID `run_id`, per-replay `play_id`; `from_existing()`
  (L91–107) is unwired.
- **Replay.** Identical event-id determinism
  (`test_ws3d_memory_absence_realisation.py:422–430`; chains:
  `test_int_08_replay_identical_event_ids_with_chain`,
  `tests/unit/test_ws3c_interpolator_realisation.py:301`); digest chain binds the
  loop-entry state snapshot plus lossless transition records
  (`runtime_loop.py:280–282`, `_snapshot_runtime_state` L1514–1532,
  `_record_state_transition` L1534+).
- **Restart vocabulary (non-recovery).** `RuntimeAdmissibilityEngine.restart_from_stasis`
  (`chorais/runtime/admissibility.py:1324+`) is an audit-event-gated re-admission, not
  state restoration; `restart_chain` provenance schemas
  (`chorais/execution/canonical_registry_contract.py:149–159`) and `RestartEventChain`
  (`cli/runtime_cli.py`) operate on event/audit lineage.
- **Tool attribution.** `ToolInvocationRequest` (`runtime_classes.py:493–500`) carries
  `stage_id`, `invocation_index`, `call_kind`, `persona_id`; `tool_invocation` /
  `tool_result` events (`stage_executor.py:2078–2085, 2091–2098`). No idempotency key
  or dedup ledger exists; duplicate invocation after mid-stage crash is undetectable
  at runtime.

Capability classification (H1-D1): stage-boundary suspension **requires bounded
extension**; mid-stage interruption, partially-completed-stage restart and concurrent
participant recovery are **unsupported**; rehydration is **unsupported** for execution
state and **component-supported** for memory/identity; governance reauthorisation is
**contract-supported**.

## 3. Relevant accepted ADRs

- **ADR-0113 — Memory Lifecycle, Persistence and Recovery Model (RATIFIED,
  promoted to `docs/adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md`,
  ratified 2026-11-06).** This candidate **honours ADR-0113 and is constrained by it**:
  - **P2 (persistent execution memory):** "Execution Snapshots, Execution Recovery,
    Execution Restoration, Execution Hibernation, and PersistentExecutionMemory are
    valid Execution Memory facilities. These facilities persist **through** Provider
    Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private
    namespaces key on execution-unique identity outside L-2 shared space names;
    restored state re-enters through governance re-validation." Execution-level
    checkpointing under this candidate is an **Execution Memory facility** under P2 —
    pre-authorised in kind by ADR-0113, never a Provider Memory record.
  - **P3 (replay-not-resume):** replay is deterministic reconstruction by selection —
    never private-state resume, checkpoint resurrection or execution continuation.
    Realised at `chorais/memory/boundary.py` (doctrine L24–26; continuity classes
    L208–218 deliberately omit "Replay-Survivable"). Nothing in this candidate may
    overturn P3 for memory surfaces: memory state is never resurrected from a
    checkpoint; restored memory references re-enter only through the boundary.
    Rehydration under this candidate routes through the **P2 execution-facility path**,
    never through the replay path.
  - **P4 (governance-revalidated recovery source):** Provider Memory is the sole
    recovery source; boundary-owned recovery requires attribution, governance
    validation, valid space and reachable substrate. Any checkpoint persistence of
    execution state that touches memory must route through these paths.
  - **P9 (continuity classes):** the lattice Execution-Only ⊂ Restart-Survivable ⊂
    Deployment-Survivable ⊆ Permanent, with Replay-Survivable a distinct
    identity-carriage property. Continuity class "derives from substrate durability +
    identity carriage + retention declaration — never assigned by fiat"; a checkpoint
    facility under this candidate inherits its continuity class by derivation, and any
    new named class requires that derivation, not declaration.
  - Scope distinction: ADR-0113 governs **memory** surfaces (and, via P2, ratifies the
    *kind* of execution-memory facility this candidate details); this candidate
    addresses **execution-level** loop suspension/resumption of `RuntimeState` —
    when/how suspension occurs, checkpoint granularity and rehydration triggers, which
    no ratified ADR governs. Complementary, not superseding.
- **ADR-0160 — Tension Primitive (`docs/adr/ADR-0160-tension-primitive.md`):** the
  highest-numbered accepted corpus entry at allocation time (allocation evidence:
  H1-D4 §1). This candidate allocates the next corpus number under CM-1
  highest-existing-number discipline.
- Adjacent candidates noted (composition verified at the WS3-D ADR quality review,
  ADR-D7): **CAND-0144** (preservation/snapshot/backup — knowledge-estate preservation
  scope, distinguished; status *Candidate/Draft* with a 2026-11-12 readiness
  determination READY, promotion target ADR-0137 — it is a **candidate, not a ratified
  or proposed ADR**, and its Determination 2 classifies runtime state as Tier 4
  "transient; need not survive restart … never authoritative" within the *preservation*
  envelope; execution checkpoints under this candidate reconcile against that boundary
  via ADR-0113 P2, not via CAND-0144's preservation machinery), CAND-0111 (identity
  carriage — adjacent to REC-AD-04, consumed not replaced), CAND-0110 (memory boundary
  layer). Related federation lineage: **ED-15** ("Carry heterogeneous federation proof
  boundaries", `.fugue/future/future-concern-register.md` ~L406 — heterogeneous
  governed outcomes/recovery Unsupported) is federation-scoped and related but not
  equivalent; ED-15 is a **Mandatory Opening Constraint (TOC-ECOS-01) on joint
  federation claims** and this candidate neither consumes nor resolves it.

## 4. Decision drivers

1. **No recovery capability exists**, and crash-restart today silently loses execution
   state and can duplicate side effects (no persistent invocation record).
2. **Replay is not recovery** (REC-P2): identical-event-id re-execution cannot restore
   an interrupted execution's state, and full re-execution re-runs every side effect.
3. **ADR-0113 P3/P4 constraints** on memory surfaces must hold under any recovery model.
4. **Governance is per-request** (`memory_adapter.py:245–262`), making reauthorisation
   on resume natural — recovery must never bypass or short-circuit it.
5. **Minimum viability matters:** the stage boundary is the natural lowest-risk
   suspension locus; finer granularity carries materially higher cost and blast radius.
6. **Evidence discipline:** recovered executions must remain attributable in the
   provenance/evidence chain without breaking replay determinism for non-recovered runs.

## 5. Architectural options considered

Full comparison matrix: H1-D3 (work dir). Summary:

### Option A — Stage-boundary checkpointing (minimum viable)

Suspend only at stage boundaries; capture the complete `RuntimeState` (nine fields,
`runtime_classes.py:470–478`) including reserved `accumulated_outputs` keys
(`stage_executor.py:75–84, 94`) plus beyond-state needs (deferred-participant queue
`runtime_loop.py:291`, completed-stage ledger, execution identity, governance-context
reference, replay/digest anchors, plan binding — H1-D2 §4). Resume via a
reset-skipping, plan-validated loop entrypoint (today's reset at `runtime_loop.py:274–277`
becomes conditional). Interrupted stages restart from their beginning (REC-P3).

### Option B — Operation-boundary checkpointing

Suspend per tool invocation / memory operation inside a stage; requires partial-stage
capture of `stage_locals` and in-flight tool cursors that today are ephemeral, plus
mandatory per-operation idempotency. Highest fidelity, highest cost and blast radius
(touches `stage_executor.execute` internals).

### Option C — Replay-assisted recovery

No state checkpoint; recover by deterministic re-execution from the beginning to the
interruption point. Reuses replay machinery but re-runs all side effects and scales
poorly; arguably not recovery in the REC-P2 sense (no state continuation).

| Criterion | A — Stage-boundary | B — Operation-boundary | C — Replay-assisted |
|---|---|---|---|
| Complexity | Moderate | High | Low mechanically, high semantically |
| Reliability | Good | Fragile (informal mid-stage state) | High determinism, unsafe side effects |
| Determinism | Preserved (new lineage) | Preserved, more bookkeeping | Strongest (is replay) |
| Recovery granularity | Whole stages | Per-operation | Whole execution prefix |
| Storage | One checkpoint per boundary | Checkpoints + cursors | None (events only) |
| Governance | Re-derived per execution (ADR-0113 P4-compatible) | Same, higher frequency | Trivially preserved |
| Compatibility | Minimal loop change | Touches stage executor internals | Zero code, semantic-only |
| Implementation cost | Bounded | High | Low code / high semantic cost |
| Failure modes | Incompatible checkpoints (fail-closed, REC-P6); one-stage side-effect repetition | State-capture errors; idempotency collisions | Duplicate side effects across prefix; unbounded recovery time |

## 6. Recommended option — RECOMMENDATION ONLY, NOT ADOPTED

**Recommended: Option A — stage-boundary checkpointing, as the minimum viable recovery
architecture.** The Authority preference recorded in the commissioning addendum
(H1-D3 §4) is recorded as a *preference*, not an adopted decision; this candidate
carries it as a recommendation. Rationale: lowest-risk suspension locus (the stage
boundary is already an event-published, state-stable point in the loop); bounded
implementation surface; compatible with REC-P2/P3 (interrupted-stage
restart-from-beginning is acceptable at minimum viability); composes with ADR-0113
P3/P4 (checkpoint persistence boundary-routed; no memory resurrection). Options B and
C are not rejected and remain available to the disposition Authority.

**This recommendation has no effect until the disposition Authority ratifies this
candidate and commissions the destination workstream.**

## 7. Consequences and trade-offs

- **Positive:** crash/suspension resilience at stage granularity; a completed/pending
  stage ledger; identity-coherent recovery; duplicate-invocation detection path.
- **Negative / costs:** new checkpoint schema and persistence surface (storage and
  governance implications §9); a second loop entry mode to keep deterministic; ledger
  and journal maintenance; at most one stage of repeated work — acceptable at minimum
  viability but not zero.
- **Constraints honoured:** replay semantics for non-recovered runs unchanged;
  memory-state resurrection forbidden (ADR-0113 P3); governance revalidation
  mandatory (P4, REC-P4); incompatible checkpoints fail closed (REC-P6).

## 8. Governance and security implications

1. **Governance reauthorisation on resume (REC-AD-10).** Governance context is
   per-execution (`context.governanceMetadata`, `memory_governance.py:74–98`) and
   enforced per request (`memory_adapter.py:245–262`). Proposed: resume **mandatory
   re-derives** governance context; governance state is never persisted into or
   restored from a checkpoint as authority (REC-P4). The per-stage `__memory_ops__`
   budget (`memory_governance.py:100–106`) resets each stage by design; whether a
   resumed stage inherits a fresh or preserved budget is **UNRESOLVED — Authority
   decision required** (see §13 REC-AD-10).
2. **No authority from rehydrated state (REC-P4).** Restored state alone confers no
   execution authority; every privileged action after resume passes normal
   governance/admission gates (precedent: `restart_from_stasis` audit-event gate,
   `admissibility.py:1324+`).
3. **Checkpoint access is governed access (REC-AD-03).** Checkpoint persistence is
   proposed to route through the memory boundary per ADR-0113 P4 — attribution,
   governance validation, valid space, reachable substrate — never a private store
   bypassing governance.
4. **Fail-closed compatibility (REC-P6 / REC-AD-11).** Incompatible or unverifiable
   checkpoints are refused, never silently reinterpreted.

## 9. Replay and provenance implications (REC-P2)

**Replay is deterministic re-execution, not state restoration.** Evidence: identical
event-id sequences and resolved metadata across runs
(`test_ws3d_memory_absence_realisation.py:422–430`); chain-level determinism
(`test_ws3c_interpolator_realisation.py:301`); codified doctrine "deterministic
reconstruction by selection — never private-state resume, never checkpoint
resurrection" (`chorais/memory/boundary.py:24–26`, realising ADR-0113 P3). Recovery
requires the opposite invariant: continuation from interrupted state with governance
revalidation. These are different guarantees; neither substitutes for the other
(REC-P2), and both must coexist (REC-AD-12):

- **Recovered executions** are a distinct execution lineage: they enter the evidence
  chain with attributable provenance (REC-P7) — checkpoint events, suspension events
  and rehydration events are themselves evidence — linking back to the interrupted
  run via execution identity (REC-AD-04).
- **Non-recovered replay determinism is untouched:** no checkpoint machinery may alter
  event production for ordinary runs; the existing identical-event-id tests must
  remain green (REC-14).

## 10. Compatibility and migration

- `RuntimeState` and stage semantics are unchanged by Option A; the loop entrypoint
  reset (`runtime_loop.py:274–277`) becomes conditional under a resume mode.
- Existing replay, fixture, regression and XM8 disciplines continue unchanged
  (REC-14); the interim XM8 drift ledger continues during any future realisation.
- Checkpoints carry a **plan-binding digest and schema version** (REC-AD-11): a
  checkpoint taken under one plan/schema refuses to rehydrate against another
  (fail-closed, REC-P6). No back-compat obligation exists yet — no checkpoints exist
  today; the first schema is defined by the future realisation.

## 11. Implementation boundaries (excluded surfaces)

This candidate, even if ratified, does **not** authorise changes to:

- `docs/adr/` (promotion is a separate authority act);
- the memory boundary's continuity classes (`chorais/memory/boundary.py:208–218`) —
  ADR-0113 remains authoritative for memory surfaces;
- XM8-pinned surfaces beyond whatever a future commission explicitly freezes and
  re-freezes;
- the governance enforcement model (`memory_governance.py`, `memory_adapter.py`) —
  consumed, not replaced;
- the replay model — non-recovered replay determinism is preserved verbatim (REC-14).

## 12. Safety principles (REC-P1..P8)

Any realisation under this candidate SHALL honour these principles:

1. **REC-P1 — Persistence ≠ checkpointing.** Durable memory is not execution-state
   checkpointing; the two are distinct capabilities.
2. **REC-P2 — Replay ≠ recovery.** Replay is deterministic re-execution, not state
   restoration; recovery is state continuation. Neither substitutes for the other.
3. **REC-P3 — Restart ≠ idempotence.** Restarting an interrupted stage from its
   beginning does not by itself make its side effects safe to repeat.
4. **REC-P4 — Rehydrated state confers no execution authority.** Governance
   revalidation is mandatory on resume.
5. **REC-P5 — Completed side effects are not repeated without an accepted
   retry/reconciliation contract.**
6. **REC-P6 — Incompatible or unverifiable checkpoints fail closed.**
7. **REC-P7 — Attributable provenance is preserved** through suspension,
   checkpointing and rehydration.
8. **REC-P8 — Concurrent recovery preserves join eligibility and participant
   identity** (eligibility continues to derive exclusively from coordinator evidence).

## 13. Open questions (REC-AD-01..12) — each with an evidence-backed proposed answer or UNRESOLVED

**REC-AD-01 — Resumable boundary. PROPOSED: stage boundary.** The stage loop in
`DefaultRuntimeLoop.run` (`runtime_loop.py:198–778`) publishes boundary events and the
only state reset is the entrypoint reset (L274–277); state is a small validated
dataclass (`runtime_classes.py:468–490`). Mid-stage suspension has no protocol today
(H1-D1 D2). *Open aspect:* whether any mid-stage suspension need justifies Option B
later — Authority disposition.

**REC-AD-02 — Checkpoint contents. PROPOSED: the H1-D2 field list.** Nine
`RuntimeState` fields (`runtime_classes.py:470–478`), seven reserved
`accumulated_outputs` keys (`stage_executor.py:75–84, 94`), plus beyond-state needs:
`deferred_stage_ids` (`runtime_loop.py:291`), completed-stage ledger, execution
identity, governance-context reference, replay/digest anchors, plan binding (H1-D2 §4).
*Open aspect:* serialisation profile for untyped `accumulated_outputs`/`stage_locals`
values — fail-closed on unserialisable state proposed (REC-P6).

**REC-AD-03 — Checkpoint persistence location. PROPOSED: Provider Memory via the
boundary per ADR-0113 P2/P4.** ADR-0113 P2 (ratified) pre-authorises the *kind* of
facility: checkpoints are an Execution Memory facility that persists **through**
Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); the checkpoint
namespace is execution-private and keys on execution-unique identity outside L-2
shared-space names; restored state re-enters only through governance re-validation.
ADR-0113 P4 supplies the boundary mechanism (`chorais/memory/boundary.py`):
attribution, governance validation, valid space, reachable substrate. The continuity
class is **derived per ADR-0113 P9, never assigned by fiat**. **UNRESOLVED — Authority
decision required:** the concrete substrate (recommended: the durable opt-in backend —
the SQLite-class store already realised in WS3-D3 — since in-memory storage cannot by
definition satisfy cross-restart recovery), retention class, and whether checkpoints
warrant a distinct derived continuity class alongside
`RESTART_SURVIVABLE`/`DEPLOYMENT_SURVIVABLE`.

**REC-AD-04 — Execution identity. PROPOSED: wire `ExecutionIdentity`
(`natos/execution_identity.py:24–38`) into the loop; recovered runs consume
`from_existing()` (L91–107)** to inherit lineage from the interrupted run while
allocating a fresh `run_id`. **Quality-review clarification:** `play_id` is a
per-replay construct (`from_existing(is_replay=True)`); recovery is a distinct
lineage from replay and SHOULD NOT be expressed by extending `play_id` semantics.
Recovery lineage SHOULD instead be evidenced by explicit recovery events linking the
distinct `execution_id` values, with provenance preserved through the replay/provenance
anchors of REC-AD-12. **UNRESOLVED — Authority decision required:** adoption of the
wiring and the lineage-evidence mechanism (recovery-event attribution vs. any
extension of `play_id`).

**REC-AD-05 — Completed vs interrupted stages. PROPOSED: a completed-stage ledger**
(new architecture; none exists — only in-memory `stage_execution_end` events,
`runtime_loop.py:~503`). The ledger derives completed/pending sets against
`plan.transition_graph` (`runtime_classes.py:462–463`); the interrupted stage is the
checkpoint's `current_stage_id` and restarts per REC-AD-06.

**REC-AD-06 — Restart policy. PROPOSED: restart-from-beginning for interrupted
stages** (REC-P3); no partial-stage continuation at minimum viability
(`stage_locals` and in-flight tool state are ephemeral by design). Any
restart-from-offset semantics would be a separate future decision.

**REC-AD-07 — Duplicate side effects. PROPOSED (choice UNRESOLVED — Authority
decision required):** either **invocation idempotency keys** derived from
`(execution_id, stage_id, invocation_index)` — the fields exist on
`ToolInvocationRequest` (`runtime_classes.py:493–500`) — or a **checkpoint-boundary
invocation journal** persisting completed invocations outside the process. Either way,
REC-P5 holds: completed side effects are not repeated without an accepted
retry/reconciliation contract. Today no dedup exists (`stage_executor.py:2078–2085,
2091–2098` attribute but nothing persists).

**REC-AD-08 — Parallel participants. PROPOSED: journal the deferred-participant queue
and participant states at checkpoint boundaries** (`deferred_stage_ids`,
`runtime_loop.py:291`; forks L1040–1049), preserving join eligibility from coordinator
evidence (`stage_executor.py:87–94`) and participant identity (REC-P8). **UNRESOLVED —
Authority decision required:** journal depth (queue only vs full participant-state
forks) — or an explicit fail-closed declaration that parallel recovery is out of scope
at minimum viability.

**REC-AD-09 — Memory rehydration. PROPOSED: restored memory references resolve only
via `MemoryBackendProtocol` + governance-checked boundary paths**
(`memory_adapter.py:245–262`); **never checkpoint resurrection** of memory state
(ADR-0113 P3/P4; `memory/boundary.py:24–26`). Memory deltas recorded in
`RuntimeState.memory_deltas` (L476) carry references, not state.

**REC-AD-10 — Governance reauthorisation. PROPOSED: mandatory re-derivation of
governance context on resume** — governance is per-request
(`memory_adapter.py:245–262`) from per-execution `context.governanceMetadata`
(`memory_governance.py:74–98`), so re-derivation is natural and REC-P4-compliant.
**UNRESOLVED — Authority decision required:** `__memory_ops__` budget semantics for a
resumed stage (fresh per current per-stage design, L100–106, vs preserved), and
retention semantics for `memory_deltas` accumulated before suspension.

**REC-AD-11 — Incompatible checkpoints. PROPOSED: plan-binding digest + schema
version on every checkpoint; fail-closed refusal (REC-P6)** on mismatch or
unverifiable state — no silent fallback, consistent with the runtime's explicit-failure
doctrine (e.g. governance refusal never becomes default success,
`test_ws3d_memory_absence_realisation.py` ABS-05 family).

**REC-AD-12 — Recovery/replay/provenance interaction. PROPOSED: checkpoint,
suspension and rehydration events enter the evidence chain with attributable
provenance (REC-P7); replay determinism is preserved for non-recovered runs** — the
identical-event-id guarantee (`test_ws3d_memory_absence_realisation.py:422–430`) and
the digest chain (`runtime_loop.py:1514–1532`) apply unchanged to ordinary executions;
recovered executions are a distinct lineage linked by identity (REC-AD-04), never
spliced into a prior event stream.

## 14. Acceptance requirements (REC-01..14 future matrix)

The fourteen future acceptance criteria REC-01..REC-14 are specified standalone in
**H1-D7-REC-01-14-ACCEPTANCE-SPECIFICATION-01.md** (work dir) and summarised in the
concern record RC-WS3D-1 (H1-D6). They become testable only under a commissioned
destination workstream after ratification of this candidate.

## 15. Future commissioning destination

**Chorais Runtime Resilience successor workstream or tranche** (proposed; to be
established by the Authority — H1-D8). On establishment, the destination inherits this
candidate, the H1-D1..D3 evidence corpus, the REC-P1..P8 safety principles and the
REC-01..14 acceptance matrix. Promotion of the concern record RC-WS3D-1 to a
`.fugue/future/` view or FCQR row occurs via the destination-establishing authority
act (H1-D6 DESTINATION RECONCILIATION).

## 16. Ratification and promotion record

Disposition of this candidate was **external-authority-reserved** (CM-5 / AC-06 /
PWA-6). That act has now occurred.

**Ratification (2026-12-15).** `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01`
(figurativelycthulhu) RATIFIED this candidate WITH CONDITIONS (§2) and adopted the
binding determinations D-1..D-7 (recorded in the header above), the safety principles
REC-P1..P8 (§11 of the disposition), and the future acceptance baseline REC-01..14 /
REC-G1..G12 (§12 of the disposition). The previously UNRESOLVED items — REC-AD-03
(substrate), REC-AD-04 (identity adoption), REC-AD-07 (idempotency mechanism),
REC-AD-08 (journal depth), REC-AD-10 (budget and delta semantics) — were adjudicated
by D-2, D-3, D-4 and D-6 respectively; where a determination defers precise semantics
(e.g. retention/lifecycle policy under D-2, budget accounting under D-6), that
deferral is an implementation-design gate of the successor commission, not an open
architectural question.

**Promotion (2026-12-15).** Executed under ADDENDUM ADR-0162-GOVERNANCE-01
exclusively through the established ADR lifecycle skills and CM-1..CM-5 conventions:
this corpus file is the promoted ADR-0162; the original candidate file was removed
from `.fugue/work/adr-candidates/` per the CM-2 ACCEPTED rule (preservation via the
`Origin:` provenance above, retained review deliverables ADR-D1..D10, and git
history); the lifecycle sidecar is retained beside the former candidate location.
Lifecycle evidence: `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01/ADR-LIFECYCLE-EXECUTION-RECORD-01.md`.

**Numbering note.** Promoted as ADR-0162 under explicit Authority allocation
(ratification target named in the disposition), consistent with AD-NR-2/AD-NR-3
precedent. ADR-0161 remains unallocated/available; CAND-0161 remains SUBMITTED
(unratified) and is unaffected.

**Status boundary.** This ADR is architecturally ratified, implementation pending.
No recovery implementation is authorised by this ADR (see Scope note). The Runtime
Resilience successor tranche is NOT opened by ratification — D-7 establishes the
destination only; commissioning requires a separate Authority act.

---

**Quality-review revision (2026-12-15).** Revised in place under
AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01: §3 aligned with the
verbatim ratified text of ADR-0113 P2/P9 and CAND-0144 status corrected to
Candidate/Draft (promotion target ADR-0137; runtime state Tier 4); §13 REC-AD-03
enriched with the P2 facility mechanism and P9 derivation rule; §13 REC-AD-04
corrected to keep recovery lineage distinct from `play_id` replay semantics; all
runtime evidence file:line claims spot-verified against source. Substance unchanged;
status unchanged.

**Status: ACCEPTED / ARCHITECTURALLY RATIFIED — IMPLEMENTATION PENDING.** Ratified
WITH CONDITIONS by `AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-RATIFICATION-DISPOSITION-01`
(figurativelycthulhu, 2026-12-15); promoted under ADDENDUM ADR-0162-GOVERNANCE-01
through the established CM-1..CM-5 ADR lifecycle. No recovery implementation is
authorised or performed; the Runtime Resilience successor tranche is not opened.

End of ADR-0162.
