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
