# FM-M5 Tranche Map

## Programme Dormancy, Reactivation and State Queryability

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Document Type | Working State — Tranche Map (operational artefact) |
| Status | EXPECTATION — NOT A BINDING PLAN |
| Derived From | `.fugue/history/governance/FM-M5/programme-map.md` |
| Stage | Programme Open |
| Classification | Operational |
| Discipline | Governance |

---

# 1. Map Status

This map is an operational expectation of FM-M5 tranche topology. It is not a completion artefact and not an authorisation. It may evolve during programme execution through recorded authority.

The tranche identifier was recorded as an expectation until opening. M5-T1 was subsequently authorised by the FM-M5-T1 Opening Commission (Status: Authorised) and opened 2026-11-03 under `fugue-tranche-open` (DECOR anchor DECOR-FM-M5.T1). M5-T1 was closed 2026-11-03 by M5-T1-CLOSURE-01 (ENACTED); FM-M5 is OPEN · INTER-TRANCHE with the adopted lifecycle capability ADOPTED / NOT APPLIED.

---

# 2. Expected Topology

```text
FM-M5
  └── [x] M5-T1   CLOSED 2026-11-03 (M5-T1-CLOSURE-01, ENACTED); opened 2026-11-03
                 (DECOR anchor DECOR-FM-M5.T1); records:
                 .fugue/history/governance/FM-M5/M5-T1/
        ├── M5-D1   Programme Dormancy Evidence Assessment        COMPLETE (confidence 88 HIGH)
        ├── M5-D2   Lifecycle Extension Draft                     COMPLETE (DRAFT — NOT ADOPTED; 85 HIGH)
        ├── M5-D3   Authority Determination                       COMPLETE — PARTIALLY ADOPT (AO-02)
        ├── M5-D4   Implementation Guidance                       COMPLETE (GUIDANCE — NOT APPLICATION; 88 HIGH)
        ├── M5-T1-Reconciliation-Report                           READY FOR CLOSURE WITH CARRY-FORWARDS
        ├── M5-T1-Closure-Assessment                              READY FOR CLOSURE WITH CARRY-FORWARDS; recommendation APPLY
        └── M5-T1-CLOSURE-01                                      ENACTED — tranche closed
```

---

# 3. Deliverable Notes

| Deliverable | Conditionality |
|-------------|----------------|
| M5-D1 | Always executed. Grounded primarily in ADR-GOV closure/state evidence consumed as evidence only (Charter IC-2) |
| M5-D2 | Expected-absent is valid if the evidence assessment concludes adoption is not supported. Absence then constitutes expected outcome, not variance |
| M5-D3 | Always executed. The framework change is not effective without this determination (Charter §1) |
| M5-D4 | Expected-absent is valid if M5-D3 rejects or partially adopts without implementation guidance |

---

# 4. Constraints Binding Tranche Execution

Charter constraints IC-1 … IC-5 apply in full to any FM-M5 tranche. In particular:

- Working state remains exclusively `.fugue/state/fm-m5/` (IC-1)
- ADR-GOV is evidence only — never transitioned, never evaluated for 0106, never given successor scope (IC-2)
- No programme governance is created (IC-3)
- Methodology changes are never "applied" without ratification (IC-5)

---

# 5. Population Carried In

Consumed by reference from the T3/T4 closure population and recorded at the FM-M5 Debt Register §3 — evidence only, ownership unchanged:

- 39 ACTIVE Questions
- IC-A … IC-E (IC-D: Expanded But Thin)
- ADR-GOV-0106 deferred territory (REQUIRE ADDITIONAL EVIDENCE, DG-04)
- ADR-GOV-0101 … 0105 ACCEPTED GOVERNANCE

---

End of FM-M5 Tranche Map