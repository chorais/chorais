# ECOS-F:5:R-01 Charter Redraft — D-6
# Risk & Dependency Assessment

## Status

Pre-opening charter deliverable, produced under the ECOS-F:5:R-01
Charter Redraft commission. Documentation only.

---

## Dependency Assessment

| Dependency | Status | Basis |
|---|---|---|
| Realised model (Register Rev 11; 42 implemented / 1 determined; 426 fields / 259 invariants) | SATISFIED — inherited input | ECOS-F:4 closure; CP-1 C-1; M-2 verified |
| CP-1 certification estate (re-executable) | SATISFIED | ECOS-F:4:6; 401-fixture corpus; three providers |
| V-01 baselines (composition, reference, persistence, equivalence) | SATISFIED | ECOS-F:4:V-01 ACCEPTED & CLOSED |
| G-7 layer-2 posture amendment (authority act before B-1) | **OPEN — staged as opening-gate precondition** | P-01 D-4 gate list (verbatim); P-01 D-5 sequencing note 2; P-CON-04 |
| X-12 Estate Policy Pack disposition | **OPEN — staged as opening-gate item; disposition reserved to Authority** | OG-4 determination; SI-5; disposition act CE-F-4/R-5 |
| SD-1 PostgreSQL standing regression directive | BINDING — mandatory on PostgreSQL-backed verification | ECOS-F:2:3 D-11; prior-tranche §Standing Pauses |
| Three certified providers; Go toolchain; generation pipeline | SATISFIED | ECOS-F:2/3/4 record |
| M-3 / CP-2 linkage | DEFINED by this redraft | D-4; ratified roadmap names CP-2 |
| ECOS-G / ECOS-H / ECOS-I | No dependency — verified none required | ECOS tranche map; ECOS-I depends on ECOS-F closure, not vice versa |
| Thirteen standing pauses | UNLIFTED — none blocks F:5 within authorised scope | prior-tranche §Standing Pauses; TA-01 D-7 / ADR-0137 / IA-01 gate only extended repository surfaces (out of scope) |

## Risk Assessment

### Technical Risks

| ID | Risk | Severity | Likelihood | Mitigation (charter treatment) |
|---|---|---|---|---|
| T-1 | Layer-2 work regresses layer-1 structural gates | HIGH | LOW | CP-2 C-4/C-5: empty-diff regeneration and CP-1 battery re-execution at every behaviour cohort; runtime code disjoint from generated model code |
| T-2 | Work touches `internal/contract/gen` or `internal/store` (indirect-only coverage, OBS-V-01-F) | MEDIUM | MEDIUM | Constraint: direct-test supplement required for any modified surface |
| T-3 | Semantic evaluation drifts from ratified semantic ADRs | HIGH | MEDIUM | CP-2 C-2: per-family outcome agreement with owning ADRs; Registry Owns Meaning precedence (ADR-0140 D-6) absolute |
| T-4 | Trust/visibility behaviours cached or over-evaluated, violating event-bound / evaluation-at-access doctrine | MEDIUM | MEDIUM | CP-2 C-7: explicit no-cache and evaluation-at-access evidence; adversarial tests |
| T-5 | Behaviour fixtures destabilise the certified corpus (401 fixtures) | MEDIUM | LOW | ECOS-F:5:4 constrained to extension with index integrity and 0 orphans; existing fixtures untouched |

### Programme Risks

| ID | Risk | Severity | Likelihood | Mitigation |
|---|---|---|---|---|
| P-1 | B-2 roadmap overlap (F:5 vs F:7) causes scope dispute at approval or execution | MEDIUM | MEDIUM | Reconciliation recorded in charter (ladder evaluation semantics → F:5 per M-3 verbatim; evolution pipeline/mesh re-evaluation → F:7); flagged for Authority confirmation at approval |
| P-2 | Downstream gates G-3/G-4 deferred past the RK-2 deadline (F:5/F:6 execution at latest) | MEDIUM | LOW–MEDIUM | Charter acknowledges deadlines; discharge is authority-side; tracked at tranche opening |
| P-3 | X-12 disposition unresolved at approval → ambient dependency returns | MEDIUM | LOW if handled at approval | Charter presents explicit disposition proposal; Authority disposes at the X-12 Disposition Review / approval |

### Governance Risks

| ID | Risk | Severity | Likelihood | Mitigation |
|---|---|---|---|---|
| G-1 | Behaviour work begins before G-7 discharge | HIGH | LOW once staged | Opening-gate precondition: G-7 authority act recorded before ECOS-F:5:0/5:1 (P-CON-04) |
| G-2 | Semantic/governance authority leaks into the schema layer | HIGH | LOW | CP-2 C-4; ADR-0140 D-5 boundary quoted in charter; G-7 amendment scope recorded |
| G-3 | Standing pause implicitly lifted by charter scope | LOW | VERY LOW | Exclusions preserved verbatim; all thirteen pauses carried unlifted; SD-1 binding |
| G-4 | Opening authority presumed by the redraft package | LOW | VERY LOW | Charter Status section: CANDIDATE — NOT APPROVED; opens nothing |

## Overall Posture

```text
Dependencies: all satisfied except two staged governance gates
              (G-7, X-12) — both authority acts, sequenced as
              opening-gate preconditions, neither an execution
              defect
Risks:        5 technical / 3 programme / 4 governance — none
              unmitigated; the highest severities (T-1, T-3, G-1,
              G-2) are all addressed by CP-2 components and the
              opening-gate structure
```

## End Of D-6
