# WS-E-SR-D8 — Recommended WS-E Roadmap

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-SCOPE-REVIEW-01 (COMMISSIONED) §12 (D8) -->
<!-- Review executor session; no authority act is created by this pack. -->
<!-- AMENDED 2026-12-07: roadmap updated per AUTHORITY-ECOS-F-15-WS-E-RETENTION-DISPOSITION-01 §§9, 11 (outcome classification, family outcome matrices, retention conformance, DEAD-LETTER/DISPATCH-LEDGER, derivation-replay verification). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** AMENDED — approved change register applied (RETENTION-DISPOSITION-01 §§9, 11)
- **Sequencing principle (AMENDED):** recording throughout; candidacy before decision; decision before execution — matching the adopted canonical law `Stimulus → Signal → Handler → Outcome (recorded, classified, closed)` with the evolution chain as specialised branch, and Outcome Classes, Retention Classes, Replay Guarantees, RL-1 and RL-2 as fixed architectural inputs (RETENTION-DISPOSITION-01 §11).
- **Test discipline:** every milestone closes with acceptance tests in the DG-10 D15 discipline (named tests, named guarantees, replay assertions) against the WS-E scope commission (SC-15-E..H).

---

## Milestones (RECOMMENDED)

### WS-E-1 — Signal Family & Handler Contract formalisation
- **Contents (AMENDED):** adopt the Signal Family Inventory (D1, as amended) and handler contract HR-1..HR-8 (D4 §1) as the WS-E governing model; **outcome classification (four classes + Recording/Closure invariants) and family outcome matrices adopted as fixed inputs; per-family Retention Classes and Replay Guarantees (RT-1..RT-4; NONE/SUMMARY/HISTORICAL/AUTHORITATIVE) declared; RL-1/RL-2 conformance checks added to handler registration** (RETENTION-DISPOSITION-01 §§9, 11).
- **Entry:** RETENTION-DISPOSITION-01 issued (satisfied); FC-R1 stimulus-persistence review run and dispositioned (ADDENDUM-07 schedules it at WS-E start).
- **Acceptance:** family/type/handler conformance check implemented, including outcome-class ∈ family Permitted set and retention/replay declarations with the RL-2 floor; no handler can register without a family binding; no code doctrine changes (A-5).

### WS-E-2 — Production handler set (inhabit the surface)
- **Contents (AMENDED):** register the seven candidate handlers (D4 §3, as amended): `MATURITY-EVIDENCE`, `REEVAL-CANDIDATE`, `GOVERNANCE-OBSERVER`, `REPLAY-AUDIT`, `LIFECYCLE-ROUTER`, `DISSONANCE-CANDIDATE`, `DEAD-LETTER` — with the `DISPATCH-LEDGER` provider realising RT-3 storage (WS-E-RT-D3 §3).
- **Acceptance:** every handler resolves to the closed outcome space or typed failure (HR-1); lineage (HR-4) and attribution (HR-5) verified on every produced candidate; idempotency tests (RET-2); RAT-B4-3-15 order preservation under re-dispatch.

### WS-E-3 — Dispatch → Runtime bridge (RS-1)
- **Contents:** bind signal dispatch to the Understanding Runtime entry (RS-1) — the missing bridge (code gap #2); Source discipline (Historical/Replay) enforced at the bridge.
- **Acceptance:** at least one end-to-end path Stimulus → Signal → Handler → Candidate exercised against the live runtime; no hidden state (SRP-3/CONC-1); bridge replay-safe.

### WS-E-4 — Evolution candidate machinery + governance decision surfaces
- **Contents:** executable Transition, Re-Evaluation and Review Candidate assembly (D5 candidacy column) and the RS-16 decision-path tooling that disposes them; promotion path governed-only (DP-DA-C).
- **Acceptance:** every candidate carries mandatory lineage (DP-DA-F); zero auto-execution paths (MUT-5, DP-3=B) — demonstrated by negative tests; governance decision produces new Events only via succession (MUT-1..8).

### WS-E-5 — Re-evaluation end-to-end (SD-5)
- **Contents:** wire `CONFIDENCE_SHIFTED` and ST-9 REVAL requests through `REEVAL-CANDIDATE` to governance decision and `internal/reeval` execution.
- **Acceptance:** full BF-2 flow demonstrable; confidence channels T-1..T-5 respected; no formula minted (WS-B-1-D3 SILENT posture preserved); replay of the whole chain re-derives the outcome.

### WS-E-6 — Replay-execution surface (RO-1..RO-5)
- **Contents (AMENDED):** persisted deterministic assignment of RO-1..RO-5 (D6 §4; code gap #1); `REPLAY_COMPLETED` / `REPLAY_OUTCOME_ASSIGNED` recorded in F-8; **derivation-based replay verification** — re-derive envelopes from Event carriage and confirm HISTORICAL-by-derivation guarantees hold (WS-E-RT-D5 §5).
- **Acceptance:** implementation-checklist item "DG-10 replay outcomes implemented" satisfied; assignment deterministic across repeated replays; Historical/Replay sources never conflated.

### WS-E-7 — Confidence-aware retrieval (T-2) + behaviour audit + integration validation
- **Contents:** T-2 confidence-aware retrieval consumption (WS-E opening scope item); behaviour audit trail per RA-1..RA-8; full-chain integration validation across RS-1..RS-16 with the handler plane live.
- **Acceptance:** retrieval honours thresholds without mutating them; audit trail answers replay/audit/explain for all eight families (D6 §2); WS-S scenario corpus may then exercise behaviour as consumer (COND-DS-C discipline); WS-F consumes disclosed outcomes only.

## Deferred (post-WS-E, per D7 classification)

- Dissonance machinery expansion; F-7 Discovery telemetry activation; stimulus persistence implementation (post FC-R1); F12-FC2 telemetry formality; DP-DA-F term reconciliation; C-2 confidence review; F5-FC1 reinforcement.

## Dependencies and risks

| Milestone | Depends on | Risk carried |
|---|---|---|
| WS-E-1 | Authority disposition of this review | Family-list divergence (report §8.2) must be dispositioned, not bypassed |
| WS-E-2 | WS-E-1 | Handler proliferation beyond reviewed classes — conformance check gates it |
| WS-E-3 | WS-E-2 | Bridge semantics for Replay-sourced signals — Source discipline must hold |
| WS-E-4 | WS-E-2 | Decision-surface scope creep into new governance authority — prohibited (D7 §3) |
| WS-E-5 | WS-E-3, WS-E-4 | None beyond inherited doctrine (engine exists) |
| WS-E-6 | WS-E-3 | Determinism of outcome assignment |
| WS-E-7 | WS-E-2..E-6 | WS-S/WS-F boundaries — consumers, not authors |

## Acceptance contribution

Satisfies commission §12 (deliverable D8). All milestones remain **RECOMMENDED** until the ECOS Authority's disposition act commissions WS-E scope; nothing here authorises work.

*End of WS-E-SR-D8.*
