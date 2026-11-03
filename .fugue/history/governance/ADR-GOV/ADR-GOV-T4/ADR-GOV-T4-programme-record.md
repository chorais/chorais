# ADR-GOV-T4 Programme Record
## Programme Governance Evidence Acquisition

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T4 |
| Document Type | Tranche Programme Record |
| Subject | Programme Governance Evidence Acquisition |
| Status | ACTIVE |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |

---

# 1. Tranche Identity

| Field | Value |
|---|---|
| Tranche | ADR-GOV-T4 |
| Formal name | Programme Governance Evidence Acquisition |
| Programme | ADR-GOV |
| Predecessor | ADR-GOV-T3 — CLOSED 2026-11-03 (ADR-GOV-T3-CLOSURE-01) |
| DECOR anchor | DECOR-ADR-GOV.T4 (ADR-GOV-T4 Tranche Activation) |
| Charter provenance | TIER-3 (user-supplied ADR-GOV-T4 Opening Commission; session log serves as charter-of-record) |
| Location | `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/` |
| Working state | `.fugue/state/adr-gov/` (exclusive) |
| Results | `tests/results/ADR-GOV/ADR-GOV-T4/` |

# 2. Constitutional Context

```text
FM-M4      CLOSED  — evidence source only (never amended)
ADR-GOV    OPEN    — STATE = INTER-TRANCHE at opening; ACTIVE tranche upon this record
ADR-GOV-T3 CLOSED  — predecessor; 0104 ACCEPTED GOVERNANCE in force;
                     successor recommendation: ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE
ADR-GOV-T4 ACTIVE  — this tranche (evidence acquisition)
ECOS       INDEPENDENT — zero contamination (SP-01)
```

# 3. Objectives

| # | Objective | Status |
|---|---|---|
| TO-18 | Programme Behaviour Expansion — expand the programme-governance evidence inventory beyond PB-1…PB-10 where evidence exists | COMPLETE (T4-D4 §2–§3: PB refresh; expansion narrow, demonstrated explicitly) |
| TO-19 | Between-Cycle Behaviour Reassessment — re-evaluate IC-D against newly observed evidence | COMPLETE (T4-D4 §4: IC-D retained Expanded But Thin, marginally strengthened) |
| TO-20 | Closure Behaviour Inventory — T1/T2/T3 closure for recurring programme-governance behaviour | COMPLETE (T4-D4 §6: 3/3 recurrent, one form variant, zero exceptions) |
| TO-21 | Successor Behaviour Inventory — carry-forward, recommendation, deferred scope, inter-tranche state | COMPLETE (T4-D4 §2 X-2, §6: consumption loop n=2; recommendations scope-free 3/3) |
| TO-22 | 0106 Readiness Reassessment — no assumption of outcome | COMPLETE (T4-D4 §8: DG-04 rendered) |

# 4. Deliverables

| ID | Deliverable | Status |
|---|---|---|
| T4-D1 | Programme Record | COMPLETE at opening — this record |
| T4-D2 | Shared Understanding | COMPLETE at opening — `ADR-GOV-T4-shared-understanding.md` |
| T4-D3 | Evidence Baseline | COMPLETE at opening — `ADR-GOV-T4-evidence-baseline.md` (starting point: T3 closure population) |
| T4-D4 | Programme Governance Evidence Assessment (IC-D; 0106 territory; successor behaviour; closure behaviour; decision gate DG-04/DG-05) | COMPLETE — `ADR-GOV-T4-Programme-Governance-Evidence-Assessment.md`; decision gate rendered: **DG-04 — REQUIRE ADDITIONAL EVIDENCE** (expansion demonstrated but narrow; IC-D retained Expanded But Thin; T3-D4 DG-03 grounds re-tested, unchanged in kind; 39 questions untouched; no governance, no successor scope) |
| T4-D5 | Conditional — only authorised if DG-05 is rendered | NOT AUTHORED (DG-05 not rendered; absence valid per DECOR R5) |

Opening record: DECOR-ADR-GOV.T4 (ADR-GOV-T4 Tranche Activation), 2026-11-03 — `session-log.md`, `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`, `ADR-GOV-T4-evidence-baseline.md`, `ADR-GOV-T4-shared-understanding.md` promoted; confidence 50 (LOW, provenance modesty); no contradictions detected. Predecessor: ADR-GOV-T3 CLOSED (ADR-GOV-T3-CLOSURE-01); carry-forwards routed per DECOR §4 (39 OQs consumed by reference; IC-A…IC-E carried with IC-D as primary re-evaluation subject; 0106 deferred territory adopted as the tranche's evidence subject; 0104 residual risks and IR-6 carried; TL-01…06 adopted as discipline; T3 successor recommendation adopted as the evidence gap T4 addresses).

# 5. Decision Gate (RENDERED in T4-D4)

```text
DG-04  REQUIRE ADDITIONAL EVIDENCE — SELECTED
       (evidence position strengthened in regularity,
        unchanged in kind; expansion narrow)
DG-05  SUFFICIENT EVIDENCE FOR 0106 EVALUATION — rejected
```

Exactly one outcome rendered. T4-D5 not authored; absence valid per DECOR R5.
Next stage: T4 Reconciliation (awaits its own commission).

# 6. Success Criteria

- Programme-governance evidence population expanded and demonstrated (not asserted) — SC per commission
- IC-D reassessed against the enlarged corpus
- No governance created without evidence support and gate authorisation
- 0106 readiness assessed through evidence rather than assumption
- Exactly one DG outcome rendered

# 7. Boundary Compliance

- Working state exclusively `.fugue/state/adr-gov/` — no `.fugue/state/` root file touched
- Records exclusively `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/`
- T1/T2/T3 records (closed tranches): read-only, cited by path + locator, never modified
- FM-M4 historical records: read-only, cited by path + locator
- ECOS: untouched
- Scope fence honoured: no 0106 drafting/evaluation/adoption; no programme governance; no resolution of the 39 OQs; no successor scope; no governance from evidence analysis alone

---

# Opening Declaration

ADR-GOV-T4 is OPEN under the ADR-GOV-T4 Opening Commission. Its purpose is to acquire evidence concerning programme behaviour, between-cycle behaviour, closure behaviour, carry-forward behaviour, successor behaviour and deferred governance territory — sufficient to reassess the current position of ADR-GOV-0106 at a future decision gate — under evidence-first principles, three-way observed/inferred/analytical discipline (R4), demonstrated-expansion discipline, and strict separation between evidence acquisition and governance codification.

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T4 — CLOSED
(ADR-GOV-T4-CLOSURE-01, ENACTED 2026-11-03; charter complete —
 evidence-acquisition objective discharged honestly; DG-04 preserved;
 carry-forwards transferred unchanged CF-A…CF-F; successor
 recommendation: ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE —
 scope-free, non-authorising)

Programme State:
ADR-GOV — OPEN / INTER-TRANCHE
(entered for the fourth time — post-T1, post-T2, post-T3, post-T4)
Next constitutional decision: reserved to the programme authority.
This act opens nothing; no successor tranche is authorised.

Objectives:
TO-18…TO-22 (programme-governance evidence acquisition)

Decision Gate (pending, to be rendered in T4-D4):
DG-04 evidence remains insufficient — continue gathering — SELECTED in T4-D4
DG-05 sufficient evidence for ADR-GOV-0106 evaluation — rejected

Accepted Governance Corpus (in force, unchanged):
ADR-GOV-0101 Lifecycle Governance
ADR-GOV-0102 Governance Artefact Model
ADR-GOV-0103 Review and Challenge Governance
ADR-GOV-0104 Ratification and Authority Governance
ADR-GOV-0105 Open Question Record Governance

Open Question Population:
39 ACTIVE — attached to owning registers; consumed by reference;
none resolved by T4

Weakly-Evidenced Concerns:
IC-A Carried · IC-B Carried · IC-C Carried
IC-D Expanded But Thin (primary re-evaluation subject, TO-19)
IC-E Carried

Deferred Governance Territory:
ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE (T3 successor recommendation —
the evidence gap this tranche addresses; not an assumption of outcome)

FM-M4:
CLOSED — Evidence Source Only

ECOS:
Unchanged — Independent
```

---

End of Programme Record