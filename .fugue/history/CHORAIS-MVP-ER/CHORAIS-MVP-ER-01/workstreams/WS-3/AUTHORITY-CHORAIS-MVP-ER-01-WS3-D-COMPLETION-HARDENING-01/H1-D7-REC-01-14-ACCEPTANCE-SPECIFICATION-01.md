# H1 D7 — REC-01..14 Future Acceptance Specification (Addendum WS3-D-H1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H1)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Classification: INVESTIGATION AND RECORDS ONLY — NO RECOVERY IMPLEMENTATION AUTHORISED

## 1. Status

REC-01..REC-14 are the **future acceptance criteria** for any realisation of RC-WS3D-1
(Execution Checkpointing, Rehydration and Failure Recovery). They are **specifications,
not tests**: nothing here is implemented, run or verified, and no realisation exists
today (capability baseline: H1-D1). They bind the destination workstream once the
Authority commissions it, subject to CAND-0162 ratification (H1-D8).

## 2. REC-01..REC-14 matrix

| # | Requirement | Acceptance evidence required | Safety principle / source |
|---|---|---|---|
| REC-01 | **Stage-boundary suspension semantics** — suspension occurs at stage boundaries only (minimum-viable Option A, if adopted); the loop entrypoint reset (`chorais/runtime/runtime_loop.py:274–277`) becomes conditional under a resume mode | End-to-end suspension/resume demonstration; mid-execution suspension is either impossible by construction or explicitly out of scope fail-closed | REC-P2; H1-D1 D1 |
| REC-02 | **Checkpoint state completeness** — every `RuntimeState` field (`runtime_classes.py:470–478`) and reserved `accumulated_outputs` key (`stage_executor.py:75–84, 94`) is captured or its exclusion is explicit and accepted | Checkpoint schema vs H1-D2 §2–§3 field-by-field reconciliation; no silent omission | REC-AD-02 |
| REC-03 | **Checkpoint persistence through the boundary** — checkpoint data persists via Provider Memory / boundary-routed paths per ADR-0113 P4; no private checkpoint store bypassing governance | Persistence-path evidence showing governance-checked access; substrate choice ratified (REC-AD-03) | REC-P1; ADR-0113 P4 |
| REC-04 | **Execution identity carriage** — recovered executions carry a coherent `ExecutionIdentity` (`chorais/natos/execution_identity.py:24–38`): stable lineage to the interrupted run, distinct per-replay identity, `from_existing()` (L91–107) wired and exercised | Identity evidence in recovery events; no identity collision across runs | REC-P7; REC-AD-04 |
| REC-05 | **Completed-stage ledger** — a completed/pending-stage population exists (new architecture; none today) from which remaining work is derived at resume | Ledger vs `plan.transition_graph` (`runtime_classes.py:462–463`) consistency evidence | REC-AD-05 |
| REC-06 | **Interrupted-stage restart policy** — a partially-completed stage restarts from the beginning of that stage; no partial-stage continuation is claimed (minimum viable) | Restart behaviour demonstration; no restart-from-offset semantics without separate ratification | REC-P3; REC-AD-06 |
| REC-07 | **Side-effect safety** — repeated tool invocation is detectable and controlled: idempotency keys derived from `(execution_id, stage_id, invocation_index)` (`ToolInvocationRequest` fields, `runtime_classes.py:493–500`) **or** a checkpoint-boundary invocation journal — the choice is ratified (REC-AD-07) | Duplicate-invocation detection evidence; negative path for unsafe repetition | REC-P5 |
| REC-08 | **Parallel participant recovery** — deferred participants and forked states (`deferred_stage_ids`, `runtime_loop.py:291`; forks L1040–1049) are journaled at the agreed depth **or** parallel recovery is declared out of scope fail-closed; join eligibility continues to derive exclusively from coordinator evidence (`stage_executor.py:87–94`) | Participant-identity and join-eligibility evidence on recovery, or explicit fail-closed scope | REC-P8; REC-AD-08 |
| REC-09 | **Memory rehydration via governance-checked paths only** — restored memory references resolve through `MemoryBackendProtocol` + governance (`memory_adapter.py:245–262`); no checkpoint resurrection of memory state | Boundary-path evidence; negative test for resurrection attempts | REC-P1; ADR-0113 P3/P4; REC-AD-09 |
| REC-10 | **Governance reauthorisation on resume** — governance context is re-derived per execution from the runtime context, never restored from the checkpoint as authority; `__memory_ops__` budget semantics on resume are explicit | Re-derivation evidence; refusal paths remain refusal paths after resume | REC-P4; REC-AD-10 |
| REC-11 | **Checkpoint compatibility validation** — checkpoints bind a plan-binding digest and schema version; incompatible or unverifiable checkpoints fail closed (no silent fallback) | Incompatible-checkpoint negative-path tests | REC-P6; REC-AD-11 |
| REC-12 | **Recovery/replay/provenance interaction** — checkpoint and recovery events enter the evidence chain with attributable provenance; replay determinism for non-recovered runs is unchanged (identical event ids, `test_ws3d_memory_absence_realisation.py:422–430`; `chorais/memory/boundary.py:24–26`) | Evidence-chain attribution; existing replay tests remain green | REC-P7; REC-AD-12 |
| REC-13 | **Rehydrated-state authority limits** — no execution authority is conferred by restored state alone; every privileged action after resume passes normal governance/admission gates | Authority-scope evidence; negative test for privilege carriage via checkpoint | REC-P4 |
| REC-14 | **Regression and determinism preservation** — the existing replay/event-id suite, Chord fixture corpus, unit regression and XM8 discipline remain green after any realisation; interim XM8 drift attribution continues | Full regression + fixture + XM8 evidence per the programme's accepted baselines | Programme-wide standing obligations |

## 3. Binding relationships

- REC-01..REC-14 operationalise the safety principles **REC-P1..P8** (verbatim-faithful text: H1-D6 §Safety principles; CAND-0162).
- Each REC maps to a REC-AD-01..12 design question in CAND-0162; where the REC leaves a
  choice open (REC-03 substrate; REC-07 idempotency mechanism; REC-08 journal depth),
  the choice is an **UNRESOLVED / Authority decision** item in CAND-0162 §Open questions.
- Acceptance of any realisation is Authority-reserved; the Executor never closes
  RC-WS3D-1 (H1-D6 ratification dependency).

---

*Future acceptance specification only. No criterion has been evaluated because no
realisation exists; REC-01..REC-14 become testable only under a commissioned
destination workstream after CAND-0162 ratification.*
