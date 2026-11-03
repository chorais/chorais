# FM-M4 Governance Gap Analysis (D6)
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Governance Gap Analysis (D6) |
| Subject | Governance capabilities, controls, bindings, evidence and structures that are absent, weakly evidenced, incomplete, variant-dependent or unresolved in the ADR-0101…0106 population |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | D6 Governance Gap Analysis |
| Classification | Constitutional |
| Discipline | Gap analysis only — no governance standards, no authority framework, no governance ADR recommendation |

---

# 1. Method

- **Input.** D3 (`fm-m4-governance-pattern-analysis.md`), D4 (`fm-m4-governance-primitives-analysis.md`), D5 (`fm-m4-governance-model-analysis.md`) and, through them, the six per-trail evidence reviews. No new evidence was read.
- **Gap classes** (operational definitions, per the D6 question):
  - **Absent** — a capability, control, binding or structure with no observed instance anywhere in the six-trail population.
  - **Weakly evidenced** — observed, but with thin population support (≤4/6 trails, single-trail, or single-form) or thin evidential depth.
  - **Incomplete** — observed, but with a recorded gap, unresolved reference, or unfinished carriage inside its own scope.
  - **Variant-dependent** — observed, but only in some model instantiations (D5 §5), with no recorded selection rule between forms.
  - **Unresolved** — deliberately carried forward by the record itself: open questions, deferred concerns, reservations, and analysis limits that the population ends without settling.
- **Model mapping.** Every gap is mapped to the D5 model component(s) it affects (entry, verification, gating, determination, traceability, whole-model) so gaps stay anchored to the composition rather than floating free.
- **Two-level caution.** A distinction is maintained throughout between **gaps in the methodology** (the composition lacks or weakly supports a capability) and **gaps in the evidence** (the population cannot test a capability even if the composition might possess it). Several absent-class gaps are actually evidence-class; the class column records which.
- **Non-goals honoured.** Analysis only. No standards, no authority framework, no governance ADR recommendation. Prioritisation, remediation and institutionalisation are later-stage work and are not attempted here.

---

# 2. Gap Register

## 2.1 Absent (no observed instance in the population)

| ID | Gap | Class | Model component affected | Basis |
|---|---|---|---|---|
| GG-01 | **State-isolation governance** — no cross-programme or state-isolation behaviour was exercised in any trail | Absent (evidence-class) | Whole model | EH-07 NOT ENCOUNTERED in 6/6 trails; all trails ECOS-internal |
| GG-02 | **Post-ratification decision-change governance** — no observed revocation, de-ratification, or amendment of an already-ratified decision; every amendment cycle ran against a Draft | Absent (methodology-class) | Determination; effects | All six amendment cycles pre-act; no post-act mutation event in any irregularity inventory |
| GG-03 | **Standing estate-conformance monitoring** — estate verification is fresh-per-review (GP-17); no observed monitoring of estate conformance between or after cycles | Absent (methodology-class) | Verification | GP-17 recorded 6/6 as per-session; no standing observation mechanism in any trail |
| GG-04 | **Authority continuity mechanics** — no observed delegation, succession, or continuity event for the acting authority; act headers record a single authority name throughout | Absent (evidence-class) | Determination | Act enactment metadata (GB-0102-34 … GB-0106-92): one authority identity across all acts; no delegation act in the population |
| GG-05 | **Review-level dissent recording** — rejection registers exist at the consensus stage (GP-06, 6/6), but no review records a dissenting reviewer, quorum, or challenge from a second independent reviewer | Absent (evidence-class) | Verification | Review artefacts record single-reviewer verdicts on a standardised scale; no dissent field observed in any review |
| GG-06 | **Expedited or lightweight instantiation** — every decision in the population ran the full cycle; no lightweight/expedited path was exercised | Absent (evidence-class) | Whole model | All six trails instantiate the full binding set (D5 §5); no reduced-cycle trail |
| GG-07 | **Failed-cycle handling** — the verdict scale defines REQUIRES REWORK and counterfactual triggers (GB-0104-41), but no cycle in the population failed to reach ratification; abandonment/rework-after-failure is unobserved | Absent (evidence-class) | Gating; determination | No REQUIRES REWORK verdict returned in six trails; no abandoned-draft record |
| GG-08 | **Governance measurement** — no observed cost, latency, conformance or health measurement of the governance itself; the nearest observed behaviour is zero-drift recording (GP-27, 2/6) | Absent (methodology-class) | Recording | No metric artefact in any trail; amendment-volume and count comparisons are recorded narratively, not as measurement (0103/0104/0105/0106 irregularities) |

## 2.2 Weakly evidenced

| ID | Gap | Class | Model component affected | Basis |
|---|---|---|---|---|
| GG-09 | **Tier 3 primitives** — GP-27, GP-38, GP-40, GP-42, GP-43 (2/6 each), the GP-28 explicit split (2/6), and GP-41 (1/6, terminal-only) | Weakly evidenced (methodology-class) | Verification (GP-27/38); determination (GP-40/41); traceability (GP-42/43) | D4 frequency tiers; all first appear at/after the standalone act |
| GG-10 | **Catalogue-thin primitives** — GP-35 consume-not-re-litigate (4/6 catalogued, not catalogued 0105–0106), GP-08 position-strength labelling (4/6), GP-05 evidence-provenance labelling (4/6, three different forms) | Weakly evidenced (evidence-class) | Traceability (GP-35); entry (GP-08/05) | D4 Tier 2; non-cataloguing is a catalogue gap, not a recorded removal (D4 §4) |
| GG-11 | **External validity of the hypothesis set** — EH-01…06 are supported in 6/6 trails, but all six trails share one programme, one authority–executor pair, and a three-day span; no cross-programme support exists | Weakly evidenced (evidence-class) | Whole model | D3 §8 population caveat; Programme Record Risk R1 |
| GG-12 | **Challenge-value evidence depth** — EH-02 is supported in 6/6, but the direct event count is small: one amendment non-application catch (0101 Phase 5b) plus per-trail drift catches; no counterfactual observation of governance without the composition exists | Weakly evidenced (evidence-class) | Verification | 0101 irregularity 6; CT-04; no negative-comparison trail in the population |

## 2.3 Incomplete

| ID | Gap | Class | Model component affected | Basis |
|---|---|---|---|---|
| GG-13 | **Commission-stage identification** — chat-direction commissions with no minted AD- ID in 6/6 trails, recorded each time and never resolved within the programme; contrast: act-stage identification is the strongest layer (disposition IDs, enactment metadata) | Incomplete (methodology-class) | Entry; traceability | GB-0101-13 … GB-0106; 0105 irregularity 1 ("commission-stage-specific") |
| GG-14 | **ADR-0106 commission-record artefact absent** — first trail with no commission-record file; the ratification record cites "ADR-0106 Commission Record" without a filed path | Incomplete (methodology-class) | Entry; traceability | 0106 irregularity 1; RR L42–44 vs RR L46–49 |
| GG-15 | **ADR-0006 status labelling** — "Proposed" status recurring across three trails (0101, 0104 RC-5, 0105 MD-9); resolved only as a relationship gap (A-11, §18D) in 0105; the status field itself unchanged as recorded | Incomplete (methodology-class) | Traceability (baseline integrity) | 0101 irregularity 4; 0104 irregularity 5; 0105 irregularity 3 |
| GG-16 | **Open-question destination execution** — the programme-level Open Questions Review is designated and preserved (0105 CR §11; 0106 act §16 routing) but never executed within the population | Incomplete (methodology-class) | Traceability (OQ handoff) | GB-0105-20; GB-0106-26/78/88; population ends before the designated review fires |
| GG-17 | **Recorded-not-adopted reservations** — forward governance concerns held as recorded-but-unadopted (0105 §21A; 0106 act §7 deferred syntax authority) | Incomplete (methodology-class) | Determination; traceability | GB-0105-19; GB-0106-85 |
| GG-18 | **Out-of-scope state carried unexamined** — unrelated working-tree modifications recorded as out of scope in 5/6 trails, by design never examined | Incomplete (evidence-class) | Entry | 0102 irregularity 5; GB-0104-51; GB-0106-31/68 |
| GG-19 | **Version-control carriage** — 0101's commit remained pending after its act and was resolved only by later activity outside its trail; tracking matured progressively rather than by recorded rule | Incomplete (methodology-class) | Effects; traceability | 0101 irregularity 3; 0102 irregularity 4; 0103 irregularity 3 |

## 2.4 Variant-dependent

| ID | Gap | Class | Model component affected | Basis |
|---|---|---|---|---|
| GG-20 | **Act form** — act embedded in the ratification record (4/6) vs standalone act file (2/6); no recorded rule selects between forms | Variant-dependent (methodology-class) | Determination | D5 §5 (I2 vs I3); Evidence Inventory §4.9; CT-19 |
| GG-21 | **GP-28 form** — status/effect-level separation (6/6) vs explicit record-prepares/act-enacts split (2/6); no recorded transition rule between forms | Variant-dependent (methodology-class) | Determination | D4 GP-28; D5 §5 |
| GG-22 | **Final-validation binding** — anticipated as a distinct commissioned step in 5/6 trails, executed as such only in 0101; absorbed by the amendment review otherwise, in three further recorded forms (combined, two-phase, authority-directed) | Variant-dependent (methodology-class) | Verification; gating | CT-12/CT-15 (5/6 divergence); 0103/0104/0106 amendment-review role recordings |
| GG-23 | **Commit governance** — 0101 pending post-act vs in-act authorisation (0102–0106); recorded as "a cross-trail inconsistency in commit governance, recorded not resolved" | Variant-dependent (methodology-class) | Effects | 0102 irregularity 4; 0101 irregularity 3 |
| GG-24 | **Drafting-boundary gate form** — evidence-readiness gate (0101) vs acceptance gate (0102–0106) | Variant-dependent (methodology-class) | Gating | D4 GP-11 form variant |
| GG-25 | **Evidence-honesty form** — three non-uniform forms (evidence-class labelling 0101; provenance/locator re-verification 0104; scope notes 0105–0106) | Variant-dependent (methodology-class) | Recording | D4 GP-05; D3 P-13 |
| GG-26 | **Programme-level disposition coverage** — programme-object determination is observed only at termination (GP-41, 1/6) plus next-artefact designation (GP-40, 2/6); no mid-programme programme-level act form is observed other than designation | Variant-dependent (methodology-class) | Determination | D5 §6; D4 Tier 3 |

## 2.5 Unresolved (deliberately carried by the record)

| ID | Gap | Class | Model component affected | Basis |
|---|---|---|---|---|
| GG-27 | **Open/deferred question population** — OQ and DQ registers are managed assets carried to successors and the programme review; their contents are unresolved by design (EH-05) | Unresolved (by design) | Traceability | GB-0101-04/29 … GB-0106-12/39; programme-review routing (GG-16) |
| GG-28 | **Live estate conflicts and substrate-less posture** — FB-3 "remains live until successor implementation work resolves it" (0104 RC-3); the architecture-first, estate-later posture persists across all six trails | Unresolved (by design) | Verification (estate inputs) | 0102 irregularity 6; 0105 irregularity 5; 0106 §19B/§19C guardrails |
| GG-29 | **Model limits** — the D5 composition does not determine authority, fix a stage sequence, classify artefacts, select among primitives, or establish durability | Unresolved (analysis-class) | Whole model | D5 §8 (five recorded limits) |
| GG-30 | **Programme risks** — R1 evidence bias, R2 retrospective rationalisation, R3 over-formalisation, R4 governance inflation, R5 constitutional ambiguity; none resolvable within the population | Unresolved (analysis-class) | Whole model | Programme Record §12 |
| GG-31 | **Causal questions left unasserted** — whether dual verification was adopted because of the 0101 non-application event; whether Tier 3 emergence is caused by the standalone act; temporal sequences recorded, causation not | Unresolved (analysis-class) | Whole model | D4 §4; D3 §9 |
| GG-32 | **Self-governance applicability** — the composition is observed governing architecture decisions; its applicability to governing methodology work of the FM-M4 kind is untested by the population (the ADR programme did not govern itself; FM-M4 analyses it from outside) | Unresolved (evidence-class) | Whole model | Programme Record constitutional note; D3 P-14 |

---

# 3. Capability-Level Synthesis

Reading the register at capability level:

1. **The composition is complete for its observed job.** Every capability the population exercised is supported by at least one primitive with 5–6/6 frequency, and all 17 dependencies close internally (D5 §7). No in-scope failure is recorded: zero silent fixes, zero unrecorded drifts, zero broken dependencies.
2. **The absent capabilities cluster at the cycle's edges.** GG-02 (post-ratification change), GG-03 (standing monitoring) and GG-08 (measurement) are all *between-cycle* or *post-cycle* capabilities: the composition is densely capable within a cycle and minimally capable between cycles. The cross-cycle mechanism that does exist (traceability output feeding the next cycle, D5 §4.3) is record-transfer, not monitoring.
3. **The absent capabilities cluster on the authority dimension.** GG-04 (continuity) and GG-05 (dissent) are both absence-of-observed-variation on the single authority–executor pair. These are evidence-class gaps: the population cannot show whether the composition supports authority variation because authority never varied.
4. **The weakest identification layer is the commission stage.** GG-13 and GG-14 compound: identification strength increases monotonically along the chain (commission 6/6 gap-recorded → reviews role-recorded → act fully ID'd with enactment metadata), and the one trail with a missing commission artefact (0106) is also the trail with the fullest act metadata. The composition's traceability output is strongest exactly where its entry identification is weakest.

---

# 4. Binding and Variant Synthesis

Variant-dependent gaps (GG-20…26) share a shape: **the record contains the variation but no selection rule.** In each case both forms completed the cycle without recorded failure, so the variation is tolerated rather than resolved. Collectively they mean the D5 model is a composition with a *variant binding set* — coherent (no variant breaks a dependency, D5 §5) but not bound tightly enough, on this evidence, to say which bindings are load-bearing and which are substitutable. Distinguishing load-bearing from substitutable bindings is an analysis the population cannot perform, because no binding's absence was ever observed (except GP-23 in the formative variant, where the first sweep absorbed its function).

---

# 5. Evidence Sufficiency Gaps

Distinct from the methodology-class gaps above:

1. **Single population** (GG-11): one programme, one authority–executor pair, six trails, three recorded working days. Every frequency and universality claim is conditional on this population.
2. **No negative comparison** (GG-12): no observation of decision-making without the composition; challenge-value claims rest on within-cycle catches, not contrast.
3. **No post-cycle observation window**: the evidence ends at each act; no trail observes the composition's outputs under later stress (consuming trails observe predecessors only at ratification-time state).
4. **Catalogue-basis measurement limitation** (GG-10): frequencies are catalogue-encounter based; non-catalogued ≠ absent. D4 §4 records this for GP-35; it applies generally.
5. **EH-07 structurally untestable here** (GG-01): the evidence set contains no cross-programme interaction to exercise state isolation.

---

# 6. Unresolved-Carriage Inventory

The record itself carries forward, by design, the following unresolved items. This is the population's own open-items ledger, reproduced here as the unresolved gap class:

| Carriage item | Destination recorded |
|---|---|
| OQ/DQ populations (all trails) | Successor ADRs; programme-level Open Questions Review |
| Programme Open Questions Review | Designated (0105 CR §11; 0106 act §16) — not yet executed |
| Deferred concerns (DQ registers per SU) | Numbered successor topics — consumed through 0106 |
| Forward governance concerns (0105 §21A) | Recorded-not-adopted; future GOV work |
| Deferred syntax/naming authority (0106 act §7) | Separate future disposition required |
| FB-3 and estate implementation gaps | Successor implementation work |
| EH-07 state isolation | Evidence outside the ECOS programme |
| Programme risks R1–R5 | FM-M4 later stages / successor methodology work |

---

# 7. Gap Interactions

Recorded compounding effects between gaps:

1. **The single-pair common factor.** GG-01, GG-04, GG-05, GG-06, GG-07 and GG-11 all reduce to one fact: authority and executor never varied. The composition was never observed under role change, role multiplication, pace change, or failure. These gaps are individually evidence-class but collectively define the population's central limitation.
2. **Variation without measurement.** GG-20…26 (variant dependence) compound with GG-08 (no measurement): binding variation is recorded but its cost and effect are unmeasured, so no basis exists in the population to prefer any form.
3. **Resolution mechanism after the population ends.** GG-16 and GG-27: the population's own unresolved-item carriage concentrates in a programme review that is designated but unexecuted — the composition ends its observed life with its resolution mechanism pending.
4. **Weakest-link identification.** GG-13 + GG-14: entry-stage identification (6/6 gap-recorded; 1/6 artefact-absent) is the weakest layer of an otherwise monotonic traceability chain, and the composition's GP-12 input verification is what currently compensates for it.
5. **Terminal-only programme disposition.** GG-26 + GG-16: programme-level determination was exercised exactly once (closure); the standing programme-level governance capability the act routes to (the OQ review) is the same capability the population never observed running.

---

# 8. What Is Not a Gap

For balance, recorded non-gaps — completeness the population *does* exhibit:

- **In-scope completeness:** 44/44 primitives traced, 14/14 pattern families covered, dependency closure verified, all six trails instantiated as model variants (D4 §6, D5 §7).
- **Recording discipline:** every drift and irregularity encountered was recorded with a disposition; zero silent fixes observed across 358 behaviours and 13 drift classes.
- **Verification integrity:** the one genuine in-cycle failure (0101 non-application) was caught by the composition's own verification and never recurred (CT-04: NO ×5).
- **Hypothesis coverage:** EH-01…06 exercised in 6/6; the one hypothesis not exercised (EH-07) is absent for a recorded structural reason (GG-01), not overlooked.

---

# 9. Boundary Compliance

- Gap analysis only: identification, classification, model mapping, synthesis and interaction recording.
- No governance standard defined. No authority framework defined (GG-04 records an absence without defining continuity mechanics). No governance ADR recommended. No remediation, prioritisation, or institutionalisation proposed — gap candidacy is not work-item candidacy.
- Consistent with standing D3–D5 discipline, no taxonomy or lifecycle model is defined here either.
- No evidence artefact was modified; all citations are read-only references carried from D3–D5 and the six FM-M4 evidence reviews.
- ECOS records, `docs/adr/` and all ECOS history untouched; FM-M4 state confined to `.fugue/state/fm-m4/` per the standing override.

---

```text
FM-M4
STATE = OPEN

Stage:
D6 Governance Gap Analysis COMPLETE

Deliverable:
fm-m4-governance-gap-analysis.md (this document)

Output:
32 gaps across 5 classes:
  8 absent, 4 weakly evidenced, 7 incomplete,
  7 variant-dependent, 6 unresolved;
mapped to model components; 5 interaction clusters;
evidence-sufficiency gaps separated from methodology gaps;
non-gap completeness recorded for balance.

Next:
Awaiting authority direction (D7+ per Programme Record §8 —
governance skill opportunities assessment, governance ADR
programme recommendation, or user-defined next stage).
```

---

End of Governance Gap Analysis