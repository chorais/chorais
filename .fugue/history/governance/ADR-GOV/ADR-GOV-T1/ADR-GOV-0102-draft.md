# ADR-GOV-0102 — Governance Artefact Model [Draft Candidate]

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | ADR (Adopted Governance) |
| ADR | ADR-GOV-0102 — Governance Artefact Model |
| Status | ACCEPTED GOVERNANCE (ADR-GOV-0102-AUTHORITY-01 §10) |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |
| Authority Basis | FM-M4-D11-AUTHORITY-01 §6 (approved for drafting); ADR-GOV-T1 Tranche Opening Commission (TO-02) |
| Evidence Basis | ADR-GOV-T1 Evidence Baseline |
| Governance Dependency | ADR-GOV-0101 — Fugue Governance Lifecycle (adopted governance per ADR-GOV-0101-AUTHORITY-01) |
| Governance Status | ACCEPTED GOVERNANCE — subject to the limitations and non-adoptions recorded in ADR-GOV-0102-AUTHORITY-01 (§5, §6) |

---

# 1. Status of This Document

This is **adopted governance**. It was accepted by authority determination ADR-GOV-0102-AUTHORITY-01 following draft review, amendment review (AMP-01), amendment verification, the DR-01 register-completeness repair (ADR-GOV-0102-DR-01-disposition.md), and ratification review (READY FOR AUTHORITY). It is subject to the explicit limitations and non-adoptions recorded in that act (§5, §6); those concerns remain unresolved and visible (BC-03, BC-04).

This document previously existed as a draft candidate under BC-01/BC-02; enactment changed its governed status only (GP-16, AD-06). Its evidence-class content is unchanged by enactment.

Evidence-class labelling is used throughout, per AG-02 and IC-01:

```text
[OBSERVED]     directly evidenced in the FM-M4 population (cited)
[INFERRED]     analytically derived from observed behaviour (marked)
[NOT OBSERVED] never exercised in the population (carried as open question)
```

# 2. Context

## 2.1 Why this ADR exists

The FM-M4 evidence population produced a recurring set of governance artefacts whose roles, forms and interactions were never classified: D5 §8.3 records that the composition references artefact kinds without classifying them. D10 §7.2 identifies ADR-GOV-0102 as where that absent determination would first be made, and requires that the determination be built from the recorded artefact inventory rather than from the model abstraction.

## 2.2 What the evidence shows

Every artefact class required by the tranche commission was produced in the population, with recorded role declarations (GP-02, 6/6), locator-anchored citation (GP-03, 6/6), and a monotonic identification gradient from weakest (commission stage) to strongest (act stage) (GG-13, GG-14; D10 §7.2).

## 2.3 What the evidence does not show

The population contains no artefact-form selection rules (GG-20…GG-25), no artefact templates (FM-M4-D11-AUTHORITY-01 §9: templates derive from ratified governance, not define it), no authority-act content beyond recorded mechanics, and no measurement of artefact cost or conformance (GG-08).

# 3. Proposed Decision Content

## 3.1 The Observed Artefact Classes [OBSERVED classes, ANALYTICAL class organisation]

The following artefact classes are an organisation authored by this draft of artefact instances that are individually recorded in the population. The named classes themselves are **not recorded artefacts of the evidence population**; the instances and their recorded roles are fully observed. This draft asserts no artefact hierarchy beyond the recorded roles [OBSERVED instances: D3 §6 per-trail artefact inventories; D10 §7.2 scope-fit record; class organisation: this draft].

| Class | Recorded in population | Representative governing primitives |
|---|---|---|
| Shared-understanding artefacts | 6/6 trails | GP-07 (managed-uncertainty registers, 6/6); GP-08 (position-strength labelling, 4/6) |
| Evidence-preparation artefacts (catalogues, inventories, baselines) | GP-01 evidence-first behaviour (6/6); evidence tables embedded in trail artefacts; standalone catalogue/inventory artefacts recorded at FM-M4 programme level (FM-M4 Programme Record §6) | GP-01; GP-05 (evidence-class labelling, 4/6, form variant) |
| Commission records | 5/6 trails (0106 absence — GG-14); 0101 analogue recorded | GP-44 (commissioned structure and scope bounding, 6/6) |
| Review artefacts (draft reviews, verification records) | 6/6 trails | GP-19 (classed findings, 6/6); GP-26 (verdict scale, 6/6) |
| Amendment packages and amendment-verification records | 6/6 trails | GP-22 (per-amendment locus verification, 6/6); GP-45 (minimal-diff mutation, 4/6 explicit) |
| Ratification packages, checklists and ratification records | 6/6 trails (package/checklist form 5/6 + 0101 variant) | GP-14 (preparation-without-mutation, 6/6); GP-37 (upstream-consumption mapping, 4/6) |
| Authority acts | 6/6 trails (form: embedded 4/6, standalone 2/6 — GG-20) | GP-28/29/30 (determination mechanics, 6/6) |
| Programme records | 6/6 trails (programme-object scale from 0101) | GP-33 (ownership recording, 6/6); GP-34 (handoff recording, 5/6) |
| Open-question registers | Held within shared-understanding and ratification artefacts, 6/6 (GP-07) | GP-39 (OQ preservation and handoff, 6/6) |

**Status invariance note [OBSERVED]:** governed artefacts held their status field constant across review and amendment cycles until the authority act (GP-16, 6/6) — per adopted ADR-GOV-0101 §3.2 (AD-03). The artefact model inherits this as a governing property of governed artefacts, not as a new determination.

## 3.2 Artefact–Lifecycle Binding [OBSERVED production, ANALYTICAL binding to adopted positions]

The observed artefact classes bind to the adopted governance lifecycle (`ADR-GOV-0101-draft.md` §3.1, adopted per `ADR-GOV-0101-AUTHORITY-01`). Per 0101 §3.1's position-numbering note, the position numbers below are presentation devices, not lifecycle ordinals. The class→position mapping below is an **analytical translation** performed by this draft: the trails recorded artefact production at their own recorded phases (D3 §6), never against 0101's position set; both schemes describe the same recorded production sequence.

| 0101 lifecycle position | Producing/consuming artefact classes [production OBSERVED: D3 §6; position mapping ANALYTICAL] |
|---|---|
| Entry (consensus + evidence state, commissioned structure) | shared-understanding artefacts; evidence-preparation artefacts; commission records |
| Evidence Verification | commission input verification tables (GP-12); draft-provenance verification (GP-13) — recorded within review artefacts |
| Acceptance Gate | acceptance records (GP-11) |
| Mutation | amendment packages (GP-45) |
| Post-Mutation Verification | amendment-verification records (GP-21/22/24) |
| Ratification Gate | ratification packages/checklists; draft reviews (GP-14/19/23/26) |
| Determination | ratification records; authority acts (GP-28/29/30) |
| Gated Effects | effects recorded under act authorisation (GP-15) |
| Traceability Output | programme records; consumed-baseline lists (GP-32); handoff tables (GP-34); open-question registers (GP-39) |

The cycle closes through its traceability output: programme records and registers produced at the output position are consumed at the next cycle's entry position [OBSERVED: D5 §4.3; adopted 0101 §3.8].

## 3.3 Artefact Role Declaration [OBSERVED]

Every recorded artefact states what it is and is not — status, ratified/unratified, scope [OBSERVED: GP-02, 6/6, form-invariant: GB-0101-01 … GB-0106-01]. This draft adopts role declaration as the defining property of a governance artefact: an artefact without a declared role is not an instance of this model.

Related recording properties observed across artefact classes:

- **Discipline records [OBSERVED]:** artefacts declare what was and was not done; unrelated state is recorded as out of scope and untouched (GP-10, 5/6 catalogued: 0102–0106).
- **Rejection recording [OBSERVED]:** rejected positions are enumerated with dispositions, never silently dropped (GP-06, 6/6).
- **Drift recording with disposition [OBSERVED]:** every encountered drift, gap or irregularity is recorded with a disposition or resolution rule (GP-09, 6/6, form matures across trails).

## 3.4 Locator-Anchored Citation [OBSERVED]

Claims cite file + locator, and locators are re-verified before reuse [OBSERVED: GP-03, 6/6: GB-0101-08; GB-0104-29; GB-0106 §-citations throughout]. This draft adopts locator-anchored citation as a governing property of all artefact classes.

## 3.5 Evidence-Class Labelling [OBSERVED, form variant]

Evidence is labelled by class or provenance — but in three recorded non-uniform forms: evidence-class labelling (0101), provenance/locator re-verification (0104), scope notes (0105–0106) [OBSERVED: GP-05, 4/6 catalogued; GG-25]. This draft records the variation and adopts **no** single form as normative. See OQ-0102-05.

## 3.6 Authority Artefacts [OBSERVED mechanics; AUTHORITY LIMITATIONS CARRIED]

Authority acts are the strongest-identified artefacts in the population, recorded with:

- **Tiered input enumeration** — subject artefact, governing reviews, commission, supporting inputs, predecessor acts (GP-31, 6/6).
- **Act referencing with enactment metadata** — acts cited by ID and §, with enactment metadata (GP-30, 6/6).
- **Consumed-baseline lists with consumption loci** (GP-32, 6/6, deepening).

**Authority-artefact limitations carried [OBSERVED limitations, NOT OBSERVED structures]:**

- Act form is variant-dependent: embedded in the ratification record (4/6) vs standalone act file (2/6), with no recorded selection rule (GG-20). See OQ-0102-01.
- Preparation/enactment separation is observed at status/effect level 6/6; the explicit record-prepares/act-enacts split is observed 2/6 (0105–0106), with no recorded transition rule (GG-21). See OQ-0102-02.
- The population records one authority identity across all six acts with no delegation, succession, or continuity event (GG-04, S-01; IC-A). Authority **structure** — who may act, delegation, continuity — is out of scope for this ADR and belongs to ADR-GOV-0104. This draft records the mechanics of authority artefacts only; it does not codify authority structure.

## 3.7 Identification Gradient [OBSERVED]

Identification strength increases monotonically along the artefact chain: the commission stage is the weakest layer (chat-direction commissions with no minted identifier in 6/6 trails, gap-recorded each time — GG-13), and the act stage is the strongest (disposition IDs, enactment metadata — GP-30) [OBSERVED: GG-13, GG-14; D6 §3 interaction 4].

Two recorded consequences are carried, not resolved:

- **Artefact absence at the entry stage is real:** 0106 produced no commission-record artefact; the ratification record cites it without a filed path (GG-14). See OQ-0102-04.
- **Compensation is observed, not designed:** commission input verification (GP-12, 5/6 + 0101 analogue) currently compensates for weak entry identification (D6 §3 interaction 4). The gradient inverts the intuitively expected pattern and is load-bearing for entry-stage risk (S-04, S-05).

## 3.8 Object Scales [OBSERVED, recorded only — per AC-02]

Artefact production is observed at two object scales: ADR-object artefacts and programme-object artefacts (programme records from 0101; programme-effect designation GP-40, 2/6; closure by act GP-41, 1/6). This draft **records** the two scales as observed evidence and makes **no determination** that they constitute a governance abstraction — consistent with adopted ADR-GOV-0101 §3.6 and its OQ-0101-02, which ADR-GOV-0106 may own. See OQ-0102-06.

# 4. Explicit Non-Decisions

This draft does not decide — and marks as out of scope — the following, per the evidence and the tranche scope fence (R4):

| Non-decision | Reason | Destination |
|---|---|---|
| Authority structure, continuity, delegation | single-authority population (GG-04, S-01; IC-A) | ADR-GOV-0104 (T-3) |
| Review and challenge process content | separate candidate — this draft records review artefacts, not review behaviour | ADR-GOV-0103 (this tranche) |
| Open-question destination governance | maintenance observed (GP-39, 6/6); destination execution unobserved (GG-16) | ADR-GOV-0105 (T-2) |
| Programme governance and closure | programme-object disposition observed only at termination (GG-26) | ADR-GOV-0106 (T-4) |
| Artefact-form selection rules | no selection rule in record for any variant-dependent form (GG-20…GG-25; D6 §4) | future evidence |
| Governance templates | templates derive from ratified governance; they do not define it (FM-M4-D11-AUTHORITY-01 §9) | post-ratification activity |
| Governance measurement | no observed artefact cost, conformance or health measurement (GG-08; IC-E) | future evidence |
| Lifecycle content | adopted governance dependency — not re-determined here | ADR-GOV-0101 (adopted) |

# 5. Codifiability Assessment (TO-04 / TO-05)

## 5.1 Sufficiently evidenced for codification [OBSERVED basis]

- The artefact classes as recorded instances with recorded roles (D3 §6; D10 §7.2 scope-fit: every commissioned class produced in the population).
- Artefact role declaration as the defining property (GP-02, 6/6, form-invariant).
- Locator-anchored citation (GP-03, 6/6).
- Rejection recording (GP-06, 6/6), drift recording with disposition (GP-09, 6/6), discipline records (GP-10, 5/6).
- Register artefacts (GP-07, 6/6) and OQ preservation/handoff (GP-39, 6/6).
- The artefact–lifecycle binding as an analytical translation of the recorded per-trail production inventories into the adopted 0101 position vocabulary.
- The identification gradient and its consequences (GG-13, GG-14, S-04, S-05).
- Authority-artefact mechanics: tiered input enumeration (GP-31, 6/6), act referencing with enactment metadata (GP-30, 6/6), consumed-baseline lists (GP-32, 6/6).
- Act form variation as recorded variation (GG-20; embedded 4/6, standalone 2/6).

## 5.2 NOT sufficiently evidenced — carried as open questions, not codified

- **Act form selection (GG-20, GG-21)** — no recorded rule selects embedded vs standalone acts, or status-level vs explicit record-prepares/act-enacts separation. Carried as OQ-0102-01, OQ-0102-02.
- **Commit governance form (GG-23)** — 0101 pending post-act vs in-act authorisation (0102–0106); recorded as a cross-trail inconsistency, not resolved. Carried as OQ-0102-09 (register-completeness repair per ADR-GOV-0102-DR-01-disposition; original defect recorded as AMP-01 DR-01).
- **Evidence-honesty form selection (GG-25)** — three non-uniform recorded forms; no normative form. Carried as OQ-0102-05.
- **Commission identification remediation (GG-13, GG-14)** — whether commissions should carry minted identifiers, and whether absence of a commission artefact should block entry, are design questions with no observed precedent. Carried as OQ-0102-03, OQ-0102-04.
- **Programme-object artefact abstraction (AC-02)** — recorded only; determination deferred, consistent with OQ-0101-02. Carried as OQ-0102-06.
- **Artefact templates** — templates are implementation artefacts derived from ratified governance (FM-M4-D11-AUTHORITY-01 §9); no template is defined or adopted here.
- **Governance measurement (GG-08)** — no observed basis for artefact cost, conformance or health measurement. Carried as OQ-0102-07 (IC-E).
- **Authority-act content beyond mechanics** — determination basis recording is evidenced (GP-29, 6/6); authority structure is not. Belongs to ADR-GOV-0104.

# 6. Open Question Register

| ID | Question | Basis | Handling |
|---|---|---|---|
| OQ-0102-01 | Which authority-act form is normative — embedded in the ratification record or a standalone act file? | GG-20; D5 §5 (I2 vs I3); CT-19 | Carried; both forms completed the cycle without recorded failure |
| OQ-0102-02 | Should the explicit record-prepares/act-enacts split become normative, and what transitions between GP-28 forms? | GG-21; D4 GP-28 | Carried |
| OQ-0102-03 | Should commissions carry minted identifiers? | GG-13; S-04, S-05 | Carried; no observed precedent |
| OQ-0102-04 | Should commission-artefact absence block lifecycle entry? | GG-14; S-04, S-05 | Carried; one recorded instance (0106), compensated by GP-12 |
| OQ-0102-05 | Which evidence-honesty form is normative — class labelling, provenance re-verification, or scope notes? | GG-25; GP-05 form variant | Carried |
| OQ-0102-06 | Do the two artefact object scales constitute a governance abstraction, and which ADR owns the determination? | AC-02; OQ-0101-02; GP-40/41 frequencies | Deferred; consistent with adopted 0101 §3.6 |
| OQ-0102-07 | How should artefact production be measured (cost, conformance, health)? | GG-08; IC-E | Carried |
| OQ-0102-08 | Is the artefact model complete, or do artefact classes exist that the population did not exercise (e.g. between-cycle or post-cycle artefacts)? | GG-02, GG-03; IC-D | Carried; absence from population is not evidence of non-existence |
| OQ-0102-09 | Which commit-governance form is normative — commit authorisation pending until post-act (0101) or authorised in-act (0102–0106)? | GG-23; D6 §2.4 | Carried; recorded as a cross-trail inconsistency; no selection rule observed; register-completeness repair per authority disposition (AMP-01 DR-01) |

# 7. Residual Risks Carried

| Risk | Statement | Basis |
|---|---|---|
| S-04 / S-05 | Entry identification is the weakest layer of an otherwise monotonic traceability chain; commission-stage misidentification has no upstream defence | D6 §3 interactions 4–5; D10 §6.3 FR-01 |
| GG-14 recurrence | Artefact absence at entry was observed once (0106) and compensated by GP-12; a future absence may go uncompensated | D6 §2.3; D10 §7.2 |
| FR-05 echo | Variant-dependent artefact forms share one shape — variation recorded, no selection rule; distinguishing load-bearing from substitutable forms is beyond this population | D6 §4 |
| External validity | One programme, one authority–executor pair, three recorded working days (2026-10-26 → 2026-10-28); artefact-form durability untested | D5 §8.5; D6 GG-11 |
| Measurement absence | Variation without measurement: artefact-form variation is recorded but its cost and effect are unmeasured (IC-E) | D6 §7 interaction 2 |

# 8. Evidence Traceability

| Content | Evidence locator |
|---|---|
| Artefact classes and per-trail production | D3 §6 artefact-set inventory; D10 §7.2 scope-fit record |
| Role declaration, locator citation, discipline records, rejection/drift recording | D4 §2 Cluster R (GP-02 L41; GP-03 L43; GP-05 L44; GP-06 L45; GP-09 L48; GP-10 L49); D3 P-1, P-13 |
| Register artefacts and OQ handoff | D4 GP-07 (L46); GP-39 (L102); D3 P-10 |
| Commission structure and scope bounding | D4 GP-44 (L50); D3 P-3 |
| Lifecycle binding and position vocabulary | adopted `ADR-GOV-0101-draft.md` §3.1–§3.3, §3.8 (per ADR-GOV-0101-AUTHORITY-01); D5 §4.2–§4.3 |
| Identification gradient | GG-13, GG-14 (D6 §2.3); D6 §3 interaction 4; D10 §7.2 required-content constraint |
| Act form variation and authority limitations | GG-20, GG-21 (D6 §2.4); GG-04, S-01 (D6; D8); FM-M4-D11-AUTHORITY-01 §6 (ADR-GOV-0104 conditions) |
| Variant-dependent forms without selection rules | GG-23, GG-25 (D6 §2.4); D6 §4 synthesis |
| Object scales | adopted 0101 §3.6 (AC-02); GP-40 (L87), GP-41 (L88) |
| Sufficiency boundaries | D10 §5.2, §7.2; D6 §2.1–§2.4; D9 §6 IC-01…IC-06 |

# 9. Boundary Compliance

| Boundary | Status |
|---|---|
| No authority-structure content (0104 territory) | COMPLIANT — §3.6 records mechanics and carries limitations; §4 fences structure |
| No review-process content (0103 territory) | COMPLIANT — artefacts recorded, behaviour deferred |
| No OQ destination governance (0105 territory) | COMPLIANT |
| No programme governance/closure content (0106 territory) | COMPLIANT — object scales recorded only per AC-02 |
| No templates, no skills | COMPLIANT — FM-M4-D11-AUTHORITY-01 §8–9 |
| 0101 consumed as adopted governance, not re-determined | COMPLIANT — §3.2, §3.8 |
| Weakly-evidenced concerns visible (IC-A…IC-E) | COMPLIANT — IC-A §3.6; IC-D OQ-0102-08; IC-E §5.2, OQ-0102-07 |
| FM-M4 records immutable | COMPLIANT — cited by path + locator only |
| ECOS untouched | COMPLIANT |

---

# ADR-GOV-T1 State

```text
ADR-GOV-T1
STATE = OPEN

Deliverable:
ADR-GOV-0102 — ACCEPTED GOVERNANCE
(ADR-GOV-0102-AUTHORITY-01 §10)

Open Questions:
OQ-0102-01 … OQ-0102-09 REMAIN ACTIVE (act §7)

Next Stage:
ADR-GOV-0103 Drafting (RELEASED per authority direction, act §11)
```

---

End of ADR-GOV-0102 — Governance Artefact Model