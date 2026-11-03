# ADR-GOV-0103 — Draft Review [Review Artefact]

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | Draft Review (Challenge) |
| ADR | ADR-GOV-0103 — Review and Challenge Process |
| Subject Artefact | `ADR-GOV-0103-draft.md` (DRAFT — CANDIDATE FOR REVIEW) |
| Status | COMPLETE — PASS WITH AMENDMENTS |
| Record Class | Programme Record |
| Classification | Constitutional |
| Review Discipline | Challenge before ratification (GP-19; D3 P-3) |
| Authority Basis | ADR-GOV Charter; ADR-GOV-T1 Tranche Opening Commission; user commission (challenge priorities 1–5) |
| Inputs | ADR-GOV-T1 Evidence Baseline; adopted `ADR-GOV-0101-draft.md` and `ADR-GOV-0102-draft.md`; FM-M4 historical evidence population (D3, D4, D5, D6, D8, D10) |
| Review Mutation | NONE — the review evaluates; the draft is unmodified |

---

# 1. Review Summary

This review performed fresh verification of `ADR-GOV-0103-draft.md` against the filed evidence sources (GP-17 discipline): every D4 frequency citation, every D6 gap citation, every D8 risk locator, the D5 sub-composition claim, the D3 pattern claims, the adopted 0101/0102 open-question registers, the evidence baseline IC-A…IC-E requirements, and the AG-02 pre-drafting agreement were re-checked at source. The draft's evidence base is exceptionally clean — more than twenty verified citations, with the two claims that extend beyond raw catalogue counts (GP-45 per-loci coverage; GP-25 depth growth) matching D4 verbatim.

Two MAJOR findings were raised. F-1 is an evidence-class labelling defect in §3.6: the act-relative independence characterisation (D8 S-07) is tagged `[OBSERVED]` where D8 itself classifies it INFERRED — the recurring failure shape of 0101 F-1 and 0102 F-1, in this review's second-highest challenge priority. F-2 is a register-integrity finding: OQ-0103-03 bundles three independently-dispositionable Tier-3 behaviours under one question, in tension with the draft's own §9 "one question per concern" claim. Two MINOR findings (a §8 locator off-by-one; an unstated §5.1 sufficiency threshold) and four OBSERVATIONS complete the register.

The recurring analytical-organisation failure shape did **not** recur: §3.1 and §3.2 are correctly labelled, and no other section was found to present analytical organisation as observation.

Verdict: **PASS WITH AMENDMENTS**.

---

# 2. Strengths Identified

| # | Strength | Verification basis |
|---|---|---|
| S-1 | §3.1 and §3.2 explicitly label their grouping and lifecycle binding as ANALYTICAL organisation/mapping, with observed production separately cited — the 0101/0102 F-1 lesson pre-applied | §3.1 [OBSERVED activities, ANALYTICAL organisation]; §3.2 [ANALYTICAL mapping; production OBSERVED] |
| S-2 | All checked D4 frequency citations match the primitive register verbatim: GP-12 (5/6 + 0101 analogue), GP-13 (5/6), GP-17/18/19/21/22/24/26/44 (6/6), GP-20/23 (5/6), GP-25 (4/6, 0103–0106), GP-37 (4/6), GP-38/42 (2/6), GP-39 (6/6), GP-45 (4/6 + 0104/0106 per-loci) | `fm-m4-governance-primitives-analysis.md` L50–104, verified line-by-line |
| S-3 | The two extended population claims match D4 exactly: GP-45 "applied in 0104/0106 via per-loci application tables" (L71) and GP-25 "depth grows 1→3→4→5 predecessors" (L76) | D4 L71, L76 |
| S-4 | D6 gap usages are exact: GG-22's three further final-validation forms ("combined, two-phase, authority-directed"), GG-26's 1/6–2/6 programme-object determination, GG-05 (no dissent field), GG-09 (Tier-3 set), GG-12 (small direct catch count, no counterfactual), GG-06/GG-07, GG-11 (three-day span) | `fm-m4-governance-gap-analysis.md` §2.1/§2.2/§2.4, verified |
| S-5 | D8 risk content is faithfully carried with correct statuses: S-02 OBSERVED-as-fact, S-06 INFERRED, F-06 INFERRED, FR-02, FR-07 (GB-0104-41 as only recorded bound), structural singularity (S-01+S-02+S-07, D8 §7.1) | `fm-m4-governance-risk-analysis.md` L39–93, L122 |
| S-6 | §3.7 correctly marks the two inferred exposures (F-06 redundancy failure; S-06 provenance defeat condition) as INFERRED, distinct from the observed single-role facts — the reviewer-singularity constraint (D10 §7.3) honoured as a population property, not a design property | §3.7 vs D8 S-02/F-06/S-06 |
| S-7 | The carried-by-reference list (OQ-0101-02/-04/-05/-06/-07/-08/-09; OQ-0102-05/-06) resolves fully against the adopted 0101 §6 (L185–195) and adopted 0102 §6 registers, with every topic correctly named | Adopted registers read at source |
| S-8 | The D5 sub-composition claim (§2.1) is verbatim-supported: the review-commissioning sub-composition was rejected as an independent model — "it is the Verification cluster's entry binding" | `fm-m4-governance-model-analysis.md` L136–137 |
| S-9 | All three D10 §7.3 required content constraints are honoured: GG-12 challenge-value limitation stated (§3.3); reviewer-role singularity as observed population property (§3.7); the three GG-22 amendment-review forms assigned to the 0103/0101 scope boundary (§3.5) | D10 §7.3 (L216–222) |
| S-10 | §4 non-decisions table is complete and correctly destinationed; the scope fence (R4) is honoured; adopted 0101/0102 are consumed, never re-determined | §4, §9 |

---

# 3. Findings

## F-1 — MAJOR — §3.6: [OBSERVED] tag on an INFERRED characterisation (Challenge Priority 2 — Verification Independence)

§3.6 states:

> The recorded independence character must be stated exactly **[OBSERVED: D8 S-07]**: the sweep is independent of the *first verification act*, not of the performer…

D8 classifies S-07 as **INFERRED**: "INFERRED (independence is act-relative, not actor-relative — the record never claims otherwise)" (`fm-m4-governance-risk-analysis.md` L47). The act-relative characterisation is analytically derived from two observed facts (same-role execution, S-02; the record's silence on actor-relative independence); it is not directly evidenced. Under the draft's own §1 legend ([OBSERVED] = "directly evidenced in the FM-M4 population") and under AG-02 ("Observed, inferred and unobserved behaviour remain explicitly distinguished in every ADR" — ADR-GOV programme shared understanding §8), the tag is incorrect.

The same unlabelled characterisation recurs in §5.1 ("independence character recorded exactly (act-relative, not actor-relative — S-07)") inside a list headed "[OBSERVED basis]". §7's risk-table framing is acceptable (risk statements need not carry evidence-class tags), but the §3.6 and §5.1 occurrences require correction.

This is the third instance of the tranche's recurring failure shape (0101 F-1, 0102 F-1, now 0103 F-1) — analytical or inferred content presented under an observed label — and it falls in the commission's second-highest challenge priority. It does not indicate evidence drift: the underlying facts are correctly observed and cited. It is a labelling defect, but one that the tranche's own review history treats as amendment-worthy.

**Classification: MAJOR** — significant amendment required (re-label; see AM-01).

## F-2 — MAJOR — OQ-0103-03 bundles three independently-dispositionable behaviours (Challenge Priority 5 — Open Question Integrity)

OQ-0103-03 asks whether "Tier-3 review behaviours (zero-drift recording GP-27, verdict non-duplication GP-38, cross-trail pattern invocation GP-42)" should become required governance. These are three functionally distinct controls:

- GP-27 — a verification-*result* recording behaviour (absence of drift recorded as a result);
- GP-38 — a verdict-*consumption* behaviour (downstream artefacts cite upstream verdicts);
- GP-42 — a review-*method* behaviour (cross-trail precedent invocation as review basis).

An authority disposition on OQ-0103-03 as filed would adopt or reject all three as a block. The three share an evidential basis (GG-09; 2/6 each; all first appear at/after the standalone act), which makes a single question defensible as a *policy* question about the tier — but the 0102 precedent (F-3, resolved by splitting) split on distinct bases, and the draft's §9 claims "one question per concern". Three dispositionable controls under one question does not satisfy that claim.

**Classification: MAJOR** — significant amendment required (split the register entry; see AM-02).

## F-3 — MINOR — §8 locator off-by-one for D8 S-06 and S-07 (Challenge Priority 4 — Register Integrity)

§8 cites "D8 S-06 (L47)" and "S-07 (L48)". Against the filed source, S-06 is at **L46** and S-07 at **L47** (L48 is S-08). Every other §8 locator verified correct (D3 P-3/P-4/P-5; D4 GP lines; D8 S-02 L42, F-01 L56, F-06 L61, FR-02 L88, FR-07 L94; D10 §7.3 L216–222). This is a DR-01-class cross-reference defect — small, but the tranche has already learned that such defects survive drafting. Caught here at review.

**Classification: MINOR** — local correction (see AM-03).

## F-4 — MINOR — §5.1 admits a pure 4/6 behaviour without a stated sufficiency criterion (Challenge Priority 1 — Analytical vs Observed)

§5.1 ("Sufficiently evidenced for codification") includes GP-25 at 4/6 — a behaviour absent from the 0101 and 0102 trails entirely and recorded only from the third trail onward. The 0102 precedent placed no 4/6 item in its §5.1: its GG-10 catalogue-thin items (GP-35, GP-08, GP-05, all 4/6) were carried as variation or form-selection questions instead. GP-45's admission is defensible (4/6 catalogued plus 0104/0106 per-loci application = effective 6/6 coverage, disclosed in §3.5 and matching D4 L71); GP-25's admission rests on an implicit threshold the draft never states.

The evidence basis is disclosed in-line ("GP-25, 4/6"), and the growth trajectory is recorded in §3.1, so this is not over-claiming — but the §5.1/§5.2 boundary is the ADR's central codifiability instrument, and its criterion should be explicit rather than inferable.

**Classification: MINOR** — clarification amendment (see AM-04).

## F-5 — OBSERVATION — OQ-0103-02 and OQ-0103-04 bundling is defensible

OQ-0103-02 bundles three role-multiplicity forms (second reviewer, quorum, dissent recording) and OQ-0103-04 bundles two verdict-discretion facets (bounding beyond the counterfactual statement; governability of the unexercised REQUIRES REWORK branch). Unlike F-2, each bundles facets of a single underlying concern (role multiplicity; verdict-scale discretion) with a single shared basis (GG-05/S-02/S-07; FR-07/GG-07). This matches the 0102 split precedent's distinguishing criterion (split when bases are distinct). No amendment required.

## F-6 — OBSERVATION — Reviewer-singularity treatment is well-disciplined (Challenge Priority 3)

§3.7 separates observed facts (single executor role; no dissent field — S-02/GG-05) from inferred exposures (F-06; S-06) with correct tags, and frames the whole as an observed population property per the D10 §7.3 required constraint. No silent conversion of the population property into process design was found.

## F-7 — OBSERVATION — §3.1 composite row frequency is defensible

The "Ratification preparation … 6/6" row is a composite (GP-14 6/6; GP-37 4/6; GP-39 6/6) whose weaker member is disclosed in-row. The 6/6 label is justified by the 6/6 members. No amendment required.

## F-8 — OBSERVATION — Register mapping integrity otherwise clean (Challenge Priority 4)

Every §3, §4 and §5 open-question reference resolves to the §6 register or the carried-by-reference list; every GG citation matches its D6 meaning (including GG-22 = final-validation binding — the exact defect class of 0102 DR-01, here correct). The 0102 DR-01 failure shape did not recur. Register topics are genuinely open; no hidden conclusion was found in any register entry.

---

# 4. Evidence Challenges

Challenges pursued and their outcomes:

| Challenge | Outcome |
|---|---|
| Are the GP-45 and GP-25 population claims supported beyond the catalogue counts? | SUPPORTED — both match D4 L71/L76 verbatim, including the per-loci coverage and the 1→3→4→5 depth growth |
| Is the widening-challenge-targets claim (§3.3) supported? | SUPPORTED — matches D3 P-3 (L83–96) population statement |
| Is the CT-04 non-application claim supported? | SUPPORTED — D8 F-01 (L56): DEMONSTRATED-DETECTABLE, CT-04: NO ×5; causal attribution correctly *not* asserted (§3.5 consumes OQ-0101-09) |
| Is the D5 sub-composition claim supported? | SUPPORTED — D5 L136–137 verbatim |
| Is the GB-0104-41 "only recorded bound" claim supported? | SUPPORTED — D8 FR-07 (L94) |
| Is the external-validity statement supported? | SUPPORTED — GG-11; one programme, one authority–executor pair, 2026-10-26 → 2026-10-28 |
| Are §3.1's two 2/6 behaviours handled as variation, not requirements? | YES — §3.1 records them explicitly as "observed variation, not requirements" |
| Does any section exceed its evidence classification? | ONE instance — F-1 (§3.6, propagating to §5.1). All other sections verified |

---

# 5. Open Question Assessment

| ID | Genuinely open? | Single concern? | Notes |
|---|---|---|---|
| OQ-0103-01 | Yes | Yes | FR-02/F-06 basis verified; no hidden trigger-mechanism conclusion |
| OQ-0103-02 | Yes | Yes (F-5) | Facets of one concern, shared basis |
| OQ-0103-03 | Yes | **No — F-2** | Three dispositionable controls; requires split |
| OQ-0103-04 | Yes | Yes (F-5) | Facets of one concern, shared basis |
| OQ-0103-05 | Yes | Yes | GG-12 basis verified; no counterfactual claim smuggled in |
| OQ-0103-06 | Yes | Yes | S-06 INFERRED status correctly carried |

Carried-by-reference integrity: all nine adopted OQ references resolve to the adopted 0101/0102 registers with correctly named topics (Strength S-7). No adopted open question is re-opened or re-determined anywhere in the draft.

---

# 6. Boundary Assessment

| Boundary | Assessment |
|---|---|
| No authority-structure content (0104 territory) | COMPLIANT — §3.6/§3.7 record verification behaviour and population facts; no authority structure, continuity, delegation or authority governance is defined |
| No OQ-destination governance (0105 territory) | COMPLIANT — OQ maintenance consumed from adopted 0102 (GP-39); §4 destinations correct |
| No programme governance/closure content (0106 territory) | COMPLIANT — §3.8 records programme-object review as unobserved per AC-02; no abstraction determination made |
| No gate design (adopted 0101 territory) | COMPLIANT — gate mechanics consumed; GG-22/GG-24 routed to OQ-0101-04/-05 |
| No templates, no skills | COMPLIANT — FM-M4-D11-AUTHORITY-01 §8–9 |
| 0101/0102 consumed as adopted governance | COMPLIANT — §3.2, §3.5, §3.8; adopted OQs consumed by reference only |
| AC-02 (object scales) | COMPLIANT — §3.8 records only; consistent with OQ-0101-02/OQ-0102-06 |
| AC-01 (variants) | Not implicated — no variant interpretation asserted |
| AG-02 / IC-01 (observed/inferred distinction) | **PARTIALLY COMPLIANT — F-1**; all other sections verified compliant |
| IC-A…IC-E visibility | COMPLIANT — §9 mapping verified against §3.7, §3.2, §4, §7 and the baseline §5 definitions |
| FM-M4 records immutable; ECOS untouched | COMPLIANT — cited by path + locator only |

---

# 7. Amendment Recommendations

| ID | Finding | Recommendation |
|---|---|---|
| AM-01 | F-1 | In §3.6, re-tag the independence characterisation: the observed facts (same-role execution — S-02; the record never claims actor-relative independence) remain [OBSERVED]; the act-relative characterisation is re-tagged [INFERRED: D8 S-07]. Apply the same distinction to the §5.1 bullet. No content change — labelling only |
| AM-02 | F-2 | Split OQ-0103-03 into per-behaviour questions (zero-drift recording GP-27; verdict non-duplication GP-38; cross-trail pattern invocation GP-42), appending new register rows rather than renumbering existing entries (minimal-diff discipline, GP-45). Update §5.2's Tier-3 bullet to reference the split entries |
| AM-03 | F-3 | Correct §8 locators: D8 S-06 L47 → L46; S-07 L48 → L47 |
| AM-04 | F-4 | State the §5.1 sufficiency criterion explicitly (e.g. behaviours evidenced at ≥4/6 with continuous presence after first appearance, or effective 6/6 coverage), or qualify the GP-25 entry with its trail-coverage limits (absent 0101–0102; recorded 0103–0106) so the codifiability boundary is not inferable only by comparison with 0102 |

Amendment disposition, execution and verification remain with the amendment stage per the established governance process. The draft is not modified by this review.

---

# 8. Draft Readiness Assessment

Assessment against the review's purpose — whether the draft accurately represents the evidence population and does not exceed the evidence available to ADR-GOV-T1:

```text
Evidence accuracy:
    VERIFIED — all checked citations match filed sources
    (Strengths S-2…S-8; Evidence Challenges table)

Observed/inferred discipline:
    ONE DEFECT — F-1 (§3.6/§5.1 labelling)

Register integrity:
    ONE DEFECT — F-2 (OQ-0103-03 bundling);
    otherwise clean (F-8)

Codifiability boundary:
    SOUND — one clarification required (F-4)

Boundary compliance:
    COMPLIANT — all fences honoured
```

```text
READINESS VERDICT:

ADR-GOV-0103 Draft Review
    PASS WITH AMENDMENTS

Justification:
    The draft's evidence base is verified clean at source,
    the analytical-organisation lesson is pre-applied,
    all three D10 §7.3 constraints are honoured, and all
    boundaries hold. The two MAJOR findings are contained
    (one labelling correction; one register split) and do
    not indicate evidence drift or over-codification.
    The draft is ready for amendment review upon
    disposition of AM-01…AM-04.
```

Per GP-16 (status invariance): `ADR-GOV-0103-draft.md` remains **DRAFT — CANDIDATE FOR REVIEW** until an authority determination changes its status. This review creates no governance (BC-02).

---

# ADR-GOV-T1 State

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T1

Stage:
T1-D7 — ADR-GOV-0103 Draft Review

Status:
COMPLETE — PASS WITH AMENDMENTS

Findings:
F-1 MAJOR (§3.6 evidence-class label)
F-2 MAJOR (OQ-0103-03 bundling)
F-3 MINOR (§8 locator off-by-one)
F-4 MINOR (§5.1 sufficiency criterion)
F-5…F-8 OBSERVATION

Amendments Recommended:
AM-01…AM-04 (undispositioned)

Governance Dependencies:
ADR-GOV-0101 (adopted)
ADR-GOV-0102 (adopted)

Next Stage:
ADR-GOV-0103 Amendment Review
(authority disposition of AM-01…AM-04)
```

---

End of ADR-GOV-0103 Draft Review