# FM-M5 Programme Inputs Report

| Field | Value |
|---------|---------|
| Programme | FM-M5 — Programme Dormancy, Reactivation and State Queryability |
| Document Type | Working State — Programme Inputs (discovery artefact) |
| Subject | Inherited Obligations Discovery |
| Status | DISCOVERY COMPLETE — no disposition applied |
| Record Class | Working State Record |
| Stage | Programme Open |
| Classification | Operational |
| Discipline | Governance |

---

# 1. Status of This Report

This report records what FM-M5 inherits. It is a discovery artefact: every item cites source evidence, and no disposition, acceptance or rejection is applied here. Disposition occurs at charter and completion-model generation.

# 2. Inherited Debt

**None.**

Fact: no historical record routes deferred work, routed debt or successor obligations to FM-M5.
Evidence: FM-M4-CLOSURE-01 §5 transfers FM-M4's remaining concerns to "ADR-GOV Programme Activities" (`.fugue/history/governance/FM-M4/FM-M4-CLOSURE-01.md` §5, L300–342); §9 records "No additional FM-M4 discovery work is authorised following closure" (L461); a corpus scan of governance records found no routing to any future FM programme.
Rationale: FM-M5 is a new programme opened on the authority's own initiative; it begins with a clean inheritance surface.

# 3. Inherited Constraints

| # | Constraint | Source | Evidence |
|---|---|---|---|
| IC-1 | FM-M5 working-state domain is exclusive: `.fugue/state/fm-m5/`. FM-M5 shall not mutate `.fugue/state/` root files (HITL-3 close legacy artefacts), `.fugue/state/adr-gov/` (ADR-GOV's exclusive domain), `.fugue/state/ecos-readiness/`, or `.fugue/state/fm-29-validation/` | FM-M5 Opening Commission (issuer directive); domain precedent | ADR-GOV Charter §7 L204–211 (".fugue/state/adr-gov … exclusive working-state domain"); ADR-GOV Charter §11 L288–290 |
| IC-2 | ADR-GOV is consumed as evidence only. FM-M5 shall not transition ADR-GOV; any future ADR-GOV dormancy transition is a separate authority act consuming FM-M5 if adopted | FM-M5 Commission ("FM-M5 shall not transition ADR-GOV"; "This reference is evidentiary only") | FM-M5 Commission §First Intended Consumer; precedent FM-M4-CLOSURE-01 §7 (evidence ≠ authority) |
| IC-3 | FM-M5 shall not become programme governance. Out of scope: programme governance, portfolio governance, business governance, funding models, cross-programme dependencies, prioritisation, ownership structures, ADR-GOV-0106 evaluation, ADR-GOV successor scope | FM-M5 Commission §Explicitly Out Of Scope | FM-M5 Commission |
| IC-4 | Protected areas respected: `archive/` always protected; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated | fugue-config.yaml | `.fugue/fugue-config.yaml` §protected L106–122 |
| IC-5 | Methodology changes follow the ratified amendment pattern: evidence → draft → ratification → disposition → applied record (FM-M1/M2/M3 precedent). No change is "applied" without ratification | Corpus precedent | AD-FM-M12-R1; AD-FM-M3-R1 (`.fugue/history/governance/`); Governance Core changelog v1.2–v1.5 |

# 4. Inherited Pauses

| Pause | Status | Applicability assessment |
|---|---|---|
| ADR-RX-01 standing pause | In force (recorded at HITL-3 close, 2026-10-14) | **Not applicable to FM-M5.** The pause concerns post-closure cluster execution/activation/unfencing requiring separate recorded authority — no FM-M5 activity executes clusters. Recorded, not lifted, and not consumed as a blocker |

Evidence: `.fugue/state/programme-close-report.md` L50 ("ADR-RX-01 pause in force; post-closure cluster execution/activation/unfencing require separate recorded authority").

# 5. Inherited Expectations

| # | Expectation | Source | Evidence |
|---|---|---|---|
| IE-1 | FM-M4 outputs are evidence, not authority; future use of FM-M4 outputs occurs through governance processes. FM-M5 may consume FM-M4 records as corpus evidence only — FM-M5 establishes no authority from them | FM-M4-CLOSURE-01 §7, §9 | FM-M4-CLOSURE-01 L380–406, L439–463 |
| IE-2 | The ratified FM methodology amendments (FM-M1 Executive Summary Layer, FM-M2 Canonical Identifiers, FM-M3 Authority Context Capture) remain in force and bind FM-M5's records (executive summaries, canonical identifiers where used) | Governance Core v1.2–v1.4 | `.agents/skills/fugue-governance/SKILL.md` changelog |

# 6. Inherited Successor Inputs

**None routed to FM-M5.**

The motivating context is the issuing authority's directive: ADR-GOV currently exists in a state operationally distinct from both INTER-TRANCHE-with-planned-work and CLOSED —

Fact: ADR-GOV is OPEN / INTER-TRANCHE with no authorised work and no planned tranche; the next constitutional decision is reserved to the programme authority.
Evidence: `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-CLOSURE-01.md` §7 (programme-state transition; "This act opens nothing"); `.fugue/history/governance/ADR-GOV/ADR-GOV-programme-record.md` Opening Declaration state block (STATE = INTER-TRANCHE, "No successor tranche is opened or authorised"); `.fugue/state/adr-gov/active-tranche.md` (Status: CLOSED, supersedence note).

This is context motivating FM-M5, recorded as evidence — not a routed obligation, and FM-M5 inherits nothing actionable from it beyond its commission.

# 7. Corpus Gap Observation (Discovery Context)

Fact: no first-class DORMANT (or equivalent parked) programme state exists anywhere in the Fugue corpus. All DORMANT/PAUSED occurrences in `.fugue/` refer to code estates, runtime object states, or the five-state tranche-entry precondition taxonomy (MET / PENDING-DECISION / PAUSED / UNMET / UNKNOWN — a precondition construct, not a programme state).
Evidence: corpus scan of `.fugue/**/*.md` for DORMANT/dormant/parked/paused programme (2026-11-03); FUGUE_ARCHITECTURE_V1.md §7 L152–154 (five-state taxonomy applies to entry preconditions).
Rationale: the lifecycle gap FM-M5 evaluates is unoccupied; the four lifecycle states observed to date are OPEN · ACTIVE-TRANCHE, OPEN · INTER-TRANCHE, tranche CLOSED, and programme-level retirement via the full programme-close path (HITL-3 precedent, 2026-10-14).

# 8. Confidence Assessment

```text
Confidence Score: 90
Confidence Level: HIGH
```

Basis: the inheritance surface is small and exhaustively scanned (governance corpus, state root, FM-M4 closure records); no routing to FM-M5 exists anywhere; the constraints are directly stated by the issuing authority and corroborated by the ADR-GOV Charter §7 domain precedent. Residual uncertainty is limited to interpretation of the FM-M4 §9 directive regarding FM-M4 output consumption, recorded explicitly at IE-1.

---

End of FM-M5 Programme Inputs Report