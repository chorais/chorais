# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/ECOS-ecosystem-expansion/ECOS-A/session-log.md`

Status: ACTIVE
Tranche: ECOS-A
Megatranche/Branch: ECOS (programme: ECOS-ecosystem-expansion)
Formal name: Stage & Action Semantics Unification
Classification: Foundation tranche (authority, Q1)
Opened: 2026-10-15
Authority grants:
  A1 pause lifts: (verbatim) "No lifts authorised. All standing pauses and inherited constraints carry forward unchanged. Specifically: ADR-RX-01 remains in force. Cluster authority remains ungranted. P-R2 remains expired. O-R10 remains binding." — i.e. none required; nothing lifted.
  A2 opening authorisation: (verbatim) "Authorised By: figurativelycthulhu. Role: Tech Lead. Authority Basis: ECOS programme-open completed 2026-10-15. Programme status: OPEN. All tranche-open preconditions satisfied. Authority Decision: ECOS-A authorised to open."
  A3 precondition decisions: (verbatim, one per item)
    - Register §A1 (CLI Mode B transport wiring + operator-facing installed-CLI provider invocation): "Decision: Re-route. Disposition: RE-ROUTE. Destination: ECOS-D Plugin Formalisation & Architecture (1st Pass). Rationale: CLI Mode B and operator-facing provider invocation are provider-surface concerns, not semantic-unification concerns. ECOS-A should establish the semantic model. ECOS-D should define how providers formally plug into that model. D1 remains inherited debt. It is not ECOS-A's mission."
    - Register §A2 (DP-7 arbitrary-provider validation boundary): "Re-affirm. DP-7 boundary reaffirmed unchanged. No narrowing. No expansion. Real-wired-tests discipline remains reserved for any future modification."
    - P-S4–P-S8 standing-rule re-adoption: "Re-adopt. P-S4 P-S5 P-S6 P-S7 P-S8 re-adopted for ECOS-A. Treat as standing tranche rules."
DECOR anchor: DECOR-ECOS.1 (ECOS-A Tranche Activation)
Charter provenance: TIER-2 (`programme-charter.md` §10 + `.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4.1 + `programme-completion-model.md` §2; no ECOS-A-specific successor charter exists — confirmed by authority Q7)
Predecessor: HITL-3 Batch P — CLOSED 2026-10-13, RATIFIED; evidence: `.fugue/state/prior-tranche.md` §Closure Authority (verbatim P-R15), §Closure Record Location. Dependency batches: Batch M (CLOSED 2026-10-06; `.fugue/history/HITL-3/Batch-M/session-log.md` §39) · Batch N (CLOSED 2026-10-08; `.fugue/history/HITL-3/Batch-N/closure-authority-record.md`, `closure-record.md`, `ratification-record.md`).
Location (programme records): `.fugue/history/ECOS-ecosystem-expansion/ECOS-A/`
Results location: `tests/results/ECOS/ECOS-A/`
Personnel: Tech Lead figurativelycthulhu · Mode: ECOS Governance + Semantics Unification · Executor: unchanged at activation

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| 1 | Dependency Batch M (unified grammar) closed | MET | `.fugue/history/HITL-3/Batch-M/session-log.md` §39 (closure ruling); `m1-closure-report.md`, `m2-closure-report.md` present |
| 2 | Dependency Batch N (unified runtime contracts) closed | MET | `.fugue/history/HITL-3/Batch-N/closure-authority-record.md`, `closure-record.md`, `ratification-record.md`, `TRANCHE_CLOSURE_REPORT.md` |
| 3 | Programme entry condition C2 (readiness accepted) | MET | `ECOS_READINESS_AUTHORITY_DECISION_RECORD.md` AD-5 |
| 4 | Programme entry condition C3 (charter path) | MET | AD-2 + programme-open completed 2026-10-15 (`programme-charter.md` §13 approval record) |
| 5 | Programme entry condition C4 (register consolidation) | MET | AD-3 executed — `programme-debt-register.md` created |
| 6 | Register §A1 disposition | PENDING-DECISION → **resolved** | A3 verbatim (above): RE-ROUTE to ECOS-D — ruling A-R2 |
| 7 | Register §A2 DP-7 boundary | PENDING-DECISION → **resolved** | A3 verbatim (above): re-affirmed unchanged — ruling A-R3 |
| 8 | P-S4–P-S8 re-adoption | PENDING-DECISION → **resolved** | A3 verbatim (above): re-adopted as ECOS-A standing tranche rules — ruling A-R4 |

## Standing Pauses Carried Forward

- **"No ADR-RX-01 implementation"** — IN FORCE (source: `.fugue/history/HITL-3/Batch-M/session-log.md` §39; carried by AD-4; re-affirmed A-R5)
- **Post-closure cluster execution/activation/unfencing** — authority ungranted; separate recorded authority required for any exercise (P-S1/P-S2 expired with Batch P; A-R5)
- **P-R2 docstring first-contact grant** — expired with Batch P, unexercised (A-R5)
- **O-R10 consensus-before-arbitration** — BINDING on any arbitration work (A-R5)

## Transition Confidence

Score: 55 (MEDIUM)
Reason: signal-derived per the tranche-opening table — explicit predecessor closure + ratification evidence +15; verbatim authority grants complete (A1-confirmation, A2, A3 ×3) +10; precondition sheet fully resolved (3 MET with evidence, 3 resolved by verbatim A3 grants) +15; consistent lineage (programme charter §10 ↔ recorded frame §4.1 ↔ tranche map ↔ predecessor rulings) +10; startup state agrees with repository signals +10; Tier-2 documentary substitute consumed +5; no Tier-1 successor charter exists for ECOS tranches −10. Lawfulness is score-independent (Governance Core decoupling rule): no unlifted pause names this tranche, no precondition remains unresolved, and all three grants are captured verbatim.

Reconciliation: 2026-10-19 — COMPLETE (report: .fugue/history/ECOS-ecosystem-expansion/ECOS-A/reconciliation-report.md)
Capability assessment: 2026-10-19 — COMPLETE (report: .fugue/history/ECOS-ecosystem-expansion/ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md)
Tranche-close review: 2026-10-19 — COMPLETE (artefact: .fugue/history/ECOS-ecosystem-expansion/ECOS-A/ECOS-A-TRANCHE-CLOSE-REVIEW.md; closure remains an authority act)
Ratification: 2026-10-19 — RATIFIED (record: .fugue/history/ECOS-ecosystem-expansion/ECOS-A/ratification-record.md; Tier-6 satisfied; closure authorised by the same ruling to follow successful ratification)