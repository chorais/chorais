# FM-M5 Programme Completion Model

## Programme Dormancy, Reactivation and State Queryability

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Document Type | Programme Completion Model |
| Status | OPEN — all completion conditions UNSATISFIED at programme opening |
| Authority Basis | FM-M5 Commission; FM-M5 Programme Charter |
| Completion Evaluator | Future FM-M5 programme-determine activity |

---

# 1. Programme Objective

Determine whether the Fugue methodology should support first-class lifecycle support for dormant, restartable and retired programme states — and if supported, establish the minimum artefacts and lifecycle transitions required to preserve state, evidence, ownership, recoverability and operator queryability — as a single-tranche framework lifecycle extension.

FM-M5 is a lifecycle patch, not a governance expansion. If the evidence does not support adoption, the programme succeeds equally by recording that determination.

---

# 2. Programme Outcomes

At completion, the following outcomes are expected:

| # | Outcome |
|---|---------|
| PO-1 | An evidence assessment of programme dormancy, reactivation, retirement and queryability behaviour grounded in ADR-GOV closure/state evidence (and other Fugue programme evidence where available) |
| PO-2 | A lifecycle extension draft addressing DQ-01 … DQ-07 — conditional upon evidence supporting adoption |
| PO-3 | An authority determination adopting, partially adopting or rejecting the lifecycle extension |
| PO-4 | Implementation guidance for programmes, agent skills, state queries and the evidence population — conditional upon adoption |

PO-2 and PO-4 are conditional outcomes: their absence is expected variance, not failure, if the evidence assessment and authority determination conclude REJECT or insufficient evidence.

---

# 3. Programme Acceptance Criteria

| # | Criterion | Evidence Expectation |
|---|-----------|---------------------|
| AC-1 | Dormancy evaluated (SC-01) | DQ-01, DQ-05 explicitly dispositioned with cited evidence |
| AC-2 | Reactivation evaluated (SC-02) | DQ-02, DQ-06 explicitly dispositioned with cited evidence |
| AC-3 | Queryability evaluated (SC-03) | DQ-04, DQ-07 explicitly dispositioned with cited evidence |
| AC-4 | Lifecycle transitions defined if adopted (SC-04) | Any adopted state set includes explicit transitions; if not adopted, rejection recorded |
| AC-5 | ADR-GOV consumed only as evidence (SC-05) | No ADR-GOV state mutation; no ADR-GOV-0106 evaluation; no ADR-GOV successor scope |
| AC-6 | Single-tranche completion achieved (SC-06) | Expected single tranche completes its charter, or recorded variance with rationale |
| AC-7 | No governance expansion (IC-3) | No §4.2 out-of-scope territory entered at any stage |

---

# 4. Programme Completion Conditions

All conditions are UNSATISFIED at programme opening. A future programme-determine activity evaluates these conditions against recorded evidence.

## PC-1 — M5-D1 Programme Dormancy Evidence Assessment

```text
Status: UNSATISFIED
```

Satisfied when: a completed evidence assessment exists covering dormancy, reactivation, retirement and queryability behaviour, with every claim classified and cited against the ADR-GOV closure/state evidence population.

## PC-2 — M5-D2 Lifecycle Extension Draft

```text
Status: UNSATISFIED — CONDITIONAL
```

Satisfied when: either (a) a lifecycle extension draft exists addressing DQ-01 … DQ-07, grounded in M5-D1 evidence; or (b) the evidence assessment and authority determination record that adoption is not supported, making this deliverable expected-absent.

## PC-3 — M5-D3 Authority Determination

```text
Status: UNSATISFIED
```

Satisfied when: an authority determination exists that explicitly adopts, partially adopts or rejects the lifecycle extension, with explicit non-adoptions recorded, and FM-M5's framework change is not treated as effective before that determination.

## PC-4 — M5-D4 Implementation Guidance

```text
Status: UNSATISFIED — CONDITIONAL
```

Satisfied when: either (a) implementation guidance exists for programmes, agent skills, state queries and the evidence population, contingent on adoption; or (b) rejection is recorded, making this deliverable expected-absent.

## PC-5 — Boundary Preservation

```text
Status: UNSATISFIED
```

Satisfied when: at programme completion, no `.fugue/state/` root, `.fugue/state/adr-gov/`, `.fugue/state/ecos-readiness/` or `.fugue/state/fm-29-validation/` mutation attributable to FM-M5 exists; ADR-GOV remains untouched and untransitioned; and no out-of-scope governance territory was entered.

## PC-6 — Deliverable Completeness

```text
Status: UNSATISFIED
```

Satisfied when: all authorised deliverables reconcile as Planned = Delivered (or recorded expected-absence for conditional deliverables), and the single expected tranche has completed its lifecycle.

---

# 5. Non-Goals Baked Into Completion

The following remain non-goals for the entire programme lifetime and are restated from the Charter (§4.2, IC-3):

- Do not create programme governance
- Do not become portfolio, business or funding governance
- Do not evaluate ADR-GOV-0106
- Do not create ADR-GOV successor scope
- Do not transition ADR-GOV

---

End of FM-M5 Programme Completion Model