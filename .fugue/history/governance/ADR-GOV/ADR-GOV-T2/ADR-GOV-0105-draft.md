# ADR-GOV-0105 — Open Question Record Governance
## Draft Candidate

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T2 |
| Document Type | ADR Draft (Candidate) |
| ADR | ADR-GOV-0105 — Open Question Record Governance |
| Status | DRAFT — CANDIDATE FOR REVIEW |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |
| Authority Basis | FM-M4-D11-AUTHORITY-01 §6 (approved for drafting, with authority condition on destination-governance review); ADR-GOV-T2 Opening Commission (TO-07…TO-11); ADR-GOV-0105 Drafting Commission |
| Evidence Basis | ADR-GOV-T2 Evidence Baseline (Tiers A–D) |
| Governance Dependencies | ADR-GOV-0101 — Fugue Governance Lifecycle (adopted per ADR-GOV-0101-AUTHORITY-01); ADR-GOV-0102 — Governance Artefact Model (adopted per ADR-GOV-0102-AUTHORITY-01); ADR-GOV-0103 — Review and Challenge Process (adopted per ADR-GOV-0103-AUTHORITY-01) |
| Governance Status | NOT GOVERNANCE — candidate only (BC-02) |

---

# 1. Status of This Document

This is a **draft candidate**. It has not passed draft review, amendment review, ratification review or an authority decision. It creates no binding governance (BC-01, BC-02).

The governance object of this ADR is **the recorded unresolved question** — the open-question record and its register. This ADR does not govern architectural answers, question content, or resolution outcomes. No open question — neither the 26 inherited questions nor any question raised here — is resolved by this document (C-01).

Evidence-class labelling is used throughout, per AG-2-01 (TL-01 discipline):

```text
[OBSERVED]      directly evidenced in the population (cited)
[INFERRED]      analytically derived from observed behaviour (marked)
[ANALYTICAL]    organisation or structure authored by this draft (marked)
[NOT OBSERVED]  never exercised in the population (carried as open question)
```

Sections that mix content classes are tagged per-part, per the T1 lesson (TL-01).

# 2. Context

## 2.1 Why this ADR exists

ADR-GOV-T1 adopted open-question **preservation** as governance (ADR-GOV-0103-AUTHORITY-01 AD-07), but explicitly **non-adopted** open-question **destination** governance (ADR-GOV-0103-AUTHORITY-01 NA-11). That non-adoption, together with the 26 active open questions transferred unchanged at T1 closure (`ADR-GOV-T1-CLOSURE-01.md` Carry-Forward Record), is the gap this ADR evaluates. FM-M4-D11-AUTHORITY-01 §6 approved ADR-GOV-0105 for drafting with the condition that destination governance and execution responsibilities be explicitly reviewed. The condition has two limbs, and this draft discharges the review obligation by evaluating the evidence for both, not by assuming a destination mechanism exists (C-07): **destination governance** is reviewed on the evidence of §3.9 and §5.2 (destination recording observed; destination governing unobserved); **execution responsibilities** are reviewed on the evidence of §3.9 and §3.10 (no destination mechanism ever acted on a question; no execution role over question records is observed).

## 2.2 What the evidence shows [OBSERVED]

The population demonstrates a dense, repeatedly exercised preservation behaviour set around open-question records: registration with stable identifiers, attachment to owning artefacts, persistence through the full governance lifecycle with non-resolution recorded in authority acts, carry-by-reference between registers, reconciliation consolidation, and transfer at closure without resolution. Ten distinct observed behaviours (OB-1…OB-10) are catalogued in `ADR-GOV-T2-shared-understanding.md` §3 and cited per-claim in §3 and §8 of this draft.

## 2.3 What the evidence does not show [NOT OBSERVED]

The population contains **zero observed instances** of: a question being closed through a recorded disposition act (NB-1); ownership transferring between registers (NB-2); a question being escalated to authority (NB-3); a destination mechanism acting on a question — routing, acceptance, rejection (NB-4); and question ageing, expiry or staleness handling (NB-5). Every one of the 26 inherited questions remains ACTIVE. This asymmetry — preservation strongly evidenced, disposition never exercised — is the central finding this draft must respect rather than repair by assumption.

# 3. Proposed Decision Content

## 3.1 The Governance Object [OBSERVED definition, cited]

The object governed by this ADR is the **recorded unresolved question**: a register entry with a stable identifier, a question statement, an evidence basis, and a handling disposition, attached to the artefact that produced it [OBSERVED: `ADR-GOV-0101-draft.md` §6; `ADR-GOV-0102-draft.md` §6; `ADR-GOV-0103-draft.md` §6 — three register artefacts with stable `OQ-<adr>-<nn>` identifiers]. The object is not the architectural answer to any question. Nothing in this ADR determines what any question's answer should be (C-01, SC-06).

## 3.2 Registration With Stable Identifiers [OBSERVED]

Questions enter the record through registration in a dedicated register section of their producing artefact, under stable identifiers of the form `OQ-<adr>-<nn>` [OBSERVED: 3/3 T1 ADR drafts carry `# N. Open Question Register` sections; `ADR-GOV-T2-shared-understanding.md` §3 OB-1]. Registration is the only observed question-creation mechanism; no question was observed entering the record by any other route [OBSERVED as absence: no counter-instance found in Tier B artefact sweep; `ADR-GOV-T2-evidence-baseline.md` §4].

## 3.3 Register Attachment and Ownership Stability [OBSERVED]

Each question is attached to the artefact that produced it, and ownership has remained stable across the entire observed lifecycle: no question has moved registers except by being raised again as a new question in a different register [OBSERVED: registers live in their owning ADR drafts; `ADR-GOV-T1-CLOSURE-01.md` transferred all 26 questions attached to their owning ADRs; `ADR-GOV-T2-shared-understanding.md` §3 OB-2, §4 NB-2]. Whether ownership should ever be transferable is carried, not decided (§5.2; OQ-0105-04; C-06).

## 3.4 Persistence Through the Lifecycle [OBSERVED persistence behaviour; ANALYTICAL alignment to adopted 0101 AD-03]

Questions persist unchanged through draft, review, amendment, ratification and authority determination. Authority acts record an open-question disposition section that marks entries ACTIVE without resolving them [OBSERVED: ADR-GOV-0101/0102/0103 authority acts each contain an open-question disposition section; `ADR-GOV-T2-shared-understanding.md` §3 OB-3]. This observed non-resolution recording is consistent with, and consumed from, the adopted lifecycle property of status invariance (ADR-GOV-0101-AUTHORITY-01 AD-03: content may change, governed status does not change until authority determination) — the questions' status of ACTIVE persisted through every lifecycle gate [OBSERVED: 26/26 questions ACTIVE at T1 closure per `ADR-GOV-T1-CLOSURE-01.md`; `ADR-GOV-T2-shared-understanding.md` §3 OB-4].

## 3.5 Preservation and Carry-Forward at Lifecycle Boundaries [OBSERVED]

At tranche reconciliation and closure, questions are carried forward unchanged, with visibility, ownership and destination recorded [OBSERVED: `ADR-GOV-T1-Reconciliation-Report.md` §4 (consolidation of 26 questions by count, theme, ownership, analytical destination); `ADR-GOV-T1-Closure-Assessment.md` §4 (carry-forward integrity); `ADR-GOV-T1-CLOSURE-01.md` Carry-Forward Record (transfer of all 26 unchanged); `ADR-GOV-T2-shared-understanding.md` §3 OB-8, OB-10]. Carry-forward at closure is the terminal preservation behaviour observed; nothing beyond transfer was observed.

## 3.6 Carry-By-Reference Between Registers [OBSERVED behaviour; characterisation INFERRED]

Adopting ADRs may carry earlier ADRs' open questions by reference, listing them without duplicating or re-owning them [OBSERVED: `ADR-GOV-0103-draft.md` §6 carries 9 adopted-governance questions by reference — 7 from 0101, 2 from 0102; `ADR-GOV-T2-shared-understanding.md` §3 OB-5]. Whether this reference-carry constitutes a transfer mechanism or something weaker is not determined by this draft [INFERRED: reference-carry transfers visibility, not ownership — the carrying register explicitly cites the owning register; the question of its mechanism status is carried as a framing input from `ADR-GOV-T2-shared-understanding.md` §8 Q3 and remains open (§6)].

## 3.7 Register Integrity Behaviour [OBSERVED]

The population records two register-correction behaviours: (a) bundled questions being detected and split — one register entry per concern emerged as a correction discipline [OBSERVED: OQ-0103-03 bundled three Tier-3 behaviours; split per AM-02 at draft review (ADR-GOV-0103-draft-review.md F-2); `ADR-GOV-T2-shared-understanding.md` §3 OB-6]; (b) register-mapping defects being detected and repaired by register-completeness entries [OBSERVED: 0102 DR-01 — a gap mapped to the wrong register; repaired via OQ-0102-09 as a register-completeness repair; `ADR-GOV-T2-shared-understanding.md` §3 OB-7]. These are observed correction behaviours; whether register-integrity validation should become a standing governance requirement is carried (§5.2, §6).

## 3.8 Reconciliation Consolidation and Handoff Recording [OBSERVED]

At reconciliation, questions are consolidated — counted, thematically grouped, ownership-listed — and destination mappings are recorded analytically with an explicit non-binding declaration; at closure, the consolidated set is transferred forward unchanged [OBSERVED: `ADR-GOV-T1-Reconciliation-Report.md` §4.1–§4.4; `ADR-GOV-T2-shared-understanding.md` §3 OB-8, OB-9, OB-10]. The thematic grouping and destination mapping are analytical organisations of the observed set, and are cited here as analytical only (C-07).

## 3.9 Destination Recording vs Destination Governance [OBSERVED recording; NOT OBSERVED governance]

The population records **destination recording**: analytical destination annotations attached to questions at reconciliation, explicitly declared non-binding [OBSERVED: T1 reconciliation §4.4; reaffirmed non-binding by the T2 Opening Commission C-05]. The population contains **no destination governance**: no mechanism ever acted on a destination mapping — no routing, acceptance, rejection or consumption of a mapped destination was observed [NOT OBSERVED: NB-4; `ADR-GOV-T2-shared-understanding.md` §4]. The distinction is preserved deliberately: recording a destination is codifiable behaviour with observed instances; governing destinations has no observed instances (§5, OQ-0105-06).

## 3.10 Disposition Behaviour [NOT OBSERVED]

No behaviour in the following set has any observed instance in the population: question closure through a recorded disposition act; ownership transition between registers; escalation of a question to authority as a blocking concern; a destination mechanism acting on a question; ageing, expiry or staleness rules [NOT OBSERVED: `ADR-GOV-T2-shared-understanding.md` §4 NB-1…NB-5; corroborated by D6 absent/uncodifiable gap groups, `fm-m4-governance-gap-analysis.md` GG-02…GG-08 L41–51]. All 26 inherited questions remain ACTIVE — there is no observed terminal state for a question record. Each absence is carried as an open question (§6), not silently normalised into governance.

## 3.11 The Proposed Record Model [ANALYTICAL organisation]

The draft organises the observed behaviours (§3.2–§3.8) into a record model:

```text
Registered → Attached → Maintained → Preserved → Carried → Consolidated → Transferred
                                                                    (no terminal state observed)
```

This organisation is **[ANALYTICAL]** — authored by this draft to present the observed behaviours coherently. It is **not an observed state machine and not a normative sequence** (per the ADR-GOV-0101 draft-review lesson on composition vs stage sequence): no trail recorded questions moving through these positions as governed states, and this draft does not propose mandatory sequencing between them. The only ordering constraints are attachment-before-carry and reconciliation-before-closure-transfer [INFERRED from the recorded artefact chronology: questions are registered inside their owning drafts (§3.2); reconciliation consolidation precedes the closure act — `ADR-GOV-T1-Reconciliation-Report.md` §4; `ADR-GOV-T1-CLOSURE-01.md` Carry-Forward Record]. The absence of any terminal state is recorded as an open question (OQ-0105-08), not as a design commitment to unbounded preservation.

# 4. Explicit Non-Decisions

This draft does not decide — and marks as out of scope — the following, per the evidence and the commission fences (C-01…C-07):

| Non-decision | Reason | Destination |
|---|---|---|
| Any architectural answer or resolution of any open question | the governance object is the record, not the answer (C-01; SC-06) | owning ADR registers / future governance |
| Open-question destination governance (routing, acceptance, rejection rules) | zero observed instances (NB-4); D11 §6 condition discharged by review, not by adoption | OQ-0105-01, OQ-0105-06; ADR-GOV-0104-adjacent territory |
| Question closure / disposition act design | no observed instance (NB-1) | OQ-0105-02, OQ-0105-08 |
| Escalation behaviour and triggers | no observed instance (NB-3); authority-adjacent | OQ-0105-03; ADR-GOV-0104 territory |
| Ownership transition mechanisms | no observed instance (NB-2); ownership stable per C-06 | OQ-0105-04 |
| Retroactive application to the 26 inherited questions | would require an inheritance determination this draft does not make (AG-2-05; C-04) | OQ-0105-05 |
| Question measurement (count, age, conformance metrics) | IC-E weakly evidenced programme-wide (GG-08) | OQ-0105-07 |
| Preservation itself as governance content | already adopted — ADR-GOV-0103-AUTHORITY-01 AD-07; consumed, not re-proven (C-02) | adopted governance (dependency) |
| Ratification/authority mechanics | adopted lifecycle and review governance territory | ADR-GOV-0101, ADR-GOV-0103 (adopted) |
| Programme governance and closure | separate candidate | ADR-GOV-0106 |
| Governance templates and skills | post-ratification activity | FM-M4-D11-AUTHORITY-01 §8–9 |

# 5. Codifiability Assessment

## 5.0 Codifiability Sufficiency Criterion [ANALYTICAL, stated as proposed governance content]

Per AG-2-04, and following the ADR-GOV-0103-AUTHORITY-01 AD-08 precedent (explicit adoption of the codifiability criterion to avoid ambiguity of status), this draft states its criterion explicitly. A behaviour is admitted to §5.1 only where all four conditions hold:

```text
(a)  repeatedly observed across multiple artefacts and/or tranches
(b)  mechanically checkable — presence/absence verifiable in the record
(c)  consistent with adopted ADR-GOV-0101/0102/0103 governance
(d)  independent of the weakly-evidenced concerns IC-A…IC-E
```

The criterion itself is draft-authored [ANALYTICAL]; if adopted by authority, it becomes governance content in the same manner as the 0103 criterion.

## 5.1 Sufficiently evidenced for codification [OBSERVED basis]

Each candidate satisfies (a)–(d); evidence locators per §8:

1. **Registration with stable identifiers** (§3.2) — 3/3 T1 registers; form-stable across every artefact class. (Basis: 26 registered entries across 3 register artefacts — OQ-0101-01…09, OQ-0102-01…09, OQ-0103-01…08; checkable by register-section presence in each owning draft.)
2. **Register attachment to the owning artefact** (§3.3) — 3/3 registers live in their owning ADRs; attachment treated as an integrity property [INFERRED: from the DR-01 repair behaviour, §3.7]. (Basis: 3/3 registers attached to their owning artefact; 1 recorded repair instance — 0102 DR-01/OQ-0102-09. Thin basis recorded explicitly.)
3. **Persistence and status invariance through the lifecycle** (§3.4) — 26/26 questions ACTIVE through every gate; consistent with adopted 0101 AD-03. (Basis: 26/26 questions ACTIVE at T1 closure; 0 recorded question-status changes across the three T1 cycles; checkable against the owning registers and `ADR-GOV-T1-CLOSURE-01.md`.)
4. **Non-resolution recording in authority acts** (§3.4) — 3/3 authority acts contain open-question disposition sections recording ACTIVE. (Basis: 3/3 authority acts — 0101 §6, 0102 §7, 0103 §6 — each recording entries ACTIVE; checkable by disposition-section presence.)
5. **Carry-by-reference between registers** (§3.6) — observed in 0103 §6; visibility transfers, ownership does not (characterisation correctly split per §3.6). (Basis: 1 carrying register — 0103 §6 — covering 9 questions (7×0101, 2×0102); consolidated at T1 reconciliation §4.1; checkable against the carried-by-reference list.)
6. **Reconciliation and closure recording** (§3.5, §3.8) — preservation and carry-forward are consumed by reference from adopted 0103 AD-07 and are not re-codified here; the admission is the observed recording chain: reconciliation consolidation → non-binding destination annotation → unchanged transfer (OB-8…OB-10). Post-transfer and between-cycle behaviour remains adopted-0101 OQ-0101-06 territory and is not admitted. (Basis: 1/1 reconciliation consolidation — 26 questions, `ADR-GOV-T1-Reconciliation-Report.md` §4.1–§4.4; 1/1 closure transfer — 26/26 unchanged, `ADR-GOV-T1-CLOSURE-01.md` Carry-Forward Record.)
7. **Register-integrity correction behaviour** (§3.7) — bundling detection/split (AM-02) and mapping-defect repair (DR-01) recorded; codified here as *correction behaviour exists and is exercised*, not as a mandated standing validation requirement (that question is carried, §5.2). (Basis: 2 correction instances — AM-02 split (0103, draft-review F-2) and DR-01 repair (0102). Thin basis recorded explicitly.)
8. **Traceability of question records by locator-anchored citation** — consumed from adopted 0102 AD-03 and observed in every register entry's evidence-basis field. (Basis: evidence-basis fields present in all 26 register entries across 3 registers; citation form per adopted 0102 AD-03; checkable by field presence per entry.)

## 5.2 NOT sufficiently evidenced — carried as open questions, not codified

- **Destination selection rules** (NB-4) — zero destination acts in the population; the D11 §6 authority condition binds this review, and the review concludes the evidence does not yet support codification. Carried as OQ-0105-01 and OQ-0105-06.
- **Question closure / disposition acts** (NB-1) — no question has ever closed; no disposition form is observed. Carried as OQ-0105-02.
- **Escalation behaviour** (NB-3) — no escalation instance; authority-adjacent (IC-A/IC-B constrain any escalation design). Carried as OQ-0105-03; escalation mechanics belong to ADR-GOV-0104 territory if ever codified.
- **Ownership transition** (NB-2) — ownership stable in every record; C-06 forbids transfer by implication. Carried as OQ-0105-04.
- **Retroactive inheritance for the 26 questions** — no observed inheritance act; the 26 remain attached to their owning registers (AG-2-05). Carried as OQ-0105-05.
- **Standing register-integrity validation as a mandate** — the correction behaviours (§3.7) are observed; a standing validation requirement is a design step beyond them. Carried within §6 handling notes (TL-03 lineage).
- **Question measurement** (IC-E) — governance measurement is weakly evidenced programme-wide (GG-08); no question metric observed. Carried as OQ-0105-07.
- **Terminal states: closure, ageing, expiry** (NB-1, NB-5) — no observed terminal state. Carried as OQ-0105-08.
- Resolution governance, programme governance, templates, skills — fenced per §4.

# 6. Open Question Register

New questions raised by this draft, one per concern (C-04, AG-2-07). None is resolved by this document.

| ID | Question | Basis | Handling |
|---|---|---|---|
| OQ-0105-01 | What form, if any, should open-question destination-selection rules take, given zero observed destination acts? | NB-4; D11 §6 condition; T1 reconciliation §4.4 (analytical mappings) | Carried; C-07 mappings remain analytical and non-binding until governance determines otherwise |
| OQ-0105-02 | Should a recorded question-closure/disposition act exist, and what form would it take? | NB-1; D6 GG-02…GG-08 L41–51 | Carried; no observed instance of any closure form |
| OQ-0105-03 | Should open-question escalation to authority exist, and what would trigger it? | NB-3; IC-A; IC-B | Carried; authority-adjacent — escalation mechanics, if ever codified, belong to ADR-GOV-0104 territory |
| OQ-0105-04 | Should ownership of a question record be transferable between registers, and by what mechanism? | NB-2; C-06 | Carried; ownership stable across the entire population; no transfer by implication |
| OQ-0105-05 | Does the record governance established here apply retroactively to the 26 inherited questions, and how — without resolving any of them? | Tier D population; C-01; AG-2-05 | Carried; this draft makes no inheritance determination |
| OQ-0105-06 | Where exactly is the boundary between recording a destination (observed) and governing destinations (not observed)? | OB-9 vs NB-4; C-07 | Carried; the distinction is preserved in §3.9 but its governance significance is undetermined |
| OQ-0105-07 | Can open-question measurement (count, age, conformance) be governed, given IC-E? | IC-E; GG-08 | Carried; measurement weakly evidenced programme-wide |
| OQ-0105-08 | Do open-question records have a terminal state — closure, expiry, ageing — or is preservation unbounded? | NB-1; NB-5; §3.11 | Carried; no observed terminal state; unbounded preservation is an observed consequence, not a design commitment |

Carried by reference — adopted-governance open questions consumed, not re-opened, and remaining attached to their owning registers (AG-2-05, C-06): the active registers of `ADR-GOV-0101-draft.md` §6 (OQ-0101-01…09), `ADR-GOV-0102-draft.md` §6 (OQ-0102-01…09) and `ADR-GOV-0103-draft.md` §6 (OQ-0103-01…08), each per its authority act. Total 26 active; consolidated record `ADR-GOV-T1-Reconciliation-Report.md` §4. This draft adds eight questions to the population (34 active upon adoption, subject to authority disposition of the eight).

# 7. Residual Risks Carried

| Risk | Statement | Basis |
|---|---|---|
| Register accumulation [INFERRED] | preservation without disposition means question registers can only grow; 26 inherited + 8 raised here, with no observed bound or pruning mechanism | derived from NB-1, NB-5 (analytical derivation from observed absences) |
| Register-integrity exposure [INFERRED] | mapping defects are observed to occur (DR-01); under accumulation, defect probability and repair cost grow with register size | derived from OB-7; ADR-GOV-0102-DR-01-disposition.md |
| F-06 / FR-02 | verification lapse and discretionary detection — nothing forces integrity or preservation checks to occur | D8 `fm-m4-governance-risk-analysis.md` F-06 (L61), FR-02 (L88) |
| IC-E | governance measurement weakly evidenced — question-register health is unmeasurable under current evidence | D6 GG-08; baseline §5 |
| Structural singularity | single authority–executor pair; the same judgement that maintains registers reviews them | D8 S-02 (L42); §7.1 (L122) |
| External validity | one programme, one authority–executor pair; question-behaviour durability untested beyond T1/T2 | D6 GG-11 (per baseline block GG-09…12, L54–60); D3 §8 |
| Reflexivity [INFERRED] | the primary population (26 questions) was produced by the same governance behaviour this ADR evaluates; circularity limits independent validation of the codified model | analytical derivation from the Tier D population definition |
| Preservation-side asymmetry risk [INFERRED] | codifying only preservation while disposition remains ungoverned may entrench the asymmetry rather than expose it | analytical derivation from §2.3, §3.10 |

# 8. Evidence Traceability

| Content | Evidence locator |
|---|---|
| Registration, attachment, persistence, carry-by-reference, correction behaviour (§3.2–§3.7) | `ADR-GOV-0101-draft.md` §6; `ADR-GOV-0102-draft.md` §6; `ADR-GOV-0103-draft.md` §6; behaviour catalogue `ADR-GOV-T2-shared-understanding.md` §3 (OB-1…OB-7), anchored per `ADR-GOV-T2-evidence-baseline.md` §2 Tier A/B, §4 |
| Authority-act non-resolution recording (§3.4) | ADR-GOV-0101/0102/0103 authority acts, open-question disposition sections; OB-3 |
| Reconciliation consolidation, non-binding destination annotation, closure transfer (§3.5, §3.8, §3.9) | `ADR-GOV-T1-Reconciliation-Report.md` §4.1–§4.4; `ADR-GOV-T1-Closure-Assessment.md` §4; `ADR-GOV-T1-CLOSURE-01.md` Carry-Forward Record; OB-8…OB-10 |
| Absence set: closure, transfer, escalation, destination action, ageing (§3.10) | `ADR-GOV-T2-shared-understanding.md` §4 (NB-1…NB-5); D6 `fm-m4-governance-gap-analysis.md` GG-02…GG-08 (L41–51); baseline §4 |
| 26-question primary population | `ADR-GOV-T2-evidence-baseline.md` §2 Tier D; `ADR-GOV-T1-Reconciliation-Report.md` §4 |
| Analytical record model and its non-normativity (§3.11) | ANALYTICAL — this draft; ordering-constraint derivation per §3.11 (recorded instances cited there) |
| Codifiability criterion (§5.0) | ANALYTICAL per AG-2-04; precedent ADR-GOV-0103-AUTHORITY-01 AD-08 |
| Preservation as adopted dependency (§4) | `ADR-GOV-0103-draft.md` (adopted governance per ADR-GOV-0103-AUTHORITY-01) AD-07; status invariance per `ADR-GOV-0101-draft.md` (adopted governance per ADR-GOV-0101-AUTHORITY-01) AD-03; citation discipline per `ADR-GOV-0102-draft.md` (adopted governance per ADR-GOV-0102-AUTHORITY-01) AD-03 |
| D11 approval and authority condition — limb 1: destination governance | `.fugue/history/governance/FM-M4/FM-M4-D11-AUTHORITY-01.md` §6 (L274–275); §2.1; §3.9; §5.2 |
| D11 authority condition — limb 2: execution responsibilities | `.fugue/history/governance/FM-M4/FM-M4-D11-AUTHORITY-01.md` §6 (L274–275); §2.1; §3.9; §3.10 |
| Risks | D8 `fm-m4-governance-risk-analysis.md` S-02 (L42), F-06 (L61), FR-02 (L88), §7.1 (L122); D6 GG-08 (per baseline block GG-02…08, L41–51), GG-11 (per baseline block GG-09…12, L54–60); IC-E per baseline §5 |

# 9. Boundary Compliance

| Boundary | Status |
|---|---|
| No open question resolved by this draft (C-01, SC-02) | COMPLIANT — §1, §6; all 26 inherited questions remain attached and ACTIVE; no register outside `OQ-0105-*` modified |
| ADR-GOV-0103 AD-07 consumed, not re-determined (C-02) | COMPLIANT — preservation cited as adopted dependency (§4, §8) |
| TL-01 labelling discipline (C-03, AG-2-01) | COMPLIANT — per-part tags throughout §3; mixed sections tagged per class |
| One question per concern (C-04, TL-02, AG-2-02) | COMPLIANT — OQ-0105-01…08 each carry a single concern with its own evidence basis |
| Register and locator integrity (C-05, TL-03, AG-2-03) | COMPLIANT — every register reference and locator verified against the T2 baseline at drafting time; carried-by-reference list cross-checked against the three owning registers |
| Ownership stability, no transfer by implication (C-06, AG-2-05) | COMPLIANT — §3.3, §3.6; the 26 questions remain owned by their originating ADRs |
| Destination mappings analytical and non-binding (C-07) | COMPLIANT — §3.9 records the observed non-binding declaration; no destination rule adopted |
| No ADR-GOV-0104 territory (authority structure, escalation, delegation) | COMPLIANT — escalation fenced (§4, OQ-0105-03) |
| No ADR-GOV-0106 territory (programme governance, closure) | COMPLIANT — §4 |
| No templates, no skills | COMPLIANT — FM-M4-D11-AUTHORITY-01 §8–9 |
| 0101/0102/0103 consumed as adopted governance, never re-adjudicated (SC-03, AG-2-06) | COMPLIANT — dependencies cited per the baseline Tier A citation convention (§8) |
| Codifiability boundary explicit (SC-05, TL-04) | COMPLIANT — criterion stated (§5.0); admitted/deferred sets separated (§5.1/§5.2) |
| Weakly-evidenced concerns visible (IC-A…IC-E) | COMPLIANT — IC-A/IC-B §5.2 (escalation), IC-C §4 (gate/binding forms consumed from adopted 0101), IC-D §4 (between-cycle governance fenced), IC-E §5.2, §7 (OQ-0105-07) |
| FM-M4 and T1 records immutable, cited read-only | COMPLIANT — path + locator citations only |
| ECOS untouched | COMPLIANT |

---

# ADR-GOV-T2 State

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T2

Stage:
T2-D4 — ADR-GOV-0105 Draft

Status:
DRAFT CANDIDATE PRODUCED
(unreviewed)

Governance Dependencies:
ADR-GOV-0101 (adopted)
ADR-GOV-0102 (adopted)
ADR-GOV-0103 (adopted)

Open Question Population:
26 inherited (ACTIVE, unchanged)
+ 8 raised by this draft (OQ-0105-01…08)

Next Stage:
ADR-GOV-0105 Draft Review
```

---

End of ADR-GOV-0105 Draft Candidate