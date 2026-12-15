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
