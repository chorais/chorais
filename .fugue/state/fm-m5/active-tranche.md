# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> `.fugue/history/governance/FM-M5/M5-T1/session-log.md`
>
> This marker is CLOSED: M5-T1 closed 2026-11-03 per M5-T1-CLOSURE-01 (ENACTED).
> FM-M5 is OPEN · INTER-TRANCHE. The adopted lifecycle capability (DORMANT,
> PROGRAMME-DORMANCY-01, PROGRAMME-RESTART-01, two transitions, D-1) stands
> ADOPTED / APPLIED (project-local skill set; FM-M5-APPLICATION-01 executed
> 2026-11-03, determination APPLIED, AC-1…AC-7 all PASS; extended by
> FM-M5-APPLICATION-02 — programme registry discovery surface, determination
> APPLIED, AC-1…AC-7 all PASS). The successor
> recommendation APPLY has been consumed by FM-M5-APPLICATION-01. The next
> expected consumer of the applied capability is a separate ADR-GOV dormancy
> authority act (non-binding reference only; no programme transitioned by
> this record).

Status: CLOSED
Tranche: M5-T1
Closed: 2026-11-03 (M5-T1-CLOSURE-01, ENACTED; charter complete — Planned = Delivered, all TO-01…TO-07 Complete, AO-02 PARTIALLY ADOPT stands, capability ADOPTED / NOT APPLIED, successor recommendation APPLY non-binding)
Megatranche/Branch: FM-M5
Formal name: Lifecycle Extension Evaluation (derived from the commission Action Type)
Opened: 2026-11-03
Authority grants:
  A1 pause lifts: none required — no standing pause names M5-T1 or FM-M5 tranche-opening. ADR-RX-01 (in force, `.fugue/state/programme-close-report.md` L50) was assessed not applicable to FM-M5 at programme opening (`.fugue/state/fm-m5/programme-inputs.md` §4) and is carried forward, not lifted
  A2 opening authorisation: FM-M5-T1 Opening Commission — "Tranche: M5-T1 · Action Type: Lifecycle Extension Evaluation · Status: Authorised" and "FM-M5 / STATUS = OPEN / M5-T1 / STATUS = ACTIVE … End of FM-M5-T1 Opening Commission" (issued by the programme authority, 2026-11-03)
  A3 precondition decisions: none required — the Phase 2.5 queue was empty; all entry preconditions MET with documentary evidence
DECOR anchor: DECOR-FM-M5.T1 (M5-T1 Tranche Activation)
Charter provenance: TIER-3 (user-supplied FM-M5-T1 Opening Commission; session-log.md serves as charter-of-record)
Predecessor: none — M5-T1 is FM-M5's first tranche; inter-tranche evidence: `.fugue/state/fm-m5/programme-open-report.md` §10 (programme OPEN, no tranche opened or authorised)
Location (programme records): `.fugue/history/governance/FM-M5/M5-T1/`
Results location: `tests/results/FM-M5/M5-T1/`

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|
| P1 | FM-M5 programme opened with complete programme artefacts | MET | `.fugue/state/fm-m5/programme-open-report.md` §7 (artefacts list); `.fugue/history/governance/FM-M5/` (charter, completion model, debt register, programme map — filed 2026-11-03) |
| P2 | Authorised opening commission present | MET | FM-M5-T1 Opening Commission (Status: Authorised, issued by programme authority, 2026-11-03) |
| P3 | No standing pause names M5-T1 or FM-M5 opening | MET | `.fugue/state/fm-m5/programme-inputs.md` §4 (ADR-RX-01 assessed not applicable to FM-M5); `.fugue/state/prior-tranche.md` §Standing Pauses (ECOS-scoped pauses; none reference FM-M5) |
| P4 | Evidence population identified and physically present | MET | Primary source ADR-GOV: `.fugue/history/governance/ADR-GOV/` (0101–0105 lifecycle chains, T1–T4 closure records, T4 evidence assessment); `.fugue/history/governance/FM-M4/` (closure records); `.fugue/state/programme-close-report.md` (HITL-3 retirement precedent) |
| P5 | No active tranche in FM-M5 state domain | MET | No `active-tranche.md` existed in `.fugue/state/fm-m5/` prior to this opening (domain listing verified this session) |
| P6 | Working-state domain exclusive and clean | MET | FM-M5 Charter §6 IC-1 (`.fugue/state/fm-m5/` exclusive); domain contains only FM-M5 artefacts (listing verified this session) |
| P7 | Startup state present and current | MET (by substitution) | Global `.fugue/state/startup-report.md` is absent (root state is ECOS-legacy); the programme-local startup-equivalent is present and current: `.fugue/state/fm-m5/programme-open-report.md`, `programme-inputs.md`, `tranche-map.md` (all filed/updated 2026-11-03). Substitution recorded here; no precondition silently upgraded — same documented substitution as ADR-GOV-T4 (T4 session log §3 P7) |

All seven preconditions MET with locators; P7 recorded as an explicit documented substitution, not a silent upgrade. No precondition required an A3 decision; the Phase 2.5 queue was empty.

## Standing Pauses Carried Forward

- ADR-RX-01 standing pause — in force; post-closure cluster execution/activation/unfencing require separate recorded authority (`.fugue/state/programme-close-report.md` L50). Does not name FM-M5; not lifted; carried as programme-wide context
- Post-closure cluster execution/activation and unfencing authority — ungranted (`.fugue/state/prior-tranche.md` §Standing Pauses item 2). Does not name FM-M5; carried

## Authority Context (FM-M3 — informational)

- Plain-language restatement: M5-T1 exists to determine whether Fugue should adopt DORMANT, REACTIVATED and RETIRED programme states as first-class lifecycle capabilities, with the minimum artefacts and transitions preserving state, evidence, ownership, recoverability and operator queryability — evaluated against ADR-GOV closure/state evidence consumed strictly as evidence, and capable of concluding ADOPT, PARTIALLY ADOPT or REJECT with no outcome assumed
- The commission supplied purpose, scope, design questions (DQ-01…DQ-07), success criteria and explicit non-goals verbatim; no additional authority context beyond the commission was provided at opening. Standing invitation for authority context remains open for the duration of the tranche

## Transition Confidence

Score: 35 (LOW)
Reason: all seven entry preconditions MET with evidence (+15); verbatim A2 authority grant complete with A1/A3 documented as none-required (+10); consistent lineage across commission, charter, completion model, programme map and tranche map (+10); programme-local startup state agrees with repository signals (+10); TIER-3 charter provenance (−10). Threshold band 30–49 = proceed with warning: the low band reflects provenance modesty under the commission-driven opening pattern, not a lawfulness concern — no hard gate was violated, no contradiction was detected, and every precondition carries a documentary locator. Recorded honestly rather than inflated (ADR-GOV-T4 precedent: 50 LOW, provenance modesty).

## Deliverable Status

| Deliverable | Status | Evidence |
|---|---|---|
| M5-D1 Programme Dormancy Evidence Assessment | COMPLETE | `.fugue/history/governance/FM-M5/M5-T1/M5-D1-programme-dormancy-evidence-assessment.md` (filed 2026-11-03; confidence 88 HIGH; evidence register E1–E14, classification register K-1…K-15, all claims fresh-verified with locators) |
| M5-D2 Lifecycle Extension Draft | COMPLETE | `.fugue/history/governance/FM-M5/M5-T1/M5-D2-lifecycle-extension-draft.md` (filed 2026-11-03; DRAFT — NOT ADOPTED; confidence 85 HIGH; issued under existing T1 opening-commission authority per authority direction 2026-11-03, no additional commission; guidance AG-M5-D2-1…6 applied, §10; determination points DP-1…DP-6 submitted to M5-D3) |
| M5-D3 Authority Determination | COMPLETE — **PARTIALLY ADOPT (AO-02)** | `.fugue/history/governance/FM-M5/M5-T1/M5-D3-authority-determination.md` (filed 2026-11-03; authority determination issued 2026-11-03, Status: DETERMINED; recording fidelity 92 HIGH; DP-1 PARTIALLY ADOPT · DP-2 ADOPTED (combined marker+record) · DP-3 ADOPTED AS DRAFTED (DORMANT→INTER-TRANCHE) · DP-4 NOT ADOPTED (closure-time generation severed) · DP-5 ADOPTED (D-1 prohibition) · DP-6 ADOPTED (application = successor work) |
| M5-D4 Implementation Guidance | COMPLETE | `.fugue/history/governance/FM-M5/M5-T1/M5-D4-implementation-guidance.md` (filed 2026-11-03; GUIDANCE — NOT APPLICATION; confidence 88 HIGH; issued under existing T1 authority per authority direction "proceed directly, no additional commission, do not revisit capability design"; covers programme procedure G-1, skill application G-2, state queries G-3, evidence population G-4, application sequencing and acceptance checks AC-1…AC-7; capability left adopted-but-unapplied per DP-6) |

Note: M5-D3 has rendered the determination (2026-11-03): **PARTIALLY ADOPT (AO-02)** — confirming M5-D1's determination candidate. The adopted capability is M5-D2 §3 as dispositioned by M5-D3 (DP-2, DP-3, DP-5 adopted; DP-4 closure-time generation severed; DP-6: application is successor ratification/application work — no skill modified, no programme transitioned, ADR-GOV unchanged, evidence only per R1/IC-2).

## Reconciliation

Reconciliation: 2026-11-03 — READY FOR CLOSURE WITH CARRY-FORWARDS (report: `.fugue/history/governance/FM-M5/M5-T1/M5-T1-Reconciliation-Report.md`; staging mirror: `.fugue/state/fm-m5/tranche-reconcile-report.md`; session log: §6 — Tranche Reconciliation — Completion Record)

## Closure Assessment

Closure assessment: 2026-11-03 — READY FOR CLOSURE WITH CARRY-FORWARDS; successor recommendation: APPLY (non-binding, non-authorising) (report: `.fugue/history/governance/FM-M5/M5-T1/M5-T1-Closure-Assessment.md`; session log: §7 — Closure Assessment Record). Capability remains ADOPTED / NOT APPLIED.

## Closure

Closure act: 2026-11-03 — M5-T1-CLOSURE-01 ENACTED (`.fugue/history/governance/FM-M5/M5-T1/M5-T1-CLOSURE-01.md`; session log: §8 — Closure Act Record). Tranche CLOSED; FM-M5 OPEN · INTER-TRANCHE; capability ADOPTED / NOT APPLIED; carry-forwards CF-A…CF-F transferred; successor recommendation APPLY recorded; no successor tranche opened or authorised.

## Application

FM-M5-APPLICATION-01 executed 2026-11-03 — determination **APPLIED** (records: `.fugue/history/governance/FM-M5/APPLICATION-01/` — assessment, applied-changes, acceptance-validation, determination, session log). Capability status: **ADOPTED / APPLIED** (project-local skill set only, per recorded user direction; global promotion is a separate later authority act). Applied: `fugue-governance` v1.6, `fugue-startup` v1.2, `fugue-tranche-open` v1.7, `fugue-reconcile` v1.1, `.fugue/FUGUE_ARCHITECTURE_V1.md` §4/§8. AC-1…AC-7 all PASS; templates byte-identical to M5-D2 §3.4. No programme transitioned; ADR-GOV unchanged (OPEN · INTER-TRANCHE, evidence only); no governance created; DP-4 remains severed. Next expected consumer: a separate ADR-GOV dormancy authority act (e.g. ADR-GOV-DORMANCY-01), non-authorised by this record.

FM-M5-APPLICATION-02 executed 2026-11-03 — determination **APPLIED** (records: `.fugue/history/governance/FM-M5/APPLICATION-02/`). Programme Registry and Discovery Alignment: `.fugue/programmes/INDEX.md` established as the canonical one-read programme-discovery surface (derived discovery state, never authoritative; state domains remain authoritative; state-domain-wins contradiction rule; row writes only by state-changing acts; ownership attribution by act). Skills amended: `fugue-governance` v1.7, `fugue-startup` v1.3, `fugue-tranche-open` v1.8, `fugue-reconcile` v1.2; architecture record §4/§8 updated. AC-1…AC-7 all PASS; constraints C-01…C-04 held (no relocation, dormancy semantics untouched, no new lifecycle rules, no dual authority). Registry seeded from verified state: ADR-GOV and FM-M5 OPEN · INTER-TRANCHE; HITL-3 and Strategic Review Programme CLOSED; ECOS OPEN · INTER-TRANCHE (refreshed 2026-11-03 refresh 1 — seed had recorded ECOS NOT OPENED; state-domain evidence shows programme-open 2026-10-15, ECOS-A…ECOS-D CLOSED, ECOS-E draft charter NOT APPROVED); no programme ACTIVE or DORMANT. No programme transitioned; ADR-GOV unchanged; no governance created.

## Programme Closure Addendum (2026-11-03 — FM-M5-PROGRAMME-CLOSE-01)

Additive dated addendum; all content above this line is retained as filed.

**FM-M5 is CLOSED · RETIRED** as of 2026-11-03 by the Programme Closure Act FM-M5-PROGRAMME-CLOSE-01 (Status: Authorised; Tech Lead). This supersedes the programme-level statements "FM-M5 is OPEN · INTER-TRANCHE" in the header block above (written at M5-T1 closure, before programme closure). The tranche-level facts recorded above (M5-T1 CLOSED by M5-T1-CLOSURE-01) are unchanged.

- Closure determination: **COMPLETE** — capability DORMANT / PROGRAMME-DORMANCY-01 / PROGRAMME-RESTART-01 / registry all ADOPTED · APPLIED · VALIDATED BY CONSUMPTION (FM-M5-EVIDENCE-REVIEW-01, §9)
- D-1 consistency: a completion-determined programme retires — it does not enter dormancy (FM-M5's own adopted rule, applied to FM-M5)
- Closure record: `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`
- Frozen operational state: `.fugue/history/governance/FM-M5/programme-state/` (byte-copies of this domain's seven operational artefacts as of closure)
- Close checklist and close report: `programme-close-checklist.md`, `programme-close-report.md` (this domain)
- Registry: FM-M5 row moved to CLOSED · RETIRED (refresh 3, written by this act per R-2)
- This working-state domain is retired and held in place (HITL-3 precedent); it no longer presents FM-M5 as current. The stale prose note "next expected consumer: a separate ADR-GOV dormancy authority act" above is superseded — that consumer executed (ADR-GOV-DORMANCY-01) and the programme has since closed (evidence-review finding UF-3, dispositioned ACCEPTED AND CLOSED at programme closure)