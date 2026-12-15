# ADR-D1 — Candidate Quality Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Candidate:** CAND-0162 — Execution Suspension, Checkpointing, Rehydration and Failure Recovery
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory quality review. No implementation, no ratification, no write to `docs/adr/`.

## Scope and method

CAND-0162 (`.fugue/work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md`, 429 lines, 16 sections, Status: CANDIDATE / PROPOSED ONLY) was reviewed in full against the ten quality axes of commission §8. Every runtime-evidence claim carrying a file:line citation was spot-verified against source. Inputs consumed: H1-D1..D8 (hardening corpus, `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01/`), ADR-0113, CAND-0144, ED-15, ADR-0113-adjacent candidates (CAND-0107..0114), the ADR lifecycle conventions (CM-1..CM-5) and the H1-D4 allocation report.

## Quality axes

| # | Axis | Assessment | Evidence |
|---|------|-----------|----------|
| 1 | Problem clarity | **Strong.** The candidate states the suspension/checkpoint/rehydration problem precisely, anchored in the real reset behaviour at `runtime_loop.py:274–277` (unconditional reset on each invocation) and the 9-field `RuntimeState` (`runtime_classes.py:468–490`). | §1–2 of candidate |
| 2 | Evidence sufficiency | **Strong.** All file:line claims verified correct this review: `runtime_loop.py:274–277`; `runtime_classes.py:468–490` (RuntimeState), `:493–500` (ToolInvocationRequest); `stage_executor.py:75–84` (WS3A_RESERVED_KEYS, 7 keys); `memory_adapter.py:245–262` (per-request governance); `memory_governance.py:74–106`; `boundary.py:24–26` (P3 doctrine) and `:208–218` (continuity classes, REPLAY_SURVIVABLE deliberately absent); `natos/execution_identity.py:24–38`, `:91–107` (`from_existing`, unwired, docstring "Used when resuming or replaying execution"). | Spot-verified 2026-12-15 |
| 3 | Architectural alternatives | **Adequate.** Options A (stage-boundary), B (operation-boundary), C (replay-assisted) compared in §5 with the Authority's preference for A recorded as a preference, not adoption. Comparison depth is expanded in review deliverable ADR-D3. | §5; ADR-D3 |
| 4 | Decision completeness | **Strong with deliberate gaps.** REC-AD-01..12 each carry a PROPOSED answer; five (03, 04, 07, 08, 10) are explicitly marked UNRESOLVED — Authority decision required. No unresolved question is silently represented as settled. This is by design, not a quality gap. | §13 |
| 5 | Internal consistency | **Strong after revision.** The candidate's §13 proposals are consistent with its §4 safety principles (REC-P1..P8) and its §6 governance posture. The §3 citation of ADR-0113 was incomplete (cited only P3/P4, missing pre-authorising P2 and the P9 derivation rule); revised in place 2026-12-15 (ADR-D9). | ADR-D9 |
| 6 | Existing ADR compatibility | **Strong after revision.** ADR-0113 P2 pre-authorises the facility kind; CAND-0162 now correctly consumes P2/P3/P4/P9 verbatim-consistent. CAND-0144 status corrected to Candidate/Draft (promotion target ADR-0137; readiness READY, authority external) with a Tier-4 watch-item (runtime state "transient … never authoritative" — recovery must supersede that tiering by Authority act, not by implication). ED-15 is related-but-not-equivalent; TOC-ECOS-01 caveat recorded. No overlap found with CAND-0107..0114. | ADR-D7 |
| 7 | Governance integrity | **Strong.** Recovery never bypasses governance: REC-AD-10 mandates re-derivation of `__memory_ops__` budgets per the per-request model (`memory_adapter.py:245–262`); restored state re-enters through the boundary; REC-P4 ("rehydrated state does not confer execution authority") is explicit. The one open governance question (`__memory_ops__` budget/delta semantics) is flagged UNRESOLVED, not assumed. | §6, §13 (AD-10) |
| 8 | Implementation feasibility | **Strong.** All checkpoint-required state maps to existing, verified machinery: RuntimeState fields, the 7 WS3A reserved keys (`stage_executor.py:75–84`), the deferred queue in the stage executor, `restart_from_stasis` precedent in `admissibility.py:1324+`. No recovery implementation was performed; feasibility is assessed structurally only. | §2; ADR-D4 |
| 9 | Acceptance testability | **Strong.** §14 carries the REC-01..14 future acceptance matrix, preserved and re-expressed as REC-G1..G12 gates in this review (ADR-D7 §Gates). Tests are specified, not claimed. | §14; ADR-D7 |
| 10 | Future-commissioning readiness | **Strong.** §15 records the destination (Runtime Resilience successor, RC-WS3D-1, register R-24); §16 records the external-authority disposition and CM-2/CM-4 promotion path. Validated in ADR-D8. | §15–16; ADR-D8 |

## Verified-fact appendix (spot checks performed)

- `runtime_loop.py:274–277` — unconditional RuntimeState reset per invocation. Confirmed.
- `runtime_classes.py:468–490` — RuntimeState with exactly the nine fields the candidate lists. Confirmed.
- `stage_executor.py:75–84` — WS3A_RESERVED_KEYS, seven keys. Confirmed.
- `natos/execution_identity.py:91–107` — `from_existing()` present, docstring anticipates resumption/replay, unwired into the loop. Confirmed.
- `boundary.py:208–218` — continuity classes EXECUTION_ONLY ⊂ RESTART_SURVIVABLE ⊂ DEPLOYMENT_SURVIVABLE; REPLAY_SURVIVABLE deliberately absent. Confirmed.
- ADR corpus at ADR-0160, candidates at CAND-0161 at time of allocation; CAND-0162 allocated under CM-1 highest-existing-number. No duplicate. `docs/adr/` untouched. (H1-D4)
- README allocation note ("next free = 0109") is stale — flagged in H1-D4 §1; correction is a maintenance act outside current scope.

## Outcome

**Classification per commission §8: READY FOR RATIFICATION** (see ADR-D10 for the full recommendation and its conditions).

The candidate is complete, coherent, evidence-backed and internally consistent. Its UNRESOLVED items are genuine Authority decisions (Option-A confirmation; REC-AD-03/04/07/08/10 substrate, identity, idempotency, concurrency and budget questions), not quality deficiencies. Candidate remains PROPOSED ONLY.

**Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. No recovery implementation performed. No write to `docs/adr/` occurred. WS-5 NOT OPENED. Thirteen standing pauses in force. No remote push.
# ADR-D10 — Ratification Readiness Recommendation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Recommendation only. **The Executor does not self-certify; ratification authority is exclusively external (CM-5).**

## Recommendation

**CAND-0162: READY FOR RATIFICATION** — with the explicit decisions below returned for Authority determination.

### Basis

1. **Quality (ADR-D1):** strong across all ten axes. Every runtime-evidence file:line claim in the candidate was spot-verified against source and found correct (`runtime_loop.py:274–277`; `runtime_classes.py:468–490`, `:493–500`; `stage_executor.py:75–84`; `memory_adapter.py:245–262`; `boundary.py:24–26, 208–218`; `natos/execution_identity.py:91–107`).
2. **Compatibility (ADR-D7):** after the ADR-D9 revisions, the candidate consumes ADR-0113 P2/P3/P4/P9 verbatim-consistently; CAND-0144 status corrected; ED-15 caveat recorded; no duplicate among CAND-0107..0114; allocation under CM-1 verified.
3. **Decision completeness (ADR-D2):** all REC-AD-01..12 dispositioned — PROPOSED recommendations with verified evidence, or explicitly reserved Authority decisions. Nothing silently settled.
4. **Options comparison (ADR-D3):** Option A (stage-boundary) recommended as minimum viable on all ten criteria; Authority preference preserved as preference, not adoption.
5. **Contract and safety (ADR-D4/D5/D6):** checkpoint/rehydration persist-vs-reconstruct contract specified; governance integrity structurally satisfied; concurrent recovery explicitly excluded (fail-closed) rather than claimed.

### Why not "READY WITH CONDITIONS"

The items below are genuine Authority *decisions* within the space the candidate and ADR-0113 P2 already authorise — not defects requiring revision before ratification. Requiring pre-ratification revision for them would conflate decision-making with drafting quality. The ratifying Authority decides them *as part of* the ratification act.

## Decisions returned for Authority ratification

| ID | Decision | Review recommendation |
|---|---|---|
| D-1 | Confirm Option A (stage-boundary checkpointing) as the adopted minimum viable recovery model | Confirm |
| D-2 | REC-AD-03 substrate: durable opt-in (SQLite-class) backend; checkpoint facility execution-private via boundary; derived continuity class; retention class | Confirm substrate; retention class and distinct-class question to Authority |
| D-3 | REC-AD-04 identity: adopt `ExecutionIdentity` wiring; recovery lineage via recovery events, fresh `run_id`; no `play_id` extension | Adopt |
| D-4 | REC-AD-07 idempotency: dual mechanism (tool-boundary keys from `(execution_id, stage_id, invocation_index)` + stage-boundary invocation journal); whether key-honouring becomes a tool-contract requirement | Adopt dual mechanism; tool-contract scope requires separate determination (frozen tool surfaces) |
| D-5 | REC-AD-08 concurrency: fail-closed exclusion (no checkpoint while deferral queue non-empty); queue-journaling as first bounded extension timing | Confirm fail-closed; extension timing to Authority |
| D-6 | REC-AD-10 `__memory_ops__` budget: re-derivation from current governance on resumption (recommended) vs. stored allocation (not recommended); delta semantics | Re-derivation recommended; delta semantics to Authority |
| D-7 | Destination: separate Runtime Resilience tranche after WS-3 closure (ADR-D8) | Recommend; establishment is a separate authority act (H1-D6 route) |

## Ratification requirements (unchanged)

Per candidate §16: external disposition; UNRESOLVED items decided; destination commissioned; on ACCEPT, promotion to `docs/adr/ADR-0162` per CM-2/CM-4. Until that act, CAND-0162 remains **CANDIDATE / PROPOSED ONLY**. A separate candidate-review/ratification commission (per Document 1 §8) prepares the decision; no recovery implementation precedes ratification.

## Compliance with this commission

- ADR-AC-01..14: all satisfied (traceability in ADR-D7; status/footer compliance throughout).
- **No recovery implementation performed.** No write to `docs/adr/`. No FCQR mutation. No successor workstream opened. WS-5 NOT OPENED.
- **Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. Thirteen standing pauses in force. No remote push. WS3-D closure not blocked by future recovery implementation.
# ADR-D2 — REC-AD-01..12 Decision Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory decision preparation. Recommendations only; all authority remains external.

Each row: verified evidence → options → recommended decision → consequences → governance implications → implementation cost → acceptance tests → remaining Authority choices. Deep treatment for the four commission-flagged questions (REC-AD-03, 04, 07, 08) per §3.

---

## REC-AD-01 — Resumable execution boundary

- **Evidence (verified):** the stage loop in `runtime_loop.py` is the natural suspension point; stage completion is observable; `runtime_loop.py:274–277` resets RuntimeState unconditionally today.
- **Options:** (a) stage boundary; (b) operation boundary within stages; (c) arbitrary interruption.
- **Recommended:** **Stage boundary** (Option A). This matches the Authority's stated preference and the candidate's PROPOSED answer.
- **Consequences:** recovery granularity = whole stages; mid-stage interruption restarts the stage (REC-AD-06).
- **Governance:** none new; each resumed stage re-enters through existing per-stage governance.
- **Cost:** low — no intra-stage progress capture needed.
- **Tests:** REC-G1 (safe suspension), REC-G4 (correct resume position).
- **Authority choice:** confirm Option A as minimum viable model.

## REC-AD-02 — Checkpoint contents

- **Evidence (verified):** H1-D2 field inventory — nine RuntimeState fields (`runtime_classes.py:468–490`), seven WS3A reserved keys (`stage_executor.py:75–84`), plus six beyond-state needs (deferred-participant queue, completed-stage ledger, execution identity, governance-context *reference*, replay/digest anchors, plan binding).
- **Options:** (a) RuntimeState only; (b) RuntimeState + reserved keys; (c) full H1-D2 list.
- **Recommended:** **(c) full H1-D2 list**, as the candidate PROPOSES. Persist vs reconstruct split in ADR-D4.
- **Consequences:** checkpoint schema needs versioning; plan-binding digest required for compatibility checks (REC-AD-11).
- **Governance:** governance context is persisted as a *reference*, never as authority (REC-P4); re-derived on resumption.
- **Cost:** moderate — mostly aggregation of existing structures.
- **Tests:** REC-G2, REC-G5.
- **Authority choice:** none beyond substrate (AD-03).

## REC-AD-03 — Checkpoint persistence substrate ★ commission-flagged

- **Evidence (verified):** ADR-0113 **P2 (ratified, verbatim)**: Execution Snapshots / Recovery / Restoration / Hibernation / PersistentExecutionMemory are valid Execution Memory facilities; they persist **through** Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private namespaces key on execution-unique identity outside L-2 shared-space names; restored state re-enters through governance re-validation. **P4** supplies the boundary mechanism (`chorais/memory/boundary.py` — attribution, governance validation, valid space, reachable substrate). **P9**: continuity classes are derived, never assigned by fiat. WS3-D3 has already realised an opt-in durable (SQLite-class) backend alongside in-memory default storage.
- **Options:** (a) new bespoke checkpoint store outside memory architecture; (b) Provider Memory via boundary as an Execution Memory facility; (c) filesystem-only side channel.
- **Recommended:** **(b)**, refined: checkpoints persist THROUGH Provider Memory as an Execution Memory facility in an execution-private namespace keyed on execution-unique identity; they never become Provider Memory records (AP-10; C-5); continuity class is derived per P9, not declared; the concrete substrate is the **durable opt-in backend (SQLite-class)** — in-memory storage cannot by definition satisfy cross-restart recovery, so stage-boundary recovery is only meaningful when the composition's memory estate includes a deployment-survivable backend.
- **Consequences:** no second storage architecture (principle D-1 spirit); recovery availability is conditional on the composition's storage selection — this must be stated in the ADR's consequences, not hidden.
- **Governance:** checkpoint writes and rehydrated reads traverse the boundary's governance validation; restored values re-enter only through re-validation (P2).
- **Cost:** low-to-moderate — the boundary and durable backend exist; work is namespace/schema and lifecycle.
- **Tests:** REC-G2 (durable checkpoint), REC-G10 (checkpoint compatibility), REC-G8 (governance reauthorisation).
- **Remaining Authority choices:** substrate confirmation (SQLite-class durable backend vs. new facility); retention class; whether checkpoints warrant a distinct derived continuity class alongside RESTART_SURVIVABLE/DEPLOYMENT_SURVIVABLE.

## REC-AD-04 — Execution identity preservation ★ commission-flagged

- **Evidence (verified):** `natos/execution_identity.py:24–38` exists; `from_existing()` at L91–107 with docstring "Used when resuming or replaying execution" — present but unwired. `play_id` is a per-replay construct (`from_existing(is_replay=True)`).
- **Options:** (a) leave unwired; (b) wire `ExecutionIdentity` into the loop; recovered runs consume `from_existing()` inheriting lineage with a fresh `run_id`; (c) extend `play_id` semantics to cover recovery lineages.
- **Recommended:** **(b), with a correction:** recovery lineage is distinct from replay. `play_id` SHOULD NOT be extended; recovery lineage SHOULD be evidenced by explicit recovery events linking the distinct `execution_id` values, with provenance preserved through the replay/provenance anchors of REC-AD-12. Recorded in the candidate §13 revision (ADR-D9).
- **Consequences:** identity continuity is attributable without overloading replay semantics; replay's per-replay `play_id` contract is untouched.
- **Governance:** identity continuity enables REC-G9 without granting restored state authority (REC-P4).
- **Cost:** low — wiring an existing, purpose-built class.
- **Tests:** REC-G9 (identity continuity), REC-G11 (replay attribution).
- **Remaining Authority choices:** adoption of the wiring; lineage-evidence mechanism (recovery-event attribution vs. any `play_id` extension — extension not recommended).

## REC-AD-05 — Completed vs interrupted stages

- **Recommended (as candidate PROPOSES):** a completed-stage ledger, written only on stage completion. Interrupted = attempted-but-not-ledgered. Trivially consistent with the boundary-ledger approach of REC-AD-01.
- **Tests:** REC-G5, REC-G6.

## REC-AD-06 — Restart policy for interrupted operations

- **Recommended (as candidate PROPOSES):** restart-from-beginning for interrupted stages, per REC-P3: restart does not imply idempotence — side-effect safety is delegated to REC-AD-07's mechanisms. Resume-from-operation-boundary (Option B) is explicitly out of minimum-viability scope.
- **Tests:** REC-G4, REC-G6, REC-G7.

## REC-AD-07 — Duplicate external side effects ★ commission-flagged

- **Evidence (verified):** `ToolInvocationRequest` (`runtime_classes.py:493–500`) already carries `execution_id`, `stage_id`, and invocation ordering — the raw material for an idempotency key exists. Stage-boundary checkpointing means **mid-stage invocations are unrecorded at checkpoint time**; the ledger records only completed stages.
- **Options:** (a) idempotency keys only; (b) invocation journal only; (c) both.
- **Recommended:** **(c) both, honestly scoped.** (i) **Idempotency keys** derived from `(execution_id, stage_id, invocation_index)` — available at the tool invocation boundary, covering mid-stage invocations including those inside an interrupted stage. (ii) A **stage-boundary invocation journal** recording tool invocations per stage, enabling reconciliation of what the interrupted stage actually did before restart. Honesty requirement per REC-P3/P5: key-based detection at the tool boundary is the **only** mid-stage protection the minimum-viable model provides; detection depends on tools honouring the key contract — that honouring is a System Probe/tool contract question for the ratifying Authority. The remainder of REC-P3 (arbitrary non-idempotent external actions) is accepted as beyond minimum viability and explicitly declared in the ADR.
- **Consequences:** no side-effect journal *subsystem* is introduced as a new architecture; the journal is a bounded checkpoint-field addition.
- **Governance:** keys are attribution data, not authority; repeat invocations still pass governance.
- **Cost:** moderate — key derivation is cheap; journal carriage through the checkpoint is additive.
- **Tests:** REC-G7 (side-effect safety), REC-G12 (explicit unsafe-recovery refusal).
- **Remaining Authority choices:** whether key-honouring becomes a tool-contract requirement (touches tool contracts — frozen surfaces — and therefore requires a separate determination); whether reconciliation (REC-P5's "accepted retry or reconciliation contract") is in or out of the first implementation.

## REC-AD-08 — Parallel participant and join reconstruction ★ commission-flagged

- **Evidence (verified):** the deferred-participant queue lives in the stage executor; join evidence is recorded per WS3 join semantics; H1's classification found concurrent recovery the least-supported capability.
- **Options:** (a) full concurrent recovery (pending/completed/abandoned/cancelled participants reconstructed); (b) fail-closed: checkpoint SHALL NOT be taken while the deferral queue is non-empty — explicit refusal; (c) queue-journaling as a first bounded extension.
- **Recommended:** **(b) fail-closed at minimum viability, with (c) as the named first bounded extension.** A checkpoint must not be created while deferred participants are outstanding; recovery of a composition that would require it fails explicitly (REC-G12, REC-P6 fail-closed). This preserves REC-P8 trivially (no concurrent state is reconstructed, so join eligibility and participant identity cannot be corrupted) without making unsupported claims — commission §7 permits explicit exclusion. (c) journals the queue contents into the checkpoint so that a *later* bounded extension can reconstruct pending participants without schema change.
- **Consequences:** recovery is limited to compositions without outstanding deferrals at suspension time — a real but clearly-bounded limitation, honestly declared.
- **Governance:** late-result exclusion and freeze-timeout semantics are untouched (no deferral exists at recovery).
- **Cost:** (b) near-zero (one guard); (c) moderate.
- **Tests:** REC-G12; REC-08/REC-G-parallel items only for the future extension.
- **Remaining Authority choices:** confirm fail-closed minimum viability; decide whether (c) is in the first implementation or the resilience successor.

## REC-AD-09 — Execution-memory rehydration

- **Recommended (as candidate PROPOSES):** restored memory references resolve only through the boundary (`boundary.py:24–26` P3 doctrine: continuity classes bound what survives restart); rehydrated values re-enter through governance re-validation; execution-private namespace per P2.
- **Tests:** REC-G3, REC-G8.

## REC-AD-10 — Governance reauthorisation

- **Candidate status:** PROPOSED (mandatory re-derivation per the per-request model, `memory_adapter.py:245–262`), with the `__memory_ops__` budget and delta semantics explicitly UNRESOLVED.
- **Recommended:** re-derivation stands. The budget question is a genuine Authority decision: whether a recovered execution re-derives its `__memory_ops__` budget from the current governance configuration (recommended) or inherits a stored allocation (not recommended — violates REC-P4).
- **Tests:** REC-G8.

## REC-AD-11 — Incompatible checkpoints

- **Recommended (as candidate PROPOSES):** plan-binding digest + checkpoint schema version; mismatch fails closed (REC-P6). Persist both in the checkpoint (ADR-D4).
- **Tests:** REC-G10, REC-G12.

## REC-AD-12 — Recovery / replay / provenance interaction

- **Recommended (as candidate PROPOSES):** checkpoint, replay and provenance remain separate ledgers; recovered executions are a distinct lineage linked by identity (REC-AD-04), never presented as a continuation of the original run. Replay remains a deterministic re-execution, not a recovery (REC-P2).
- **Tests:** REC-G11.

---

**Posture:** all REC-AD-01..12 dispositioned — PROPOSED recommendations with evidence, or explicitly reserved Authority decisions (03 substrate/retention, 04 adoption, 07 tool-contract scope, 08 extension timing, 10 budget semantics). No question silently settled. No implementation performed.
# ADR-D3 — Recovery Architecture Options Comparison

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory comparison against the ten criteria of commission §4. The Authority's preference for Option A is recorded as a preference, not an adopted decision.

## Options

- **Option A — Stage-boundary checkpointing.** Persist execution state after completed stages; resume at the next eligible stage. Interrupted stages restart from their beginning (REC-AD-06), with side-effect safety via REC-AD-07's idempotency keys + invocation journal.
- **Option B — Operation-boundary checkpointing.** Persist finer-grained progress within a stage; resume from an identified operation boundary.
- **Option C — Replay-assisted reconstruction.** Reconstruct execution state from accepted execution evidence, subject to explicit side-effect and governance controls.

## Comparison matrix

| Criterion | Option A (stage-boundary) | Option B (operation-boundary) | Option C (replay-assisted) |
|---|---|---|---|
| **Execution correctness** | Strong: checkpoint state is exactly the post-stage state the loop already computes; resume position is unambiguous (completed-stage ledger). | Complex: requires defining stable operation boundaries inside stages; mid-stage state includes partial tool effects that are not cleanly capturable. | Weak-to-moderate: reconstruction depends on evidence completeness; deterministic only where evidence is exhaustive. |
| **Storage** | One checkpoint per completed stage (or latest); bounded size; fits the Provider-Memory-via-boundary facility (REC-AD-03). | High-frequency writes; checkpoint size grows with operation granularity; more churn on the durable backend. | Low incremental storage (evidence already exists) but requires evidence retention beyond current replay horizons. |
| **Complexity** | Lowest. Guard + ledger + checkpoint write at an existing boundary in `runtime_loop.py`. | High: intra-stage progress tracking threads through `stage_executor.py` and every executor path. | High: replay machinery currently resets RuntimeState (`runtime_loop.py:274–277`); diverging "replay-as-recovery" from "replay-as-attribution" risks REC-P2 confusion. |
| **Governance** | Clean: every resumed stage re-enters per-stage governance; budgets re-derived per-request (`memory_adapter.py:245–262`). | Same re-entry model but more intermediate governance events to re-evaluate. | Hard: replayed operations were authorised under *evidence of past* authorisation; REC-P4 requires re-authorisation, which replay evidence does not supply. |
| **Side-effect safety** | Moderate: mid-stage invocations unrecorded at checkpoint; protection = idempotency keys at the tool boundary + invocation journal (REC-AD-07). Honest, bounded. | Better observation of intra-stage progress but does not by itself prevent duplicate external effects; same tool-boundary problem. | Weakest: replaying a partially executed stage risks repeating external actions unless a reconciliation contract exists (REC-P5). |
| **Concurrency (parallel participants)** | Cleanest fail-closed story: refuse checkpoints while the deferral queue is non-empty (REC-AD-08). | Deferral state is mid-stage by nature; concurrency problem is *worse*, not better. | Join evidence may be reconstructable but eligibility re-derivation under REC-P8 is unproven. |
| **Replay interaction** | Clean separation: recovery lineage ≠ replay lineage (REC-AD-04, REC-AD-12). | Same. | Inherent conflation risk (REC-P2: replay is not automatically recovery). |
| **Migration / compatibility** | Additive checkpoint fields; no frozen-contract change; schema version + plan-binding digest (REC-AD-11). | Requires executor-contract evolution; touches more protected surfaces. | Requires replay-evidence schema extensions and new retention contracts. |
| **Implementation cost** | Low-to-moderate. | High. | High, and architecturally riskiest. |
| **Recovery failure modes** | Interrupted stage restarts (duplicate-effect exposure mitigated by REC-AD-07); explicit refusal on deferrals; fail-closed on incompatible checkpoints. | More failure surfaces (partial states); harder to fail closed cleanly. | Silent mis-reconstruction is possible; hardest to fail closed with confidence. |

## Determination

**Option A is the recommended minimum viable recovery model**, consistent with the Authority's expressed preference and the candidate's own recommendation. It is the only option that satisfies all of: lowest complexity, clean governance re-entry, a coherent fail-closed concurrency story, and clean separation from replay/provenance (REC-P1/P2/P3 all preserved). Option B's granularity buys little where stages are the natural transaction unit and costs the most protected-surface exposure. Option C is retained as a *supplementary* mechanism (replay evidence corroborating recovery attribution), never as the primary recovery model.

**This comparison is advisory. Option A remains unratified until the Authority's disposition.**

**Posture:** no implementation performed; CAND-0162 remains CANDIDATE / PROPOSED ONLY.
# ADR-D4 — Checkpoint and Rehydration Contract

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory contract specification for the PROPOSED candidate. Persist-vs-reconstruct determination per commission §5.

## Contract statement

A checkpoint is the minimum state a **new runtime process** requires to resume a suspended execution from the next eligible stage, without bypassing governance and without misrepresenting interrupted work as completed. Elements below are classified **PERSIST** (must be written into the checkpoint) or **RECONSTRUCT** (derivable in the resuming process from persisted inputs + composition plan).

| # | Element | Class | Basis (verified) |
|---|---------|-------|------------------|
| 1 | Execution identity (`execution_id`, `run_id`, lineage) | **PERSIST** | `natos/execution_identity.py:24–38`; recovered runs allocate fresh `run_id` via `from_existing()` (L91–107); recovery lineage evidenced by recovery events, not `play_id` extension (REC-AD-04) |
| 2 | Composition identity and version | **PERSIST** | Required for plan binding; plan-binding digest is the REC-AD-11 compatibility check |
| 3 | Plan-binding digest + checkpoint schema version | **PERSIST** | REC-AD-11 fail-closed; mismatch ⇒ explicit refusal (REC-G10/G12) |
| 4 | Completed-stage ledger | **PERSIST** | Written only on stage completion (REC-AD-05); the definitive completed/interrupted classifier |
| 5 | Interrupted-stage record | **PERSIST** | Identity of the stage in flight at suspension; classifies it as interrupted (REC-G6) |
| 6 | Pending stages | **RECONSTRUCT** | Derived from the composition plan (`plan.transition_graph`) minus the completed ledger |
| 7 | Accumulated stage outputs | **PERSIST** (via RuntimeState + reserved keys) | Nine RuntimeState fields (`runtime_classes.py:468–490`) + seven WS3A reserved keys (`stage_executor.py:75–84`) constitute the accumulated-output estate |
| 8 | Join evidence (completed joins) | **PERSIST** | Recorded per completed stage; REC-G9 requires its preservation |
| 9 | Deferred-participant queue | **PERSIST the guard, not the queue** (minimum viability) | Checkpoint SHALL NOT be taken while the queue is non-empty — explicit refusal (REC-AD-08 option b); queue-journaling is the named first bounded extension (option c) |
| 10 | Memory references | **RECONSTRUCT** (re-resolve) | Re-resolved through the boundary (`boundary.py:24–26` P3 doctrine); continuity classes bound what survives restart; checkpoint namespace execution-private per ADR-0113 P2 |
| 11 | Governance context | **RECONSTRUCT (re-derive)** — persisted only as a reference | REC-P4: rehydrated state confers no authority; budgets re-derived per-request (`memory_adapter.py:245–262`); REC-AD-10 |
| 12 | Replay/provenance anchors | **PERSIST** | Digest anchors linking the checkpoint to execution evidence; REC-AD-12 / REC-G11 |
| 13 | External side-effect status | **PERSIST** (invocation journal, bounded) | Stage-boundary invocation journal + tool-boundary idempotency keys from `(execution_id, stage_id, invocation_index)` (`runtime_classes.py:493–500`); mid-stage invocations of an interrupted stage are detectable only at the tool boundary (REC-AD-07) |
| 14 | Current stage pointer | **RECONSTRUCT** | Next eligible stage = first plan stage not in the completed ledger |

## Rehydration procedure (PROPOSED)

1. New process loads the checkpoint; validates schema version and plan-binding digest — fail closed on mismatch (REC-P6).
2. Reconstructs the pending-stage set from plan + completed ledger; rejects if a deferral guard is set (REC-AD-08).
3. Allocates identity via `from_existing()` — inherited lineage, fresh `run_id`; records a recovery event (REC-AD-04).
4. Re-resolves memory references through the boundary under current governance (REC-AD-09); re-derives `__memory_ops__` budgets (REC-AD-10).
5. Resumes at the next eligible stage; interrupted stages restart from their beginning under REC-AD-06/REC-P3, with REC-AD-07 mechanisms as the sole mid-stage side-effect protection.

## Explicit non-claims

- A stored memory value is not a checkpoint (REC-P1).
- Replay evidence does not constitute a resumable checkpoint (REC-P2).
- Nothing here authorises implementation. All classes above are PROPOSED for the candidate, subject to Authority ratification.

**Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. No implementation performed.
# ADR-D5 — Governance and Side-Effect Safety Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory assessment of commission §6. The governing principle: **a previously authorised operation does not automatically remain authorised when execution resumes.**

## Governance integrity requirements — status

| Requirement (commission §6) | Candidate disposition | Assessment |
|---|---|---|
| Recovery does not bypass current governance | REC-AD-10: mandatory re-derivation of governance on resumption, per the per-request model (`memory_adapter.py:245–262` — governance evaluated at each request, not held as durable authority). | **Satisfied structurally.** The per-request model is the natural re-derivation point; no durable-authority path exists to bypass. |
| Checkpoints validated under an accepted trust contract | REC-AD-11: schema version + plan-binding digest; fail closed on incompatibility (REC-P6). | **Satisfied at minimum viability**; authentication of checkpoints beyond digest/plan compatibility (e.g. tamper-evidence of the store itself) is an open hardening item the candidate should inherit into the resilience successor. |
| Rehydrated values retain provenance | REC-AD-12 + replay/digest anchors persisted (ADR-D4 #12). | **Satisfied.** |
| Restricted state is not disclosed | Boundary doctrine (`boundary.py:24–26`): restored values re-enter only through governance re-validation; execution-private namespace (ADR-0113 P2). | **Satisfied.** |
| Repeated external actions prevented, reconciled or explicitly refused | REC-AD-07: tool-boundary idempotency keys + stage-boundary invocation journal; REC-P5 refuses uncontracted repetition. | **Bounded and honest**: mid-stage protection exists only at the tool boundary and only where tools honour the key contract; remainder explicitly declared out of minimum viability. |
| Unsafe restart fails closed | REC-P6 + REC-AD-08 deferral guard + REC-AD-11 mismatch refusal (REC-G12). | **Satisfied.** |
| Incompatible checkpoints rejected | REC-AD-11 (above). | **Satisfied.** |
| Replay is not mistaken for recovery | REC-P2; REC-AD-04/12 lineage separation; `REPLAY_SURVIVABLE` deliberately absent from continuity classes (`boundary.py:208–218`). | **Satisfied — and structurally reinforced** by the continuity-class design. |
| Rehydrated state confers no execution authority | REC-P4. | **Satisfied.** |

## Open governance item

**`__memory_ops__` budget and delta semantics (REC-AD-10 remainder)** — UNRESOLVED in the candidate, correctly flagged. Recommendation (ADR-D2): a recovered execution re-derives its `__memory_ops__` budget from the **current** governance configuration; inheriting a stored allocation is not recommended (violates REC-P4). Delta semantics (whether a recovered run's budget resets, resumes or is prorated) is a genuine Authority determination requiring a governance-policy decision — it cannot be settled by evidence alone.

## Side-effect safety boundary (honest scope)

- **Protected at minimum viability:** invocation-duplicate detection via `(execution_id, stage_id, invocation_index)` keys at the tool boundary; reconciliation of recorded (journaled) invocations for the interrupted stage.
- **Not protected at minimum viability (declared):** external actions by tools that do not honour the key contract; non-idempotent side effects repeated on stage restart (REC-P3 remainder) — mitigated only by the interrupted stage restarting *instead of resuming mid-operation*, which bounds but does not eliminate duplication. This is explicitly surfaced for the ratifying Authority as the principal safety trade-off of Option A.

**Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. No governance code touched; no implementation performed.
# ADR-D6 — Concurrent Recovery Scope Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory scope determination per commission §7. If safe concurrent recovery cannot be established within the minimum viable architecture, the candidate SHALL explicitly exclude it — this document makes that exclusion explicit.

## Capability-by-capability assessment

| Capability (commission §7) | Current support (verified) | Minimum-viable disposition |
|---|---|---|
| Pending participant reconstruction | Deferred-participant queue lives in the stage executor; not captured by RuntimeState or reserved keys (`runtime_classes.py:468–490`, `stage_executor.py:75–84`). | **EXCLUDED** — no reconstruction. Checkpoint SHALL NOT be taken while the deferral queue is non-empty; explicit refusal (REC-AD-08 option b). |
| Completed participant preservation | Completed participants are recorded in accumulated stage outputs / join evidence — persisted estate. | **PRESERVED** — recovered runs retain completed-participant results and join evidence (REC-G5/REC-G9). |
| Abandoned participant handling | Freeze/abandon semantics exist in the join machinery (WS3-B realisation); abandonment is terminal in current behaviour. | **EXCLUDED from recovery** — an abandoned participant remains abandoned; recovery does not resurrect or re-poll it. |
| Join decision preservation | Join evidence recorded per completed stage. | **PRESERVED** — join decisions recorded before suspension carry forward; not re-evaluated (REC-G9 basis). |
| Late-result exclusion | Late results after freeze are excluded by existing WS3-B semantics. | **UNCHANGED** — recovery introduces no new late-result pathway; since no deferral exists at checkpoint time (guard), there is no recovery-side late-result surface. |
| Cancellation state | Cancellation is execution-terminal today. | **EXCLUDED** — a cancelled execution is not recoverable; explicit behaviour, declared. |
| Partial / freeze-timeout behaviour | Freeze timeout resolves deferrals to abandonment. | **UNCHANGED / EXCLUDED** — timeouts are pre-suspension semantics; recovery never observes a mid-timeout state because checkpoints refuse during deferrals. |

## Determination

**Safe concurrent recovery CANNOT be established within the minimum viable architecture, and the candidate therefore explicitly excludes it.** The fail-closed guard (REC-AD-08 option b) makes the exclusion enforceable rather than aspirational: any composition that would require participant reconstruction at recovery time fails explicitly with an attributable refusal (REC-G12), and REC-P8 (join eligibility and participant identity preserved in concurrent recovery) is preserved trivially — no concurrent state is ever reconstructed, so none can be corrupted.

**Queue-journaling (REC-AD-08 option c)** is recorded as the named first bounded extension for the Runtime Resilience destination: journal the deferred queue into the checkpoint so a later implementation can reconstruct pending participants without checkpoint-schema change. It is NOT recommended for a first implementation: the reconstruction of pending participants, join re-evaluation and cancellation revival each require their own governance and REC-P8 analysis.

**Posture:** no concurrent-recovery claim is made beyond the fail-closed exclusion. CAND-0162 remains CANDIDATE / PROPOSED ONLY. No implementation performed.
# ADR-D7 — Existing ADR and Candidate Compatibility Review

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory compatibility determination. Governing rule: a candidate must be compatible with the *verbatim ratified text* of accepted ADRs and must not misstate the status of other candidates.

## ADR-0113 (memory lifecycle, persistence and recovery model) — BINDING

Verbatim ratified provisions bearing on CAND-0162:

- **P2:** "Execution Snapshots, Execution Recovery, Execution Restoration, Execution Hibernation, and PersistentExecutionMemory are valid Execution Memory facilities. These facilities persist **through** Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private namespaces key on execution-unique identity outside L-2 shared space names; restored state re-enters through governance re-validation."
  - **Effect:** P2 pre-authorises the *kind* of facility CAND-0162 proposes. The candidate originally cited only P3/P4; **revised in place (ADR-D9)** to consume P2 — this closes the largest compatibility gap found by the review.
- **P3 (candidate L154–158 ref):** execution-memory continuity doctrine — `boundary.py:24–26` realises it.
- **P4:** boundary mechanism (attribution, governance validation, valid space, reachable substrate) — `chorais/memory/boundary.py` is the realisation; recovery routes through it.
- **P9:** continuity classes are **derived, never assigned by fiat** — checkpoint continuity class must be derived, which REC-AD-03 (as revised) now states.

**Compatibility after revision: FULL, modulo the unresolved REC-AD-03 substrate decision** (which is an Authority choice within the space P2 authorises, not a conflict).

## CAND-0144 (knowledge-estate preservation) — adjacent, no overlap

- **Status corrected (ADR-D9):** Candidate/Draft — not "PROPOSED" as the candidate previously implied. Readiness determination READY (2026-11-12); promotion target ADR-0137; authority external. It must never be represented as ratified.
- **Scope:** knowledge-estate preservation, not execution checkpointing. Zero textual overlap.
- **Interaction:** Determination 2 classifies runtime state as **Tier 4** — "transient; need not survive restart … never authoritative". If execution checkpointing is ratified, runtime state gains a persistence path, which **supersedes that tiering for the checkpoint facility only** — by explicit Authority act, never by implication. Recorded as a watch-item; CAND-0144's promotion (ADR-0137) should carry a cross-reference note.

## ED-15 (federation proof boundary) — related but not equivalent

- Federation proof-boundary concern; Mandatory Opening Constraint **TOC-ECOS-01** governs joint claims. CAND-0162's revised §3 states "related but not equivalent" and claims to consume or resolve nothing of ED-15. **Compatibility: satisfied with the caveat recorded.**

## Other adjacent candidates — no overlap

CAND-0107, 0108, 0109, 0110 (memory boundary carriage — adjacent to REC-AD-04, consumed not replaced), 0111, 0112, 0114: reviewed; none addresses execution suspension, checkpointing, rehydration or recovery. **No duplicate ADR exists** (ADR-AC-02 satisfied; H1-D4 allocation under CM-1 confirmed; corpus at ADR-0160).

## Future acceptance gates (REC-G1..G12) mapped to candidate REC-01..14

| Gate | Candidate test(s) |
|---|---|
| REC-G1 safe stage-boundary suspension | REC-01 |
| REC-G2 durable checkpoint | REC-02 |
| REC-G3 independent-process rehydration | REC-03 + REC-04 |
| REC-G4 correct resume position | REC-05 |
| REC-G5 completed-output preservation | REC-06 |
| REC-G6 interrupted-stage classification | REC-07 |
| REC-G7 side-effect safety | REC-08 |
| REC-G8 governance reauthorisation | REC-10 |
| REC-G9 execution identity continuity | REC-11 |
| REC-G10 checkpoint compatibility | REC-12 |
| REC-G11 replay attribution | REC-13 |
| REC-G12 explicit unsafe-recovery refusal | REC-14 (and the REC-AD-08 deferral guard) |

These are **specified future requirements, not passing tests** (ADR-AC-11: measurable, not claimed).

## ADR-AC criteria traceability

AC-01/02 (lifecycle, no duplicate) — this document + H1-D4. AC-03..05 — ADR-D2/D3/D4. AC-06..08 — ADR-D2/D5. AC-09 — ADR-D6. AC-10 — this document. AC-11 — REC-G table above. AC-12 — ADR-D8. AC-13/14 — status footer of CAND-0162 and every deliverable's posture line.

**Posture:** CAND-0162 remains CANDIDATE / PROPOSED ONLY. `docs/adr/` untouched. No implementation performed.
# ADR-D8 — Future-Concern Ownership and Destination Recommendation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Classification:** Advisory destination validation. No successor workstream is opened by this commission; no FCQR mutation performed.

## Ownership validation

- **Concern:** RC-WS3D-1 — "Execution Checkpointing, Rehydration and Failure Recovery", priority HIGH, origin WS3-D Completion Hardening (ADDENDUM WS3-D-H1 §6).
- **Register record:** R-24 in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (entry at L519+), validated against programme conventions.
- **Duplicate check:** no equivalent concern exists elsewhere in the register or `.fugue/future/future-concern-register.md` (ED-15 at L398–423 is the federation proof-boundary concern — related but not equivalent; explicitly *not* consumed). **No duplicate created.**
- **Candidate linkage:** CAND-0162 (allocated under CM-1; H1-D4) is the concern's architectural vehicle. The candidate's §15 records the concern's promotion route: RC-WS3D-1 to a `.fugue/future/` view or FCQR row occurs via the destination-establishing authority act (H1-D6 DESTINATION RECONCILIATION) — **not** by this review.

## Destination assessment

Candidate §15 proposes: **Chorais Runtime Resilience successor workstream or tranche.** Commission Document 1 (§10) and ADDENDUM WS3-D-H1 (§11) preserve this as subject to candidate-review; the hardening commission's WS3-D Closure Boundary explicitly states WS3-D closure is NOT blocked by future recovery implementation.

| Option | Assessment |
|---|---|
| Narrowly scoped WS-3 successor | Rejected as primary: recovery is not a WS-3 data-flow concern; a narrow successor risks inheriting WS-3's XM8/freeze context for unrelated architecture. |
| WS-5 or WS-6 | Rejected for now: WS-5 is NOT OPENED and its mandate is not runtime resilience; attaching recovery there would expand its scope without authority. |
| **Separate Runtime Resilience tranche (successor to WS-3, after WS-3 closure)** | **RECOMMENDED.** Recovery is a self-contained runtime-resilience architecture with its own ADR (CAND-0162), its own REC-AD decision set and its own REC-G1..G12 acceptance family. A dedicated tranche isolates its freeze implications (checkpointing touches the execution loop, stage executor and memory boundary — all protected surfaces) from the WS-3 closure package. |

## Preconditions and triggers recorded for the concern

- **Ratification dependency:** CAND-0162 must be ratified (Option A confirmed; REC-AD-03/04/07/08/10 decided) before any implementation commission. Candidate remains PROPOSED ONLY.
- **Implementation prerequisites (from this review):** durable opt-in substrate selected (REC-AD-03); identity wiring adopted (REC-AD-04); tool-side idempotency-key contract decided (REC-AD-07 — may require a separate tool-contract determination given frozen tool surfaces); concurrent-recovery scope confirmed as fail-closed minimum viability (REC-AD-08); `__memory_ops__` budget/delta semantics decided (REC-AD-10).
- **Reconsideration trigger:** Authority decision to commission the Runtime Resilience tranche, or an operational driver (e.g. long-running compositions in the System Probe estate) requiring suspension capability earlier.
- **Acceptance criteria:** REC-G1..G12 (ADR-D7 gate table); measurable, none currently claimed.
- **XM8/freeze implications:** checkpointing implementation will touch the execution loop, stage executor and memory boundary; every modified pinned surface requires an attributable interim-ledger entry under the standing XM8 preservation regime; the consolidated re-freeze remains deferred until WS-3 preservation.

**Posture:** destination recommended, not established. No FCQR mutation, no successor workstream opened, WS-5 NOT OPENED. CAND-0162 remains CANDIDATE / PROPOSED ONLY.
# ADR-D9 — Revision Record: In-Place Revisions to CAND-0162

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CAND-0162-ADR-QUALITY-REVIEW-01
**Executor:** Zed · **Date:** 2026-12-15
**Target:** `.fugue/work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md`
**Classification:** Revision provenance record. Substance of the candidate unchanged; status unchanged (CANDIDATE / PROPOSED ONLY).

All revisions were applied in place per commission §13/§3 (candidate may be revised in place but stays PROPOSED; never enters `docs/adr/`). A dated quality-review revision note was added to the candidate above its status footer recording this provenance.

## Revision 1 — §3 ADR-0113 bullet (rewritten)

- **Before:** cited only ADR-0113 P3 and P4; P2 (the pre-authorising provision) and P9 (derivation rule) absent; CAND-0144 described with incorrect status; ED-15 caveat absent.
- **After:** consumes the verbatim ratified text of **P2** — Execution Memory facilities persist through Provider Memory and SHALL NOT become Provider Memory (AP-10; C-5); execution-private namespaces key on execution-unique identity outside L-2 shared-space names; restored state re-enters through governance re-validation — plus the P3 rehydration-routes-via-P2-path clarification, P4 (boundary mechanism, kept) and **P9** (continuity classes derived, never assigned by fiat). Adds the scope note that no ratified ADR governs execution-suspension semantics themselves.
- **Why:** P2 pre-authorises the kind of facility the candidate proposes; omitting it left the candidate's authority basis incomplete against the ratified corpus.

## Revision 2 — §3 adjacent-candidates bullet (rewritten)

- **CAND-0144 status corrected** from implied "PROPOSED" to **Candidate/Draft** (readiness determination READY, 2026-11-12; promotion target ADR-0137; authority external). Tier-4 watch-item added: runtime state classified "transient … never authoritative" — recovery supersedes that tiering only by explicit Authority act.
- **ED-15 caveat added:** related but not equivalent; Mandatory Opening Constraint TOC-ECOS-01 noted; CAND-0162 claims to consume or resolve nothing of ED-15.

## Revision 3 — §13 REC-AD-03 (enriched)

- Adds the P2 facility mechanism: checkpoints persist THROUGH Provider Memory as an Execution Memory facility in an execution-private namespace keyed on execution-unique identity, never becoming Provider Memory records; continuity class derived per P9, not declared.
- Adds the concrete substrate recommendation: the **durable opt-in backend (SQLite-class, realised in WS3-D3)** — in-memory storage cannot satisfy cross-restart recovery; recovery availability is therefore conditional on the composition's storage selection (stated, not hidden).

## Revision 4 — §13 REC-AD-04 (corrected)

- Clarifies that `play_id` is a per-replay construct (`from_existing(is_replay=True)`) and that **recovery lineage is distinct from replay**: recommended mechanism is recovered runs inheriting `execution_id` lineage via `from_existing()` with a fresh `run_id`, lineage evidenced by explicit recovery events — NOT by extending `play_id` semantics. Authority choice preserved between recovery-event attribution and any `play_id` extension (extension not recommended).

## Revision 5 — dated revision note above the status footer

- Records the revision provenance (this document), the spot-verification of all runtime-evidence file:line claims against source, and that substance and status are unchanged.

## What was NOT changed

- §5 option set and the Authority-preference framing (preference, not adoption) — untouched.
- §4 REC-P1..P8 safety principles — untouched.
- §14 REC-01..14 matrix — untouched (re-expressed as REC-G1..G12 in ADR-D7).
- §15 destination and §16 ratification requirements — untouched.
- **Status: CANDIDATE / PROPOSED ONLY** — unchanged in every revision.

**Posture:** no write to `docs/adr/`; no recovery implementation; no ratification represented.
