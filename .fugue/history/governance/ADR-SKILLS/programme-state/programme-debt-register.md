# ADR-SKILLS Programme Debt Register

## ADR Capability Suite Design and Implementation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Document Type | Programme Debt Register |
| Status | OPEN — no inherited debt at opening |
| Discovery Basis | ADR-SKILLS Programme Inputs Report (`.fugue/state/adr-skills/programme-inputs.md`) |
| Register Maintainer | ADR-SKILLS tranche reconciliations; future programme determination |

---

# 1. Register Statement

ADR-SKILLS was opened with:

```text
INHERITED DEBT: NONE
```

Discovery scanned the governance corpus (zero pre-existing `ADR-SKILLS` references), all programme closure records (FM-M4, FM-M5, ADR-GOV tranches, HITL-3), and the programme registry. No historical record routes deferred work, routed debt or successor obligations to ADR-SKILLS (Inputs Report §2). This is a substantive finding, not an omission.

# 2. Debt Register

| ID | Description | Origin | Class | Status | Owner | Destination |
|----|-------------|--------|-------|--------|-------|-------------|
| — | No inherited debt identified at programme opening | — | — | — | — | — |

The register is empty at opening.

# 3. Carry-In Populations (Consumed By Reference — Not Debt)

| Population | State | Owner | ADR-SKILLS Relationship |
|---|---|---|---|
| ADR-GOV Accepted Governance | ADR-GOV-0101…0105 ACCEPTED GOVERNANCE | ADR-GOV programme authority | Dependency, consumed by reference (IC-2/IC-5). Never re-adjudicated |
| ADR-GOV Dormant Programme State | OPEN · DORMANT; live marker `.fugue/state/adr-gov/programme-dormancy.md`; 39 ACTIVE questions; IC-A…IC-E; 0106 REQUIRE ADDITIONAL EVIDENCE | ADR-GOV programme authority | Dependency/authority input. Never transitioned, never mutated, never evaluated for 0106; no restart act issued |
| FM-M5 Capability | DORMANT / PROGRAMME-DORMANCY-01 / PROGRAMME-RESTART-01 / two transitions / D-1 / registry — ADOPTED · APPLIED · VALIDATED | Capability stands independently of the closed FM-M5 programme | Operational environment consumed by ADR-LIFECYCLE / ADR-GOVERNANCE design; not modified |
| Programme Registry | `.fugue/programmes/INDEX.md` (R-1…R-6) | Registry discipline (FM-M5-APPLICATION-02) | Consumed for discovery integration; row written by this open only |
| FM-M5 Closure Lessons | UF-1 (registry seed-derivation check), UF-2 (dormancy marker supersession note), UF-4 (placement-note requirement) | Future registry/template maintenance | Informational design context only — no obligation routed |

# 4. Routing Model

| Rule |
|------|
| Debt identified inside ADR-SKILLS tranches is recorded at tranche reconciliation and carried in the tranche carry-forward record |
| Debt originating in other programmes is never accepted into ADR-SKILLS unless explicitly routed by recorded authority; discovery found no such routing |
| Debt requiring governance outside ADR-SKILLS scope (Charter §9 non-goals) is recorded as deferred territory with a named destination — never absorbed silently |
| Global skill promotion of any ADR-SKILLS output is never ADR-SKILLS work; it routes to a separate authority act (IC-6) |

# 5. Debt Ownership Expectations

```text
ADR-SKILLS owns only debt it creates.

ADR-SKILLS inherits nothing.

ADR-SKILLS owns nothing that another programme created.
```

At future ADR-SKILLS programme determination, this register is reconciled against the tranche carry-forward population; any discrepancy is surfaced as a determination finding rather than silently corrected.

---

End of ADR-SKILLS Programme Debt Register