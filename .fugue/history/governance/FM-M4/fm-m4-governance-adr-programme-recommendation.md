# FM-M4 Governance ADR Programme Recommendation (D10)
## Governance Methodology Discovery and Formalisation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | Fugue Methodology (FM) |
| Tranche | FM-M4 |
| Document Type | Governance ADR Programme Recommendation (D10) |
| Subject | Whether the governance methodology observed in ADR-0101…0106 should become the subject of formal governance, and what governance ADR programme should be recommended to authority |
| Status | COMPLETE |
| Record Class | Working State (`.fugue/state/fm-m4/`) |
| Stage | D10 Governance ADR Programme Recommendation |
| Classification | Constitutional |
| Discipline | Recommendation to authority — MAY recommend governance ADRs, governance skills, and formalisation; MAY NOT create governance, ratify governance, declare governance standards, or establish authority structures. All outputs advisory. |

---

# 1. Method and Authority Basis

- **Authority basis.** FM-M4 Tranche Charter; FM-M4 Programme Record; D10 Commission (this stage's authorising directive).
- **Inputs.** D3 (Governance Pattern Analysis), D4 (Governance Primitives Analysis), D5 (Governance Model Analysis), D6 (Governance Gap Analysis), D7 (Governance Skill Opportunities Assessment), D8 (Governance Risk Analysis). No new evidence was read; every citation is carried from those documents and, through them, from the six per-trail evidence reviews.
- **First recommendation stage.** D10 is the first FM-M4 stage permitted to recommend. All prior discipline (evidence → analysis → model → recommendation) terminates here: this document recommends and stops. It does not establish anything.
- **Ceiling maintained.** No hypothesis is declared proven. Population frequencies are stated as "observed in X of 6 trails" on a catalogue-encounter basis; non-catalogued ≠ absent (D6 FR-06 caveat, carried).
- **Recommendation position requirement.** Per the commission, one of RECOMMEND / RECOMMEND WITH CONDITIONS / DEFER / DO NOT RECOMMEND is selected in §2 and justified against the evidence population.

---

# 2. Executive Recommendation

## 2.1 Position

```text
RECOMMEND WITH CONDITIONS
```

**FM-M4 recommends that authority establish a governance ADR programme to formalise the methodology observed in the ADR-0101 through 0106 evidence population.** The recommendation is conditional: the evidence supports immediate codification of the composition's within-cycle mechanics, but constrains the scope of any authority-related and programme-level ADR, and requires that all observed binding variation be carried into the programme as open questions rather than silently standardised.

## 2.2 Constitutional question answered

The charter question was: *did the ADR-0101 through 0106 programme reveal a repeatable governance methodology that should become part of the formal Fugue system?*

The evidence answer, at population level:

- The 358 catalogued behaviours decompose into 14 pattern families (D3), 44 candidate primitives (D4), and one connected, dependency-closed composition (D5) — the **gated evidence-determination cycle** — observed in four binding variants and at two object scales (ADR-local and programme-level).
- Six of seven Evidence Catalogue hypotheses (EH-01…06) are supported in 6 of 6 trails; EH-07 (state isolation) was structurally untestable in this population.
- The composition is repeatable, consistent, traceable, and composable **within the population**. Its transferability is the weakest assessed dimension: one programme, one authority–executor pair, three recorded working days.

A methodology that recurs identically across six consecutive decisions, survives 78 amendment events with zero silent fixes, and composes into a single self-feeding cycle is, on this evidence, a codification candidate. The population's limitations do not contradict that finding; they constrain how codification should proceed.

## 2.3 Programme form assessment

| Form | Assessment | Basis |
|---|---|---|
| **No Governance ADR Programme** | **Not supported.** The evidence shows a coherent, repeatable composition that currently exists only as recorded behaviour and analysis. Without codification, the seven unbound variant bindings (D6 GG-20…26) and the discretionary detection mechanism (D8 FR-02) leave the methodology's future operation to memory and precedent rather than governance. | D5 §7 (one coherent composition); D6 §2.4 (variation without selection rules); D8 FR-02, FR-05 |
| **Partial Governance ADR Programme** | **Supported as a floor, not as the recommendation.** A reduced programme covering only the three strongest-evidenced candidates (0101, 0102, 0103) would codify the within-cycle mechanics while leaving authority, open questions, and programme governance unformalised — precisely the areas where D6 shows the composition's edges are weakest. Partial codification would formalise the strong interior and leave the weak edges ungoverned, which is the inverse of what the gap analysis indicates is needed. | D6 §3 (absent capabilities cluster at cycle edges and on the authority dimension); D8 §7.1 |
| **Full Governance ADR Programme** | **Supported with conditions.** All six candidates have at least conditional evidence support (§7). A full programme is recommended, with staged readiness: three candidates recommended for immediate drafting, three conditional on scope constraints recorded in this document. | §7 and §8 below; D6 gap classes; D8 risk classes |

## 2.4 Summary of conditions

The recommendation carries six conditions, recorded in full in §10:

1. Candidate status only — every ADR produced remains subject to its own future governance process; nothing here binds.
2. The authority ADR's scope is constrained to observed preparation/ratification mechanics; authority *structure* questions must be answered as open questions, not assumed (D6 GG-04/05, GG-29; D8 S-01/S-02/S-07).
3. All seven variant-dependent bindings are carried into the programme as explicit open questions; no ADR may silently select one form and present it as observed-uniform (D6 GG-20…26).
4. The programme-level ADR's scope is limited to behaviours actually observed; the designated-but-unexecuted Programme Open Questions Review (D6 GG-16) should be treated as a primary evidence source before or during that ADR's drafting.
5. Governance skills remain opportunities (D7 SO-01…09); any skill decision is a separate authority disposition, not part of the ADR programme's mandate.
6. The measurement gap (D6 GG-08) is carried into the programme as a standing open question rather than omitted from scope.

---

# 3. Analysis Summary

Summary of D3–D8 findings at the level needed to justify the recommendation. The underlying analyses stand as written; nothing here re-opens them.

| Deliverable | Finding relied upon |
|---|---|
| **D3 Pattern Analysis** | 358 catalogued behaviours (31/42/48/71/74/92) across six trails; 14 pattern families (P-1…P-14); behaviour-catalogue size grows monotonically; lifecycle stable in shape from 0102 (Phase 0 + 5) with two recorded structural variations (standalone act at 0105; programme-closure extension at 0106); EH-01…06 supported 6/6, EH-07 not encountered 6/6; 13 drift/irregularity classes inventoried with the amendment non-application event caught once (0101) and never recurring (CT-04 NO ×5). |
| **D4 Primitives Analysis** | 44 candidate primitives in five clusters (R Recording 10, G Gating 6, V Verification 12, D Determination 5, T Traceability 11); 25 of 44 universal (6/6) — including 9 of 10 Recording primitives; two universality shapes (form-invariant, form-maturing); 17 named dependencies; strict progressive formation — no Tier 3 primitive precedes its enablers; GP-06 and GP-44 operate at trail entry with no recorded dependencies. |
| **D5 Model Analysis** | The primitive set forms **one** connected composition — the gated evidence-determination cycle: Entry → Evidence verification → Gate → Mutation under status invariance → Post-mutation verification → Gate (independent second sweep) → Determination → Effects under gating → Traceability output → next cycle. Self-feeding across trails via traceability output. Four instantiation variants (I1 formative, I2 standard, I3 act-separated, I4 terminal) differing in bindings, not structure; no variant breaks a dependency; the second-model test found no independent second composition — programme-level governance is the same composition at a second object scale. The model explicitly does **not** determine authority, fix a stage sequence, classify artefacts, select among primitives, or establish durability (D5 §8). |
| **D6 Gap Analysis** | 32 gaps in five classes. Within-cycle capability is complete for its observed job (zero silent fixes, zero unrecorded drifts, zero broken dependencies). Absent capabilities cluster at cycle edges (GG-02 post-ratification change, GG-03 standing monitoring, GG-08 measurement) and on the authority dimension (GG-04 continuity, GG-05 dissent) — the latter six gaps reduce to one fact: authority and executor never varied. Seven variant-dependent bindings contain variation without selection rules (GG-20…26). Entry identification is the weakest traceability layer (GG-13/14). Population limits: single programme, single pair, three days, no negative comparison (GG-11, GG-12). |
| **D7 Skill Opportunities** | 12 emergent capabilities derived from the 44 primitives; 9 STRONG, 2 PARTIAL skill-shape verdicts; the composition's own preparation/enactment separation (GP-28) is what makes most of the composition skill-shaped; 6 not-skill-shaped operations (enactment-side and absent capabilities); 9 skill opportunities (SO-01…09) mapped to Charter §10 candidate labels without endorsement; every D6 variant-dependent gap lands inside a skill opportunity's scope. |
| **D8 Risk Analysis** | 8 single-point dependencies (S-01…08), 12 failure modes (F-01…12), 5 threats (T-01…05), 7 fragilities (FR-01…07). Inside the cycle, defences are dense — F-01…F-05 all demonstrated-detectable with observed mitigations. Outside the cycle, F-06…F-12 have no observed mitigation or full residual. The dominant aggregate is **structural singularity** (one authority, one executor, same-role verification independence). The silent-degradation window (FR-02 + FR-04 + FR-03 → F-06 + F-07) is inferred entirely from structure; no instance occurred. Growth without bound (S-08 + F-10 + F-12) compounds unmeasured. |

---

# 4. Assessment of Governance Repeatability

Assessed against the evidence population only. These are population-level assessments, not claims about unobserved contexts.

## 4.1 Repeatability — STRONG (within population)

- Every trail executed the same composition: acceptance gate, classed amendments with dual verification, ratification package, determination, traceability output (D5 I2 standard shape, 3 of 6 trails; I3/I4 carry the same structure with different bindings).
- 78 amendment events across six trails, all processed through the same classed-package mechanism; the single application failure (0101) was caught by the composition's own verification and never recurred (CT-04 NO ×5).
- 25 of 44 primitives are universal (6/6); the Tier 2 absences have recorded shapes (first-trail absence consistent with 0101's formative character; terminal non-cataloguing recorded as a catalogue gap, not a control removal).
- Strict progressive formation: no late primitive precedes its enablers; the formation sequence is reproduced exactly at primitive granularity (D4 §4).

## 4.2 Consistency — STRONG on structure, PARTIAL on bindings

- No variant breaks any of the 17 dependencies (checked per instantiation in D5 §5); internal-consistency tensions checked and resolved in D5 §7.2; dependency closure verified in D5 §7.1.
- However, seven bindings vary across trails with no recorded selection rule: act form (GG-20), GP-28 form (GG-21), final-validation binding (GG-22, anticipated 5/6 and executed as a distinct act only in 0101), commit governance (GG-23), drafting-boundary gate form (GG-24), evidence-honesty form (GG-25), programme-disposition coverage (GG-26). The composition tolerates this variation — both forms completed the cycle without recorded failure in every case — but the population cannot say which bindings are load-bearing and which are substitutable (D6 §4).

## 4.3 Traceability — STRONG, with a recorded weak layer

- Traceability primitives deepen monotonically: tiered inputs (6/6), consumed baseline with consumption loci (6/6, growing every trail), ownership/non-ownership (6/6), per-successor handoffs (5/6), precedent anchoring (5/6), governance-domain baseline layering (2/6, late).
- The chain is strongest at the act stage (disposition IDs, enactment metadata, 6/6) and weakest at the entry stage (commission IDs absent 6/6; one trail with no commission-record artefact at all — GG-13/14, FR-01). The composition's own GP-12 input verification is what currently compensates.

## 4.4 Composability — STRONG

- One composition, fully connected, dependency-closed, internally consistent, complete against the population (D5 §7.4).
- The composition demonstrably re-composes at a second object scale (programme-level governance reuses the same primitives over the programme object, D5 §6) — direct population evidence that the methodology scales across object types without structural change.

## 4.5 Transferability — WEAK (evidence-limited)

- One programme, one authority–executor pair, three recorded working days (GG-11; D5 §8.5). Every universality claim is conditional on this population.
- EH-07 (state isolation) structurally untestable here (GG-01); self-governance applicability untested (GG-32); programme start-up untested (T-04); slow-time behaviour unexercised (T-01 — the only time-mediated drift class observed appeared within days at minimal elapsed time).
- No negative comparison exists (GG-12): the population cannot show what decision-making looks like without the composition.

**Repeatability conclusion:** the evidence supports repeatability, consistency, traceability and composability as population-level findings. Transferability is not established by this population and must not be implied by any future ADR.

---

# 5. Assessment of Governance Sufficiency

**Is the methodology sufficiently mature for codification?**

## 5.1 Sufficiency finding

**Sufficient for codification candidacy, at different readiness levels per candidate area.** Per the commission, the presence of known gaps does not automatically prevent recommendation; the question is whether each codification area's evidence supports drafting an ADR whose content is faithful to what was actually observed.

## 5.2 What is mature

- **The within-cycle mechanics.** The verification cluster is the largest and most universal (12 primitives, dense mitigations, F-01…F-05 all demonstrated-detectable); amendment governance (classed packages, dual verification, structural verification, baseline re-validation) ran 78 times without recurrence of its one failure.
- **The review behaviour.** Review-as-challenge with classed findings, fresh estate verification, fidelity verification, standardised verdict scale with explicit reasoning, and commissioned structure/scope bounding are all 6/6 and form-stable (C3 is the most form-stable capability in the population, D7).
- **The determination mechanics.** Preparation-without-mutation (6/6), status invariance until act (6/6), effect gating on the act (6/6), determination recording with consideration basis (6/6), act referencing with enactment metadata (6/6). These are form-invariant across the population regardless of act-form variation.
- **Open-question maintenance.** Register formation, invariance under mutation, preservation through ratification, and handoff to successors are 6/6 (designation of destinations is 2/6 — see §5.3).

## 5.3 What is not yet mature

- **Authority structure.** The composition records that determinations are prepared and enacted by distinct events; it does not record who or what holds determination power, how authority delegates, or how authority varies (GG-04/05; D5 §8.1). An authority ADR drafted beyond this boundary would be codifying inference as observation.
- **Programme-level act dispositions.** GP-40 is 2/6, GP-41 is 1/6 (terminal-only); no mid-programme programme-level act form other than next-artefact designation was observed (GG-26). The standing programme-level mechanism the act routes to — the Open Questions Review — is designated but never executed (GG-16).
- **Between-cycle and post-cycle governance.** Post-ratification change, standing monitoring, and measurement are absent from the population entirely (GG-02/03/08). These must enter codification as open questions, not as unstated assumptions.
- **Binding selection.** The seven variant bindings cannot be codified as rules on this evidence; the record contains the variation but no selection rule (D6 §4).

## 5.4 Sufficiency conclusion

Codification is warranted, and the population is deep enough to draft faithful ADRs for the composition's interior. The population is **not** deep enough to draft faithful ADRs that assert authority structure, binding rules, or between-cycle mechanisms. The staged recommendation in §8 follows directly from this split.

---

# 6. Assessment of Governance Risks

From D6 and D8. The commission requires explicit separation of what is known, unknown, and weakly evidenced.

## 6.1 What is known (observed in the population)

- **Structural singularity is the central condition.** One authority identity across all six acts (S-01), one executor role for all preparation/verification (S-02), verification independence that is act-relative not actor-relative (S-07). This is observed as fact; the *failure* consequences are inferred.
- **Five failure modes demonstrated-detectable:** amendment non-application (F-01, caught 0101, never recurred), silent divergence (F-02, detected in widening forms 5/6 trails), latent baseline inconsistency (F-03, MD-4), estate silence (F-04), commission input drift (F-05). All carry observed in-cycle mitigations (D8 §6).
- **Entry identification is the weakest layer** and is weakest precisely where detection is least equipped: commission IDs absent 6/6 (S-04), one citation-without-path passed through the cycle unchallenged (S-05), entry misidentification has no upstream defence (F-08, FR-01).
- **Detection is discretionary.** Nothing in the record forces verification to occur (FR-02); every catch depended on a reviewer choosing to run the check.
- **Growth is real and unbounded in the record:** consumed baseline grows every trail (S-08), unresolved carriage accumulates while the disposal mechanism never executes (F-10), verification sets deepen every trail (F-12).
- **Provenance mechanism has a structural defeat condition:** the untracked-draft check would be defeated by ordinary pre-review committing (S-06).
- **Time and environment:** staleness drift appeared within three days (T-01); out-of-scope environmental noise was tolerated by deliberate ignoring in 5/6 trails (T-02); state-location conventions demonstrably can change between programmes (T-03, evidenced by FM-M4's own standing override).

## 6.2 What remains unknown (inferred from structure; no instance)

- Whether verification lapses can occur and go undetected (F-06 — no observed mitigation; full residual).
- Whether between-cycle divergence occurs and goes unnoticed (F-07 — no between-cycle mechanism exists; FR-04).
- Whether authority and executor variation break or merely re-bind the composition (GG-04/05/06/07 — the population never varied roles, pace, or outcome; no lightweight path, no failed cycle, no dissent, no delegation was ever exercised).
- Whether the silent-degradation window (FR-02 + FR-03 + FR-04) opens in practice — inferred entirely from structure; no instance.
- Whether binding erosion occurs across future trails (F-09 — 5/6 trails already show pipeline-declaration erosion; no instance caused recorded failure).
- Whether the composition can govern its own reform (F-11, T-05 — no second-order verification; no observed self-application path).
- Whether cost scales tolerably (F-12 — no measurement exists to produce a signal).
- Programme transition behaviour (T-04 — termination observed; start-up not).

## 6.3 What remains weakly evidenced

- **Tier 3 primitives** (GG-09): GP-27, GP-38, GP-40, GP-42, GP-43 (2/6 each), the explicit GP-28 split (2/6), GP-41 (1/6). All first appear at/after the standalone act. Correlation with the act-form change is recorded; causation is not asserted.
- **Catalogue-thin primitives** (GG-10): GP-35 (4/6 catalogued, non-cataloguing is a catalogue gap), GP-08, GP-05 (three different forms).
- **External validity** (GG-11): EH-01…06 rest on one programme, one pair, three days.
- **Challenge value** (GG-12): EH-02 supported 6/6, but the direct catch count is small and no counterfactual observation exists.

## 6.4 Risk posture for the recommendation

The risk profile does not argue against codification — it argues for codification that is honest about its own evidence. Several of the inferred risks (F-09 binding erosion, F-06 verification lapse, F-10 carriage saturation) are precisely the risks that a governance ADR programme is the mechanism for reducing, provided the ADRs carry the open questions rather than suppressing them. Conversely, an ADR programme that codified single-pair authority as if it were a designed property would convert R5 (constitutional ambiguity) from a methodological risk into a real one.

---

# 7. Conditional ADR Scope Assessment

Assessment of the six ADR candidates specified by the commission. Verdicts: Recommend / Conditional / Defer / Reject, with rationale.

> **Scope note on labels.** The commission defines GOV-ADR-0106 as *Programme Governance and Closure*; the Tranche Charter §10 lists ADR-GOV-0106 as *Governance Templates and Standard Forms*. This document assesses the commission's scope. The Charter's template-catalogue candidate (`governance-template-catalogue.md`, an expected Charter output not yet produced in FM-M4) remains a separate, unassessed item for authority; no template catalogue exists in the record to assess it against.

## 7.1 GOV-ADR-0101 — Fugue Architecture Governance Lifecycle

**Verdict: RECOMMEND (immediate).**

- **Scope fit:** observed lifecycle behaviour, states, transitions, and controls are the population's most heavily evidenced content. The executed lifecycle is stable in shape from 0102 onward (Phase 0 + 5, acceptance gate, classed amendments, dual verification, ratification package — D3 §6); the gate/progression mechanics are 6/6 primitives (GP-11, GP-14, GP-15, GP-16).
- **Evidence:** D3 P-2, P-7 and the lifecycle variation inventory; D4 Gating cluster (6 primitives, all 5–6/6); D5 cycle positions Entry → Verification → Gate → Mutation → Verification → Gate → Determination → Effects.
- **Required content constraints (not options):** the ADR must record the final-validation binding variation (GG-22 — anticipated 5/6, executed as a distinct act only in 0101, absorbed in three further recorded forms) and the drafting-boundary gate-form variation (GG-24) as open questions. It must not present the 0102–0104 phase structure as a required sequence — D5 §8.2 records that the model does not fix a stage sequence, and the record shows binding substitution completing the same cycle.
- **Residual risk carried:** F-09 (binding erosion), FR-05 (variant plurality) — both are risks this ADR is the mechanism for addressing *if* it carries the variants honestly.

## 7.2 GOV-ADR-0102 — Governance Artefact Model

**Verdict: RECOMMEND (immediate).**

- **Scope fit:** every artefact class the commission lists was produced in the population: shared-understanding artefacts (6/6), commission/acceptance records (5/6 full form + 0101 analogue; 0106 artefact absence — GG-14), draft reviews (6/6), amendment reviews/packages (6/6), ratification packages/checklists (5/6 + 0101 variant), ratification records (6/6), authority acts (6/6 — embedded 4/6, standalone 2/6), programme records (6/6, programme-object from 0101).
- **Evidence:** D4 GP-02 (artefact-role declaration, 6/6, form-invariant), GP-03 (locator-anchored citation, 6/6), GP-10 (discipline records, 5/6); D3 P-1, P-13.
- **Required content constraints:** act form (GG-20) and the 0106 commission-record absence (GG-14) must be recorded as variation, not normalised; the identification gradient (commission stage weakest, act stage strongest — GG-13, FR-01) must be stated, since it inverts the intuitively expected pattern and is load-bearing for entry-stage risk (S-04, S-05).
- **Note:** D5 §8.3 records that the composition does not classify artefacts — this ADR is where that absent determination would first be made, which is precisely why it must be built from the recorded artefact inventory rather than from the model abstraction.

## 7.3 GOV-ADR-0103 — Review and Challenge Process

**Verdict: RECOMMEND (immediate).**

- **Scope fit:** review types, review behaviour, challenge behaviour, and verification behaviour are the population's deepest and most form-stable content. Review-as-challenge with classed findings (GP-19, 6/6), fresh estate verification (GP-17, 6/6), fidelity verification against upstream consensus (GP-18, 6/6), commissioned structure and scope bounding (GP-44, 6/6), standardised verdict scale with explicit reasoning (GP-26, 6/6), silent-divergence detection (GP-20, 5/6).
- **Evidence:** D3 P-3, P-13; D4 Verification cluster (largest, 12 primitives); D5 connectivity (the review-commissioning sub-composition is the Verification cluster's entry binding, not an independent model); D7 C3 — the most form-stable capability in the population; SO-03.
- **Required content constraints:** the challenge-value evidence limitation (GG-12) must be stated — EH-02 is supported 6/6 but on a small direct catch count with no counterfactual. Reviewer-role singularity (GG-05, S-02, S-07, FR-07) must be recorded as an observed property of the population, not a design property of the process. The three recorded amendment-review forms (GG-22) belong to this ADR's scope boundary with 0101.

## 7.4 GOV-ADR-0104 — Ratification and Authority Model

**Verdict: CONDITIONAL.** This ADR carries the strongest caveats in this recommendation, as the commission anticipated.

- **What the evidence supports:** the *mechanics* of ratification and authority exercise are strongly evidenced — preparation-without-mutation (GP-14, 6/6), status invariance until act (GP-16, 6/6), effect gating on the act (GP-15, 6/6), independent second verification sweep at the ratification gate (GP-23, 5/6), determination recording with consideration basis (GP-29, 6/6), act referencing with enactment metadata (GP-30, 6/6), preparation/enactment separation at status/effect level (GP-28, 6/6).
- **What the evidence does not support:** any authority *structure*. The population records one authority identity across all six acts with no delegation, succession, or continuity event (GG-04, S-01); no review-level dissent, quorum, or second independent reviewer (GG-05, S-02); no observed authority variation of any kind. D5 §8.1 is explicit that the model does not determine authority. Programme Record R5 (constitutional ambiguity — authority boundaries appear clearer in artefacts than in practice) is consistent with S-01's evidence-class status (D8 §8).
- **Condition:** the ADR's scope must be constrained to the observed preparation → ratification → determination → effects mechanics, with the determination basis, act forms (GG-20, GG-21), and enactment metadata codified from the record. Authority structure — who may act, how authority is delegated, continuity, dissent handling — must enter the ADR as explicitly carried open questions (EH-05-consistent handling), not as codified content. If authority cannot be drafted within that constraint, this ADR should be deferred until evidence exists (e.g. from the first governance-ADR programme itself, which will be the methodology's first act of self-application and therefore its first authority-variation-adjacent event).
- **Residual risk carried:** the full authority-dimension gap set (D6 §3.3, D8 S-01/S-02/S-07, F-06). Codifying the mechanics while carrying the structure questions is the honest posture; codifying structure from a single-pair population would be the failure mode R5 warns about.

## 7.5 GOV-ADR-0105 — Open Question Governance

**Verdict: RECOMMEND (immediate, with a scope condition).**

- **Scope fit:** deferred decisions, open questions, reservations, and governance carry-forward are all well evidenced. Managed-uncertainty registers (GP-07, 6/6); OQ preservation through ratification with register invariance under mutation and handoff to successors (GP-39, 6/6); EH-05 (open questions are governance assets) supported 6/6; the OQ/DQ populations are the record's own unresolved-carriage ledger, maintained by design across all six trails (D6 §6).
- **Evidence:** D3 P-10; D4 GP-07/39; D5 traceability position (OQ preservation is part of the cycle's cross-trail output); D7 C11 (maintenance fully skill-shaped; designation determination-adjacent), SO-06.
- **Scope condition:** the ADR's maintenance content (register formation, invariance, preservation, handoff) is fully supported. Destination designation (2/6) and programme-level routing are determination-adjacent (D7 §3) and thinner evidenced; the designated-but-unexecuted Programme Open Questions Review (GG-16) means the composition's terminal OQ operation is observed only as handoff, never as completion. The ADR should codify the maintenance mechanism and carry destination-execution as an open question — or, better, execute the designated programme review before drafting, converting GG-16 into evidence.

## 7.6 GOV-ADR-0106 — Programme Governance and Closure

**Verdict: CONDITIONAL (deferral-defensible).**

- **What the evidence supports:** programme-level governance *behaviour* is real and recurrent — EH-06 supported 6/6; the programme record pre-dates drafting (0101); successor sequencing (5/6) and per-successor handoff tables (GP-34, 5/6); programme-effect designation (GP-40, 2/6); completion determination and closure by act (GP-41, 1/6); governance-domain baseline layering (GP-43, 2/6); cross-trail pattern invocation (GP-42, 2/6).
- **What the evidence does not support:** programme-level *act* content beyond the terminal trail. Programme-object determination was exercised exactly once (closure); the standing programme-level mechanism the terminal act routes to is the same capability never observed running (GG-26 + GG-16 interaction, D6 §7.5). Programme start-up is untested (T-04). Mid-programme programme-level governance is observed only as designation.
- **Condition:** scope to the behaviours actually observed — programme records, successor relationships and handoffs, cross-ADR governance via consumed baselines and precedent, OQ routing, and terminal closure as observed at 0106 — with mid-programme programme-level acts and successor-programme start-up carried as open questions. If authority prefers not to draft against a 1/6–2/6 act-level evidence base, deferral until the governance ADR programme itself generates programme-level governance evidence is a defensible alternative, since the ADR programme will itself need programme-level governance (it will be a multi-ADR programme with successor relationships of its own).
- **Skill implications belong here by commission scope** (§9), not as codified content.

---

# 8. Recommendation Set: Immediate / Conditional / Deferred

Per the commission's expected recommendation form:

| Candidate | Readiness | Verdict basis (one line) |
|---|---|---|
| GOV-ADR-0101 Governance Lifecycle | **Immediate** | Strongest scope evidence; stable executed lifecycle from 0102; variants carried as open questions |
| GOV-ADR-0102 Governance Artefact Model | **Immediate** | All listed artefact classes produced and role-declared in the population; identification gradient recorded |
| GOV-ADR-0103 Review and Challenge Process | **Immediate** | Deepest, most form-stable capability; verification cluster densest and most universal |
| GOV-ADR-0104 Ratification and Authority Model | **Conditional** | Mechanics 6/6; authority structure absent from population (GG-04/05, S-01/02) — scope-constrain or defer |
| GOV-ADR-0105 Open Question Governance | **Immediate** (scope condition on designation) | Maintenance 6/6; destination execution unobserved (GG-16) |
| GOV-ADR-0106 Programme Governance and Closure | **Conditional** (deferral-defensible) | Behaviour 6/6, programme-level act content 1/6–2/6 (GG-26, GG-16, T-04) |

**Programme shape:** a six-ADR programme, established with the three immediate candidates sequenced first, the two conditional candidates scoped per §7.4/§7.6 (or deferred by authority), and the measurement gap (GG-08) plus the seven binding variants (GG-20…26) entered into the programme's own open-question register at establishment.

**What FM-M4 does not recommend:** no skill adoption decision (D7 SO-01…09 remain opportunities); no binding form; no authority structure; no template catalogue (not yet produced — see §7 scope note). All of these remain separate authority dispositions.

---

# 9. Governance Skill Implications

Assessment only. No design, no implementation, no adoption recommendation. Evidence: D7 exclusively.

| Skill label (Charter §10 / commission) | Implication from the evidence | D7 basis |
|---|---|---|
| `fugue-governance` (enhancements) | Four opportunity classes map here: commission/acceptance processing (SO-02), amendment application and verification (SO-04), traceability record production (SO-08), drift/irregularity recording (SO-09); plus shared-understanding facilitation adjacent (SO-01). Each is bounded, artefact-producing, verifiable, and executor-executable on the record. Constraints: commission-ID absence (GG-13) means a commission-processing skill would operate with gap-recording as its observed norm; three recorded amendment-review forms (GG-22) must be absorbed as parameters, not assumed uniform. | SO-01, SO-02, SO-04, SO-08, SO-09 |
| `fugue-review` | The strongest single skill candidate on the evidence: review execution (C3) is the most form-stable capability in the population (6/6), composed with boundary verification and precedent invocation. Constraint: the skill must absorb three observed review forms (GG-22) and the challenge-value evidence depth (GG-12) limits claims about the skill's value. | SO-03 |
| `fugue-ratification` | Ratification package preparation (C5 + C6 + C9-anchoring) is strongly evidenced (5/6 full form); preparation/enactment separation is the composition's strongest observed boundary, which is exactly what makes this skill shapeable. Constraint: act form and GP-28 form are variant-dependent (GG-20/21) — preparation is form-stable even where the act form varies; commit governance variant (GG-23) sits at this skill's effects boundary. | SO-05 |
| `fugue-open-question` | OQ portfolio maintenance (register formation, invariance, preservation, handoff) is 6/6 and skill-shaped. Boundary condition: destination designation and programme review are determination-adjacent; the skill's terminal operation is observed only as handoff, never as completion (GG-16). | SO-06 |
| `fugue-authority` (Charter §10 label; not in the commission's assessment list, recorded for completeness) | Determination-preparation support (SO-07) is skill-shaped **only as preparation support**; enactment is not skill-shaped on the record's own boundary (D7 §3.1). This is the most boundary-sensitive opportunity in the register. | SO-07 |
| Governance-support skills (general) | The record's own preparation/enactment separation defines where any skill boundary can be drawn: nine of twelve capabilities are STRONG skill-shaped precisely because determinations are authority-reserved. Two embedded capabilities (drift recording, discipline recording) may not warrant standalone skills (D7 §4.1.4). All opportunities share the single-pair limitation (GG-11): no opportunity has evidence of operation under role variation. | D7 §4.1 |

**Assessment conclusion:** the evidence supports the *existence* of skill opportunities with sharply drawn boundaries; it does not support any adoption decision, and every opportunity inherits the population's limitations. Skill decisions, if taken, should follow — not precede — the governance ADR programme, because the ADRs will define the artefact classes the skills would produce.

---

# 10. Recommendation Conditions Register

The six conditions of the RECOMMEND WITH CONDITIONS position, stated as bindings on any future programme establishment:

| # | Condition | Evidence basis |
|---|---|---|
| C-1 | **Candidate status only.** Every output of the recommended programme is a candidate governance artefact subject to its own review, ratification, and authority process. Nothing in FM-M4's record binds. | Charter §11 Authority Basis; Programme Record §13 |
| C-2 | **Authority scope constraint.** GOV-ADR-0104 codifies observed preparation/ratification/determination mechanics only; authority structure (delegation, continuity, dissent, variation) enters as open questions. | GG-04, GG-05, GG-29(1), D5 §8.1; S-01, S-02, S-07 |
| C-3 | **Variant honesty.** The seven variant-dependent bindings (GG-20…26) enter the programme's open-question register at establishment; no ADR may present one observed form as uniform practice. | GG-20…26; D6 §4; D8 F-09, FR-05 |
| C-4 | **Programme-level evidence gate.** GOV-ADR-0106's scope is limited to observed behaviours; the Programme Open Questions Review designated in the 0105/0106 record (GG-16) should be executed before or during its drafting, converting the population's own pending mechanism into evidence. | GG-16, GG-26, T-04; D6 §7.5 |
| C-5 | **Skills follow ADRs.** Any skill decision is a separate authority disposition taken after the ADR programme defines the artefact classes; SO-01…09 remain opportunities. | D7 §4, §6; commission non-goal |
| C-6 | **Measurement carried, not omitted.** The absence of governance measurement (GG-08) and the cost-scaling risk (F-12, FR-03) enter the programme as a standing open question. | GG-08; D8 F-12, FR-03, §7.3 |

---

# 11. Evidence Traceability Matrix

Per the commission's required matrix. Cells identify the supporting FM-M4 deliverable content for each recommendation area.

| Recommendation Area | D3 | D4 | D5 | D6 | D7 | D8 |
|---|---|---|---|---|---|---|
| **Governance Lifecycle** | P-2, P-7; §6 lifecycle variation inventory (stable Phase 0+5 from 0102; two structural variations) | GP-01, 11, 12, 13, 14, 15, 16 (gating spine, 5–6/6) | Cycle positions Entry→Verification→Gate→Mutation→Verification→Gate→Determination→Effects; variants I1–I4; §8.2 (no fixed stage sequence) | GG-06, GG-07 (no lightweight/failed cycle observed), GG-22, GG-24 | C2–C5 capability coverage of the cycle; SO-03/04/05 shapes | F-06, F-09; FR-02, FR-05, FR-07; S-06 |
| **Governance Artefact Model** | P-1, P-13; §6 artefact-set inventory per trail | GP-02, GP-03, GP-10 (role declaration, locator anchoring, discipline records) | Model references artefact kinds without classifying them (§8.3) — classification is this ADR's absent determination | GG-13, GG-14 (identification gradient), GG-14 (0106 commission artefact), GG-20, GG-25 | C1–C6 exit artefacts; SO-02, SO-05, SO-08 | S-04, S-05; FR-01 (entry weakest layer) |
| **Review & Challenge Process** | P-3, P-13; drift-class rows 2, 13 (review-stage detections) | GP-03, 05, 17, 18, 19, 20, 26, 44 (verification cluster core) | Verification cluster as largest consumer (D4 §5.3); review-commissioning sub-composition rejected as independent model | GG-05 (no dissent), GG-07 (verdict scale untriggered at REQUIRES REWORK), GG-12 (challenge-value depth), GG-22 | C3 (most form-stable capability), C8, C10; SO-03 | S-02, S-07; F-06; FR-02, FR-07 |
| **Ratification & Authority** | P-7, P-8; drift-class row 6 (act embedded 4/6 vs standalone 2/6) | GP-14, 15, 16, 23, 28, 29, 30 (determination cluster; 5–6/6) | Preparation/enactment binding; I2 vs I3; §8.1 (model does not determine authority) | GG-04 (continuity), GG-05, GG-20, GG-21, GG-29(1) | C5, C12; SO-05, SO-07; §3.1 (enactment not skill-shaped) | S-01, S-02, S-07 (structural singularity aggregate); R5 echo in §8 |
| **Open Question Governance** | P-10; drift-class row 7 (SU-OQ silent omission, resolved) | GP-07, GP-39 (both 6/6) | OQ preservation at the traceability position; cross-trail closure output | GG-16 (destination execution unobserved), GG-27 (carriage by design) | C11 (maintenance skill-shaped; designation determination-adjacent); SO-06 | F-10 (carriage saturation; disposal zero-observed) |
| **Programme Governance** | P-12, P-14; §6 programme-posture row (record → sequencing → handoffs → designation → closure) | GP-32, 34, 36, 40, 41, 42, 43 (programme-scale traceability and late act dispositions) | Second-model test: same composition at second object scale; no independent model | GG-01 (state isolation untestable), GG-16, GG-26 (terminal-only programme disposition) | C11 terminal half; GP-40/41 in not-skill-shaped register (§3.1) | F-10, F-12; S-08 (unbounded growth); T-04 (start-up untested) |
| **Governance Skills** | Pattern families as supporting evidence (14/14 coverage) | Primitive sources for all 12 capabilities (44/44 coverage) | Capabilities are composition operations; GP-28 separation defines the skill boundary | GG-11 (single pair), GG-13, GG-20…26 (constraints land inside every opportunity's scope) | **Primary evidence:** SO-01…09 register; 9 STRONG / 2 PARTIAL verdicts; 6 not-skill-shaped operations | S-02, S-07, F-06 (no opportunity has evidence under role variation) |

---

# 12. Boundary Compliance

- **Recommendations only.** This document recommends; it does not create governance, ratify governance, declare standards, or establish authority structures. Every ADR and skill named remains a candidate subject to its own future governance process.
- **Consistent with prior stages.** No content from D3–D8 has been re-opened, re-analysed, or altered; their hypotheses remain at population-frequency wording, none proven. Causation is nowhere asserted (GG-31 carried).
- **No ECOS contamination.** No ECOS artefact, `docs/adr/` file, or ECOS governance record was read for modification or modified. FM-M4 state is confined to `.fugue/state/fm-m4/` per the standing override (authorised for FM-M4 scope only); constitutional records remain in `.fugue/history/governance/FM-M4/`.
- **Evidence read-only.** The six per-trail evidence reviews and all cited evidence artefacts are unmodified; all citations are carried from D3–D8.
- **Charter §10 labels** are used for traceability; the commission's GOV-ADR-0106 scope supersedes the Charter label for this assessment, and the divergence is recorded in §7's scope note.
- **Scope note for authority.** The Charter expected output `governance-template-catalogue.md` has not been produced in FM-M4 and is not assessed here; this is recorded in §7 rather than silently dropped.

---

```text
FM-M4
STATE = OPEN

Stage:
D10 Governance ADR Programme Recommendation COMPLETE

Deliverable:
fm-m4-governance-adr-programme-recommendation.md (this document)

Output:
RECOMMEND WITH CONDITIONS — a full six-ADR governance ADR
programme is recommended to authority, staged: GOV-ADR-0101,
0102, 0103 immediate; 0104 and 0106 conditional (scope-
constrained or deferral-defensible); 0105 immediate with a
designation-scope condition. Six recommendation conditions
(C-1…C-6) recorded. All outputs advisory to authority.

Next:
Awaiting authority direction — programme-establishment
disposition on this recommendation, reconciliation toward
tranche closure (fugue-reconcile), or user-defined next stage.
```

---

End of Governance ADR Programme Recommendation