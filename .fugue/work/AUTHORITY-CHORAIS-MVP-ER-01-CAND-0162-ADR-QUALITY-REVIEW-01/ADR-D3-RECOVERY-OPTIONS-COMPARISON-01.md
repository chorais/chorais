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
