# FM-M5 Programme Debt Register

## Programme Dormancy, Reactivation and State Queryability

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Document Type | Programme Debt Register |
| Status | OPEN — no inherited debt at opening |
| Discovery Basis | FM-M5 Programme Inputs Report (`.fugue/state/fm-m5/programme-inputs.md`) |
| Register Maintainer | FM-M5 tranche reconciliations; future programme-determine |

---

# 1. Register Statement

FM-M5 was opened with:

```text
INHERITED DEBT: NONE
```

Discovery scanned the governance corpus, state root and FM-M4 closure records. No historical record routes deferred work, routed debt or successor obligations to FM-M5. The full discovery evidence is recorded at the Programme Inputs Report §2 (FM-M4-CLOSURE-01 §5 L300–342 transfers concerns to ADR-GOV; §9 L439–463 closes further FM-M4 work; no corpus routing to any future FM programme exists).

---

# 2. Debt Register

| ID | Description | Origin | Class | Status | Owner | Destination |
|----|-------------|--------|-------|--------|-------|-------------|
| — | No inherited debt identified at programme opening | — | — | — | — | — |

The register is empty at opening. This is a substantive finding, not an omission.

---

# 3. Carry-In Populations (Consumed By Reference — Not Debt)

The following populations are consumed by FM-M5 as evidence and are explicitly not owned by FM-M5. Recording them here prevents later misclassification as FM-M5 debt.

| Population | Size | Owner | FM-M5 Relationship |
|------------|------|-------|--------------------|
| ADR-GOV Active Questions | 39 ACTIVE (0101×9, 0102×9, 0103×8, 0104×5, 0105×8; OQ-T3-01…03 on the T3-D4 register) | ADR-GOV programme authority | Evidence only (IC-2). FM-M5 shall not resolve, transfer or renumber any question |
| ADR-GOV Weakly-Evidenced Concerns | IC-A, IC-B, IC-C, IC-D, IC-E (IC-D status: Expanded But Thin) | ADR-GOV programme authority | Evidence only. No status change by FM-M5 |
| ADR-GOV-0106 Deferred Territory | REQUIRE ADDITIONAL EVIDENCE (DG-04) | ADR-GOV programme authority | Evidence only. No evaluation, no successor scope |
| ADR-GOV Accepted Governance Corpus | ADR-GOV-0101 … 0105 ACCEPTED GOVERNANCE | ADR-GOV programme authority | Accepted-governance dependencies, consumed by reference. Not re-adjudicated |
| ADR-RX-01 Standing Pause | In force (HITL-3 close, 2026-10-14) | Issuing authority | Not applicable to FM-M5 — no FM-M5 activity executes clusters. Recorded, not lifted, not a blocker |

---

# 4. Routing Model

Future debt arising during FM-M5 execution:

| Rule |
|------|
| Debt identified inside FM-M5 tranches is recorded at tranche reconciliation and carried in the tranche carry-forward record |
| Debt originating in other programmes is never accepted into FM-M5 unless explicitly routed by recorded authority; discovery found no such routing |
| Debt requiring governance outside FM-M5's lifecycle-extension scope (Charter §4.2) is recorded as deferred territory with a named destination — never absorbed silently |
| Any future routing of FM-M5 outputs to ADR-GOV (e.g. the intended ADR-GOV dormancy application) occurs through separate governance processes consuming FM-M5's adopted outputs — it is not FM-M5 debt and is not owned by FM-M5 |

---

# 5. Debt Ownership Expectations

```text
FM-M5 owns only debt it creates.

FM-M5 inherits nothing.

FM-M5 owns nothing that another programme created.
```

At future FM-M5 programme-determine, this register is reconciled against the tranche carry-forward population; any discrepancy is surfaced as a determination finding rather than silently corrected.

---

End of FM-M5 Programme Debt Register