# ADR-GOV-T4 Evidence Baseline
## Starting Point: T3 Closure Population

Tranche: ADR-GOV-T4 — Programme Governance Evidence Acquisition
Date: 2026-11-03
Status: ACTIVE — recorded at tranche opening (T4-D3)

---

## 1. Purpose of This Record

This record establishes the evidence population T4 inherits and works from (T4-D3). It inventories what exists at opening, classifies its provenance, and identifies the populations TO-18…TO-22 must expand or re-evaluate. No evidence analysis is performed here; that belongs to T4-D4 under its own stage commission.

## 2. Inherited Evidence Population

### 2.1 Accepted Governance Corpus (dependencies — consumed, never re-adjudicated, R3)

| ADR | Subject | Accepting Authority Act | Location |
|---|---|---|---|
| ADR-GOV-0101 | Lifecycle Governance | ADR-GOV-0101-AUTHORITY-01 | `.fugue/history/governance/ADR-GOV/ADR-GOV-T1/` |
| ADR-GOV-0102 | Governance Artefact Model | ADR-GOV-0102-AUTHORITY-01 | `.fugue/history/governance/ADR-GOV/ADR-GOV-T1/` |
| ADR-GOV-0103 | Review and Challenge Governance | ADR-GOV-0103-AUTHORITY-01 | `.fugue/history/governance/ADR-GOV/ADR-GOV-T1/` |
| ADR-GOV-0104 | Ratification and Authority Governance | ADR-GOV-0104-AUTHORITY-01 | `.fugue/history/governance/ADR-GOV/ADR-GOV-T3/` |
| ADR-GOV-0105 | Open Question Record Governance | ADR-GOV-0105-AUTHORITY-01 | `.fugue/history/governance/ADR-GOV/ADR-GOV-T2/` |

All verified in force at T3 closure (T3-CLOSURE-01 §CF-05/Governance Effect).

### 2.2 Programme-Level Record Population (TO-18/TO-20/TO-21 subjects)

| Record | Location |
|---|---|
| ADR-GOV Charter; ADR-GOV programme record; ADR-GOV shared understanding; programme-open-report; programme-inputs | `.fugue/history/governance/ADR-GOV/` and `.fugue/state/adr-gov/` (working) |
| T1 lifecycle: session log, DECOR, reconciliation report, closure assessment, T1-CLOSURE-01 | `.fugue/history/governance/ADR-GOV/ADR-GOV-T1/` |
| T2 lifecycle: session log, DECOR, reconciliation report, closure assessment, T2-CLOSURE-01; 0105 governance chain | `.fugue/history/governance/ADR-GOV/ADR-GOV-T2/` |
| T3 lifecycle: session log, DECOR, T3-D4 evidence assessment, 0104 governance chain (draft → review → amendment disposition/pack/verification → ratification review → AUTHORITY-01), reconciliation report, closure assessment, T3-CLOSURE-01 | `.fugue/history/governance/ADR-GOV/ADR-GOV-T3/` |
| FM-M4 historical record set (evidence source only) | `.fugue/history/governance/FM-M4/` |
| Working-state behavioural record: active-tranche markers, tranche map, staging DECORs, open reports | `.fugue/state/adr-gov/` |

### 2.3 Baseline Inventories Inherited from T3-D4

- **Authority behaviour inventory AB-1…AB-8** (T3-D4 §2) — consumed as baseline; 0104 adoption (AD-01…AD-11) and non-adoption (NA-01…NA-12) now sit on top of it.
- **Programme behaviour inventory PB-1…PB-10** (T3-D4 §3) — consumed as the floor for TO-18 expansion. Known mechanically-stale counts at opening (to be re-inventoried in T4-D4, not here): PB-3 inter-tranche state (was 2, now 3 post-T3); PB-4 reconciliation (was 2, now 3); PB-5 closure assessment (was 2, now 3); PB-6 closure act (was 2, now 3); PB-7 carry-forward transfer (was 2, now 3); PB-8 successor recommendation (was 2, now 3).
- **Weakly-evidenced concerns IC-A…IC-E** — carried statuses: IC-D *Expanded But Thin*; all others *Carried* (T3-Reconciliation-Report §7; T3-CLOSURE-01 §CF-B).

### 2.4 Open Question Population (R2 — by reference only)

39 ACTIVE questions: 0101×9, 0102×9, 0103×8, 0105×8, 0104×5; OQ-T3-01…03 owned by the T3-D4 register. Consumed by reference to owning registers; no ownership transfer or modification; none resolved by T4.

## 3. Provenance Classification

| Population | Classification |
|---|---|
| Accepted governance corpus + authority acts | OBSERVED (enacted records) |
| T1/T2/T3 lifecycle records | OBSERVED (enacted records) |
| PB-1…PB-10 counts | OBSERVED as of T3-D4; stale in part — re-inventory required before use |
| IC statuses | OBSERVED (recorded determinations) |
| Groupings of PB behaviour into a programme lifecycle model | ANALYTICAL ONLY — no such model is observed (0102 object-scale lesson applies) |

## 4. Populations T4 Must Expand or Re-Evaluate ( pointers, not analysis )

- **TO-18**: programme behaviour beyond PB-1…PB-10 — including any behaviour first observed during the T3 closure cycle itself.
- **TO-19**: IC-D against newly observed between-cycle evidence (post-T2 closure → T3 opening → T3 closure → T4 opening now spans three full cycles).
- **TO-20**: recurring behaviour across three closure acts (T1-CLOSURE-01, T2-CLOSURE-01, T3-CLOSURE-01) — structure, findings form, carry-forward records, governance effects, successor recommendations.
- **TO-21**: successor behaviour — carry-forward routing (DECOR §5/§4 per tranche), scope-free recommendations, deferred-scope records, inter-tranche state declarations (now three occurrences: post-T1, post-T2, post-T3).
- **TO-22**: 0106 readiness — assessed strictly against this population, with DG-04 a legitimate outcome.

## 5. Boundary Compliance

Working state exclusively `.fugue/state/adr-gov/`; records exclusively `.fugue/history/governance/ADR-GOV/ADR-GOV-T4/`; closed tranches and FM-M4 cited, never modified; ECOS untouched; no evidence analysis performed in this record.

---

End of Evidence Baseline — ADR-GOV-T4