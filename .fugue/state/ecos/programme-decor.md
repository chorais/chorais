# Programme DECOR — ECOS (ECOS-F)

Status: **ACTIVE** — activated 2026-11-19 by the ECOS-F:P-02 Acceptance
Determination and Programme DECOR Activation
(`ECOS-F/ECOS-F-P-02-acceptance-determination-and-programme-decor-activation.md`).

Scope: **Programme** (ECOS-F). Assumption A-1 CONFIRMED by the same act:
the programme DECOR provides programme-level direction, constraints,
risks, opportunities and reconciliation authority; it does **not**
supersede tranche DECORs — existing and future tranche DECORs remain
valid at tranche scope and relate to this baseline through citation,
reconciliation and inheritance. Tranche DECORs continue to govern
tranche execution and closure.

Originating proposal: `ECOS-F/ECOS-F-P-02-programme-decor-reconciliation/ECOS-F-P-02-programme-decor-reassessment.md` §4
(accepted in full by the activation act). This live record restates the
activated baseline for working-state queryability; the reassessment §4
text remains the accepted formulation of record.

State: ACTIVE (per decor-model §4 — currently governs ECOS-F work; all
ECOS-F work items reconcile against it). Lifecycle progression beyond
ACTIVE requires evidence per decor-model §5.

---

## Design

| ID | Element |
|---|---|
| P-DES-01 | Programme objective: realise the Lattice knowledge platform from Register Revision 6 through the ratified tranche structure ECOS-F:4..13, reaching M-9 (ECOS-F complete) |
| P-DES-02 | Milestone framework: M-2 (43/43 type-realised), M-3 (semantics executable), M-4 (discovery & query operational), M-5 (knowledge evolution operational), M-6 (understanding realised), M-7 (runtime operational), M-8 (platform consumable), M-11 (repository manageable), M-9 (ECOS-F complete) |
| P-DES-03 | Success criteria: each tranche achieves its ratified milestone and certification point; CP-F establishes full-population conformance and repository truth at completion |
| P-DES-04 | Planned work streams: 63 work packages per D-4 (8 domain, 13 behavioural, 8 runtime, 12 operational, 9 platform, 13 deferred) distributed across the ratified tranche structure |
| P-DES-05 | Architectural intent: executable realisation of the derived knowledge model — records, fields, invariants, relationships, determinations, discovery, understanding, runtime and platform surfaces — implemented against the certified store seam and regenerated per revision |

## Extensions

| ID | Element | Source |
|---|---|---|
| P-EXT-01 | Forward tranche structure ECOS-F:4..13 (ECOS-F:12 conditional) adopted as the programme planning baseline | Authorised (P-01 ratification D-1) — planning authority only; no execution authorisation |
| P-EXT-02 | Milestone model M-2..M-9/M-11 adopted as the programme completion framework; future charters align objectives, acceptance criteria and milestone references unless formally amended | Authorised (P-01 ratification D-2) |
| P-EXT-03 | ECOS-F:11 (Advanced Repository Capabilities) as a parallel option after T1; ECOS-F:12 as a conditional tranche materialising only on recorded pause lift | Authorised (P-01 ratification D-1) — planning posture |

No execution extension is granted by this baseline. Every tranche and
work unit requires its own commissioning authority act (serial
commissioning discipline, unchanged).

## Constraints

| ID | Element |
|---|---|
| P-CON-01 | 13 standing pauses carried unlifted and gating their recorded targets: ADR-RX-01; cluster execution/activation authority ungranted; xm8 freeze; HITL-3 sentinel; O-R10; certified-surface requirement (AD-ECOS-D-5-CS-01); byte-identity; six-peer-root; protected areas (`docs/adr/`, `docs/design/`, `docs/architecture/`); SD-1 PostgreSQL directive; TA-01 D-7 sharding; ADR-0137 snapshot/preservation; IA-01 concurrency (`.fugue/state/ecos/prior-tranche.md` §Standing Pauses) |
| P-CON-02 | Serial commissioning discipline: recognition ≠ commission; each tranche opening and each work unit requires a separate recorded authority act |
| P-CON-03 | Knowledge Corpus construction remains outside ECOS-F scope; separate programme authority required (strategic assessment §Capability Chain closing note) |
| P-CON-04 | Governance gates G-1..G-8 must be discharged by their owning authorities before the work they gate may proceed; gate deferral is governed, never silent |
| P-CON-05 | SD-1 restart chain re-execution is mandatory on every store-semantics change — never assumed (D-6 §Certification Points) |
| P-CON-06 | IC-1 remains DISCHARGED and shall not be reintroduced; residual implementation concerns are governed through R-1..R-7 and future-tranche mechanisms (`ECOS-F-3-IC1-disposition-determination.md`) |
| P-CON-07 | Directive D-3B: this baseline and its acceptance alter no accepted outcome, closure record, determination, or register content |

## Opportunities

| ID | Element |
|---|---|
| P-OPP-01 | Parallel execution of ECOS-F:11 after T1 (M-11) where authority sequencing permits — non-mandatory |
| P-OPP-02 | Partial T2/T3 overlap (ECOS-F:5 / ECOS-F:6) recorded by D-6 — non-mandatory |
| P-OPP-03 | Batch grouping of work packages within ECOS-F:4 by family (extending the ECOS-F:3:1 batching practice to type realisation) — non-mandatory |
| P-OPP-04 | Conditional scope reduction: if no ECOS-F:12-gating pause is lifted, programme completion is defined without it, legitimately shrinking the forward programme — non-mandatory, authority-directed |

## Risks

| ID | Element |
|---|---|
| P-RSK-01 | ECOS-F:4 volume risk — first multi-class generation cohort (RK-1); mitigated by register completeness and the proven single-class pipeline |
| P-RSK-02 | Gate-deferral risk — G-3..G-6 block T4/T5 if discharged late (RK-2); recommendation to discharge G-1/G-2 at ECOS-F:4 opening recorded in D-6 |
| P-RSK-03 | Conformance-suite construction risk — IA-04 and IA-05 suites do not exist today; their construction effort lands inside delivery tranches (RK-3-class) |
| P-RSK-04 | Pause-lock risk — tranches gated on unlifted pauses may stall the critical path if lifts are not sought early (RK-4-class) |
| P-RSK-05 | Scale-accumulation risk — certification effort compounds as the corpus grows toward full population; regeneration byte-stability at 43-class scale is unproven until CP-1 (RK-5-class) |
| P-RSK-06 | Planning-drift risk — the ratified structure is a planning baseline, not a guarantee; future charters may amend boundaries, requiring reconciliation against this baseline rather than silent divergence |

---

## Activation Record

```text
Activated by        ECOS-F:P-02 Acceptance Determination and Programme
                    DECOR Activation (2026-11-19, verbatim record)
Elements accepted   P-DES-01..05 · P-EXT-01..03 · P-CON-01..07 ·
                    P-OPP-01..04 · P-RSK-01..06
Binding elements    P-CON-01..07 — remain binding until amended by
                    authority act
Continuing review   P-RSK-01..06 — under continuing reconciliation
                    review
Complexity          HIGH (accepted — execution-planning characteristic,
                    not grounds to delay ECOS-F:4)
Directive D-3C      SATISFIED — DECOR prerequisite for ECOS-F:4 opening
                    approval satisfied
Programme state     ECOS-F OPEN · INTER-TRANCHE; ECOS-F:4 charter NOT
                    YET APPROVED; ECOS-F:4 NOT OPENED
Next authority      ECOS-F:4 charter review, opening determination, and
activity            disposition of G-1 (WP-08), G-2 (IC-2) and TA-R3
                    trigger-complete exclusions
```

Reconciliations against this baseline are appended below at recorded
write points, per decor-model §8.

## DECOR Reconciliation — 2026-11-19 (activation write point)

```text
Reconciliation performed    2026-11-19 (activation write point — the
                            acceptance act itself)
Elements evaluated          Design 5 · Extensions 3 · Constraints 7 ·
                            Opportunities 4 · Risks 6 (25 rows)
Dispositions                All elements ACCEPTED as activated; no
                            element deferred, rejected or superseded at
                            activation
Unresolved / silent lapses  NONE
Contradictions              NONE
Programme complexity        HIGH — accepted
Anchor state                ACTIVE
```
