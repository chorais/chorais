# Programme Summary — HITL-3

**Artefact class:** programme-state record (frozen archive)
**Generated:** 2026-10-14, programme-close execution
**Canonical location:** `.fugue/history/HITL-3/programme-state/programme-summary.md`
**Standing:** archival record of final programme state; preserves what happened, grants nothing, opens nothing.

---

## Programme

**HITL-3**

| Field | Value |
| --- | --- |
| Opened | 2026-09-07 — "HITL-3 — Critical Resolution & Hardening" (eight-item issue intake HITL-3-001…008) |
| Final tranche closed | 2026-10-13 — Batch P (P-R15 verbatim closure authority; ratified P-R14; disposition CLOSED, not CLOSED WITH RECORDED VARIANCE) |
| Completion authority exercised | 2026-10-14 — AUTHORISED_COMPLETE_WITH_ROUTED_DEBT |
| Programme closed / retired | 2026-10-14 — programme-close execution (see `programme-closure-record.md`) |
| Classification | Hybrid Programme |

## Lifecycle

**A → P** — executed lineage: A, B, C, C+1, D, D+1, E, F, G, H, I, J, K, L, M, N, O, P (one announced-but-never-executed batch, D+2; one planned successor batch never recorded, G.7). Batches A–G executed before Fugue governance existed; Batch N (2026-10-06) was the first Fugue-governed tranche; N, O, P ran under DECOR-X.9.1.

## Programme Classification

**Hybrid Programme** — opened before programme-open, programme-determine, readiness-determine, and programme-close existed; evolved through multiple Fugue governance generations; gained formal tranche governance only in its later lifecycle. Absent programme-open artefacts are recorded as the Legacy Programme Governance Gap — a governance-evolution observation, not a closure defect (`programme-closure-record.md` §2).

## Determination Result

**COMPLETE WITH ROUTED DEBT** — `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 7 (L436–448). The determination is an analysis artefact by its own standing (L8–14); it was **accepted as the determination-of-record** by the Completion Authority (`completion-authority-record.md` §3.3) under the Legacy Programme Rule.

## Readiness Result

**CONDITIONALLY_READY** — confidence 65 (MODERATE). `readiness-determination.md` (FM-29 Validation Activity 2 rehearsal; decision support only — it does not perform the ECOS Readiness Determination). Condition mapping recorded by the Completion Authority (§9): C1 satisfied by the completion-authority record; C5 satisfied by the Batch P commits (`a5e2d52e`/`0d20ecba`); C6 accepted via the Legacy Programme Rule; **C2, C3, C4 remain open for the successor stage**.

## Completion Authority

**AUTHORISED_COMPLETE_WITH_ROUTED_DEBT** — `completion-authority-record.md`, decision date 2026-10-14, Tech Lead directive provenance. Authority questions Q1–Q5: YES / YES / NO / YES / NO. ECOS recognised as the authorised successor destination (§10); opening ECOS, charter approval, tranche naming, and the ECOS Readiness Determination are separate future authority acts.

## Successor

**ECOS** — authorised as successor **destination** for all routed HITL-3 items (`Batch-P/SUCCESSOR_INPUTS.md` §2, §6). The DRAFT successor tranche charter (`Batch-P/SUCCESSOR_TRANCHE_CHARTER.md` — Status DRAFT, NOT APPROVED, identity TBD BY AUTHORITY) remains raw material for the successor stage.

## Debt Posture (final)

| Class | Count | Disposition |
| --- | --- | --- |
| Resolved | 14 | consumed within HITL-3 (determination Part 7 §Resolved) |
| Routed | 12 rows | destinations recorded, **0 UNKNOWN** (`Batch-P/SUCCESSOR_INPUTS.md` §2) |
| Deferred / paused | 5 | constraints in force — ADR-RX-01 standing pause; post-closure cluster execution/activation + unfencing require separate recorded authority (P-S1/P-S2 expired); O-R10 consensus-before-arbitration binding; 18 deferred FM items + 2 methodology questions in the baseline-review queue; artifact-set-wide SHA pinning delegated to RC |
| Abandoned | 11 | closed as abandoned with recorded evidence |
| Unknown | 5 | each with a recorded disposition path |

Plus 14 capability boundaries in three groups (`SUCCESSOR_INPUTS.md` §4) and one successor-stage item created by the readiness rehearsal: consolidation of the ECOS entry-debt register into a standalone artefact (T2/C4 — recorded, routed to the successor stage).

## Historical Significance

First programme spanning the pre-Fugue and programme-governance eras. It began as a bug-fix campaign with no governance tooling and ended as the **provenance source for the programme governance layer itself** — programme-determine, readiness-determine, programme-open, programme-close, and History Root governance were all designed against, validated on, or exercised first through HITL-3 (evidence and declaration in `programme-closure-record.md` §10). Its final records are trustworthy not because they are optimistic but because they are auditable: claims classified, boundaries visible, uncertainty refused promotion into fact.

## Purpose (recorded evolution)

- **Original:** fix eight blocking production issues; "100% determinism, zero regressions"; prepare for GA.
- **Realised (P charter, verbatim):** "Complete governed cluster cognition as LLM-executing and deployment-reachable while retiring remaining HITL-owned capability and governance debt prior to ECOS consideration."
- **Throughline:** determinism and governance-first reliability of the runtime — with at least four material re-scopes and an unplanned meta-objective (from Batch N onward): the live incubation and field test of the Fugue governance methodology.

## Notable Outcomes

- Governed cluster cognition executes end-to-end — deterministic and, on the provider route, LLM-executing — within the ONE authoritative pipeline; per-run evidence persisted by default and retrievable by trace-hash identity; installed-surface reachability of the deterministic path; provenance frozen under authority (P7 digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`).
- Full-suite failure taxonomy driven to zero twice (Batch L 17,435/17,435; Batch M certified); at determination verification: xm8 lockdown 3 + 409 green; P1/P3/P4.5 31 + 25 green; 18,929 tests collected.
- Unified grammar system: persona grammar, four-layer lowering pipeline (Assembly→Scena→IR→EffectiveIR), runtime hydration and replay, governance-ingress writer, handoff contract (coverage 1.0), structured consumption (adoption fidelity 672/672).
- Governance corpus canonicalised to the History Root non-destructively (671 files / 115 dirs / 11,969,830 bytes — `HISTORY_MIGRATION_REPORT.md`).
- Honest capability fencing preserved throughout: boundaries recorded, never upgraded; claim triage 11 Reasonable / 5 Premature / 6 False.

## Archive Contents

- `programme-state/`: `tranche-map.md` · `programme-summary.md` (this file) · `closure-checklist.md` · `programme-state-summary.md`
- `programme-history/`: `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` · `completion-authority-record.md` · `readiness-determination.md` · `readiness-authority-brief.md` · `programme-closure-record.md`
- Referenced in place (preserved originals, not duplicated): the batch corpora under `.fugue/history/HITL-3/` (batch-H … Batch-P), the pre-H corpus under `.fugue/history/HITL/`, the FM-29 validation workspace at `.fugue/state/fm-29-validation/` (readiness-gap-register.md, rehearsal programme-close-checklist.md, closure-blockers.md), and `.fugue/HISTORY_MIGRATION_REPORT.md`.
- Path note for historical references: documents written before the History Root canonicalisation cite `conversation_history/…` locations; the migrated equivalents live under `.fugue/history/…` (e.g. `conversation_history/HITL/…` → `.fugue/history/HITL/…`).