# H1 D6 — Recovery Future Concern Record RC-WS3D-1 (Addendum WS3-D-H1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H1)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Classification: INVESTIGATION AND RECORDS ONLY — NO RECOVERY IMPLEMENTATION AUTHORISED

## Concern record (authoritative)

| Field | Record |
|---|---|
| Concern ID | RC-WS3D-1 |
| Title | Execution Checkpointing, Rehydration and Failure Recovery |
| Priority | HIGH (Addendum WS3-D-H1 §6) |
| Origin | WS3-D Completion Hardening (ADDENDUM WS3-D-H1, 2026-12-15); Programme: Chorais MVP Execution Realisation, Tranche CHORAIS-MVP-ER-01 |
| Status | OPEN, RECORDED — ADR CANDIDATE ALLOCATED, NO IMPLEMENTATION AUTHORISED |
| Proposed destination | Chorais Runtime Resilience successor workstream or tranche (to be established by the Authority) |
| Allocated ADR candidate | CAND-0162 — `.fugue/work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md` (Status: CANDIDATE / PROPOSED ONLY) |
| Proposed options | A stage-boundary checkpointing (minimum viable — Authority *preference*, not adopted; H1-D3) · B operation-boundary checkpointing · C replay-assisted recovery |
| Outstanding decisions | REC-AD-03 (checkpoint persistence substrate — proposed Provider Memory via the boundary per ADR-0113 P4, choice UNRESOLVED), REC-AD-04 (ExecutionIdentity wiring — proposed, adoption UNRESOLVED), REC-AD-07 (idempotency keys vs invocation journal — UNRESOLVED choice), REC-AD-08 (parallel-participant journal depth — UNRESOLVED), REC-AD-10 aspects (memory-delta and `__memory_ops__` budget semantics on resume), plus all twelve REC-AD items requiring Authority ratification (CAND-0162 §Open questions) |
| Implementation prerequisites | CAND-0162 ratification by the disposition Authority; commissioning of the destination workstream; completed/pending-stage ledger design; execution-identity wiring (`chorais/natos/execution_identity.py:24–38`, `from_existing()` L91–107 currently unwired); checkpoint serialisation profile for `accumulated_outputs` / `stage_locals` (H1-D2 §6) |
| Security / governance requirements | Restored state confers no execution authority (REC-P4); governance context re-derived per execution, never restored as authority (REC-P4; `memory_adapter.py:245–262` per-request enforcement); memory rehydration only via governance-checked boundary paths — never checkpoint resurrection (ADR-0113 P4); incompatible/unverifiable checkpoints fail closed (REC-P6); attributable provenance preserved (REC-P7) |
| Reconsideration trigger | The Authority opens a runtime-resilience commission or a WS3 successor workstream; or any commission proposing to modify the runtime loop entrypoint (`chorais/runtime/runtime_loop.py:274–277`), execution identity, or the memory boundary continuity classes (`chorais/memory/boundary.py:208–218`) |
| Acceptance criteria | REC-01..REC-14 future acceptance matrix (Addendum WS3-D-H1 §8; standalone specification: H1-D7) |
| Ratification dependency | **CAND-0162 ratification is required before any implementation.** No recovery implementation is authorised by this record, the commission, or the addendum |

## Safety principles binding any future realisation (REC-P1..P8)

1. **REC-P1 — Persistence ≠ checkpointing.** Durable memory (e.g. opt-in SQLite backend) is not execution-state checkpointing; the two are distinct capabilities.
2. **REC-P2 — Replay ≠ recovery.** Replay is deterministic re-execution producing identical event ids (`test_ws3d_memory_absence_realisation.py:422–430`; `chorais/memory/boundary.py:24–26`); recovery is state restoration/continuation. Neither substitutes for the other.
3. **REC-P3 — Restart ≠ idempotence.** Restarting an interrupted stage from its beginning is not the same as guaranteeing its side effects are safe to repeat; side-effect safety requires its own contract.
4. **REC-P4 — Rehydrated state confers no execution authority.** Restored state alone authorises nothing; governance revalidation is mandatory on resume.
5. **REC-P5 — Completed side effects are not repeated without an accepted retry/reconciliation contract.**
6. **REC-P6 — Incompatible or unverifiable checkpoints fail closed.**
7. **REC-P7 — Attributable provenance is preserved** through suspension, checkpointing and rehydration.
8. **REC-P8 — Concurrent recovery preserves join eligibility and participant identity** (coordinator evidence — `merge_order` / `decision.winner` — remains the sole eligibility source, `stage_executor.py:87–94`).

## DESTINATION RECONCILIATION

Why this concern is recorded here rather than in `.fugue/future/` or FCQR:

1. **FCQR is mutated only by authority acts (change rule 1).** `.fugue/future/fcqr/INDEX.md`
   is the authoritative future-concerns registry, opened 2026-11-25 by AD-FCQR-OPEN-01.
   The Executor does not create FCQR rows; **no FCQR row is created by this deliverable**.
2. **No existing destination view in `.fugue/future/` matches** a runtime-resilience
   successor: the available views (`gov/`, `ecos/`, `dx/`, `rc/`, `post-1.0/`,
   `unestablished/`) do not contain a runtime-resilience/execution-recovery destination,
   and creating a new `.fugue/future/` view is an authority-level structural act.
3. **Precedent model.** The precedent for executor-recorded standalone concerns is the
   ECOS-J documentation record (`.fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md`,
   recorded 2026-12-14 under commission §12) — used because its destination (ECOS-J) was
   an *established external* Fugue destination. Here the destination is a
   **programme-internal successor** (a Chorais Runtime Resilience workstream/tranche that
   does not yet exist), so there is no established external view to record into. The
   authoritative concern record is therefore kept in **MVP programme records** (this
   work dir, H1-D6) and indexed in the **MVP residual-concerns register**
   (`.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`, entry **R-24 ·
   RC-WS3D-1**, added additively).
4. **Promotion path.** Promotion of RC-WS3D-1 into a `.fugue/future/` view or an FCQR
   row occurs via the **authority act that establishes the destination programme** —
   at that point the destination exists and the concern can be recorded in its
   authoritative Fugue location by that act.
5. **Related-not-duplicate.** ED-15 ("Carry heterogeneous federation proof boundaries",
   `.fugue/future/future-concern-register.md` ~L406 — Current Status: heterogeneous
   governed outcomes/recovery Unsupported) is federation-scoped and addresses
   cross-estate governed outcome/recovery evidence; RC-WS3D-1 is intra-runtime execution
   recovery of the canonical Chorais runtime. Cited as related (H1-D4 §2.3); no
   supersession, no merge, no duplicate identifier.

---

*This record preserves an obligation; it does not discharge it, open the destination
workstream, or authorise implementation. Status changes occur only through Authority
decisions (register RC-AC-10).*
