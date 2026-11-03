# ADR-GOV-0103 — Review and Challenge Process [Draft Candidate]

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | ADR Draft (Candidate) |
| ADR | ADR-GOV-0103 — Review and Challenge Process |
| Status | DRAFT — CANDIDATE FOR REVIEW |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |
| Authority Basis | FM-M4-D11-AUTHORITY-01 §6 (approved for drafting); ADR-GOV-T1 Tranche Opening Commission (TO-03) |
| Evidence Basis | ADR-GOV-T1 Evidence Baseline (§4, ADR-GOV-0103 mapping) |
| Governance Dependencies | ADR-GOV-0101 — Fugue Governance Lifecycle (adopted per ADR-GOV-0101-AUTHORITY-01); ADR-GOV-0102 — Governance Artefact Model (adopted per ADR-GOV-0102-AUTHORITY-01) |
| Governance Status | NOT GOVERNANCE — candidate only (BC-02) |

---

# 1. Status of This Document

This is a **draft candidate**. It has not passed draft review, amendment review, ratification review or an authority decision. It creates no binding governance (BC-01, BC-02).

Evidence-class labelling is used throughout, per AG-02 and IC-01:

```text
[OBSERVED]     directly evidenced in the FM-M4 population (cited)
[INFERRED]     analytically derived from observed behaviour (marked)
[NOT OBSERVED] never exercised in the population (carried as open question)
```

# 2. Context

## 2.1 Why this ADR exists

The FM-M4 evidence population's review and verification behaviour is its deepest and most form-stable content (D10 §7.3: "deepest, most form-stable capability"; D4's Verification cluster is the largest at 12 primitives). D5 records that the review-commissioning sub-composition is the Verification cluster's entry binding, not an independent model. D10 §7.3 identifies ADR-GOV-0103 as the codification of review types, review behaviour, challenge behaviour and verification behaviour, with ratification preparation, under three required content constraints, all honoured in this draft (see §3.3, §3.6, §3.7).

## 2.2 What the evidence shows

Review-as-challenge with classed findings is observed in 6/6 trails (D3 P-3). Verification behaviour is universal and visibly deepening trail-over-trail (D3 P-5). Amendment treatment is first-class and classed in 6/6 trails (D3 P-4), with one recorded non-application event, caught by verification, never recurred (CT-04: NO ×5).

## 2.3 What the evidence does not show

The population records no review-level dissent, quorum, or second independent reviewer (GG-05); no standing or forced verification trigger — every catch required a reviewer choosing to run the check (FR-02); no failed cycle or expedited path (GG-06, GG-07); and no counterfactual observation of governance without the composition (GG-12). These are carried, not resolved (§6).

# 3. Proposed Decision Content

## 3.1 The Recorded Review Activities [OBSERVED activities, ANALYTICAL organisation]

The following review activities are individually recorded in the population. Their grouping into the sequence below is an **analytical organisation performed by this draft** — the trails recorded the activities at their own phases; the grouping describes the same recorded activities [OBSERVED instances: D3 P-3/P-4/P-5; D4 Clusters G/V — per-activity frequencies below; organisation: this draft].

| Review activity | Recorded behaviour | Frequency |
|---|---|---|
| Commission input verification | Commissioned work begins with enumerated, tabled verification of every named input (GP-12) | 5/6 (+ 0101 analogue, Phase 1 evidence preparation) |
| Draft-provenance verification | The provenance of the draft is verified (untracked status, executor-session provenance, mtime/git state) (GP-13) | 5/6 |
| Fresh estate verification | The live estate is re-verified per review session with line-verified citations and negative evidence (GP-17) | 6/6 |
| Fidelity verification against upstream consensus | Drafts are verified against the SU/commission as primary basis, with coverage checks (GP-18) | 6/6 (form varies: tabulated, annexed) |
| Draft review (review-as-challenge) | Reviews surface omissions, ambiguities and conflicts as classed findings with severity (GP-19) | 6/6 |
| Silent-divergence / drift detection | Findings detect positions that diverged silently from recorded upstream or baseline positions (GP-20) | 5/6 |
| Amendment review | Findings are dispositioned by authority direction into lettered, classed amendment packages (ratification-material vs clarification) (D3 P-4) | 6/6 |
| Amendment application verification | Each amendment is individually evidenced as applied, at a recorded locus (GP-22) | 6/6 |
| Structural verification after mutation | Post-mutation checks: numbering, duplicates, cross-references, coherence, style fidelity (GP-21) | 6/6 (check set deepens per trail) |
| Baseline re-validation after mutation | After any mutation, the whole ratified baseline is re-checked for contradictions (GP-24) | 6/6 |
| Ratification review (independent second sweep) | A second, independent verification of the same object at the ratification gate (GP-23) | 5/6 (+ 0101 formative variant: non-application caught by the first sweep) |
| Ratification preparation | Preparation artefacts record pre-action status without mutation (GP-14); upstream-consumption mapping (GP-37, 4/6); OQ preservation (GP-39, 6/6) | 6/6 |

Two further recorded activities are weakly evidenced (2/6 each — GG-09, Tier 3) and are recorded as observed variation, not requirements: zero-drift recording as a verification result (GP-27; 0105–0106), cross-trail pattern invocation as a review method (GP-42; 0105–0106). Pre-anchored boundary consumption verification (GP-25, 4/6, depth growing 1→3→4→5 predecessors) is recorded from the third trail onward.

## 3.2 Binding to the Adopted Lifecycle [ANALYTICAL mapping; production OBSERVED]

The recorded review activities bind to the adopted lifecycle positions (`ADR-GOV-0101-draft.md` §3.1, adopted per ADR-GOV-0101-AUTHORITY-01). As with ADR-GOV-0102 §3.2 (lesson F-1 pre-applied): this mapping is an **analytical translation** performed by this draft — the trails recorded review activity at their own recorded phases, never against 0101's position set [production OBSERVED: D3 P-3/P-4/P-5; position mapping ANALYTICAL].

| 0101 lifecycle position | Review activities recorded at that phase [ANALYTICAL mapping] |
|---|---|
| Evidence Verification | commission input verification (GP-12); draft-provenance verification (GP-13); pre-anchored boundary consumption verification (GP-25) |
| Acceptance Gate | gate-adjacent verification per adopted 0101 (GP-11, 6/6); gate form variation carried as OQ-0101-05 — not re-determined here |
| Mutation | amendment review precedes mutation; minimal-diff application (GP-45) |
| Post-Mutation Verification | amendment application verification (GP-22); structural verification (GP-21); baseline re-validation (GP-24) |
| Ratification Gate | ratification review — independent second sweep (GP-23); ratification preparation (GP-14, GP-37, GP-39) |

Gate-adjacent mechanics are consumed from adopted 0101 governance (AD-02: transitions occur through recorded verification and gating). This draft records review behaviour, not gate design.

## 3.3 Review Behaviour — Challenge Before Endorsement [OBSERVED]

Reviews in the population are adversarial verification acts, not approvals (D3 P-3): they surface omissions, silent divergences and baseline conflicts as classed findings, verify the estate freshly with line-verified citations and negative evidence, and return verdicts with explicit reasoning.

Recorded properties:

- **Commissioned structure and scope bounding [OBSERVED]:** every review was commissioned with mandated structure, verdict scale, and explicit authorised/not-authorised scopes (GP-44, 6/6 — "Review evaluates. The review does not modify."). Review-without-mutation is catalogued 5/6 (D3 P-3).
- **Widening challenge targets [OBSERVED]:** the challenge *targets* widen across the series — draft fidelity (0101) → authority drift (0102–0103) → ratified-baseline latent inconsistency (0104) → estate governance-domain silence (0105–0106) [OBSERVED: D3 P-3 population statement; GP-20].
- **Challenge-value evidence limitation [OBSERVED limitation — D10 §7.3 required constraint, stated here]:** review-as-challenge is supported 6/6, but the direct event count is small — one amendment non-application catch (0101 Phase 5b) plus per-trail drift catches; no counterfactual observation of governance without the composition exists (GG-12). Challenge-value claims rest on within-cycle catches, not contrast [NOT OBSERVED: negative-comparison trail].

## 3.4 Verdict Discipline [OBSERVED]

Reviews return verdicts on a standardised scale with explicit reasoning, including conditions that would change the verdict (GP-26, 6/6). The 0104 trail adds a counterfactual trigger statement — the only recorded bound on verdict-scale judgement (GB-0104-41).

Recorded properties and limits:

- **Scale discretion [OBSERVED property]:** the scale defines REQUIRES REWORK, but its triggering is reviewer-judged (D8 FR-07). No REQUIRES REWORK verdict was returned in six trails (GG-07) — the failed-cycle branch of the scale is unexercised [NOT OBSERVED].
- **Verdict non-duplication [OBSERVED, weakly evidenced]:** downstream artefacts cite upstream verdicts rather than re-issuing them (GP-38, 2/6 — GG-09). Recorded variation, not a requirement.

## 3.5 Amendment Behaviour [OBSERVED]

Amendments are lettered, classified (ratification-material vs clarification), individually located, and verified after application (D3 P-4, 6/6). Mutation is minimal-diff — lettered insertion or localised extension, no renumbering, rewriting or silent deletion (GP-45, 4/6 catalogued explicitly; applied in two further trails via per-loci application tables).

The single amendment non-application event in the population (0101 Phase 5b) was caught by the application-verification sweep and never recurred (CT-04: NO ×5; D8 F-01, DEMONSTRATED-DETECTABLE). Consistency-of-response (the dual-verification shape from 0102 onward) is an observation; **causal attribution is not asserted** — that question is adopted 0101's OQ-0101-09 and is consumed, not resolved, here.

The three further recorded final-validation forms (combined, two-phase, authority-directed — GG-22) belong to this ADR's scope boundary with 0101 (D10 §7.3). The final-validation binding question is adopted 0101's OQ-0101-04 and is not re-determined here.

## 3.6 Dual Verification [OBSERVED; independence facts OBSERVED, characterisation INFERRED]

A second, independent verification of the same object occurs at the ratification gate in 5/6 trails, with a formative variant in 0101 (the non-application catch) (GP-23).

The independence character must be stated exactly. The observed facts are [OBSERVED: D8 S-02]: every verification in the population was executed by the same role that prepared and applied the work, and the record never claims actor-relative independence. From these facts the independence character is derived [INFERRED: D8 S-07]: the sweep is independent of the *first verification act*, not of the performer. This draft adopts no independence form. Whether actor-relative independence should become governance is carried as OQ-0103-02.

## 3.7 Reviewer-Role Singularity [OBSERVED population property, NOT a design property]

Per the D10 §7.3 required constraint: reviewer-role singularity is recorded as an observed property of the population, not a design property of the process.

- **Single executor role [OBSERVED as fact]:** every preparation, review, application and verification act was performed by one executor role; no second reviewer, quorum, or dissent path was observed (S-02; GG-05 — no dissent field in any review artefact).
- **Redundancy failure is INFERRED, not observed:** no instance of verification lapse occurred in the population; the structure permits it, and every failure-mode catch depended on the verification being exercised (D8 F-06, INFERRED; FR-02 — detection is discretionary, nothing forces verification). The composition's only recorded defence against lapse is the discipline record declaring what was done (GP-10, 5/6).
- **Provenance-mechanism defeat condition [INFERRED]:** draft-provenance verification (GP-13) keys on drafts being uncommitted; normal version-control hygiene would defeat the observed mechanism (S-06). The mechanism is real and observed; the defeat condition is structural, never exercised.

## 3.8 Object Scales [OBSERVED, recorded only — per AC-02]

Review and challenge behaviour is observed at the ADR-object scale in all six trails. Programme-object review behaviour is not separately observed in the population (programme-object act content is 1/6–2/6 — GG-26). Consistent with adopted 0101 §3.6 and OQ-0101-02, and adopted 0102 OQ-0102-06, this draft records the observation and makes no determination; ADR-GOV-0106 may own the abstraction question.

# 4. Explicit Non-Decisions

This draft does not decide — and marks as out of scope — the following, per the evidence and the tranche scope fence (R4):

| Non-decision | Reason | Destination |
|---|---|---|
| Reviewer-role multiplicity design (second reviewer, quorum, dissent field) | absent from population (GG-05, S-02, S-07); a design question with no observed precedent | carried — OQ-0103-02 |
| Mandatory/triggered verification | detection is discretionary in the record (FR-02); no forced-verification mechanism observed | carried — OQ-0103-01 |
| Final-validation binding form | adopted 0101 open question — not re-determined here | OQ-0101-04 (adopted 0101) |
| Drafting-boundary gate form | adopted 0101 open question — gate mechanics consumed, gate design not re-decided | OQ-0101-05 (adopted 0101) |
| Dual-verification causation | adopted 0101 open question — temporal sequence recorded, causation not asserted | OQ-0101-09 (adopted 0101) |
| Expedited/failed-cycle paths | unexercised (GG-06, GG-07); adopted 0101 open question | OQ-0101-08 (adopted 0101) |
| Between-cycle and post-cycle monitoring | no observed instance (GG-02, GG-03) | OQ-0101-06 (adopted 0101) |
| Governance measurement | no observed basis (GG-08; IC-E) | OQ-0101-07 (adopted 0101) |
| Authority structure, continuity, delegation | separate candidate — this draft records review behaviour, not authority | ADR-GOV-0104 (T-3) |
| Open-question destination governance | separate candidate — OQ maintenance is consumed from adopted 0102 (GP-39) | ADR-GOV-0105 (T-2) |
| Programme governance and closure | separate candidate — programme-object review unobserved (GG-26) | ADR-GOV-0106 (T-4) |
| Governance templates | templates derive from ratified governance; they do not define it (FM-M4-D11-AUTHORITY-01 §9) | post-ratification activity |

# 5. Codifiability Assessment (TO-04 / TO-05)

## 5.1 Sufficiently evidenced for codification [OBSERVED basis]

Admission criterion [ANALYTICAL, stated per AM-04]: a behaviour is admitted where it is recorded in at least four of six trails with continuous presence after first appearance (or effective full coverage when catalogue and application records are combined). Behaviours recorded 2/6 remain observed variation (§5.2).

- Review-as-challenge with classed findings (GP-19, 6/6) — reviews surface omissions, ambiguities and conflicts; they are not approvals.
- Fresh estate verification with line-verified citations and negative evidence (GP-17, 6/6).
- Fidelity verification against upstream consensus with coverage checks (GP-18, 6/6).
- Commissioned review structure and scope bounding (GP-44, 6/6) — mandated structure, verdict scale, authorised/not-authorised scopes; review evaluates and does not modify (GP-14, 6/6; review-without-mutation catalogued 5/6).
- Standardised verdict scale with explicit reasoning (GP-26, 6/6), including the recorded counterfactual trigger statement (GB-0104-41).
- Silent-divergence / drift detection (GP-20, 5/6) as recorded review behaviour.
- Commission input verification (GP-12, 5/6 + 0101 analogue) and draft-provenance verification (GP-13, 5/6) as recorded entry-adjacent verification.
- Amendment treatment: lettered, classed packages; per-amendment application verification at recorded loci (GP-22, 6/6); structural verification after mutation (GP-21, 6/6); baseline re-validation after mutation (GP-24, 6/6); minimal-diff mutation (GP-45, 4/6 explicit + 2 per-loci application).
- Independent second sweep at the ratification gate (GP-23, 5/6 + 0101 formative variant), with its independence character recorded — observed facts (same-role execution, S-02 [OBSERVED]) and inferred characterisation (act-relative, not actor-relative — S-07 [INFERRED]).
- Pre-anchored boundary consumption verification (GP-25, 4/6 — recorded 0103–0106, absent from the 0101–0102 formative trails) as recorded behaviour.

## 5.2 NOT sufficiently evidenced — carried as open questions, not codified

- **Reviewer-role multiplicity (GG-05, S-02, S-07)** — no dissent field, quorum, or second reviewer was ever observed; whether any should become governance is a design question with no observed precedent. Carried as OQ-0103-02.
- **Mandatory or triggered verification (FR-02, F-06)** — nothing in the record forces verification to occur; every catch was discretionary. Carried as OQ-0103-01.
- **Tier-3 review behaviours as requirements (GG-09)** — zero-drift recording (GP-27), verdict non-duplication (GP-38) and cross-trail pattern invocation (GP-42) are recorded 2/6 each; carried as observed variation. Carried as OQ-0103-03 (zero-drift recording), OQ-0103-07 (verdict non-duplication) and OQ-0103-08 (cross-trail pattern invocation), split per AM-02.
- **Verdict-scale discretion bounds (FR-07, GG-07)** — the REQUIRES REWORK branch is unexercised; the counterfactual trigger statement is the only recorded bound. Carried as OQ-0103-04.
- **Challenge-value generalisation (GG-12)** — no counterfactual or negative-comparison observation exists. Carried as OQ-0103-05.
- **Provenance-mechanism durability (S-06)** — the untracked-draft mechanism would be defeated by normal version-control hygiene; never exercised. Carried as OQ-0103-06.
- Final-validation binding, gate form, dual-verification causation, expedited/failed paths, between-cycle monitoring, measurement — all carried by adopted 0101's register (OQ-0101-04, -05, -08, -09, -06, -07) and not re-opened here.
- Authority structure, OQ destination governance, programme governance, templates, skills — fenced per §4 and FM-M4-D11-AUTHORITY-01 §8–9.

# 6. Open Question Register

| ID | Question | Basis | Handling |
|---|---|---|---|
| OQ-0103-01 | Should verification be mandatory or triggered by mechanism, rather than discretionary reviewer choice? | FR-02; F-06 | Carried; nothing in the record forces verification; no observed trigger mechanism |
| OQ-0103-02 | Should review-level role multiplicity (a second independent reviewer, quorum, or dissent recording) become governance? | GG-05; S-02; S-07 | Carried; absence in a single-role population; no observed precedent for any form |
| OQ-0103-03 | Should zero-drift recording as a verification result (GP-27) become required governance? | GG-09; D4 Tier 3 | Carried; 2/6 (0105–0106); first appears at the standalone act; narrowed to a single behaviour per AM-02 (ADR-GOV-0103-draft-review.md F-2) |
| OQ-0103-04 | Should verdict-scale discretion be bounded beyond the recorded counterfactual trigger statement, and is the unexercised REQUIRES REWORK branch governable? | FR-07; GG-07; GB-0104-41 | Carried; no REQUIRES REWORK verdict returned in six trails |
| OQ-0103-05 | Can challenge-value be validated beyond within-cycle catches (counterfactual or negative-comparison observation)? | GG-12; D10 §7.3 | Carried; no negative-comparison trail exists in the population |
| OQ-0103-06 | Should draft-provenance verification be redesigned to survive normal version-control hygiene (committed drafts)? | S-06; GP-13 | Carried; defeat condition structural and inferred, never exercised |
| OQ-0103-07 | Should verdict non-duplication (GP-38) — downstream artefacts citing upstream verdicts rather than re-issuing them — become required governance? | GG-09; D4 Tier 3 | Carried; 2/6 (0105–0106); first appears at the standalone act; split per AM-02 |
| OQ-0103-08 | Should cross-trail pattern invocation as a review method (GP-42) become required governance? | GG-09; D4 Tier 3 | Carried; 2/6 (0105–0106); first appears at the standalone act; split per AM-02 |

Carried by reference — adopted-governance open questions consumed, not re-opened: OQ-0101-02 (object scales), OQ-0101-04 (final-validation binding), OQ-0101-05 (drafting-boundary gate form), OQ-0101-06 (between-cycle/post-cycle governance), OQ-0101-07 (measurement), OQ-0101-08 (expedited/failed paths), OQ-0101-09 (dual-verification causation); adopted 0102 OQ-0102-05 (evidence-honesty form) and OQ-0102-06 (object scales).

# 7. Residual Risks Carried

| Risk | Statement | Basis |
|---|---|---|
| S-02 / S-07 | Single executor role; verification independence is act-relative, not actor-relative — the same judgement that could err performs the check | D8 §2; §7.1 |
| F-06 | Verification lapse — every catch depended on verification being exercised; no observed mitigation; the only recorded defence is the discipline record (GP-10) | D8 §3; §6 |
| FR-02 | Detection is discretionary, not standing — nothing forces verification to occur | D8 §5 |
| FR-07 | Verdict-scale discretion — REQUIRES REWORK triggering is reviewer-judged; worst case: a defective draft passing as PASS | D8 §5; GB-0104-41 |
| S-06 | Provenance-mechanism defeat condition — normal version-control hygiene would defeat GP-13 | D8 §2 |
| GG-12 | Challenge-value depth — small direct catch count, no counterfactual | D6 §2.2 |
| External validity | One programme, one authority–executor pair, three recorded working days (2026-10-26 → 2026-10-28); review-behaviour durability untested | GG-11; D3 §8 |
| Structural singularity | S-01 + S-02 + S-07 jointly: every critical function has exactly one performer | D8 §7.1 |

# 8. Evidence Traceability

| Content | Evidence locator |
|---|---|
| Review-as-challenge, estate verification, drift detection, verdict scale, second sweep, review-without-mutation | D3 P-3 (L83–96); D4 GP-17 (L67), GP-18 (L68), GP-19 (L69), GP-20 (L70), GP-23 (L74), GP-26 (L77) |
| Amendment behaviour, dual verification, non-application event | D3 P-4 (L98–109); D4 GP-22 (L73), GP-45 (L71); D8 F-01 (L56); CT-04 |
| Structural verification, baseline re-validation | D3 P-5 (L111–120); D4 GP-21 (L72), GP-24 (L75) |
| Entry-adjacent verification (commission inputs, provenance, boundaries) | D4 GP-12 (L57), GP-13 (L58), GP-25 (L76); D8 S-06 (L46) |
| Commissioned structure and scope bounding | D4 GP-44 (L50); GB-0101-12/14; GB-0102-12; GB-0103-15; GB-0106-24 |
| Reviewer-role singularity and verification independence | D6 GG-05; D8 S-02 (L42), S-07 (L47), FR-07 (L94), F-06 (L61), FR-02 (L88) |
| Gaps and weakly-evidenced behaviours | D6 GG-05, GG-06, GG-07, GG-09, GG-12; D4 GP-27 (L78), GP-38 (L104), GP-42 (L101) |
| Lifecycle and artefact dependencies | adopted `ADR-GOV-0101-draft.md` §3.1 (per ADR-GOV-0101-AUTHORITY-01); adopted `ADR-GOV-0102-draft.md` §3.1 (per ADR-GOV-0102-AUTHORITY-01) |
| Sufficiency boundaries and required constraints | D10 §7.3 (L216–222); D6 §5 (L119); D9 §6 IC-01…IC-06 |

# 9. Boundary Compliance

| Boundary | Status |
|---|---|
| No authority-structure content (0104 territory) | COMPLIANT — review behaviour recorded; authority fenced (§4) |
| No OQ destination governance (0105 territory) | COMPLIANT — OQ maintenance consumed from adopted 0102 (GP-39) |
| No programme governance/closure content (0106 territory) | COMPLIANT — programme-object review recorded as unobserved per AC-02 (§3.8) |
| No gate design (adopted 0101 territory) | COMPLIANT — gate mechanics consumed; GG-22/GG-24 carried via OQ-0101-04/-05 |
| No templates, no skills | COMPLIANT — FM-M4-D11-AUTHORITY-01 §8–9 |
| 0101 and 0102 consumed as adopted governance, not re-determined | COMPLIANT — §3.2, §3.5, §3.8; carried-by-reference list (§6) |
| Review mechanisms evidence-traceable (R6) | COMPLIANT — every mechanism cites trail-representative GB-IDs via D3/D4 locators (§8) |
| Analytical organisations labelled (0101/0102 lesson) | COMPLIANT — §3.1 and §3.2 explicitly labelled ANALYTICAL organisation/mapping |
| Register mapping integrity (0102 DR-01 lesson) | COMPLIANT — every §3/§5 open-question reference verified against the §6 register; one question per concern |
| Weakly-evidenced concerns visible (IC-A…IC-E) | COMPLIANT — IC-A/IC-B §3.7 (single authority–executor pair); IC-C §3.2 (gate form); IC-D §4 (between-cycle); IC-E §4 (measurement) |
| FM-M4 records immutable | COMPLIANT — cited by path + locator only |
| ECOS untouched | COMPLIANT |

---

# ADR-GOV-T1 State

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T1

Stage:
T1-D6 — ADR-GOV-0103 Draft

Status:
DRAFT CANDIDATE PRODUCED
(unreviewed)

Governance Dependencies:
ADR-GOV-0101 (adopted)
ADR-GOV-0102 (adopted)

Next Stage:
ADR-GOV-0103 Draft Review
```

---

End of ADR-GOV-0103 Draft Candidate