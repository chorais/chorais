# FM-M5 Programme Open Report

## Programme Dormancy, Reactivation and State Queryability

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Document Type | Working State — Programme Open Report |
| Stage | Programme Open — COMPLETE |
| Classification | Operational |
| Discipline | Governance |
| Confidence Score | 90 |
| Confidence Level | HIGH |

---

# 1. Programme Identity

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Name | Programme Dormancy, Reactivation and State Queryability |
| Type | Framework Lifecycle Extension |
| Execution Model | Single Tranche |
| Status | OPEN |
| Working-State Domain | `.fugue/state/fm-m5/` (exclusive) |
| Historical Record | `.fugue/history/governance/FM-M5/` |

# 2. Opening Authority Interpretation

The commission was issued with `Status: Proposed`. The issuing authority's directive prose was treated as the opening authority; this interpretation is recorded at Charter §1. The lifecycle extension itself remains subject to FM-M5's own M5-D3 authority determination — nothing becomes binding without it. The user's directive prose was treated as pre-confirmation of the Phase 7 programme summary (intent, direction, success criteria and programme shape were supplied verbatim by the authority); the confirmation note is recorded here rather than re-requested.

# 3. Evidence Sources

| Source | Use |
|--------|-----|
| FM-M5 Commission (issuer directive, verbatim) | Programme purpose, scope, design questions, success criteria, deliverables |
| `.fugue/history/governance/FM-M4/FM-M4-CLOSURE-01.md` §5 L300–342, §7 L380–406, §9 L439–463 | Inheritance surface: no routing to FM-M5; FM-M4 outputs are evidence-not-authority |
| `.fugue/history/governance/ADR-GOV/ADR-GOV-charter.md` §7 L204–211, §11 L288–290 | Exclusive working-state domain precedent |
| `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-CLOSURE-01.md` §7; `ADR-GOV-programme-record.md` Opening Declaration; `.fugue/state/adr-gov/active-tranche.md` | ADR-GOV current state: OPEN · INTER-TRANCHE, no authorised work, no planned tranche |
| `.fugue/state/programme-close-report.md` L50 (HITL-3, 2026-10-14) | ADR-RX-01 standing pause; only observed programme-retirement precedent |
| `FUGUE_ARCHITECTURE_V1.md` §7 L152–154 | Five-state taxonomy = tranche-entry preconditions, not programme states |
| Corpus scan of `.fugue/**/*.md` (2026-11-03) | No first-class DORMANT/parked programme state exists anywhere in the corpus |
| `.fugue/fugue-config.yaml` §protected L106–122 | Protected-area constraints |

# 4. Inherited Discoveries (Summary)

| Discovery | Result |
|-----------|--------|
| Inherited debt | **None** — exhaustively scanned; no record routes work to FM-M5 |
| Inherited constraints | IC-1 … IC-5 (recorded and dispositioned at Charter §6) |
| Inherited pauses | ADR-RX-01 in force but **not applicable** to FM-M5 (no cluster execution) |
| Inherited expectations | IE-1 (FM-M4 outputs = evidence not authority); IE-2 (FM-M1/M2/M3 ratified amendments remain in force and bind FM-M5 records) |
| Inherited successor inputs | **None routed** — ADR-GOV's state motivates the programme but is evidence, not obligation |
| Corpus gap | The lifecycle gap FM-M5 evaluates is unoccupied — no DORMANT/parked programme state exists |

Full detail with citations: `.fugue/state/fm-m5/programme-inputs.md`.

# 5. Interview Summary (Phase 4)

The programme interview was satisfied directly by the commission, which supplied: identity (FM-M5; Framework Lifecycle Extension; single tranche), purpose (enable clean parking/restart of programmes like ADR-GOV), intended outcomes (lifecycle extension, not governance expansion), constraints (§4.2 exclusions, state-domain exclusivity, ADR-GOV evidence-only), successor expectation (ADR-GOV as first candidate consumer, non-binding; ratification/application of adopted changes is successor work). No open interview items remain.

# 6. Completion Model (Summary)

- **Objective:** determine whether Fugue should support DORMANT / RESTARTABLE / RETIRED programme states and, if supported, establish minimum artefacts and transitions preserving state, evidence, ownership, recoverability and queryability — single tranche.
- **Outcomes:** PO-1 evidence assessment; PO-2 lifecycle extension draft (conditional); PO-3 authority determination; PO-4 implementation guidance (conditional). Conditional outcomes may be expected-absent if rejection is recorded — absence is not failure.
- **Completion conditions:** PC-1 … PC-6, all UNSATISFIED at opening (Completion Model §4).
- **Acceptance criteria:** AC-1 … AC-7 including boundary preservation and the no-governance-expansion test.

Full detail: `.fugue/history/governance/FM-M5/programme-completion-model.md`.

# 7. Generated Artefacts

| Artefact | Location |
|----------|----------|
| Programme Charter | `.fugue/history/governance/FM-M5/programme-charter.md` |
| Programme Completion Model | `.fugue/history/governance/FM-M5/programme-completion-model.md` |
| Programme Debt Register | `.fugue/history/governance/FM-M5/programme-debt-register.md` (empty at opening — substantive finding) |
| Programme Map | `.fugue/history/governance/FM-M5/programme-map.md` |
| Tranche Map (expectation only) | `.fugue/state/fm-m5/tranche-map.md` |
| Programme Inputs Report | `.fugue/state/fm-m5/programme-inputs.md` |
| Programme Open Report | `.fugue/state/fm-m5/programme-open-report.md` (this document) |

# 8. Boundary Compliance at Opening

FM-M5 created state only within `.fugue/state/fm-m5/` and history only within `.fugue/history/governance/FM-M5/`. No mutation occurred to `.fugue/state/` root, `.fugue/state/adr-gov/`, `.fugue/state/ecos-readiness/`, `.fugue/state/fm-29-validation/`, or any ADR-GOV record. ADR-GOV was read and cited only.

# 9. Uncertainties

| # | Uncertainty | Treatment |
|---|-------------|-----------|
| U-1 | Commission `Status: Proposed` vs opening authority | Resolved by recorded interpretation (§2 of this report; Charter §1) — directive prose = opening authority; framework change still subject to M5-D3 |
| U-2 | Tranche identifier unspecified by the commission | Recorded as expectation `M5-T1` only; authorised identifier established at tranche open (tranche-map §1) |
| U-3 | FM-M4 §9 directive scope regarding consumption of FM-M4 outputs | Recorded at Inputs Report IE-1; consumed as corpus evidence only, no authority derived — residual uncertainty explicitly surfaced rather than resolved |
| U-4 | Whether additional FM programme evidence exists beyond ADR-GOV and HITL-3 | Left open for M5-D1's evidence assessment; no assumption made at opening |

# 10. Next Recommended Action

Open the FM-M5 tranche under its own commission using `fugue-tranche-open`. This programme-open activity explicitly does not open the tranche and does not authorise work.

---

End of FM-M5 Programme Open Report