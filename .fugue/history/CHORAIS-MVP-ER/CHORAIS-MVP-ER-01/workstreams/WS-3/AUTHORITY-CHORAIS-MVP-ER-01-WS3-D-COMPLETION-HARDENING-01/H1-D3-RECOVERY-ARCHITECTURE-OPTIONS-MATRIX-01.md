# H1 D3 — Recovery Architecture Options Matrix (Addendum WS3-D-H1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H1)
Date: 2026-12-15 · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Classification: INVESTIGATION AND RECORDS ONLY — NO RECOVERY IMPLEMENTATION AUTHORISED

## 1. Status of this document

This matrix **compares options; it adopts nothing**. The Authority preference recorded
below is a *preference*, not an adopted decision. Any adoption occurs only through
ratification of CAND-0162 by the disposition Authority (H1-D8).

## 2. The options

**Option A — Stage-boundary checkpointing (minimum viable).** Suspend only at stage
boundaries; capture the full `RuntimeState` (H1-D2 §2–§3) plus beyond-state needs
(H1-D2 §4) at each boundary; resume via a reset-skipping, plan-validated loop
entrypoint. Interrupted (mid-stage) work restarts from the beginning of the
interrupted stage (REC-P3).

**Option B — Operation-boundary checkpointing.** Suspend at finer grain — per tool
invocation / per memory operation inside a stage — requiring partial-stage state
capture (`stage_locals`, in-flight tool call cursors) and per-operation idempotency.

**Option C — Replay-assisted recovery.** No state checkpoint at all: recover by
re-executing from the beginning with the existing deterministic replay machinery,
replaying to the interruption point. (Equivalent to today's replay semantics
re-purposed as recovery; state restoration never occurs.)

## 3. Comparison matrix

| Criterion | Option A — Stage-boundary | Option B — Operation-boundary | Option C — Replay-assisted |
|---|---|---|---|
| **Complexity** | Moderate: one checkpoint locus (stage boundary), one resume entrypoint; bounded extension of `runtime_loop.py:198–778` (reset at L274–277 must become conditional) | High: partial-stage capture of `stage_locals` / tool cursors that today are ephemeral; synchronous stage execution (`stage_executor.execute`) offers no suspension points | Low mechanically (reuses replay), but recovery latency grows with progress; needs a replay-to-offset driver that does not exist |
| **Reliability** | Good: checkpoint state is small, validated (`runtime_classes.py:480–490`), well-defined at boundaries | Fragile: mid-stage state is informal (`stage_locals` dict), `accumulated_outputs` may hold non-serialisable values | High determinism (identical event ids, `test_ws3d_memory_absence_realisation.py:422–430`) but full re-execution re-runs every side effect — unsafe without idempotency |
| **Determinism** | Preserved: recovered runs are a new execution lineage; non-recovered replay unchanged (REC-AD-12) | Preserved with more complex lineage bookkeeping | Strongest — replay determinism is the mechanism itself |
| **Recovery granularity** | Whole stages: at most one stage of work is repeated | Per-operation: minimal repeated work | Whole execution: all work repeated up to the interruption point |
| **Storage requirements** | One checkpoint per boundary: 9 `RuntimeState` fields + 7 reserved keys + beyond-state needs (H1-D2 §2–§4) | Same state plus operation cursors and in-flight stage locals | None beyond existing event/digest evidence |
| **Governance** | Restored state re-enters via governance-checked paths; governance context re-derived per execution (`memory_adapter.py:245–262`) — satisfies ADR-0113 P4 and REC-P4 | Same, plus per-operation governance events at higher frequency | Governance is trivially preserved (plain re-execution through the normal path) |
| **Compatibility** | Minimal loop change; `RuntimeState`/stage semantics untouched; XM8-pinned surfaces at risk limited to the loop entrypoint and a new checkpoint module | Touches `stage_executor.execute` internals (execution surface, XM8-relevant) | Zero code change for mechanism, but changes recovery *semantics* contract only |
| **Implementation cost** | Bounded: checkpoint module, resume entrypoint, ledger, identity wiring (REC-AD-04/05) | High: suspension protocol, partial-state schema, per-operation idempotency (REC-AD-07 becomes mandatory) | Low code / high semantic cost: no true recovery (no state continuation); unacceptable for long executions or non-idempotent side effects without retry contracts (REC-P5) |
| **Failure modes** | Checkpoint incompatibility (mitigated fail-closed, REC-P6); duplicate side effects for the one repeated stage (mitigated by REC-AD-07 choice) | State-capture errors inside stages; idempotency-key collisions; much larger blast radius | Duplicate side effects across the whole prefix; recovery time unbounded; not a recovery capability in the REC-P2 sense |

## 4. Authority preference (recorded, NOT adopted)

The Authority preference for **Option A (stage-boundary checkpointing) as the minimum
viable** recovery architecture is recorded as a preference. It is consistent with:

- The evidence: the stage boundary is the natural, lowest-risk suspension locus
  (`runtime_loop.py` stage loop; state reset at L274–277 is the only reset locus).
- REC-P2 / REC-P3: replay is not recovery; restart-from-beginning for interrupted
  stages is acceptable at minimum viability.
- ADR-0113 P3/P4: checkpoint persistence must be boundary-routed through Provider
  Memory with governance re-validation; checkpoint resurrection of memory state is
  forbidden regardless of option.

Option B and Option C are **not rejected**; they remain available to the disposition
Authority. Option C in particular remains the governing model for *replay* (unchanged),
and any recovery design must compose with it (REC-AD-12).

## 5. Failure modes common to all options

1. **Duplicate side effects** — no idempotency ledger exists today
   (`runtime_classes.py:493–500`; `stage_executor.py:2078–2085, 2091–2098`); any option
   that repeats work must pair with REC-AD-07 (idempotency keys or invocation journal —
   choice UNRESOLVED).
2. **Parallel participants** — `deferred_stage_ids` and forked states are process-local
   (`runtime_loop.py:291, 1040–1049`); all options require either journaling or a
   fail-closed declaration that parallel recovery is out of scope (REC-AD-08, depth UNRESOLVED).
3. **Governance reauthorisation** — mandatory re-derivation on resume in all options
   (REC-P4; `memory_governance.py` per-request model makes this natural).
4. **Replay interaction** — recovered executions must enter the evidence chain without
   breaking replay determinism for non-recovered runs (REC-AD-12).

---

*Comparison only. No option is adopted, implemented or authorised. Allocation:
CAND-0162 (H1-D4/H1-D5).*
