# H1 D8 — Authority Ratification and Commissioning Brief (Addendum WS3-D-H1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H1)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Classification: INVESTIGATION AND RECORDS ONLY — NO RECOVERY IMPLEMENTATION AUTHORISED

## 1. What the Executor has done (for the Authority's information)

Investigation and records only, per the addendum mandate: capability inventory
(H1-D1), checkpoint/rehydration boundary assessment (H1-D2), options matrix with the
Authority's recorded Option A preference as *preference only* (H1-D3), ADR allocation
CAND-0162 under highest-existing-number discipline (H1-D4/H1-D5), authoritative
concern record RC-WS3D-1 (H1-D6), future acceptance matrix REC-01..14 (H1-D7), and an
additive register entry R-24 in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`.
No implementation, no `docs/adr/` write, no FCQR mutation, no source changes.

## 2. Ratification requirements (what the Authority must decide)

1. **Disposition of CAND-0162** (`.fugue/work/adr-candidates/CAND-0162-execution-suspension-checkpointing-rehydration-recovery.md`,
   Status: CANDIDATE / PROPOSED ONLY). The candidate is deliberately incomplete as a
   decision: twelve design questions REC-AD-01..12 are answered with evidence-backed
   proposals or explicitly marked **UNRESOLVED — Authority decision required**. The
   Authority may:
   - direct **quality review / strategic assessment / readiness determination**
     (sidecar lifecycle per the candidates README CM-3) before disposition, or
   - disposition directly (ACCEPT → promotion to `docs/adr/ADR-0162` per CM-2/CM-4;
     REJECTED / DEFERRED → retained in the candidates directory with disposition recorded).
2. **Resolve the UNRESOLVED items** — at minimum: REC-AD-03 (checkpoint persistence
   substrate; proposed Provider Memory via the boundary per ADR-0113 P4), REC-AD-04
   (ExecutionIdentity wiring adoption), REC-AD-07 (idempotency keys vs invocation
   journal), REC-AD-08 (parallel-participant journal depth). All others carry
   evidence-backed proposals the Authority may accept or amend.
3. **Confirm or amend the Option A preference** (stage-boundary checkpointing as
   minimum viable — H1-D3 §4). The preference is *recorded, not adopted*; Options B
   and C remain available.
4. **Establish the destination** — confirm (or redirect) the proposed destination
   "Chorais Runtime Resilience successor workstream or tranche" (RC-WS3D-1, H1-D6).
   This is the act that would also justify promoting RC-WS3D-1 into a `.fugue/future/`
   view or FCQR row (H1-D6 DESTINATION RECONCILIATION §4).
5. **Composition check** — confirm CAND-0162 composes without conflict with
   ADR-0113 (honoured: P3 replay-not-resume; P4 governance-revalidated recovery source),
   CAND-0144 (preservation scope — distinguished, H1-D4 §2.2), and the federation
   recovery lineage ED-15 (related, not duplicate, H1-D4 §2.3).

## 3. Proposed commissioning destination

**Chorais Runtime Resilience successor workstream or tranche** (programme-internal
successor; not yet established). On commissioning, that workstream inherits:

- the capability baseline (H1-D1), state inventory (H1-D2) and options analysis (H1-D3);
- the allocated candidate CAND-0162 (H1-D5) and its twelve REC-AD questions;
- the acceptance matrix REC-01..14 (H1-D7) as its acceptance criteria;
- the binding safety principles REC-P1..P8 (H1-D6);
- the ratification dependency: **CAND-0162 ratification is required before any
  implementation.**

Alternative destinations the Authority may prefer: a WS3 successor stage under
CHORAIS-MVP-ER-01; a standalone corrective commission; or deferral into an existing
future-concern view with an Authority-created destination.

## 4. What the Executor has NOT done (explicit non-authorisations honoured)

- No recovery implementation of any kind (no checkpoint, resume, rehydration or dedup code).
- No write to `docs/adr/` (no adoption claimed; H1-AC-02 satisfied — no duplicate ADR).
- No FCQR mutation (FCQR rows are authority acts only; H1-D6 DESTINATION RECONCILIATION).
- No source-code changes; no pinned/XM8 surface modified.
- Register change is additive only: R-24 entry appended in a dated addendum section;
  every existing byte of `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` unchanged.

## 5. Residual risks to surface in ratification

1. **Duplicate side effects** remain possible today on any crash-restart because no
   invocation record persists outside the process (H1-D2 §5; REC-AD-07 UNRESOLVED).
2. **Parallel recovery depth** is the least-evidenced area — `deferred_stage_ids` and
   forked states are process-local (`runtime_loop.py:291, 1040–1049`); a fail-closed
   out-of-scope declaration is a legitimate minimum-viable outcome (REC-AD-08).
3. **The stale README allocation note** (`.fugue/work/adr-candidates/README.md` ~L46,
   "next free = 0109") should be corrected by a maintenance act outside this
   commission's write scope (flagged, H1-D4 §1).

---

*Brief for the Authority. Nothing herein ratifies, adopts or implements; all status
changes remain Authority-reserved.*
