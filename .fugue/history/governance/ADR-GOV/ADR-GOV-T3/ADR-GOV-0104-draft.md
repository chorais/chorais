# ADR-GOV-0104 Draft
## Ratification and Authority Governance — Draft Candidate

---

# 1. Status Of This Document

| Field | Value |
|---------|---------|
| ADR | ADR-GOV-0104 |
| Subject | Ratification and Authority Governance |
| Status | DRAFT CANDIDATE (T3-D5) |
| Tranche | ADR-GOV-T3 |
| Commission | ADR-GOV-0104 Drafting Commission (Status: Authorised) |
| Evidence basis | DG-02 — T3-D4 decision gate (`ADR-GOV-T3-Authority-and-Programme-Evidence-Assessment.md`) |
| Dependencies | ADR-GOV-0101, ADR-GOV-0102, ADR-GOV-0103, ADR-GOV-0105 — accepted governance, consumed as dependencies, never re-adjudicated (C-04) |

This document is a draft candidate. Nothing herein is governance until it passes draft review, amendment review, ratification review and authority determination under ADR-GOV-0101. All behavioural statements carry explicit evidence-class labels — [OBSERVED], [INFERRED], [ANALYTICAL], [NOT OBSERVED] — and the label discipline is itself part of this draft's content (TL-01; AG-3-01).

---

# 2. Context

## 2.1 Why this ADR exists

FM-M4-D11-AUTHORITY-01 §6 conditionally approved ADR-GOV-0104 with conditions requiring explicit treatment of the single-authority population, authority continuity gaps and authority variation gaps (conditional approval L237–238; conditions L242–254). Both T1 and T2 closure assessments found the evidence insufficient and recorded REQUIRE ADDITIONAL EVIDENCE. T3 was chartered to gather that evidence; T3-D4 (Authority and Programme Evidence Assessment) rendered DG-02: the authority-governance population is now sufficient to evaluate this ADR.

## 2.2 The central distinction

The organising distinction of this draft is inherited from the 0102 review and authority precedent (0102-AUTHORITY-01 AF-04: "Authority-Artefact Mechanics Are Evidenced; Authority Structure Is Not"):

```text
AUTHORITY MECHANICS     the recorded forms authority behaviour takes —
                        determination acts, findings, adoption scopes,
                        non-adoptions, dispositions, ratification gates,
                        commissions, authority-basis chaining
                        [OBSERVED — densely, coherently recurring]

AUTHORITY STRUCTURE     what authority IS and how it persists, varies,
                        succeeds or is limited — identity, continuity
                        mechanisms, variation, succession, delegation
                        [NOT OBSERVED as mechanisms — behaviour only]
```

C-01 and C-03 bind this draft: the existence of authority acts does not itself evidence authority governance, and observed mechanics do not automatically become adopted governance. Each behaviour is assessed on its own evidentiary basis.

## 2.3 The evaluated population

Per T3-D4 §2, the primary population comprises [OBSERVED]:

- Seven authority-class acts: FM-M4-D11-AUTHORITY-01; ADR-GOV-0101/0102/0103-AUTHORITY-01; ADR-GOV-0105-AUTHORITY-01; ADR-GOV-T1-CLOSURE-01; ADR-GOV-T2-CLOSURE-01
- Thirty-plus named authority commissions across T1, T2 and T3 (opening, drafting, draft review, amendment disposition, amendment pack, ratification review, reconciliation, closure assessment, closure act, stage)
- The condition lifecycle datum: D11 §6 condition creation → 0105-AUTHORITY-01 AF-07 discharge (single discharge instance [OBSERVED])

The full inventory, with per-behaviour instance counts and locators, is T3-D4 §2 (AB-1…AB-8, §2.3, §2.4). This draft consumes that inventory as its evidence basis and does not re-inventory.

## 2.4 D11 conditional-approval obligations (SC-02)

The four outstanding D11 §6 conditions are addressed explicitly in §3.10 and §4, and their evidentiary status is determined there:

| D11 §6 condition | Evidentiary status determined by this draft |
|---|---|
| Single-Authority Population | Observed population characteristic; explicitly NOT adopted as a requirement (§4 NA-07) |
| Authority Continuity | Observed behaviour; inferred property; no observed mechanism — non-adoptable (§3.10, §4 NA-02) |
| Authority Variation | Not observed; repetition distinguished from variation (§3.10, §4 NA-03) |
| Mechanics vs Governance | Applied as the draft's organising distinction (§3.0); determines every AD/NA disposition |

No condition is treated as disappeared. Each is determined, labelled and preserved.

---

# 3. Proposed Decision Content

All content in this section is PROPOSED. Nothing is adopted until authority determination.

## 3.0 Governing rule: mechanics before structure

[ANALYTICAL] The draft proposes that authority governance be codified only where behaviour is observed as a recurring, coherent, mechanically checkable form — and that authority structure be explicitly recorded as observed-absent where it is absent. This rule applies the 0102 AF-04 precedent and the T3-D4 mechanics/governance discipline (AG-3-03). It is analytical method proposed as a governance rule; its adoption is itself a determination for review.

## 3.1 Determination-act form

[OBSERVED — 7 of 7 authority-class acts] Every authority act in the population exhibits a stable recorded form: act metadata; authority basis; purpose; findings (AF-xx); determination; adoption scope (AD-xx); explicit non-adoptions (NA-xx); open-question disposition; residual-risk disposition; effects.

[ANALYTICAL] The generalisation of this form into a required structure for future acts is analytical organisation of observed instances, presented as proposed governance. It is not claimed as an observed rule — no act has ever been rejected or corrected for form deviation, so no enforcement behaviour is observed.

## 3.2 Findings-based determination

[OBSERVED — 4 of 4 ADR determination acts; closure acts use CF-xx findings analogously] Authority determinations are preceded by recorded, individually labelled findings grounded in the evidence population (AB-1). No determination in the population lacks a findings section.

## 3.3 Adoption scope and explicit non-adoption

[OBSERVED — 4 of 4] Adopted governance content is itemised under explicit adoption identifiers (AD-xx) with boundaries. Unadopted content is itemised under explicit non-adoption identifiers (NA-xx); each act records that no adoption occurs by omission (AB-3; 46 NA entries total).

[OBSERVED — §2.4 restraint behaviour] Authority has repeatedly declined to adopt unsupported content: destination governance reviewed and left unobserved (0105 AF-05); successor recommendations recorded without scope creation (both closure acts).

## 3.4 Disposition behaviours in authority acts

[OBSERVED — 4 of 4] Authority determination acts record open-question dispositions (entries ACTIVE, unresolved — 34 questions preserved across the corpus) and residual-risk dispositions (concerns recorded active; acceptance does not remove them) (AB-4, AB-5).

[DEPENDENCY] This behaviour consumes ADR-GOV-0105 (open-question record governance: registration, preservation, traceability, ownership stability) and does not re-determine it. The authority-act disposition is a consumption site of adopted 0105 governance, not a new mechanism.

## 3.5 Governance-effect declaration

[OBSERVED — 4 of 4, plus both closure acts] Authority acts declare their governance effects in recorded state form (STATUS = ACCEPTED GOVERNANCE; tranche STATE = CLOSED) per GP-15 (determination → governance effect) (AB-6).

## 3.6 Ratification gate

[OBSERVED — 4 of 4] No authority determination has occurred without a completed review lifecycle: every ADR determination consumed a ratification review verdict of READY FOR AUTHORITY (AB-7). Ratification reviews occurred only after draft review and amendment completion (0102's ratification followed the DR-01 register repair and amendment pack; 0105's followed AM-01…AM-05 and verification).

[OBSERVED — 4 of 4] Draft review verdicts of PASS WITH AMENDMENTS were followed by amendment packs and verification before ratification; no draft reached authority with unresolved review findings.

[ANALYTICAL] The ratification gate is herein proposed as the mechanism connecting review governance (0103) to authority effect. The two-step relation (review verdict → authority determination) is observed; whether it is one mechanism or two is OQ-0104-03.

## 3.7 Commission behaviour

[OBSERVED — 31 commissions across 11 enumerated categories] Authority initiates governance stages through named commissions, each carrying: explicit Status: Authorised; explicit authority basis; explicit constraints; explicit non-goals (T3-D4 §2.2; category-count basis, checkable by sum; per-instance locators not held in a register). No stage in the population began without a commission; no commission lacked an authority basis.

## 3.8 Authority-basis recording

[OBSERVED — 7 of 7 acts; all commissions] Every authority act and commission records its authority basis — the commissions, acts and records from which its authority derives (AB-8). The chaining is continuous from FM-M4-D11-AUTHORITY-01 through every successor act.

## 3.9 Authority condition recording

[OBSERVED] Authority conditions are created in determination acts (D11 §6 created the 0104/0105/0106 conditions and BC/IC conditions), carried as outstanding obligations in successor records (tranche baselines and programme records list outstanding D11 §6 conditions as active constraints), and their satisfaction is recorded in authority acts when reviewed (0105-AUTHORITY-01 AF-07).

[EVIDENCE-STrength note] Condition creation and recording are multi-instance [OBSERVED]. Condition discharge is a single occurrence [OBSERVED, thin basis — explicitly flagged per the 0105 AM-04 lesson]. A condition lifecycle (creation → tracking → discharge rules) is therefore proposed only as recording behaviour (§5.1 item 10); lifecycle governance remains non-adoptable (§4 NA-08; OQ-0104-01, carrying OQ-T3-02).

## 3.10 Authority structure: observed-absent record (D11 §6 discharge)

This subsection determines the evidentiary status of the three structure conditions. It adopts nothing.

### 3.10.1 Single-authority population

[OBSERVED] Every authority act and commission in the corpus (7 acts, 30+ commissions, across two programmes and three tranches) is attributed to one authority. This is a population characteristic.

[ANALYTICAL — C-02] The population contains zero variation instances; therefore no requirement (singular or plural) about authority can be evidence-supported. Repetition is not variation. The characteristic is recorded; a single-authority requirement is explicitly non-adopted (§4 NA-07).

### 3.10.2 Authority continuity (IC-A)

[OBSERVED] Continuity as behaviour: uniform attribution across FM-M4 → T1 → T2 → T3 with no recorded discontinuity; authority-basis chaining continuous (§3.8); one condition-discharge datum showing the authority returning to its own prior condition (0105 AF-07).

[INFERRED] Continuity as property: that authority is continuous across the programme is inferred from the behavioural record — the inference is stated here and labelled; it is not observed fact.

[NOT OBSERVED] Continuity as mechanism: no authority identity record, succession rule, delegation instrument, transition instance, or any governance act that would make continuity governed rather than happened.

Determination: continuity is Observed Behaviour + Inferred Property + Not-Observed Mechanism, simultaneously and explicitly. Only the behaviour is codifiable (as authority-basis recording, §3.8). Mechanism governance is non-adoptable (§4 NA-02).

### 3.10.3 Authority variation (IC-B)

[NOT OBSERVED] No authority variation instance exists in the population: no delegation, plurality, transition, suspension or authority-identity change (T3-D4 §5). Variation governance is non-adoptable (§4 NA-03). The variation/repetition distinction is preserved exactly as T3-D4 recorded it.

### 3.10.4 Mechanics vs governance (DQ-07)

[ANALYTICAL] Applying the §3.0 rule to every behaviour under review: each AD candidate in §3.1–3.9 is an observed mechanic proposed for codification; each structure concern in §3.10 is an observed absence recorded and non-adopted. The 0102 lesson is applied, not merely cited: dense authority mechanics in this draft do not become authority-structure governance anywhere.

## 3.11 Two scales of authority behaviour

[OBSERVED] Authority behaviour occurs at two scales: ADR-lifecycle acts (determinations about ADRs) and programme/tranche-level acts (closure acts, programme establishment). This mirrors the 0101 two-object-scales observation (ADR Object; Programme Object).

[ANALYTICAL] The organisation of these scales into a binding model is analytical; the binding is not observed (0102 AF-03 precedent: "The Binding Is Analytical, Not Observed"). Which governance territory owns the closure-act form is OQ-0104-02 (carrying OQ-T3-01); the draft consumes closure acts as authority-class evidence without settling their territorial placement.

---

# 4. Explicit Non-Decisions

The following are explicitly NOT adopted by this draft. No adoption occurs by omission (§3.3 discipline).

| ID | Non-decision | Basis |
|---|---|---|
| NA-01 | Authority identity or registration governance | [NOT OBSERVED] — no identity record exists anywhere |
| NA-02 | Authority continuity mechanisms (succession, continuity rules) | [NOT OBSERVED] as mechanism (§3.10.2); IC-A carried |
| NA-03 | Authority variation governance | [NOT OBSERVED] — zero instances (§3.10.3); IC-B carried |
| NA-04 | Authority succession rules | [NOT OBSERVED] — no transition instance |
| NA-05 | Authority delegation rules | [NOT OBSERVED] — no delegation instance |
| NA-06 | Authority plurality or quorum requirements | [NOT OBSERVED] — no plurality instance |
| NA-07 | Single-authority requirement | [OBSERVED characteristic, not adopted as requirement] — zero variation instances prevent any requirement being evidence-supported (C-02; §3.10.1) |
| NA-08 | Authority condition lifecycle governance (tracking/discharge rules) | [OBSERVED, single discharge instance] — thin basis; OQ-0104-01 carries the codifiability question |
| NA-09 | Determination timing rules beyond the ratification gate | [NOT OBSERVED] — no determination has been timed, deferred or refused on non-review grounds |
| NA-10 | Dissent, appeal or challenge-to-authority mechanisms | [NOT OBSERVED] — no instance |
| NA-11 | Authority measurement governance | [NOT OBSERVED] — IC-E carried unchanged |
| NA-12 | Programme and tranche closure governance | [OUT OF SCOPE] — ADR-GOV-0106 territory (C-07); closure acts consumed as evidence only; OQ-0104-02 records the territorial question |

---

# 5. Codifiability Assessment

## 5.0 Criterion

Per the adopted codifiability sufficiency criterion (ADR-GOV-0103 AD-08; ADR-GOV-0105 AD-10): behaviour is codifiable where it is observed as a recurring, coherent pattern with a mechanically checkable evidence basis. Single-instance behaviour and behaviour absent from the population are not codifiable and are recorded as such.

## 5.1 Codifiable — proposed for governance adoption

Each item lists its observed-instance basis (mechanically checkable; locators per T3-D4 §2). Thin-basis items are explicitly flagged.

| # | Behaviour | Instances | Basis |
|---|---|---|---|
| 1 | Determination-act recorded form (§3.1) | 7 of 7 authority-class acts | AB-1/§3.1; every act listed in T3-D4 §2.1 |
| 2 | Findings-based determination (§3.2) | 4 of 4 ADR acts (+2 closure-act analogues) | AB-1; AF sections verified |
| 3 | Itemised adoption scope (§3.3) | 4 of 4 | AB-2; AD sections verified |
| 4 | Explicit non-adoption discipline (§3.3) | 4 of 4; 46 NA entries | AB-3; NA sections verified |
| 5 | Open-question disposition recording (§3.4) | 4 of 4; 34 questions preserved | AB-4; consumes 0105 |
| 6 | Residual-risk recording (§3.4) | 4 of 4 | AB-5 |
| 7 | Governance-effect declaration (§3.5) | 4 of 4 (+2 closure acts) | AB-6; GP-15 |
| 8 | Ratification gate (§3.6) | 4 of 4 | AB-7; ratification reviews verified |
| 9 | Commission form (§3.7) | 31 commissions, 11 categories | T3-D4 §2.2 (category-count basis, checkable by sum); session logs |
| 10 | Authority-basis recording (§3.8) | 7 of 7 acts; all commissions | AB-8 |
| 11 | Authority condition recording (§3.9) | creation multi-instance; discharge 1 instance | D11 §6 L237–238 (approval), L242–254 (conditions), L274, L285–289; 0105 AF-07 — **thin-basis item, explicitly flagged** |

## 5.2 Not codifiable from the observed population

| # | Behaviour | Status | Rationale |
|---|---|---|---|
| 1 | Authority identity governance | [NOT OBSERVED] | zero instances |
| 2 | Authority continuity mechanisms | [NOT OBSERVED] as mechanism | behaviour observed; mechanism absent (§3.10.2) |
| 3 | Authority variation governance | [NOT OBSERVED] | zero instances (§3.10.3) |
| 4 | Succession, delegation, plurality | [NOT OBSERVED] | zero instances |
| 5 | Single-authority requirement | [ANALYTICAL — unadoptable] | C-02: repetition ≠ variation |
| 6 | Condition lifecycle rules (beyond recording) | [OBSERVED, single discharge instance] | thin basis; OQ-0104-01 |
| 7 | Determination timing rules beyond the gate | [NOT OBSERVED] | zero instances |
| 8 | Dissent/appeal mechanisms | [NOT OBSERVED] | zero instances |
| 9 | Closure governance (tranche/programme) | [OUT OF SCOPE] | 0106 territory (C-07) |

## 5.3 Expected shape of the determination

[ANALYTICAL] If review sustains this draft, the likely authority determination is the shape the evidence supports: **authority mechanics codifiable; authority structure recorded as observed-absent and explicitly non-adopted**. This is the outcome the commission's Expected Result anticipates, and it is the outcome the population can honestly support. It is not predetermined: review may challenge any item's basis, and the draft may be amended accordingly.

---

# 6. Open Question Register

One question per concern, one evidence basis each (TL-02). New questions attach to this ADR; no inherited question is renumbered, transferred or resolved (0105 AD-03 ownership stability).

| ID | Concern | Evidence basis | Status |
|---|---|---|---|
| OQ-0104-01 | Can the authority condition lifecycle (creation → tracking → discharge) be codified beyond the single observed discharge instance? | 1 discharge instance (0105 AF-07); creation multi-instance (D11 §6) | ACTIVE |
| OQ-0104-02 | Does the tranche closure-act form belong to authority governance (this ADR) or programme governance (ADR-GOV-0106) evaluation scope? | 2 closure acts, authority-class form performing programme-level acts (T3-D4 §3 PB-6) | ACTIVE |
| OQ-0104-03 | Is the ratification-verdict → authority-determination relation one governance mechanism or two? | 4 gate instances; the relation is observed, its unity is not (§3.6) | ACTIVE |
| OQ-0104-04 | Can authority identity be recorded without creating authority-structure governance? | no identity record exists; every act names its issuing authority only implicitly | ACTIVE |
| OQ-0104-05 | What kind of future authority event (transition, delegation, plurality) would constitute admissible evidence for variation governance, and under what observation conditions? | zero variation instances; IC-B carried | ACTIVE |

Carried by reference, ownership unchanged:

- OQ-0101-01…09, OQ-0102-01…09, OQ-0103-01…08, OQ-0105-01…08 — 34 ACTIVE questions remain attached to their owning registers per ADR-GOV-0105 AD-03. This draft consumes them as evidence context; none is resolved, transferred or renumbered.
- OQ-T3-01 and OQ-T3-02 (T3-D4 register) are consumed as the originating concerns of OQ-0104-02 and OQ-0104-01 respectively; they remain attached to the T3-D4 assessment. OQ-T3-03 (inter-tranche state governance vs recording) remains attached to T3-D4 and is not consumed here — its natural evaluation territory is ADR-GOV-0106 (C-07).

---

# 7. Residual Risks

| # | Risk | Note |
|---|---|---|
| 1 | Structural singularity exposure | The entire authority population is one authority; any codified mechanic is validated against a single operator (D8 §7.1 lineage). Codification may encode idiosyncrasy as governance |
| 2 | Reflexive population | This draft governs the authority behaviour that produced it (RV-6 lineage). Authority acts adopting authority governance evaluate themselves; review should test for self-serving codification |
| 3 | Condition-lifecycle gap | Only one discharge instance exists; a codified recording rule may imply a lifecycle the population cannot yet support (OQ-0104-01) |
| 4 | Boundary pressure toward 0106 | Closure acts and between-cycle behaviour sit adjacent to programme governance; drafting drift into 0106 territory is a live risk (C-07) |
| 5 | Continuity asymmetry carried | IC-A remains weakly evidenced; any future authority transition will arrive with no governance prepared for it (T3-D4 §4) |
| 6 | Register growth exposure | New OQ-0104-01…05 grow the active population from 34 to 39; 0105-AUTHORITY-01 §6 register-growth risk applies |

---

# 8. Evidence Traceability

| Draft content | Evidence source (path + locator) |
|---|---|
| §2.3 population; §3.1–3.9 mechanics; §5.1 items 1–11 | ADR-GOV-T3-Authority-and-Programme-Evidence-Assessment.md §2 (AB-1…AB-8, §2.2–§2.4) — act locators therein |
| §3.6 ratification gate | 0101/0102/0103/0105 ratification reviews + AUTHORITY acts (T1/T2 dirs); T3-D4 AB-7 |
| §3.9, OQ-0104-01 | FM-M4-D11-AUTHORITY-01 §6 L237–238 (approval), L242–254 (conditions), L274, L285–289; 0105-AUTHORITY-01 AF-07 |
| §3.10.1–3.10.3 | T3-D4 §4 (IC-A), §5 (IC-B); 0102-AUTHORITY-01 AF-04 |
| §3.11 two scales | 0101-AUTHORITY-01 AF-04 (two object scales observed); 0102-AUTHORITY-01 AF-03 (binding analytical) |
| §4 NA-07, §3.10.1 | C-02; T3-D4 §5 variation/repetition distinction |
| Dependency consumption | 0101 (lifecycle), 0102 (artefact model — acts as artefacts), 0103 (review/challenge — gate behaviour), 0105 (OQ record governance — dispositions) |
| Boundary (§4 NA-12) | T3-D4 §9 DG-03 rejection; commission C-07 |

---

# 9. Boundary Compliance

- No programme governance drafted; 0106 territory excluded (C-07; §4 NA-12)
- No successor-tranche governance created
- OQ-T3-01/OQ-T3-02 consumed as evidence, not resolved; OQ-T3-03 left attached to T3-D4; the 34 inherited questions untouched
- No accepted governance re-adjudicated: 0101/0102/0103/0105 consumed as dependencies throughout (C-04)
- Every behavioural statement labelled [OBSERVED] / [INFERRED] / [ANALYTICAL] / [NOT OBSERVED] with basis (C-05; TL-01)
- Analytical organisations (act-form generalisation, scale model, §5.3 shape) labelled analytical, never presented as observed
- Per-item mechanically checkable evidence bases in §5.1, thin-basis items explicitly flagged (0105 AM-04 lesson)
- One question per concern in the register (TL-02); no bundled questions
- ECOS untouched; FM-M4 and T1/T2 records cited read-only by path + locator

---

End of ADR-GOV-0104 Draft Candidate —
DRAFT — NOT GOVERNANCE —
awaiting Draft Review