# ADR-GOV-T2 Shared Understanding
## Open Question Governance

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T2 |
| Document Type | Tranche Shared Understanding |
| Subject | Open Question Governance — pre-drafting understanding |
| Status | COMPLETE |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |

---

# 1. Purpose

This document records the tranche's shared understanding of the open-question governance domain before ADR-GOV-0105 drafting begins. It establishes what is observed, what is analytical, and what is not yet understood — so that drafting proceeds from a common, evidence-disciplined baseline (C-02).

---

# 2. The Gap Being Evaluated

T1 adopted Open Question Preservation (ADR-GOV-0103 AD-07): open questions remain explicitly preserved and transferred through governance artefacts unless separately dispositioned.

T1 explicitly non-adopted Open Question Destination Governance (0102 NA-12; 0103 NA-11). The result is an adopted half-mechanism:

```text
ADOPTED:     questions are preserved, attached, transferred
NOT ADOPTED: where questions go, who governs their resolution,
             how they close, transfer or escalate
```

26 active open questions currently exist under preservation without destination governance. This is the gap T2 evaluates.

---

# 3. Observed Open Question Behaviour (Evidence)

The following behaviours are observed in the T1/FM-M4 population. Each is classified OBSERVED with its evidence basis.

| # | Behaviour | Classification | Evidence |
|---|---|---|---|
| OB-1 | Questions are created during drafting as registered entries with stable identifiers (`OQ-<adr>-<nn>`) | OBSERVED | Three T1 drafts carry register sections; e.g. `ADR-GOV-0101-draft.md` OQ-0101-01…09 |
| OB-2 | Questions are attached to the artefact that produced them | OBSERVED | Each register lives in its owning ADR; T1 reconciliation §4.3 |
| OB-3 | Authority acts record open-question disposition without resolving questions | OBSERVED | 0101/0102/0103 authority acts each contain an open-question disposition section recording entries ACTIVE |
| OB-4 | Questions persist unchanged through the full governance lifecycle | OBSERVED | T1-CLOSURE-01 transferred all 26 unchanged; closure assessment CA-03 |
| OB-5 | Questions carry by reference between ADRs | OBSERVED | ADR-GOV-0103 carries 9 adopted OQs by reference (7 from 0101, 2 from 0102) — reconciliation §4.1 |
| OB-6 | Questions may be bundled and require splitting | OBSERVED | OQ-0103-03 bundled three Tier-3 behaviours; split by AM-02 (draft review F-2) |
| OB-7 | Register-mapping defects occur and require completeness repair | OBSERVED | 0102 DR-01: GG-23 mapped to wrong register; repaired via OQ-0102-09 |
| OB-8 | Questions are consolidated by count, theme, ownership and analytical destination at tranche reconciliation | OBSERVED | T1 reconciliation §4 (26 questions, themes, ownership, destination mapping) |
| OB-9 | Destination mapping is performed analytically and declared non-binding | OBSERVED | T1 reconciliation §4.4; T2 commission C-05 |
| OB-10 | Questions are transferred forward at tranche closure without resolution | OBSERVED | T1-CLOSURE-01 §Carry-Forward Record |

# 4. What Is Not Observed

The following behaviours have no observed instances in the population. Per C-02 they may not be presented as observed, and per the codifiability discipline they cannot be codified from current evidence:

| # | Absent Behaviour | Note |
|---|---|---|
| NB-1 | A question being resolved and closed through a recorded disposition act | No instance exists — every recorded question remains ACTIVE |
| NB-2 | A question transferring ownership between ADRs or registers by governance act | Ownership has always been stable (R4 consistent with observation) |
| NB-3 | A question being escalated to authority as a blocking concern | No escalation instance exists |
| NB-4 | A destination mechanism acting on a question (routing, acceptance, rejection) | The T1 destination mapping was analytical only; no mechanism consumed it |
| NB-5 | Question ageing, expiry or staleness rules | No question has aged beyond one tranche |

This absence is itself evidence: the population demonstrates preservation behaviour strongly, and destination/closure/escalation behaviour not at all. TO-09 hinges on this asymmetry.

---

# 5. Analytical Framing (Not Observed)

The following analytical organisations exist and must remain labelled analytical in any draft (R2, R3):

- The thematic grouping of the 26 questions (T1 reconciliation §4.2)
- The destination mapping to 0104/0105/0106/future-evidence territories (T1 reconciliation §4.4) — analytical, non-binding (R5)
- Any taxonomy of question types, severity or lifecycle states — none exists in evidence and any draft taxonomy is designed, not observed

---

# 6. Key Tension to Carry Into Drafting

The central evidence asymmetry:

```text
Preservation behaviour:     strongly and repeatedly evidenced
Disposition behaviour:      zero observed instances
```

Therefore the evidence supports codifying what already happens (registration, attachment, preservation, transfer, non-resolution-by-omission) and does not support codifying what has never happened (closure, ownership transfer, escalation, destination routing) — except as explicitly proposed governance, clearly distinguished, or as deferred/insufficiently evidenced.

The D11 authority condition binds the review, not the answer: destination governance and execution responsibilities shall be explicitly reviewed. Whether 0105 adopts destination rules, defers them, or records them as uncodifiable is a determination the ADR and its lifecycle must make on evidence.

---

# 7. Pre-Drafting Agreements

The following agreements bind T2 drafting, derived from T1 lessons (TL-01…TL-06) and commission constraints:

| ID | Agreement |
|---|---|
| AG-2-01 | Every behavioural statement in the draft carries an explicit OBSERVED / INFERRED / ANALYTICAL / NOT OBSERVED label (R2; TL-01 check per R3) |
| AG-2-02 | One open question per concern — no bundling (TL-02) |
| AG-2-03 | All register and cross-reference mappings are verified explicitly at drafting time, not left to review (TL-03) |
| AG-2-04 | The codifiability sufficiency criterion is stated explicitly as governance content, per the T1 AD-08 precedent (TL-04) |
| AG-2-05 | The 26 existing OQs are consumed as evidence population and remain attached to their owning ADR registers; no renumbering, no transfer, no resolution (C-01, C-04, R1, R4) |
| AG-2-06 | T1 accepted governance (0101, 0102, 0103) is consumed as dependency — never re-adjudicated (SC-03; TL-06) |
| AG-2-07 | Any new open questions raised by the 0105 draft are registered in the 0105 register (`OQ-0105-*`), one per concern, and do not disturb the 26 (AG-2-05 corollary) |

---

# 8. Open Questions About Open Question Governance

The following are the tranche's own framing questions for the 0105 draft. They are registered here for visibility; formal registration occurs in the draft's own register (AG-2-07):

1. Can destination rules be codified from a population with zero destination acts, or only recorded as proposed/uncodifiable?
2. Is question closure possible without an enacted disposition mechanism — and would creating one exceed current evidence?
3. Does the carry-by-reference behaviour (OB-5) constitute a transfer mechanism, or something weaker?
4. What, if anything, governs the relationship between the 26 inherited questions and the mechanism 0105 establishes?
5. Is question measurement possible given IC-E (governance measurement weakly evidenced)?

These are framing inputs, not determinations. None is resolved here (R1).

---

# 9. Boundary Compliance

- No open question resolved by this document (R1)
- No T1 governance re-adjudicated
- No ownership transfer performed or implied (R4)
- T1 reconciliation destination mapping cited as analytical only (R5)
- FM-M4 and T1 records cited read-only

---

End of Shared Understanding