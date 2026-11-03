# ADR-GOV-T2 Programme Record
## Open Question Governance

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T2 |
| Document Type | Tranche Programme Record |
| Subject | Open Question Governance |
| Status | CLOSED |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |

---

# 1. Programme Statement

ADR-GOV-T2 is opened to evaluate the open-question governance gap left explicitly non-adopted by ADR-GOV-T1, as one draft ADR candidate:

```text
ADR-GOV-0105  Open Question Governance
```

The tranche determines whether governance should define open-question destination rules and their selection (TO-07), and ownership, transfer, closure and escalation behaviour (TO-08); whether the existing population provides sufficient evidence to establish Open Question Governance as accepted governance (TO-09); identifies codifiable versus insufficiently evidenced behaviour using the T1 codifiability discipline (TO-10); and preserves governance continuity for all active open-question registers (TO-11).

All outputs remain candidates. None is governance until it passes draft review, amendment review, ratification review and authority decision.

---

# 2. Constitutional Context

```text
FM-M4      CLOSED  — evidence source only (never amended)
ADR-GOV    OPEN    — successor programme (authority: FM-M4-D11-AUTHORITY-01)
ADR-GOV-T1 CLOSED  — predecessor; 0101/0102/0103 ACCEPTED GOVERNANCE in force
ADR-GOV-T2 OPEN    — this tranche
ECOS       INDEPENDENT — zero contamination (SP-01)
```

T1 accepted governance is consumed as dependency and never re-adjudicated (T1-CLOSURE-01 Effects; SC-03).

---

# 3. Authority Basis

| Grant | Content |
|---|---|
| A1 (pause lifts) | none required |
| A2 (opening authorisation) | "This commission establishes ADR-GOV-T2." — ADR-GOV-T2 Opening Commission, Status: Authorised, basis ADR-GOV Charter + ADR-GOV-T1-CLOSURE-01 + T1 Reconciliation Report + T1 Closure Assessment, 2026-11-02 |
| A3 (precondition decisions) | none required — all preconditions MET (P7 startup-state substitution documented in session-log §3) |

Full verbatim record: `session-log.md` §5.

---

# 4. Identity

| Field | Value |
|---|---|
| Tranche | ADR-GOV-T2 |
| Formal name | Open Question Governance |
| DECOR anchor | DECOR-ADR-GOV.T2 (ADR-GOV-T2 Tranche Activation) |
| Charter provenance | TIER-3 (commission; session log is charter-of-record) |
| Opened | 2026-11-02 |
| Working state | `.fugue/state/adr-gov/` (exclusive) |
| Records | `.fugue/history/governance/ADR-GOV/ADR-GOV-T2/` |
| Results | `tests/results/ADR-GOV/ADR-GOV-T2/` |

---

# 5. Objectives

| ID | Objective |
|---|---|
| TO-07 | Determine whether governance should define Open Question Destination Rules, and if so how destinations are selected |
| TO-08 | Determine whether governance should define Open Question Ownership, Transfer, Closure and Escalation behaviour |
| TO-09 | Determine whether the existing population provides sufficient evidence to establish Open Question Governance as accepted governance |
| TO-10 | Identify codifiable open-question behaviour versus insufficiently evidenced behaviour, using the T1 codifiability discipline |
| TO-11 | Preserve governance continuity for all active open-question registers |

---

# 6. Deliverables

| ID | Deliverable | Status |
|---|---|---|
| T2-D1 | Tranche Programme Record (this document) | COMPLETE |
| T2-D2 | Tranche Shared Understanding | COMPLETE |
| T2-D3 | Tranche Evidence Baseline | COMPLETE |
| T2-D4 | ADR-GOV-0105 Open Question Record Governance — Draft Candidate | COMPLETE — ACCEPTED GOVERNANCE (ADR-GOV-0105-AUTHORITY-01 §9); full lifecycle: draft review PASS WITH AMENDMENTS → AM-01…AM-05 applied and verified (PASS WITH OBSERVATIONS) → ratification READY FOR AUTHORITY → authority determination ENACTED |

Opening record: DECOR-ADR-GOV.T2 (ADR-GOV-T2 Tranche Activation), 2026-11-02 — `session-log.md`, `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`, `ADR-GOV-T2-evidence-baseline.md`, `ADR-GOV-T2-shared-understanding.md` promoted; confidence 50 (LOW, provenance modesty); no contradictions detected. Predecessor: ADR-GOV-T1 CLOSED (ADR-GOV-T1-CLOSURE-01); carry-forwards routed per DECOR §5 (26 OQs adopted as primary evidence population; 0104/0106/future-evidence deferred; IC-A…IC-E carried; TL-01…06 adopted as drafting discipline).

---

# 7. Active Constraints

```text
R1–R5        tranche rulings (DECOR)
C-01…C-05    commission explicit constraints
BC-01…BC-05  authority boundary conditions
IC-01…IC-06  institutionalisation conditions
IC-A…IC-E    weakly-evidenced concerns — visible, never silently resolved
SP-01…SP-03  constitutional separation
D11 §6       0105 authority condition — destination governance and execution
             responsibilities shall be explicitly reviewed
```

---

# 8. Success Criteria

Per commission:

- SC-01 — Open Question Governance is evaluated against observed evidence
- SC-02 — all 26 active open questions remain visible, traceable and accounted for
- SC-03 — no adopted governance from T1 is re-adjudicated
- SC-04 — governance continuity is preserved
- SC-05 — any codified open-question behaviour is evidence-traceable and explicitly distinguished from insufficiently evidenced behaviour

---

# 9. Boundary Compliance

- Working state exclusively `.fugue/state/adr-gov/` — no `.fugue/state/` root file touched
- Records exclusively `.fugue/history/governance/ADR-GOV/ADR-GOV-T2/`
- T1 records (closed tranche): read-only, cited by path + locator, never modified
- FM-M4 historical records: read-only, cited by path + locator
- ECOS: untouched
- Scope fence honoured: no 0104/0106 work; no resolution of the 26 OQs outside an enacted governance process; no templates, skills, authority or programme governance

---

# Opening Declaration

ADR-GOV-T2 is OPEN under the ADR-GOV-T2 Opening Commission. Its purpose is to determine whether Open Question Governance is sufficiently evidenced for governance adoption and to produce ADR-GOV-0105 as a governance candidate, under evidence-first principles, three-way observed/analytical/proposed discipline (R2), and strict separation between ADR-GOV governance, T1 evidence and ECOS architecture.

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T2 — ACTIVE

Current Stage:
ADR-GOV-T2 Closure Act — ENACTED
ADR-GOV-T2-CLOSURE-01 (filed transcription, 2026-11-03)

Closure Determination:
ADR-GOV-T2 — CLOSED — CHARTER COMPLETE
(Reconciliation: READY FOR CLOSURE WITH CARRY-FORWARDS;
Closure Assessment: READY FOR CLOSURE)

Governance Effect:
ADR-GOV-0105 — ACCEPTED GOVERNANCE (unchanged)

Carry-Forwards Transferred (act Carry-Forward Record):
34 ACTIVE open questions (owning registers)
Deferred governance register (0104/0106/future-evidence)
IC-A…IC-E · act residual risks · analytical mappings
TL-01…06 lineage · irregularity carry-forwards

Successor Recommendation (recorded, not enacted):
ADR-GOV-0104 REQUIRE ADDITIONAL EVIDENCE
ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE
Disposition-shaped governance DEFERRED pending
an observed disposition population

Programme State:
ADR-GOV — OPEN, INTER-TRANCHE
Next Constitutional Decision:
Authority consideration of future ADR-GOV activity
```

---

End of Programme Record