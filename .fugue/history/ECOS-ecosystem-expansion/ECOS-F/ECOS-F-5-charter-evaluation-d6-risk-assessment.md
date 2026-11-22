# ECOS-F:5 Charter Evaluation — D-6
# Risk Assessment (CE-6)

## Status

Inter-tranche evaluation deliverable, produced under the ECOS-F:5
Charter Evaluation commission. Read-only: no charter approved, no
tranche opened, no pause lifted. Evidence-backed only.

---

## Technical Risks

| ID | Risk | Severity | Likelihood | Mitigation |
|---|---|---|---|---|
| T-1 | Layer-2 engine built *through* the ADR-0140 D-5 boundary regresses layer-1 structural gates (regeneration byte-stability, equivalence, SD-1) | HIGH | LOW | Runtime code kept disjoint from generated model code; CP-1 battery + empty-diff regeneration re-run at every work unit (candidate exit condition already anchors on this) |
| T-2 | F:5 work touches `internal/contract/gen` or `internal/store`, which have indirect-only test coverage (OBS-V-01-F) | MEDIUM | MEDIUM | Charter note requiring direct-test supplement when those surfaces are modified; determinism gates pin behaviour meanwhile |
| T-3 | Ghost identifiers (OBS-V-01-D) and untyped references (OBS-V-01-B) admit at layer-1 and are misread as layer-2 defects | MEDIUM | MEDIUM | Charter records both as designed admission boundaries and assigns their runtime treatment to the layer-2 owner (D-3 finding) |
| T-4 | Four-component typed-reference graph (OBS-V-01-A) breaks naive traversal assumptions in behaviour suites | LOW | MEDIUM | Component separation recorded as a design input for traversal-scoped work |

## Programme Risks

| ID | Risk | Severity | Likelihood | Mitigation |
|---|---|---|---|---|
| P-1 | Candidate approved as written → ECOS-F:5 delivers only the semantic-enforcement fragment; **M-3 is not reached** and downstream tranches (F:6 deps F:5; F:7 deps F:5+F:6) inherit an unmet dependency | HIGH | MEDIUM (if approved without revision) | Revision: adopt the ratified Behaviour & Invariants scope (D-7 R-1/R-2) |
| P-2 | Open-ended "discovery / observation / analytics / evolution runtime behaviour" clause invites tranche drift into ratified ECOS-F:6/:7 territory | MEDIUM | MEDIUM | Revision: scope clause reworded to defer discovery/understanding explicitly to their ratified tranches (D-7 R-5) |
| P-3 | Downstream gates G-3 (record-status grant, gates F:7) and G-4 (ADR-C01/C02, gates F:8) left too late — RK-2 requires discharge at F:5/F:6 execution at latest | MEDIUM | LOW–MEDIUM | Redraft acknowledges the RK-2 deadlines; discharge is an authority act, not F:5 work |

## Governance Risks

| ID | Risk | Severity | Likelihood | Mitigation |
|---|---|---|---|---|
| G-1 | Behaviour work begins **without** the G-7 posture amendment, violating the recorded gate on ADR-0140 D-5 | HIGH | MEDIUM as written (the gate is absent from the candidate entirely) | Revision: G-7 recorded as an explicit opening/execution precondition (D-7 R-3) |
| G-2 | No milestone/certification boundary for F:5 — acceptance would be argued from prose alone (readiness-review condition C-1 unmet) | HIGH | CERTAIN as written | Revision: M-3 linkage + CP-2-equivalent boundary defined at charter approval (D-7 R-4) |
| G-3 | X-12 Estate Policy Pack left undispositioned past its recorded destination (due at this evaluation/opening) | MEDIUM | LOW if handled here | Disposition X-12 at this evaluation or at charter approval (D-7 R-6) |
| G-4 | Standing pauses inadvertently scoped-in (TA-01 D-7, ADR-0137, IA-01 surfaces) | LOW | LOW | Candidate already excludes them; redraft preserves the exclusions verbatim |

## Scope Risks

| ID | Risk | Severity | Likelihood | Mitigation |
|---|---|---|---|---|
| S-1 | Scope too narrow: semantic-enforcement fragment only; ratified core (layer-2 engine + family behaviours) absent | HIGH | CERTAIN as written | Revision R-1/R-2 |
| S-2 | Scope too vague: no work units, no acceptance boundaries beyond one prose exit sentence | MEDIUM | CERTAIN as written | Revision R-4/R-7 (structure + measurable boundaries) |
| S-3 | Name divergence ("Runtime Knowledge Capability" vs ratified "Behaviour & Invariants") causes record confusion across acceptance acts | LOW | MEDIUM | Revision R-1 adopts the ratified identity (or the Authority explicitly re-names by act) |

## CE-6 Output

```text
Technical:   4 risks — none blocking redraft; T-1/T-2 carry
             recorded mitigations
Programme:   P-1 is the decisive risk — approval-as-written
             fails M-3 by construction
Governance:  G-1/G-2 are the decisive governance gaps — the
             recorded gate and the acceptance boundary are both
             absent from the candidate
Scope:       S-1/S-2 structural — the charter defines neither the
             ratified scope nor an executable structure
```

## End Of D-6
