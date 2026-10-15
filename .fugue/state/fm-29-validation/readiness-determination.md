# Readiness Determination — HITL-3 → ECOS Entry

**Date:** 2026-10-14
**Skill:** `readiness-determine` v0.1 (Draft) — executed as **FM-29 Validation Activity 2** (rehearsal of the unexercised ECOS Readiness Determination stage)
**Standing:** Decision support only. This determination performs no authority act, grants no approval, creates no governance state, and does not perform the ECOS Readiness Determination — which remains an unexercised tech-lead authority stage (`.fugue/state/prior-tranche.md` §Successor-Input Location; `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §2 row 1).
**Target State:** ECOS Entry
**Placement note:** the skill names three output files but specifies no locations (FM-29 finding F3); these decision-support outputs are placed in working state at `.fugue/state/fm-29-validation/` — not programme records. This file is not a programme-record determination.

---

## Phase 1 — Current State

All claims from recorded evidence; nothing upgraded.

| Dimension | Recorded state | Evidence |
|---|---|---|
| Programme status | HITL-3's final tranche Batch P **CLOSED** 2026-10-13 (CLOSED — not CLOSED WITH RECORDED VARIANCE); no active tranches | `.fugue/state/prior-tranche.md` §Final Disposition, §Closure Date; `.fugue/state/tranche-map.md` Batch-P row (L90–122) |
| Determination posture | Programme completion determination exists as a **non-authoritative analysis artefact**: COMPLETE WITH ROUTED DEBT; the formal HITL-3 Completion Determination authority stage is unexercised by design | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §Standing of This Document (L8–14), §Determination (L436–444) |
| Capability state | Governed cluster cognition executes end-to-end — deterministic and, on the provider route, LLM-executing — within the ONE authoritative pipeline; per-run evidence persisted and trace-hash-retrievable; installed-surface reachability of the deterministic path; provenance frozen (digest `72586f2b…8c6`) | `.fugue/state/prior-tranche.md` §Capability Summary; `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L318–335 (Demonstrated/operational table) |
| Capability boundaries | Operator-facing provider invocation from installed CLI **NOT evidenced** (routed to ECOS entry-debt register); provider validation bounded to one recorded target (DP-7); suite not green — R2/R3 ratified recorded drift with owners; CS5 Closed Not Exercised; ADR-RX-01 paused; multi-node distributed execution not proven | `.fugue/history/HITL-3/Batch-P/SUCCESSOR_INPUTS.md` §4 (items 1–14); `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L337–346 |
| Material state | Batch P capability state **uncommitted**: HEAD `b40c4439` (Batch O), 64 modified files / ~12,431 insertions in the working tree | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §A material provenance caveat (L353–355), L40 |
| Governance state | Verbatim signed authority records through P-R15; standing pauses in force (ADR-RX-01; post-closure cluster execution/activation authority expired with Batch P); routed debt 12 rows + 14 boundaries, 0 UNKNOWN destinations | `.fugue/state/prior-tranche.md` §Standing Pauses; `SUCCESSOR_INPUTS.md` §2, §4, §5 |
| Debt state | 14 resolved / 12 routed / 5 deferred-paused / 11 abandoned / 5 unknown items, each dispositioned with destinations | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 (L359–435) |
| Programme-open artefacts | **None exist** — HITL-3 predates the layer (no charter, completion model, debt register, or programme map) | Verification by absence: no such files under `.fugue/history/HITL-3/` or `.fugue/state/` (listings, 2026-10-14); corroborated by FM-29 validation run 3, Phase 1 |
| Governance corpus | Canonical at `.fugue/history/` (671 files / 115 dirs / 11,969,830 bytes); originals retired non-destructively; `conversation_history/RELOCATED.md` pointer | `.fugue/HISTORY_MIGRATION_REPORT.md` §1 |

---

## Phase 2 — Target State: ECOS Entry

The target state is recorded, not invented: the P-R15 post-closure sequence names the ECOS Readiness Determination as the next authority stage, and the DRAFT successor charter's strategic objective defines the ECOS entry intent.

| Source | Contribution to target model |
|---|---|
| `.fugue/state/prior-tranche.md` §Successor-Input Location; `SUCCESSOR_INPUTS.md` §2 rows 1–2 | ECOS Readiness Determination is a recorded, unexercised authority stage — this run rehearses its decision support |
| `.fugue/history/HITL-3/Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` §2–§3 (L16–23) | ECOS entry intent: consume the recorded ECOS entry debt so the governed cluster capability becomes operator-reachable end-to-end |
| `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §B (L515–526) | Entry posture: structural conditions satisfied on recorded evidence; what remains is precisely the authority act; consolidate the register; CLI Mode B as first debt candidate; carry R2/R3 |

**Candidate target requirements** (assembled from the recorded sources above; not yet an authority-recorded criteria set — that absence is itself gap G3):

- **T1** — A programme determination of record exists and is consumable by the successor.
- **T2** — The ECOS entry-debt register is physically consolidated as a standalone artefact.
- **T3** — Entry-debt items carry terminal destinations and owners.
- **T4** — Successor identity and charter are approved.
- **T5** — The capability floor is demonstrated with honest recorded boundaries.
- **T6** — The governance corpus is consumable by the successor without active-state artefacts.
- **T7** — Standing pauses are carried forward and visible.
- **T8** — Material state is committed, or its absence is recorded as a named variance.

---

## Phase 3 — State Comparison

| Requirement | Classification | Evidence |
|---|---|---|
| T1 determination of record | **PARTIALLY SATISFIED** | Analysis artefact exists with COMPLETE WITH ROUTED DEBT (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L438–444); declared non-authoritative (L8–14); authority stage unexercised (`SUCCESSOR_INPUTS.md` §2 row 1 post-recording note) |
| T2 register consolidated | **UNSATISFIED** | "the register is recorded as routing rows across Batch P closure records; no standalone file located" (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L431); §B.2 recommends consolidation before ECOS opens (L518) |
| T3 destinations and owners recorded | **PARTIALLY SATISFIED** | Recorded and complete (12 routing rows, 0 UNKNOWN; `SUCCESSOR_INPUTS.md` §2; §4.2 item 5) — but physically distributed (see T2) |
| T4 successor identity/charter approved | **UNSATISFIED** | "Status: DRAFT / Authority: NOT APPROVED"; identity "TBD BY AUTHORITY" (`SUCCESSOR_TRANCHE_CHARTER.md` L1–6, L14; `SUCCESSOR_INPUTS.md` §7.1) |
| T5 capability floor demonstrated | **SATISFIED** | Ratified capability statement (`.fugue/state/prior-tranche.md` §Capability Summary; `BATCH_P_CAPABILITY_ASSESSMENT.md` §4–§8 as ratified at P-R14); demonstrated/operational table with per-claim evidence (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L318–335); boundaries recorded, never upgraded (L337–346) |
| T6 corpus consumable | **SATISFIED** | Migration verified (`.fugue/HISTORY_MIGRATION_REPORT.md` §1, §3); successor-consumption notes recorded (`SUCCESSOR_INPUTS.md` §7.5) |
| T7 standing pauses carried | **SATISFIED** | Four pauses/expiries carried with sources (`SUCCESSOR_INPUTS.md` §5; `.fugue/state/prior-tranche.md` §Standing Pauses) |
| T8 material state committed or variance recorded | **UNSATISFIED** | 64 modified files / ~12,431 insertions uncommitted; HEAD at Batch O (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L353–355) |

---

## Phase 4 — Readiness Gaps

Full register with owners and proposed dispositions: `readiness-gap-register.md` (same directory).

| Gap | Type | Summary |
|---|---|---|
| G1 | Capability | Operator-facing provider invocation from the installed CLI not evidenced — the one recorded claim boundary between demonstrated capability and ECOS's likely first user-visible goal (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L339, L519) |
| G2 | Governance | ECOS entry-debt register not physically consolidated (L431, L518) |
| G3 | Governance | No programme-open artefacts — readiness anchored to reconstructed intent (determination + successor inputs) rather than charter/completion-model commitments |
| G4 | Governance | Successor identity TBD; charter DRAFT/NOT APPROVED (`SUCCESSOR_TRANCHE_CHARTER.md` L1–14) |
| G5 | Debt | R2/R3 suite drift inherited with 18,929 collected tests (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L341, L520) |
| G6 | Evidence | Material state uncommitted (L353–355) |
| G7 | Governance | HITL-3 Completion Determination authority stage unexercised (`SUCCESSOR_INPUTS.md` §2 row 1) |
| G8 | Debt | 18 deferred FM items + 2 open methodology questions; unowned queue item persists (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L407) |

---

## Phase 5 — Readiness Risk Assessment

Evidence-backed risks only; none speculative.

| Risk | Type | Evidence |
|---|---|---|
| R1 — ECOS opens against a material state divergent from its documentary state (uncommitted Batch P surface; ~12,431 lines) | Transition | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L353–355, L40 |
| R2 — Suite drift (R2/R3) inherited by a successor that should want the taxonomy-back-to-zero ritual early, not late | Operational | `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L341, §B.4 (L520) |
| R3 — Readiness assessed against reconstructed intent; no charter/completion-model exists to test against, so the T1–T8 set is candidate, not authority-recorded | Governance | FM-29 finding F5; `SUCCESSOR_TRANCHE_CHARTER.md` L1–6; `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §A.8 (L513) |
| R4 — Grammar-gate re-closure posture remains UNKNOWN (programme-level open note) | Unknown | `SUCCESSOR_INPUTS.md` §2 row 7; `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` L350 |

---

## Phase 6 — Authority Support Assessment

What recorded authority would be **asked to accept** (this assessment never grants acceptance):

1. **Determination standing** — accept the analysis artefact as the determination of record for transition planning, or commission a formal `fugue-programme-determine` run first (G7/T1).
2. **Routed debt acceptance** — G1 items into the ECOS entry-debt register (recorded destination: `SUCCESSOR_INPUTS.md` §2 row 3); R2/R3 carried with their recorded owners (rows 4–5); register consolidation (G2) as a pre-entry task; G8 to the next baseline review.
3. **Capability boundaries as entry posture** — DP-7 provider-validation bound; suite-not-green (ratified drift); CS5 Closed Not Exercised; ADR-RX-01 paused.
4. **Material-state variance** — accept T8's absence as a named variance, or remediate (commit) before entry (G6).

What would be **asked to waive**: nothing recommended for waiver — the standing pauses remain in force by their own terms (`SUCCESSOR_INPUTS.md` §5).

What would be **asked to defer**: successor identity/charter approval (G4) — sequenced after the two determination stages per the P-R15 post-closure sequence.

---

## Readiness Classification

**CONDITIONALLY_READY** — confidence 65 (MODERATE).

Justification:

- **Not READY**: T2, T4, T8 are UNSATISFIED and the two programme-level authority stages are unexercised by design.
- **Not NOT_READY**: no material capability blocker for ECOS Entry exists — the capability floor is evidenced (T5 SATISFIED), and the largest capability gap (G1) is routed by design *into* the ECOS entry-debt register, i.e. it is the successor's own first work candidate, not a bar to entry (`HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` §B.1: "The ECOS Entry Gate's structural conditions are, on the recorded evidence, satisfied").
- **Why CONDITIONALLY_READY rather than READY_WITH_ACCEPTED_GAPS**: defined conditions remain outstanding — the authority stages themselves (G7 + acceptance of this assessment), charter approval (G4), register consolidation (G2), and material-state disposition (T8/G6). Transition may proceed only if these conditions are subsequently satisfied. That is the skill's CONDITIONALLY_READY definition, and the acceptance set is not yet accepted by any recorded authority.

Confidence basis: every current-state claim cites ratified records; the target-requirement set is an assembly from recorded sources rather than an authority-recorded criteria set (G3's cause), and confidence is reduced accordingly — not upgraded.