# ADR-GOV-0105 — Draft Review

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T2 |
| Document Type | Draft Review |
| ADR | ADR-GOV-0105 — Open Question Record Governance |
| Status | REVIEW COMPLETE — PASS WITH AMENDMENTS |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |
| Authority Basis | ADR-GOV-0105 Draft Review Commission (RQ-0105-01…10); ADR-GOV-0103-AUTHORITY-01 AD-01 (challenge-before-endorsement) |
| Reviewed Artefact | `ADR-GOV-0105-draft.md` (draft candidate) |
| Review Discipline | The review evaluates; the review does not modify |

---

# 1. Review Summary

ADR-GOV-0105 was challenged against the T2 evidence baseline, the T2 shared understanding, the T1 reconciliation and closure records, the three adopted T1 ADRs, and the 26 active open-question records, under the commission's central question: whether **preservation governance is silently expanded into disposition governance**.

The central determination **survives challenge**. The draft's §3.10 records disposition behaviour as [NOT OBSERVED] with zero claimed instances; §3.11's record model terminates at Transferred with an explicit "no terminal state observed" annotation and is tagged ANALYTICAL and non-normative; §5.2 defers every disposition-family behaviour (destination selection, closure acts, escalation, ownership transfer, terminal states, measurement) to the register rather than codifying it. No section was found that converts preservation behaviour into disposition governance, and no [OBSERVED] claim was found to rest on a disposition event that does not exist.

Evidence accuracy was verified at source: register IDs, authority-act disposition sections, the carried-by-reference list, the DR-01 repair lineage, the AM-02 split lineage, the D11 §6 authority condition, and the D6/D8 locator blocks were all re-checked against filed artefacts during this review (§4). All verified.

Five MINOR findings and three OBSERVATIONS are raised. No MAJOR or CRITICAL finding. The MINOR set is concentrated in labelling precision (one TL-01 per-part defect), adoption-scope clarity against adopted 0103 AD-07, condition-traceability for the second limb of the D11 §6 authority condition, and mechanical checkability of the draft's own codifiability criterion. All are local corrections; none changes the draft's determination.

# 2. Strengths Identified

| # | Strength |
|---|---|
| S-1 | The central asymmetry is preserved structurally, not just rhetorically: §3.9 splits destination recording [OBSERVED] from destination governance [NOT OBSERVED] as separate tagged content, and §3.10 records the entire disposition family as unobserved — the draft cannot drift by accident without a visible tag change |
| S-2 | §3.11 applies the 0101 composition-vs-stage-sequence lesson correctly: the record model is tagged ANALYTICAL, explicitly declared non-normative, and its ordering claims are narrowed to two chronology-backed constraints rather than a state machine |
| S-3 | The codifiability criterion (§5.0) is stated explicitly as proposed governance content per the 0103 AD-08 precedent (AG-2-04), with four checkable conditions — the TL-04 lesson pre-applied |
| S-4 | Register discipline: one question per concern holds across OQ-0105-01…08; the 26 inherited questions are carried by reference with correct owning-register attribution and no renumbering, transfer or resolution (C-01, C-06, AG-2-05 all honoured) |
| S-5 | The D11 §6 authority condition is discharged by review rather than by adoption: the draft evaluates destination governance on evidence and records the insufficiency finding (§5.2, OQ-0105-01/06) instead of inventing a mechanism |
| S-6 | Absence-claims are labelled as absence: §3.2's "no other creation route", §3.5's "nothing beyond transfer", and §3.10's NB-set are all marked as observed absences with their sweep basis, not stated as positive findings |
| S-7 | INFERRED content is correctly split from OBSERVED where it matters most: §3.6 separates reference-carry behaviour (observed) from its mechanism characterisation (inferred) — the 0103 AM-01 distinction pre-applied |
| S-8 | Residual risks include draft-authored derivations (accumulation, integrity exposure under growth, reflexivity) honestly tagged [INFERRED] rather than presented as population findings |

# 3. Findings

## F-1 — MINOR — §3.4 contains analytical alignment content inside an [OBSERVED]-tagged section (Challenge Priority 3 — TL-01 discipline)

§3.4 is tagged [OBSERVED]. Its observed content (authority acts record disposition sections marking ACTIVE; 26/26 questions ACTIVE at closure) is verified. But the sentence "consistent with, and consumed from, the adopted lifecycle property of status invariance (ADR-GOV-0101-AUTHORITY-01 AD-03)" is an **analytical alignment** performed by the draft: AD-03's status invariance was adopted for governed artefact status, and the draft extends the principle to question-record status by analogy. The alignment is defensible as dependency consumption, but it is not itself an observed behaviour, and it sits unlabelled inside an [OBSERVED]-tagged section. The same defect recurs in §5.1 item 2 ("attachment treated as an integrity property by the observed repair behaviour" — an inferential characterisation under an [OBSERVED basis] heading).

This is the 0103 F-1 failure shape at reduced severity: not a wrong class label on a sourced claim, but unlabeled analytical content inside an observed-labelled section. Per the commission's TL-01 instruction ("apply aggressively"), it is a finding.

**Classification: MINOR** — labelling correction; see AM-01.

## F-2 — MINOR — The second limb of the D11 §6 authority condition is not explicitly traced (Challenge Priority 6 — traceability)

The D11 §6 condition reads, verbatim: "Destination governance and execution responsibilities shall be explicitly reviewed." (`FM-M4-D11-AUTHORITY-01.md` L274–275, verified). The draft quotes and discharges the condition in §2.1, and its §3.9/§3.10 content genuinely covers the substance of **execution responsibilities** (no destination mechanism ever acted on a question; no execution role over question records is observed). But the draft never maps the condition's second limb to that content — §3.9/§3.10 are framed under the destination heading, and the §8 traceability table cites the condition only for approval. A reviewer or authority actor tracing the condition's discharge finds the first limb explicitly addressed and the second limb implicit.

**Classification: MINOR** — condition-traceability clarification; see AM-02.

## F-3 — MINOR — §5.1 item 6 overlaps adopted 0103 AD-07 without consuming it by reference (Challenge Priority 9 — dependency consumption)

§5.1 item 6 admits "preservation and carry-forward at reconciliation and closure" as codifiable. Preservation is **already adopted governance**: ADR-GOV-0103-AUTHORITY-01 AD-07 adopts preservation and transfer of open questions through governance artefacts. Item 6 therefore bundles (a) behaviour already adopted (preservation, carry-forward) with (b) genuinely new observed behaviour (reconciliation consolidation, non-binding destination annotation, unchanged transfer recording — OB-8…OB-10, which AD-07's text does not cover). Presenting (a) inside a new codification list risks re-adjudicating adopted governance by inclusion (SC-03, C-02).

Adjacent to this: item 6 touches a tranche boundary, and the draft does not state that **post-transfer / between-cycle** behaviour remains outside item 6's scope (that territory is adopted 0101's OQ-0101-06). The behaviour admitted is the recorded handoff, not between-cycle governance; the distinction is true but unstated.

**Classification: MINOR** — scope clarification; see AM-03.

## F-4 — MINOR — §5.1 lacks a per-item observed-instance basis, leaving criterion condition (a) not mechanically checkable (Challenge Priority 7 — codifiability boundary)

§5.0's criterion demands that admitted behaviour be "repeatedly observed across multiple artefacts and/or tranches" (condition a) and that presence/absence be "mechanically checkable in the record" (condition b). The draft applies its own condition (b) standard to the codified behaviour but not to its own admission decisions: §5.1 states qualitative evidence pointers per item, with no instance counts or artefact-class coverage. Two items are thin and would benefit from explicit instance recording — item 7 (register-integrity correction: two instances, both within T1, across two ADR chains) and item 8 (locator-anchored citation: universal in registers but never frequency-recorded). Without per-item basis, an authority actor cannot run condition (a) as a check; they must re-derive it.

**Classification: MINOR** — mechanical-checkability clarification; see AM-04.

## F-5 — MINOR — §3.11's ordering-constraint citation over-cites its evidence (Challenge Priority 4 — record model)

§3.11 tags its two ordering constraints "[OBSERVED as chronology: Tier B artefact sequence; baseline §2 Tier B]". The T2 baseline's Tier B is a table of artefact **classes and roles**, not a recorded sequence; no filed artefact records a chronology of question-record positions. The constraints themselves are genuinely evidenced — attachment-before-carry and reconciliation-before-closure-transfer both follow from recorded artefact facts (questions are registered inside drafts; the reconciliation report precedes the closure act; transfer is recorded at closure) — but the citation points at an artefact list rather than the recorded instances, and the tag claims OBSERVED where the derivation is analytical from distributed records.

**Classification: MINOR** — evidence-class and locator correction; see AM-05.

## F-6 — OBSERVATION — Register relatedness: OQ-0105-01/OQ-0105-06 and OQ-0105-02/OQ-0105-08

OQ-0105-01 (destination-selection rule form) and OQ-0105-06 (recording vs governing boundary) are separately dispositionable but an authority determination on one materially constrains the other's answer space. Likewise OQ-0105-02 (closure act form) and OQ-0105-08 (terminal state existence): a terminal-state determination partially answers the closure-act question. Neither pair is bundled — each question carries one concern with its own basis (C-04 holds; the 0103 F-5 distinguishing criterion is satisfied, since each pair shares a concern family but not a single dispositionable question). No amendment required. Handling-note acknowledgements of the relationships may be added at amendment if desired.

## F-7 — OBSERVATION — Two block locators are looser than the baseline-verified forms

§8 cites "GG-08 (L48–51 block)" and "GG-11 (L54–60 block)". Both targets were verified during this review: GG-08 sits at the close of the §2.1 absent-gaps table (L41–51) and GG-11 inside the §2.2 weakly-evidenced table (L54–60). The cited blocks contain their targets, so no DR-01-class defect exists — but the baseline's own verified locators (GG-02…08 L41–51; GG-09…12 L54–60) are the canonical forms, and the draft's variants add no precision. No amendment required; optional alignment at amendment.

## F-8 — OBSERVATION — §5.1 item 7's adopted form is ambiguous

The draft admits register-integrity correction behaviour while disclaiming a "mandated standing validation requirement", leaving the adopted form unstated. A precedent exists for the intended shape — 0103 AD-04 adopts the dual-verification pattern "as an observed governance control" with no actor-multiplicity requirement inferred — and item 7 could align to it, or defer the normative-form question to the register. No amendment required; the ambiguity is resolvable at authority disposition without redraft. The per-item basis added by AM-04 will record item 7's thin (2-instance) basis regardless.

# 4. Evidence Challenges

Every load-bearing citation in the draft was re-verified against filed sources during this review. Results:

| Draft claim | Verification | Result |
|---|---|---|
| 3/3 T1 drafts carry `# N. Open Question Register` sections; OQ-0101-01…09, OQ-0102-01…09, OQ-0103-01…08 (§3.2, §6) | Registers verified in `ADR-GOV-0101-draft.md` §6, `ADR-GOV-0102-draft.md` §6, `ADR-GOV-0103-draft.md` §6 | VERIFIED |
| 3/3 authority acts contain open-question disposition sections recording ACTIVE (§3.4) | `ADR-GOV-0101-AUTHORITY-01.md` §6; `ADR-GOV-0102-AUTHORITY-01.md` §7; `ADR-GOV-0103-AUTHORITY-01.md` §6 — all verified | VERIFIED |
| 26/26 questions ACTIVE at T1 closure (§3.4, §3.5) | `ADR-GOV-T1-CLOSURE-01.md` Carry-Forward Record: "26 ACTIVE OPEN QUESTIONS" | VERIFIED |
| 0103 carries 9 questions by reference: 7 from 0101, 2 from 0102 (§3.6) | `ADR-GOV-0103-draft.md` §6 carried-by-reference list: OQ-0101-02/-04/-05/-06/-07/-08/-09 + OQ-0102-05/-06 — exact match | VERIFIED |
| OQ-0103-03 bundling and AM-02 split (§3.7) | `ADR-GOV-0103-draft-review.md` F-2; AM-02 split recommendation verified | VERIFIED |
| DR-01 register-mapping defect and OQ-0102-09 completeness repair (§3.7) | `ADR-GOV-0102-DR-01-disposition.md` exists; OQ-0102-09 handling column references AMP-01 DR-01 | VERIFIED |
| D11 §6 approval + condition wording (§2.1, §8) | `FM-M4-D11-AUTHORITY-01.md` §6, L274–275: "Destination governance and execution responsibilities shall be explicitly reviewed." — verbatim | VERIFIED |
| T1 reconciliation §4.1 count / §4.2 themes / §4.3 ownership / §4.4 analytical destination mapping (§3.8, §3.9, OQ-0105-01) | `ADR-GOV-T1-Reconciliation-Report.md` §4.1–§4.4 — structure verified, §4.4 titled "Destination Mapping (Analytical Only)" | VERIFIED |
| D6 gap locators GG-02…08 (L41–51), GG-09…12 (L54–60) (§3.10, §7, §8) | `fm-m4-governance-gap-analysis.md` — table blocks verified; GG-08 and GG-11 inside cited blocks (F-7) | VERIFIED (two block locators loose) |
| D8 risk locators S-02 L42, F-06 L61, FR-02 L88, §7.1 L122 (§7, §8) | Match T2 baseline §3 verified locators | VERIFIED |
| NB-1…NB-5 absence set (§3.10, §5.2, §7) | `ADR-GOV-T2-shared-understanding.md` §4 — matches | VERIFIED |
| Adopted dependencies AD-03 (0101), AD-03 (0102), AD-07/AD-08 (0103) | Per authority acts and T2 baseline Tier A | VERIFIED |

No unsupported citation was found. No DR-01-class register defect was found. One analytical-alignment and one chronology-tag defect are raised as F-1 and F-5.

# 5. Open Question Assessment

| ID | Genuinely open? | One concern? | Notes |
|---|---|---|---|
| OQ-0105-01 | Yes | Yes | NB-4 basis verified — zero destination acts; no selection-rule conclusion smuggled into §3.9 |
| OQ-0105-02 | Yes | Yes | NB-1 basis verified; no closure-form design implied anywhere in §3 |
| OQ-0105-03 | Yes | Yes | Escalation fenced to 0104 territory in basis and §4; IC-A/IC-B correctly attached |
| OQ-0105-04 | Yes | Yes | C-06 honoured; no transfer mechanism implied by §3.6's characterisation |
| OQ-0105-05 | Yes | Yes | No inheritance determination made; 26 questions explicitly untouched (§6 carried-by-reference) |
| OQ-0105-06 | Yes | Yes | The §3.9 recording/governing split is preserved as observation; the boundary question itself is not pre-answered (F-6 relatedness note) |
| OQ-0105-07 | Yes | Yes | IC-E attached; no metric proposed |
| OQ-0105-08 | Yes | Yes | §3.11 correctly refuses to commit to unbounded preservation as design; question left open (F-6 relatedness note) |

No open question was found to contain a hidden conclusion. No inherited question was re-opened, renumbered, transferred or resolved.

# 6. Boundary Assessment

| Boundary | Status |
|---|---|
| Preservation vs disposition (RQ-0105-01, central) | **HOLDS** — no section converts preservation into disposition governance; §3.10/§5.2/OQ register all hold the line; §3.11 terminates without a terminal state |
| Governance object = records, not answers (RQ-0105-02) | COMPLIANT — §1, §3.1, §4 row 1 fence architectural outcomes; no outcome-governance content found |
| TL-01 labelling (RQ-0105-03) | ONE DEFECT — F-1 (§3.4/§5.1 per-part labelling); otherwise per-part tags correct throughout, including the three hardest mixed sections (§3.6, §3.9, §3.11) |
| Record model non-normativity (RQ-0105-04) | HOLDS — §3.11 ANALYTICAL, non-normative, non-sequenced; one citation-tag defect (F-5) |
| One question per concern (RQ-0105-05, TL-02) | COMPLIANT — OQ-0105-01…08 all single-concern; two relatedness observations (F-6), no bundling |
| Register integrity (RQ-0105-06, TL-03) | COMPLIANT — all register IDs, carried-by-reference attributions, DR-01/AM-02 lineages and condition wording verified at source (§4); two loose block locators (F-7), no broken mapping |
| Codifiability boundary (RQ-0105-07) | HOLDS — all disposition-family behaviour correctly excluded (§5.2); admission set evidence-backed; mechanical-checkability gap raised (F-4) |
| Ownership stability (RQ-0105-08, C-06) | COMPLIANT — no transfer performed or implied anywhere |
| Dependency consumption (RQ-0105-09) | COMPLIANT with one defect — AD-07 consumed as dependency (§4, §8, §9) but §5.1 item 6 overlaps it without consuming by reference (F-3) |
| 0104/0106/architectural fences (RQ-0105-10) | COMPLIANT — escalation fenced (OQ-0105-03), programme governance fenced (§4), no successor scope created |

# 7. Amendment Recommendations

| ID | Finding | Recommendation |
|---|---|---|
| AM-01 | F-1 | In §3.4, re-tag the heading to per-part form — e.g. "## 3.4 Persistence Through the Lifecycle [OBSERVED persistence behaviour; ANALYTICAL alignment to adopted 0101 AD-03]" — so the status-invariance alignment is labelled analytical within the section. In §5.1 item 2, tag "attachment treated as an integrity property" as [INFERRED: from the DR-01 repair behaviour]. Labelling only; no content change |
| AM-02 | F-2 | Add one sentence to §2.1 (or §3.9) explicitly mapping the D11 §6 condition's second limb: the observed facts of §3.9/§3.10 (no destination mechanism ever acted on a question; no execution role over question records observed) constitute the review of execution responsibilities. Add a matching §8 traceability row citing `FM-M4-D11-AUTHORITY-01.md` §6 L274–275. Clarification only |
| AM-03 | F-3 | Reword §5.1 item 6 to consume adopted 0103 AD-07 by reference for preservation/carry-forward (as §4 row 8 already does) and present as new codification only the reconciliation/closure recording chain (OB-8…OB-10). Add one sentence: post-transfer and between-cycle behaviour remains adopted-0101 OQ-0101-06 territory and is not admitted here. Scope clarification only |
| AM-04 | F-4 | Add a per-item observed-instance basis to §5.1 (instance counts and artefact classes, e.g. 3/3 registers; 3/3 authority acts; 26/26 transferred; 2 correction instances across two ADR chains) so criterion condition (a) is mechanically checkable by the criterion's own condition (b) standard. Record item 7's thin basis explicitly |
| AM-05 | F-5 | In §3.11, re-tag the ordering constraints [INFERRED from the recorded artefact chronology] and cite the concrete recorded instances (registration loci in the owning drafts; `ADR-GOV-T1-Reconciliation-Report.md` §4; `ADR-GOV-T1-CLOSURE-01.md` Carry-Forward Record) instead of the Tier B table. Optionally align the §8 GG-08/GG-11 locators to the baseline-verified block forms (F-7) |

F-6, F-7, F-8 require no amendment; F-6/F-8 handling notes and F-7 locator alignment may ride AM-04/AM-05 at the drafter's discretion.

# 8. Draft Readiness Assessment

```text
Central determination (RQ-0105-01):
    PRESERVED — no preservation→disposition drift found

Evidence accuracy:
    VERIFIED — all load-bearing citations match filed
    sources; no DR-01-class defect

Observed/inferred/analytical discipline:
    ONE DEFECT — F-1 (per-part labelling in §3.4/§5.1)

Record model discipline:
    HOLDS — §3.11 analytical and non-normative;
    one citation-tag defect (F-5)

Dependency consumption:
    ONE DEFECT — F-3 (§5.1 item 6 vs adopted AD-07)

Register integrity:
    CLEAN — IDs, lineages, condition wording verified;
    two loose block locators (F-7)

Codifiability boundary:
    HOLDS — exclusions correct; checkability gap (F-4)
```

READINESS VERDICT:

```text
ADR-GOV-0105 Draft Review
    PASS WITH AMENDMENTS
```

Justification: the draft's central determination — preservation governance codifiable, disposition governance not codifiable from current evidence — survives the highest-priority challenge intact, and the evidence base verifies clean at source, including every register ID, lineage, and the verbatim D11 §6 condition. The five MINOR findings are all local corrections (two labelling, two scope/checkability clarifications, one condition-traceability addition); none alters the determination, the record model, the register, or any boundary. The draft is ready for amendment review upon disposition of AM-01…AM-05.

---

# ADR-GOV-T2 State

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T2

Stage:
ADR-GOV-0105 Draft Review — COMPLETE

Findings:
F-1 MINOR (per-part labelling, §3.4/§5.1)
F-2 MINOR (D11 §6 second-limb traceability)
F-3 MINOR (§5.1 item 6 vs adopted AD-07)
F-4 MINOR (per-item instance basis, §5.1)
F-5 MINOR (§3.11 chronology tag/citation)
F-6…F-8 OBSERVATION (no amendment required)

Verdict:
PASS WITH AMENDMENTS (AM-01…AM-05)

Next Stage:
Amendment Disposition (awaiting commission)
```

---

End of ADR-GOV-0105 Draft Review