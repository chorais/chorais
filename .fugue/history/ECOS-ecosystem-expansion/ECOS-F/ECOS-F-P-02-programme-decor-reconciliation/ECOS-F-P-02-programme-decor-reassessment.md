# ECOS-F:P-02
# Programme DECOR Reassessment & Programme Complexity Review

## Status

Deliverable of ECOS-F:P-02 (Programme Complexity & DECOR Reconciliation).

**ACCEPTED — BASELINE ACTIVATED.** The Authority accepted ECOS-F:P-02 and
activated the §4 baseline as the authoritative ECOS-F programme DECOR
baseline on 2026-11-19 (verbatim act:
`ECOS-F/ECOS-F-P-02-acceptance-determination-and-programme-decor-activation.md`).
Assumption A-1 was CONFIRMED (programme scope; tranche DECORs relate by
citation and are not superseded). Live working-state record:
`.fugue/state/ecos/programme-decor.md`. The acceptance-pathway statement
in §8 is retained below as the historical record of the pre-acceptance
posture; its conditions are now discharged.

This work unit performs **no implementation activity, opens no tranche,
commissions no work, approves no charter, and lifts no pause**.

---

# Commission Basis

Commissioned by the Authority in:

```text
ECOS-F:P-01 Acceptance Determination and Programme Definition Ratification
Determination D-3 — DECOR Reconciliation Determination
Directives D-3A / D-3B / D-3C
```

Recorded verbatim at:
`ECOS-F/ECOS-F-P-01-acceptance-determination-and-programme-definition-ratification.md`

Directive D-3A requires a formal DECOR reassessment against the newly
ratified programme-definition baseline covering:

```text
revised programme scope
revised tranche count
revised dependency depth
revised governance obligations
revised certification obligations
revised completion horizon
revised programme complexity
```

Directive D-3B requires that the reassessment **not alter** accepted
tranche outcomes, historical closure records, authority determinations,
or accepted register content. The reassessment is analytical only.

Directive D-3C establishes that the resulting DECOR becomes the
authoritative programme DECOR baseline upon acceptance, and is a
**mandatory prerequisite** before approval of any ECOS-F:4 opening
determination.

---

# Inputs Reviewed

| Source | Locator | Use |
|---|---|---|
| `ECOS-F/ECOS-F-P-01-acceptance-determination-and-programme-definition-ratification.md` | Determinations D-1..D-3; Directives D-3A..D-3C | Commissioning authority; ratified baseline |
| `ECOS-F/ECOS-F-P-01-programme-completion-planning/D1-capability-inventory.md` | whole document | Revised scope inputs (25 families, ~170 capabilities) |
| `ECOS-F/ECOS-F-P-01-programme-completion-planning/D2-capability-dependency-graph.md` | whole document | Revised dependency depth inputs |
| `ECOS-F/ECOS-F-P-01-programme-completion-planning/D3-register-to-capability-mapping.md` | whole document | Realisation position (1/43) |
| `ECOS-F/ECOS-F-P-01-programme-completion-planning/D4-remaining-work-breakdown.md` | WBS sections; governance gates G-1..G-8 | Work volume; governance obligations |
| `ECOS-F/ECOS-F-P-01-programme-completion-planning/D5-candidate-tranche-structure.md` | whole document | Revised tranche count (ECOS-F:4..13) |
| `ECOS-F/ECOS-F-P-01-programme-completion-planning/D6-recommended-programme-roadmap.md` | Roadmap; Gating Conditions; Certification Points; Roadmap Risks | Milestones M-2..M-9; gates; CP-1..CP-F; RK-1..RK-5 |
| `ECOS-F/ECOS-F-post-closure-strategic-assessment.md` | §Capability Chain (six-step chain); §Sequencing Recommendations (candidates A..D) | Prior programme-scale assumptions |
| `ECOS-F/state/tranche-3/tranche-decor.md` (mirror of `Tranche-3-Register-Completion-Knowledge-Model-Derivation/DECOR.md`) | refresh 37 reconciliation (L261-300) | Latest recorded tranche DECOR posture |
| `ECOS-F/Tranche-3-Register-Completion-Knowledge-Model-Derivation/ECOS-F-3-IC1-disposition-determination.md` | whole document | IC-1 DISCHARGED — not reintroduced |
| `ECOS-F/Tranche-3-Register-Completion-Knowledge-Model-Derivation/ECOS-F-3-7-ic1-disposition-recommendation.md` | residual risks R-1..R-7 | Residual implementation risk posture |
| `.fugue/state/ecos/prior-tranche.md` | §Standing Pauses | 13 standing pauses, unlifted |
| `.fugue/state/ecos/tranche-map.md` | programme state narrative | ECOS-F OPEN · INTER-TRANCHE |
| `.fugue/programmes/INDEX.md` | ECOS row | Registry continuity (not modified by this work unit) |

---

# Boundary Compliance (Directive D-3B)

This work unit has not modified:

```text
accepted tranche outcomes (ECOS-F:1, ECOS-F:2, ECOS-F:3 closure records)
historical closure records
authority determinations (including the P-01 ratification itself)
accepted register content (Register Revision 6)
the Tranche-3 DECOR record (DECOR-ECOS.9) — historical, protected
the programme registry INDEX.md
any ADR, platform decision, or architecture record
any code artefact in the Lattice repository
```

All content below is newly written analysis. Where prior DECOR values are
quoted, they are cited, not amended.

---

# 1. Previous Programme-Scale Assumptions (as recorded)

The prior assumptions being reconciled are those recorded before and
during ECOS-F:P-01:

## 1.1 Implicit scope model

The post-closure strategic assessment recorded a **six-step capability
chain** as the forward programme shape:

```text
1  Field-level register completion (IC-1)          — discharged (ECOS-F:3)
2  Provider capability extension (OP-1..OP-7)      — update/delete/enumeration/
                                                     indexing/pagination/
                                                     transactions/concurrency
3  Record envelope & lifecycle (IC-4, OP-13/14)    — contract-amendment path
4  Collection & relationship persistence (OP-15/16)
5  Discovery & understanding surfaces (FD families)
6  Platform & federation (Governance Runtime, Mesh, Federation)
```

Source: `ECOS-F/ECOS-F-post-closure-strategic-assessment.md` §Capability
Chain. The Knowledge Corpus was recorded as sitting beyond all six steps,
requiring separate programme authority.

## 1.2 Implicit sequencing model

Sequencing was expressed as four successor candidates:

```text
A  Register Expansion           → discharged by ECOS-F:3
B  Record Envelope & Lifecycle  → pairable with A
C  Persistence Capability Extension → depends on A
D  Discovery/Relationships/Collections → depends on A and C
```

Source: `ECOS-F/ECOS-F-post-closure-strategic-assessment.md`
§Sequencing Recommendations.

## 1.3 Recorded DECOR posture at programme pause point

The latest recorded reconciliation (refresh 37, ECOS-F:3:4 execution write
point) recorded, at Tranche-3 scope:

```text
Elements evaluated          40 rows (Rulings 1 · Design 14 · Extensions 4 ·
                            Routed Items 6 · Constraints 7 ·
                            Opportunities 3 · Risks 5)
Constraints                 all 7 CONFIRMED / carried
Risks                       all 5 ACCEPTED-carried
Contradictions / lapses     NONE
```

Source: `ECOS-F/state/tranche-3/tranche-decor.md` L261-300 (mirror of the
authoritative `Tranche-3-.../DECOR.md`). This is a **tranche-scope**
DECOR; no programme-scope DECOR existed before this reassessment.

## 1.4 Recorded complexity posture

Complexity was recorded per tranche, not per programme. The largest
recorded single surface was Tranche-3's own scale risk: "42 staged classes
across six families is the largest single register-derivation surface
attempted in ECOS-F" (`ECOS-F/state/tranche-3/tranche-decor.md` §Risks).
No recorded figure existed for remaining-work volume, forward tranche
count, or completion horizon.

---

# 2. Newly Ratified Baseline (ECOS-F:P-01, ratified by Determination D-1)

```text
Capability inventory      25 capability families, ~170 capabilities (D-1)
Dependency graph          family-level depends-on/enables, cycle-free,
                          6 recorded chains (D-2)
Register-to-capability    1/43 realised (FA-ASSERTION); 41 unrealised
                          derived; 1 determined (D-3)
Remaining work            63 work packages — 8 domain, 13 behavioural,
                          8 runtime, 12 operational, 9 platform,
                          13 deferred (D-4); governance gates G-1..G-8
Tranche structure         10 forward tranches ECOS-F:4..13, ECOS-F:12
                          conditional (D-5, ratified)
Milestones                M-2..M-9 plus M-11 (D-6, ratified as completion
                          framework)
Certification points      CP-1..CP-F per-tranche battery + CP-F
                          full-population conformance
Roadmap risks             RK-1..RK-5 (D-6)
Standing pauses           13 recorded, all unlifted
IC-1                      DISCHARGED — shall NOT be reintroduced
                          (ECOS-F-3-IC1-disposition-determination.md)
```

---

# 3. D-3A Reassessment — Seven Dimensions

Each dimension records Prior (as-recorded assumption) → Reassessed
(against the ratified baseline) → Delta, with evidence and confidence.

## 3.1 Revised Programme Scope

| | |
|---|---|
| Prior | Six-step capability chain (strategic assessment); successor candidates A..D; focus on register + persistence + derivation as the completed body of work |
| Reassessed | 25 capability families, ~170 capabilities spanning core model, knowledge, discovery, understanding, runtime, platform and future-execution domains; 42/43 register classes unrealised in executable code |
| Delta | **Material expansion.** The recognised remaining programme is no longer "a few capability successors" but a full knowledge-platform realisation programme. Scope is now bounded and inventoried rather than implicit |

Evidence: `D1-capability-inventory.md`; `D3-register-to-capability-mapping.md`;
strategic assessment §Capability Chain.

**Confidence Score: 90 HIGH** — direct evidence from the ratified
inventory and the repository-truth crosswalk; no contradictions.

## 3.2 Revised Tranche Count

| | |
|---|---|
| Prior | Three closed tranches (ECOS-F:A, :2, :3); forward shape expressed as informal candidate letters, then a single draft successor charter (ECOS-F:4, DRAFT/NOT APPROVED) |
| Reassessed | **10 forward tranches** ECOS-F:4 through ECOS-F:13 (ECOS-F:12 Deferred/Pause-Lifted, CONDITIONAL), ratified as the programme planning baseline. Total programme footprint: 13 tranches |
| Delta | Forward tranche count formalised from "undetermined" to 10 (9 unconditional + 1 conditional). Serial commissioning discipline unchanged: ratification grants planning authority only |

Evidence: P-01 ratification Determination D-1; `D5-candidate-tranche-structure.md`.

**Confidence Score: 85 HIGH** — ratified determination is direct evidence;
the conditional tranche's materialisation depends on future pause lifts.

## 3.3 Revised Dependency Depth

| | |
|---|---|
| Prior | Six capability strata in a single chain; within ECOS-F:3, a seven-class derivation sequence per cohort |
| Reassessed | Ten sequenced tranche stages (T1..T7, P parallel-after-T1, C conditional, F final) with a 12-row pause-gate table overlaying the sequence; 6 family dependency chains underneath; 63 work packages with intra-tranche dependency ordering |
| Delta | **Deepened and stratified.** Dependency depth grows from a single 6-step chain to a three-layer structure: capability families → work packages → tranche stages, with cross-cutting authority gates. Two parallelisation points exist (ECOS-F:11 after T1; partial T2/T3 overlap). No cycles recorded |

Evidence: `D2-capability-dependency-graph.md`; `D6-recommended-programme-roadmap.md`
§Gating Conditions.

**Confidence Score: 80 HIGH** — graphs and gate tables are ratified
planning artefacts; execution-order dependencies within tranches remain
subject to future charters.

## 3.4 Revised Governance Obligations

| | |
|---|---|
| Prior | IC-1..IC-5 inheritance chain (IC-1 now DISCHARGED; IC-2 review outstanding; IC-3/IC-4 deferred/observation); per-work-unit IC-5 results discipline; serial commissioning; reconciliation refreshes |
| Reassessed | Eight governance gates G-1..G-8 now overlay the programme: WP-08 disposition (G-1), IC-2 review (G-2), record-status grant (G-3), ADR-C01/C02 reconciliation (G-4), ADR-C11/AR-02 degradation scoping (G-5), ADR-C07 enhancement (G-6), layer-2 posture amendment ADR-0140 D-5 (G-7), identity-issuance authority decision (G-8/B-13). Plus: 13 standing pauses gating specific tranches/work packages; TA-R3 trigger-complete exclusions disposition owed at ECOS-F:4 opening; estate policy pack decision (X-12) |
| Delta | **Governance surface roughly triples.** From a single outstanding review item (IC-2) plus standing discipline to eight recorded gates, most requiring separate ACA-08-class authority acts. Gate deferral is itself a recorded risk (RK-2: gates G-3..G-6 block T4/T5 if deferred late) |

Evidence: `D4-remaining-work-breakdown.md` §governance gates;
`D6-recommended-programme-roadmap.md` §Gating Conditions;
`.fugue/state/ecos/prior-tranche.md` §Standing Pauses.

**Confidence Score: 85 HIGH** — gates are enumerated in ratified
deliverables with named owning authorities.

## 3.5 Revised Certification Obligations

| | |
|---|---|
| Prior | Per-work-unit gate battery (regeneration / build / vet / tests / certification), register-revision backward compatibility, SD-1 PostgreSQL restart chain when PostgreSQL evidence is required |
| Reassessed | Per-tranche certification points CP-1..CP-n (gate battery at the then-current register revision, corpus expansion each tranche) plus CP-F: full-population conformance over every realised class, cross-provider equivalence, restart validation, and an ECOS-F:3:7-pattern repository-truth verification (complete non-sampled inspection, no architectural substitution, no test inflation). New conformance surfaces: discovery/query (IA-04) and understanding (IA-05 AC1..AC16). Regeneration byte-stability at 43-class scale. SD-1 restart chain re-run **mandatory on every store-semantics change, never assumed** |
| Delta | **Certification deepens from per-work-unit gates to programme-scale conformance.** Corpus grows from 11 FA-ASSERTION fixtures toward full-population; two new conformance suites (IA-04, IA-05) must be constructed where none exist today |

Evidence: `D6-recommended-programme-roadmap.md` §Certification Points;
`D1-capability-inventory.md` (IA-04/IA-05 surfaces).

**Confidence Score: 75 MEDIUM** — certification points are ratified; the
effort to build the new conformance suites is estimated, not yet
chartered.

## 3.6 Revised Completion Horizon

| | |
|---|---|
| Prior | No recorded completion horizon. Post-ECOS-F:3 records spoke of "successor capability work" without a tranche count, milestone set, or completion definition |
| Reassessed | Bounded horizon: nine programme milestones (M-2 43/43 realised → M-3 semantics executable → M-4 discovery/query operational → M-5 knowledge evolution → M-6 understanding realised → M-7 runtime operational → M-8 platform consumable → M-11 repository manageable → M-9 ECOS-F complete at ECOS-F:13). ECOS-F:12 may extend or, if no pause lifts, completion is defined without it |
| Delta | **Horizon formally established and materially longer than any prior implicit expectation, but now measurable.** Completion has a recorded definition (M-9) and a recorded certification posture (CP-F) |

Evidence: P-01 ratification Determination D-2; `D6-recommended-programme-roadmap.md`
§Roadmap, §Major Milestones Summary.

**Confidence Score: 80 HIGH** — milestone model ratified; actual calendar
duration is not estimated by this reassessment (no evidence basis for
time projection; recorded as an Unknown rather than invented).

## 3.7 Revised Programme Complexity

| | |
|---|---|
| Prior | Complexity recorded per tranche only (largest recorded single surface: Tranche-3's 42-class derivation). No programme-level complexity figure |
| Reassessed | Programme-level complexity assessment below (§3.7.1) |

### 3.7.1 Complexity Assessment

```text
Size              63 work packages across 10 tranches; ~170 capabilities.
                  Largest single prior surface (42-class derivation) is
                  roughly comparable to ONE tranche (ECOS-F:4, 42 classes
                  type-realised) of ten.

Coupling          25 families with cross-family reference surfaces
                  (recorded during ECOS-F:3:2..3:6 derivation); 6
                  dependency chains; behaviour layer (ECOS-F:5) touches
                  every family; CP-F requires full-population integration.

Governance
density           8 gates + 13 standing pauses + serial commissioning
                  (one authority act per tranche opening AND per work
                  unit) + IC-5 discipline per work unit. Highest
                  governance density recorded in ECOS-F to date.

Certification
depth             Per-tranche battery + two new conformance suites
                  (IA-04, IA-05) + full-population CP-F verification.
                  Certification effort compounds per tranche as the
                  corpus grows.

Uncertainty       One conditional tranche (ECOS-F:12) whose existence
                  depends on pause lifts; several tranches gated on
                  ACA-08-class reconciliations whose outcomes may alter
                  scope; time duration Unknown (no estimation basis).
```

**Determination:** Programme complexity is assessed as **HIGH** — the
highest recorded in ECOS-F — driven primarily by governance density and
certification compounding rather than raw engineering volume.

**Confidence Score: 70 MEDIUM** — size, coupling and governance figures
are evidence-derived from ratified artefacts; the HIGH rating itself is
an inference from those figures (reasoning stated above); time-based
complexity is Unknown.

---

# 4. Proposed Programme DECOR Baseline

**Scope:** Programme (ECOS-F). Per `decor-model.md` §2, a DECOR belongs to
exactly one scope and a project determines its maximum authoritative
scope. The prior ECOS-F DECORs have all been tranche-scoped; this is the
first programme-scope DECOR. **Inference requiring Authority confirmation
at acceptance:** that the Authority intends this baseline to sit at
programme scope, with tranche DECORs (existing and future) remaining
in force and relating to it by citation only.

**State at issuance: DRAFT** (definition exists; not authorised; no
governance force — `decor-model.md` §4). Upon Authority acceptance the
baseline activates (Activated → Active) and future ECOS-F work
reconciles against it. Existing tranche-scope DECOR values remain valid
for continuity until then (D-3C).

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

# 5. Implications Arising (Directive D-3A scope item)

```text
I-1  Governance implications
     ECOS-F:4 opening review must dispose G-1 (WP-08) and G-2 (IC-2
     review) or record their deferral destinations; TA-R3 trigger-complete
     exclusions require disposition at opening. Without this, ECOS-F:4
     cannot be recommended for opening approval.

I-2  Milestone implications
     Future charters must reference ratified milestones (M-2..M-9/M-11)
     in their objectives and success criteria; milestone references in
     pre-P-01 documents (e.g. the DRAFT successor charter) require
     alignment review at charter evaluation.

I-3  Certification implications
     Certification capacity must scale per tranche (CP-1..CP-n) and the
     IA-04/IA-05 conformance suites must be chartered before the tranches
     that consume them (ECOS-F:6, ECOS-F:8). CP-F's repository-truth
     inspection should reuse the ECOS-F:3:7 pattern and criteria.

I-4  Programme-definition implications
     The programme registry and tranche map now carry a ratified
     forward structure; registry updates occur at state-changing acts
     only (tranche open/close, programme acts), not at this analytical
     acceptance.

I-5  Complexity implications
     Programme complexity HIGH (§3.7.1) supports, rather than obstructs,
     proceeding to ECOS-F:4: the first tranche is the best-understood
     and best-tooled (proven pipeline, complete register, ratified WBS).
     The HIGH rating is a forward-programme property, not an ECOS-F:4
     blocker.
```

---

# 6. Suitability for ECOS-F:4 Opening Review

This reassessment supplies the DECOR prerequisite directed by D-3C. For
the ECOS-F:4 opening determination, the reviewing authority may consume:

```text
- Revised scope:      D-1 inventory + §3.1 (scope now bounded)
- Tranche position:   §3.2 (ECOS-F:4 = T1, first of ten)
- Complexity:         §3.7.1 (programme HIGH; ECOS-F:4 itself carries
                      RK-1 volume risk, mitigated)
- Governance entry:   §5 I-1 (G-1/G-2/TA-R3 disposition at opening)
- Certification:      CP-1 (byte-stability at 43-class scale; expanded
                      corpus)
- DECOR baseline:     §4 (Draft — activates on acceptance)
```

Recommended confidence posture for the programme baseline at acceptance:
**75 MEDIUM** — evidence-derived from ratified artefacts (size, structure,
gates, pauses all directly recorded), with forward execution uncertainty
(charters not yet formed, pause lifts unknown) preventing HIGH. This is
an evidence-sufficiency statement only; it gates nothing by itself.

---

# 7. Assumptions and Unknowns

```text
Assumption A-1   The Authority intends the baseline at programme scope,
                 with tranche DECORs related by citation (flagged as an
                 inference in §4 for confirmation at acceptance).

Assumption A-2   The ratified tranche structure remains stable until
                 ECOS-F:4 charter approval; future charters may amend
                 boundaries through recorded authority acts (P-RSK-06).

Unknown U-1      Calendar duration of the forward programme. No time
                 estimation basis exists in the record; deliberately
                 not invented.

Unknown U-2      Whether any ECOS-F:12-gating pause will be lifted.
                 Governed by the owning authorities, not by this
                 reassessment.
```

---

# 8. Acceptance Pathway

*(Historical record of the pre-acceptance posture — DISCHARGED 2026-11-19:
the Authority accepted this reassessment and all three conditions below
were executed; see the activation act and
`.fugue/state/ecos/programme-decor.md`.)*

Upon Authority acceptance of this reassessment:

```text
1  The §4 baseline ceases to be DRAFT and becomes the authoritative
   programme DECOR baseline (D-3C), activated for reconciliation use.
2  Existing DECOR values cease to be provisional with respect to the
   recognised ECOS-F scope.
3  ECOS-F:4 opening approval becomes ungated with respect to the D-3C
   DECOR prerequisite (other opening preconditions unaffected).
```

Until acceptance, nothing in this document carries governance force.

## End Of Reassessment
