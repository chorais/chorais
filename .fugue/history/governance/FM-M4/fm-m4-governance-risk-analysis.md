# FM-M4 Governance Risk Analysis (D8)
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Governance Risk Analysis (D8) |
| Subject | Threats, fragilities, single-point dependencies and failure modes in the observed governance model (D5 composition) |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | D8 Governance Risk Analysis |
| Classification | Constitutional |
| Discipline | Risk analysis only — no governance standard, no authority framework, no governance ADR recommendation |

---

# 1. Method

- **Input.** D3–D7 and, through them, the six per-trail evidence reviews. No new evidence was read.
- **Risk classes** (operational definitions, per the D8 question):
  - **Single-point dependency (S)** — a component through which the entire composition's operation passes with no observed alternative path or redundancy.
  - **Failure mode (F)** — a way the composition can produce or fail to detect an incorrect governed state. A failure mode is **observed** if an instance occurred in the population, **demonstrated-detectable** if an instance occurred and was caught, or **inferred** if no instance occurred but the structure permits it.
  - **Threat (T)** — an external or environmental condition that stresses the composition.
  - **Fragility (FR)** — a structural property that raises the likelihood or cost of the failure modes, without being one itself.
- **Evidence status.** Every risk is marked **OBSERVED** (instance in the record), **INFERRED** (structural, no instance). This distinction is maintained strictly: observed risks carry citations; inferred risks carry the structural basis and are not inflated into observations.
- **Scope.** Risks are identified against the **observed model** (the D5 composition and its instantiations), not against FM-M4's own process. The Programme Record's tranche risks R1–R5 are methodological risks to this analysis's validity and are carried separately (§8), as the Programme Record already records them.
- **Mitigation balance.** For each failure mode, the record's observed mitigations are mapped (§6), including failure modes with **no observed mitigation**. This keeps the analysis honest about what the composition already defends against.
- **Non-goals honoured.** Analysis only. No standards, no authority framework, no governance ADR recommendation. No mitigation design, no prioritisation, no risk acceptance decisions — those are later-stage work.

---

# 2. Single-Point Dependencies

| ID | Single-point dependency | Model component | Basis | Status |
|---|---|---|---|---|
| S-01 | **Single authority identity** — every determination in the population flows through one authority; no delegation, succession, or continuity path was ever observed (D6 GG-04) | Determination | Act enactment metadata across all six acts: one authority name; no delegation act | OBSERVED (as fact); continuity failure INFERRED |
| S-02 | **Single executor role** — every preparation, review, application and verification act was performed by one executor role; no second reviewer, quorum, or dissent path observed (D6 GG-05) | Whole cycle | Review artefacts record single-reviewer verdicts; no dissent field in any review | OBSERVED (as fact); redundancy failure INFERRED |
| S-03 | **Consensus state as sole upstream basis** — fidelity verification (GP-18), drift detection (GP-20) and position labelling all presuppose the SU artefacts; no independent re-derivation of consensus exists in the record | Entry → verification | GP-18/20 dependencies (D4 §5.2) | INFERRED (structure); no SU-integrity event observed |
| S-04 | **Chat-direction entry channel** — authority intent enters the composition only via chat direction; commission IDs were never minted (6/6) and one trail has no commission-record artefact at all (0106) | Entry | GG-13, GG-14 | OBSERVED (identification gap every trail) |
| S-05 | **The filed record itself** — every verification consumes artefacts at cited paths; the traceability chain has no observed recovery mechanism for a missing or misfiled artefact (the 0106 citation-without-path passed through the cycle unchallenged) | Whole cycle | GG-14; RR L42–44 | OBSERVED (one instance, no correction) |
| S-06 | **Untracked-draft provenance check** — GP-13 verifies drafts by their being *uncommitted*; normal version-control hygiene (committing a draft before review) would defeat the observed provenance mechanism | Gating | GB-0102-14; GB-0104-26; GB-0105-28; GB-0106-30 — all four forms key on untracked status | INFERRED (mechanism is real and observed; the defeat condition is structural) |
| S-07 | **Same-role verification independence** — the "independent" second sweep (GP-23) is independent of the *first verification act*, not of the performer; every verification in the population was executed by the same role that applied the mutations | Verification | GP-23 recorded as an independent sweep at the gate, executed in the same preparation act | INFERRED (independence is act-relative, not actor-relative — the record never claims otherwise) |
| S-08 | **Unbounded traceability growth** — the consumed baseline grows every trail (0101-era → ten ADRs → dual-layer estate); input verification and boundary checks scale with it with no observed bound or sampling | Traceability → next-cycle verification | D4 GP-32 "deepening"; 0106 verifies against eleven inputs plus D1–D7 | OBSERVED (growth); scale-failure INFERRED |

---

# 3. Failure Modes

| ID | Failure mode | Model component | Status | Basis |
|---|---|---|---|---|
| F-01 | **Amendment non-application** — amendments believed applied but absent from the artefact | Mutation/verification | **DEMONSTRATED-DETECTABLE** — occurred once (0101 Phase 5b), caught by the verification sweep, never recurred (CT-04: NO ×5) | 0101 irregularity 6; GB-0101-21 |
| F-02 | **Silent divergence** — a governed position drifts from its recorded upstream basis without any artefact noticing | Drafting; verification | **DEMONSTRATED-DETECTABLE** — detected 5/6 trails in widening forms (B-2 silent divergence; MD-2 silent demotion; MD-1 silent non-recording; MD-6 SU-OQ silent omission) | CT-10 register; D3 drift-class inventory row 7 |
| F-03 | **Latent baseline inconsistency** — a draft is individually coherent but contradicts the ratified baseline | Verification | **DEMONSTRATED-DETECTABLE** — MD-4 (0104) caught scheduling-ownership contradiction against ADR-0102/0103 verbatim text | GB-0104-32 |
| F-04 | **Estate silence** — a decision is made without consuming ratified governance-domain artefacts in its own subject domain | Verification | **DEMONSTRATED-DETECTABLE** — E-4 (thirteen ADRs, 0105); six-surface silence (0106) | GB-0105-31; GB-0106-34/35 |
| F-05 | **Commission input drift** — commissions naming wrong filenames, wrong topics, stale authority states, or absent inputs | Entry | **DEMONSTRATED-DETECTABLE** — filename, topic-numbering, staleness and absent-input drift all caught at GP-12 (0104–0105) | GB-0104-14/15/16; GB-0105-12 |
| F-06 | **Undetected recurrence of F-01…F-05 through verification lapse** — every catch above depended on the verification being exercised; the failure mode is verification not being exercised, or being exercised by the same bias that produced the drift | Verification | **INFERRED** — no instance (all six trails verified); structure permits it (S-02, S-07) | D4 §5.2 dependency of all detection on GP-19/20 being run |
| F-07 | **Post-ratification undetected divergence** — reality diverges from a ratified decision between cycles; no between-cycle monitoring exists to notice | Between cycles | **INFERRED** — GG-02/GG-03; the composition observes the estate only fresh-per-review, so divergence is visible only when the next cycle happens to look | D6 GG-02, GG-03 |
| F-08 | **Entry-identification failure propagating undetected** — a commission misidentification (wrong predecessor, wrong scope) that passes input verification because the verification consumes the same erroneous commission | Entry | **INFERRED** — GP-12 verifies inputs against the commission; no observed mechanism verifies the commission against an independent identification source (IDs absent, S-04) | GG-13; GB-0104-13 (verification is commission-relative) |
| F-09 | **Binding erosion** — the seven variant-dependent bindings (act form, GP-28 form, final-validation substitution, commit governance, gate form, honesty form, programme disposition) drift independently over time because no selection rule binds them | Whole cycle | **INFERRED** — 5/6 trails already show pipeline-declaration erosion ("Final validation" anticipated, never executed); no instance caused recorded failure | GG-20…26; CT-12/CT-15 |
| F-10 | **Unresolved-carriage saturation** — OQ/deferred populations grow each trail while the designated disposal mechanism (programme review) never executes; deferred items accumulate without observed throughput | Traceability | **INFERRED** — GG-16, GG-27; populations observed growing, disposal observed zero times | 0106 act §16 routing; D6 §6 |
| F-11 | **Self-referential verification limit** — the composition verifying governance-domain artefacts (GP-43 layer) uses the same primitives; a systematic bias in the primitives themselves is not detectable by the primitives | Verification (governance layer) | **INFERRED** — structural; the 0105/0106 governance-layer verification is recorded, but no second-order verification exists in the population | GB-0105-69; D3 P-14 |
| F-12 | **Cost scaling** — verification sets deepen every trail (structural sets, sweeps, contradiction greps, baseline tables) while no measurement exists; governance cost could grow super-linearly with programme size without any signal | Whole cycle | **INFERRED** — GG-08; per-trail deepening observed (D4 GP-21 form-maturing) | D4 §4 Tier 1 form-maturing; 0104's largest verification set |

---

# 4. Threats

| ID | Threat | Stressed components | Basis | Status |
|---|---|---|---|---|
| T-01 | **Calendar time** — the population compressed into three recorded working days; staleness drift (0105) appeared within days; longer inter-trail gaps would raise staleness, staleness-drift, and baseline-integration failure likelihood | Entry (GP-12); traceability | 0105 staleness drift is the only time-mediated drift class observed | OBSERVED (one instance at minimal elapsed time); amplification INFERRED |
| T-02 | **Environment mutation between cycles** — out-of-scope working-tree state was recorded in 5/6 trails and deliberately never examined; the composition tolerates environmental noise by ignoring it, which is safe only while the noise is genuinely irrelevant | Entry; verification | GG-18; 0102–0106 out-of-scope notations | OBSERVED (recurrent, by-design unexamined) |
| T-03 | **State-location instability** — governed state depends on agreed locations; FM-M4 itself required a standing state-location override, demonstrating that location conventions can change between programmes | Whole cycle | FM-M4 Programme Record §3.1 standing override (ECOS ≠ FM-M4 state separation) | OBSERVED (in this tranche's own establishment) |
| T-04 | **Programme transition** — the composition was observed terminating a programme (0106) but never observed starting a successor programme; start-up mechanics are untested | Entry (next programme) | 0106 act §16 routes to "subsequent authority dispositions"; no successor-programme trail exists | INFERRED |
| T-05 | **Methodology self-application** — the composition has never governed its own reform; if the methodology changes, the change passes through no observed governance path | Whole cycle | GG-32; constitutional note in the Programme Record | INFERRED |

---

# 5. Fragilities

| ID | Fragility | Amplifies | Basis |
|---|---|---|---|
| FR-01 | **Entry identification is the weakest traceability layer** (IDs absent 6/6; one artefact absent) while downstream identification is the strongest — failure at entry is least detectable precisely because entry records are least identified | F-05, F-08 | GG-13/14; §3 of D6 |
| FR-02 | **Detection is discretionary, not standing** — every failure-mode catch required a reviewer choosing to run the check; nothing in the record forces verification to occur | F-06 | GP-19/20 are review-stage activities; no trigger mechanism observed |
| FR-03 | **No measurement** — drift, cost and variation are recorded narratively; without measurement, F-09/F-12 produce no signal until a human notices | F-09, F-12 | GG-08 |
| FR-04 | **Between-cycle blind window** — the composition's verification is cycle-bound; anything happening between cycles is invisible by construction | F-07 | D6 §3.2 |
| FR-05 | **Variant plurality without rules** — seven unbound variant bindings make behaviour less predictable per trail and complicate any future consolidation | F-09 | GG-20…26 |
| FR-06 | **Catalogue-basis blind spots** — frequencies are catalogue-encounter based; behaviour exercised but not catalogued is invisible to population claims (GP-35's non-cataloguing is the live example) | Population-claims generally | D4 §4; GG-10 |
| FR-07 | **Verdict-scale discretion** — the scale defines REQUIRES REWORK but its triggering is reviewer-judged; the counterfactual trigger statement (0104) is the only recorded bound on that judgement | F-06 (worst case: a defective draft passing as PASS) | GB-0104-41 |

---

# 6. Observed Mitigations in the Record

For balance — defences the composition already demonstrated, mapped to the failure modes they address:

| Failure mode | Observed mitigation (from the record) | Residual exposure |
|---|---|---|
| F-01 amendment non-application | Application verification sweep (GB-0101-21) + dual verification from 0102 (GP-23, 5/6) | Caught twice-verified thereafter; mitigation is discretionary (FR-02) |
| F-02 silent divergence | Drift detection with cross-trail precedent (GP-20, 5/6); amendment-resolution with recorded rationale | Detection is review-stage only (FR-02); between cycles unmitigated (F-07) |
| F-03 latent inconsistency | Baseline re-validation after mutation (GP-24, 6/6); ratification-gate consistency checks | Depends on baseline being correctly consumed (S-03) |
| F-04 estate silence | Fresh estate verification (GP-17, 6/6); governance-domain baseline layer (GP-43, 2/6) | Fresh-per-session only; no standing monitor (GG-03) |
| F-05 commission drift | Input verification with resolution rules (GP-12 + GP-09); zero-drift recording (GP-27, 2/6) | Commission-relative verification only (F-08); IDs absent (S-04) |
| F-06 verification lapse | No observed mitigation — nothing forces verification; the composition's only defence is the discipline record declaring what was done | Full residual (S-02, S-07, FR-02) |
| F-07 between-cycle divergence | No observed mitigation — no between-cycle mechanism exists in the population | Full residual (FR-04) |
| F-08 entry misidentification | Pre-anchored boundary verification (GP-25, 4/6) catches downstream effects; no upstream identification defence | Partial residual (S-04, FR-01) |
| F-09 binding erosion | Zero-drift and no-drift-posture recording (2/6); no binding rule | Mostly residual |
| F-10 carriage saturation | OQ register invariance checks (4/6); destination designation (2/6) | Disposal throughput unobserved; residual high |
| F-11 self-referential limit | No observed mitigation — no second-order verification exists | Full residual |
| F-12 cost scaling | Zero-drift/efficiency observations recorded narratively; no measurement | Full residual (FR-03) |

**Observation (recorded, not evaluated):** the composition's defences are dense *inside* the cycle (F-01…F-05 all demonstrated-detectable) and absent *outside* it (F-06…F-12 have no observed mitigation or full residual). This mirrors the D6 capability finding that absent capabilities cluster at the cycle's edges.

---

# 7. Risk Aggregation

1. **The dominant aggregate is structural singularity.** S-01 + S-02 + S-07 reduce to one condition: every critical function (determine, prepare, verify, apply) has exactly one performer. No failure mode in the register requires this condition, but every *undetected* failure mode becomes more likely under it, because the same judgement that could err also performs the check. This is the population's central risk, already visible in D6 §7.1 and here confirmed at failure-mode level.
2. **The silent-degradation window.** FR-02 (discretionary detection) + FR-04 (between-cycle blindness) + FR-03 (no measurement) compound into a window in which governed state can drift with no mechanism and no signal — F-06 + F-07 jointly. No instance occurred in the population; the window is inferred entirely from structure.
3. **Growth without bound.** S-08 (baseline growth) + F-10 (carriage saturation) + F-12 (cost scaling) compound: each cycle adds baseline, unresolved items, and verification cost simultaneously, with the disposal and measurement mechanisms unobserved.
4. **Entry weakness vs downstream strength.** FR-01 inverts the composition's own traceability achievement: the chain is most rigorous where it is already most identified and least rigorous where identification is weakest (S-04, S-05).
5. **Time as untested dimension.** T-01 + T-04: the population observed only a compressed, continuous, single-programme run. Every slow-time and transition risk is unexercised.

---

# 8. Methodological Risks Carried (not model risks)

The Programme Record §12 risks apply to *this analysis's validity* and are carried, not re-analysed: R1 evidence bias (single programme), R2 retrospective rationalisation (observed orderliness may exceed in-flight orderliness), R3 over-formalisation, R4 governance inflation (partially evidenced at model level by F-12), R5 constitutional ambiguity (authority boundaries appear clearer in artefacts than in practice — consistent with S-01's evidence-class status). R4 and R5 have model-level echoes recorded above (F-12; S-01); R1–R3 remain analysis-validity risks.

---

# 9. Boundary Compliance

- Risk identification, classification, mitigation mapping and aggregation recording only.
- No governance standard defined. No authority framework defined (S-01 records the continuity absence without defining succession mechanics). No governance ADR recommended. No mitigation design, risk treatment, or prioritisation proposed — risk candidacy is not work-item candidacy.
- Consistent with standing D3–D7 discipline, no taxonomy or lifecycle model is defined here.
- OBSERVED/INFERRED status discipline maintained; no inferred risk is stated as an observed instance.
- No evidence artefact was modified; all citations are read-only references carried from D3–D7 and the six FM-M4 evidence reviews.
- ECOS records, `docs/adr/` and all ECOS history untouched; FM-M4 state confined to `.fugue/state/fm-m4/` per the standing override.

---

```text
FM-M4
STATE = OPEN

Stage:
D8 Governance Risk Analysis COMPLETE

Deliverable:
fm-m4-governance-risk-analysis.md (this document)

Output:
8 single-point dependencies, 12 failure modes
(5 demonstrated-detectable with citations, 7 inferred),
5 threats, 7 fragilities, mitigation map with residual
exposures, 5 aggregation findings.
Dominant aggregate: structural singularity (one performer
per critical function). Densest defence: inside the cycle.
Zero observed mitigation: between-cycle and self-referential
failure modes.

Next:
Awaiting authority direction (Governance ADR Programme
Recommendation / reconciliation toward tranche closure, or
user-defined next stage).
```

---

End of Governance Risk Analysis