# FM-M5 Programme Charter

## Programme Dormancy, Reactivation and State Queryability

---

# Programme Metadata

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Programme Name | Programme Dormancy, Reactivation and State Queryability |
| Programme Type | Framework Lifecycle Extension |
| Execution Model | Single Tranche |
| Status | OPEN |
| Opening Authority | Issuing authority directive (FM-M5 Commission) |
| Subject Domain | Fugue Programme Lifecycle State Management |
| Governance Scope | Lifecycle Extension only — no governance framework creation |
| Architecture Scope | None |
| Implementation Scope | None |
| Working-State Domain | `.fugue/state/fm-m5/` (exclusive — see IC-1) |
| Historical Record | `.fugue/history/governance/FM-M5/` |

---

# 1. Opening Status Interpretation

The FM-M5 Commission was issued with:

```text
Status: Proposed
```

The issuing authority's directive prose accompanying the commission constitutes the opening authority for establishing the FM-M5 programme.

The commission's Status is therefore recorded as follows:

```text
FM-M5 Programme        OPENED on the issuing authority's directive
FM-M5 Lifecycle Change NOT AUTHORISED — subject to M5-D3
```

FM-M5 evaluates and proposes; the framework extension itself (DORMANT / RESTARTABLE / RETIRED states and their transitions) remains subject to FM-M5's own authority determination at M5-D3. Nothing proposed by FM-M5 becomes binding without that determination.

---

# 2. Programme Statement

FM-M5 exists because the Fugue lifecycle model, as observed to date, supports four programme/tranche states:

```text
OPEN · ACTIVE-TRANCHE
OPEN · INTER-TRANCHE
TRANCHE CLOSED
PROGRAMME RETIRED (full programme-close path)
```

Following completion of ADR-GOV-T4, the ADR-GOV programme exists in a state operationally distinct from both:

- INTER-TRANCHE with planned or authorised work, and
- CLOSED.

The programme remains valid, restartable and evidence-bearing, but has no authorised work and no planned tranche. The corpus contains no first-class state for this condition (evidence: corpus scan of `.fugue/**/*.md`, 2026-11-03; `FUGUE_ARCHITECTURE_V1.md` §7 L152–154 — the five-state taxonomy applies to tranche-entry preconditions, not programme states).

FM-M5 determines whether Fugue should support DORMANT, RESTARTABLE and RETIRED programme states, and if supported, establishes the minimum artefacts and lifecycle transitions required to preserve state, evidence, ownership, recoverability and operator queryability.

The purpose of FM-M5 is not to create programme governance.

The purpose of FM-M5 is not to govern ADR-GOV or any other programme.

FM-M5 is a lifecycle patch to Fugue, not an exploration programme.

---

# 3. Constitutional Context

FM-M5 continues the Fugue-examining-Fugue constitutional position first occupied by FM-M4: its subject is the Fugue methodology itself rather than a system governed by Fugue.

FM-M5 is independent of ECOS, of other FM programmes (FM-M1/M2, FM-M3, FM-M4) and of ADR-GOV.

```text
FM-M5 ≠ ECOS
FM-M5 ≠ FM-M4
FM-M5 ≠ ADR-GOV
```

No programme governs FM-M5. FM-M5 governs nothing. Its state resides exclusively in `.fugue/state/fm-m5/` following the exclusive working-state domain precedent established at ADR-GOV Charter §7 L204–211 (ADR-GOV Charter, `.fugue/history/governance/ADR-GOV/ADR-GOV-charter.md`).

---

# 4. Scope

## 4.1 In Scope

- Programme Dormancy
- Programme Reactivation
- Programme Retirement (as distinct from DORMANT)
- Dormancy Records
- Restart Records
- Programme State Queries
- Evidence Preservation
- Restart Conditions
- Lifecycle Transitions

## 4.2 Explicitly Out Of Scope

- Programme Governance
- Portfolio Governance
- Business Governance
- Funding Models
- Cross-Programme Dependencies
- Programme Prioritisation
- Programme Ownership Structures
- ADR-GOV-0106 Evaluation
- ADR-GOV Successor Scope

FM-M5 extends lifecycle state management only. Any drift beyond §4.1 is a boundary violation.

---

# 5. Design Questions

The programme carries the following design questions into its tranche:

| # | Question |
|---|----------|
| DQ-01 | Should DORMANT exist as a first-class programme state (no active work, no planned tranche, restartable, evidence preserved)? |
| DQ-02 | Is REACTIVATED a state, a transition, a record type, or another construct? |
| DQ-03 | Should RETIRED be distinct from DORMANT, and what evidence does retirement require? |
| DQ-04 | What minimum information answers: what were we doing, why did this stop, can it restart, what remains unresolved, what governance applies, what evidence remains missing, what was the last decision — without historical reconstruction? |
| DQ-05 | Does Fugue require a canonical PROGRAMME-DORMANCY-01 artefact (programme, reason, last tranche, current state, governance position, active questions, active concerns, restart conditions, date)? |
| DQ-06 | Does Fugue require a canonical PROGRAMME-RESTART-01 artefact (dormancy consumed, what changed, why restart, authorising basis, new work)? |
| DQ-07 | Should lifecycle records be structured to support agent skills, state queries, progress queries and restart assessments without full programme replay? |

---

# 6. Programme Constraints

The following constraints bind FM-M5. They are recorded with full evidence at the FM-M5 Programme Inputs Report (`.fugue/state/fm-m5/programme-inputs.md` §3) and are dispositioned here as binding.

| # | Constraint |
|---|-----------|
| IC-1 | FM-M5 working-state domain is exclusive: `.fugue/state/fm-m5/`. FM-M5 shall not mutate `.fugue/state/` root files (HITL-3 close legacy artefacts), `.fugue/state/adr-gov/`, `.fugue/state/ecos-readiness/`, or `.fugue/state/fm-29-validation/` |
| IC-2 | ADR-GOV is consumed as evidence only. FM-M5 shall not transition ADR-GOV; any future ADR-GOV dormancy transition is a separate authority act consuming FM-M5 if adopted |
| IC-3 | FM-M5 shall not become programme governance. §4.2 exclusions are absolute |
| IC-4 | Protected areas respected: `archive/` always protected; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated (`.fugue/fugue-config.yaml` §protected L106–122) |
| IC-5 | Methodology changes follow the ratified amendment pattern: evidence → draft → ratification → disposition → applied record (FM-M1/M2/M3 precedent). No change is "applied" without ratification |

---

# 7. Evidence Basis

Primary evidence source:

```text
ADR-GOV
```

consumed as evidence only (IC-2), with particular attention to:

- T1 Closure, T2 Closure, T3 Closure, T4 Closure
- OPEN / INTER-TRANCHE states
- ADR-GOV-0106 deferred territory
- 39 Active Questions
- IC-A … IC-E weakly-evidenced concerns

Additional Fugue programme evidence may be consumed where available, including the HITL-3 programme-close precedent (2026-10-14) as the only observed programme-retirement path to date.

FM-M4 outputs are evidence, not authority; future use of FM-M4 outputs occurs through governance processes (FM-M4-CLOSURE-01 §9 L439–463).

---

# 8. Successor Expectation

If FM-M5 adopts a dormancy model, the expected first candidate consumer is:

```text
ADR-GOV
```

currently OPEN · INTER-TRANCHE with:

- Accepted Governance Corpus: ADR-GOV-0101 … 0105
- ADR-GOV-0106: REQUIRE ADDITIONAL EVIDENCE (DG-04)
- 39 ACTIVE Questions
- IC-A … IC-E concerns carried, IC-D Expanded But Thin

This reference is evidentiary and non-binding. FM-M5 shall not transition ADR-GOV (IC-2). Application of any adopted lifecycle change — including any future ADR-GOV dormancy transition and the amended programme closure/reopening process the authority intends to apply — is successor work performed through separate governance processes consuming FM-M5's adopted outputs.

---

# 9. Success Criteria

| # | Criterion |
|---|-----------|
| SC-01 | Dormancy evaluated |
| SC-02 | Reactivation evaluated |
| SC-03 | Queryability evaluated |
| SC-04 | Lifecycle transitions defined if adopted |
| SC-05 | ADR-GOV consumed only as evidence |
| SC-06 | Single-tranche completion achieved |

---

# 10. Expected Outcome

The likely successful outcome is intentionally narrow:

```text
Lifecycle Extension
    not
Governance Expansion
```

resulting in the ability to transition programmes from:

```text
OPEN · INTER-TRANCHE
    to
OPEN · DORMANT
```

while preserving sufficient evidence to answer:

- Where are we up to?
- Why did we stop?
- What remains open?
- What would justify restart?

without replaying programme history.

---

End of FM-M5 Programme Charter