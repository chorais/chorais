# ADR-GOV-0102-AUTHORITY-01

# Authority Determination

---

# Authority Act Metadata

| Field | Value |
|---------|---------|
| Authority Act | ADR-GOV-0102-AUTHORITY-01 |
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Subject | ADR-GOV-0102 — Governance Artefact Model |
| Decision Type | Authority Determination |
| Status | ENACTED |
| Date | 2026-11-02 |
| Authority Basis | FM-M4-D11-AUTHORITY-01; ADR-GOV Charter; ADR-GOV Programme Record; ADR-GOV-T1 Evidence Baseline |

---

# 1. Purpose

This Authority Determination records the authority disposition of:

```text
ADR-GOV-0102
Governance Artefact Model
```

following completion of:

```text
Draft Review            PASS WITH AMENDMENTS
Amendment Review        AM-01, AM-02, AM-03 ACCEPTED
Amendment Pack          ADR-GOV-0102-AMP-01 EXECUTED
Amendment Verification  ADR-GOV-0102-amendment-verification-01.md — ALL CHECKS PASS
Drift Disposition       ADR-GOV-0102-DR-01-disposition.md — DR-01 ACCEPTED, register-completeness repair executed
Ratification Review     READY FOR AUTHORITY
```

---

# 2. Inputs Considered

Authority has considered:

```text
FM-M4-D11-AUTHORITY-01

ADR-GOV Charter
ADR-GOV Programme Record
ADR-GOV-T1 Tranche Opening Commission
ADR-GOV-T1 Evidence Baseline

ADR-GOV-0102 Draft Candidate (as mutated by AMP-01 and the DR-01 repair)
ADR-GOV-0102-draft-review.md
ADR-GOV-0102-amendment-pack-01.md
ADR-GOV-0102-amendment-verification-01.md
ADR-GOV-0102-DR-01-disposition.md
ADR-GOV-0102-ratification-review.md

ADR-GOV-0101-AUTHORITY-01
ADR-GOV-0101 (adopted governance — lifecycle dependency)

FM-M4 Historical Evidence Population
D3 Governance Pattern Analysis
D4 Governance Primitives Analysis
D5 Governance Model Analysis
D6 Governance Gap Analysis
D9 Governance Institutionalisation Assessment
D10 Governance ADR Programme Recommendation
```

---

# 3. Findings

## AF-01
### A Coherent Artefact Population Exists

Authority finds that the FM-M4 evidence population produced a coherent, recurring set of governance artefacts whose production is recorded across all six trails. Every artefact class required by the tranche commission was produced in the population (D10 §7.2 scope-fit record).

## AF-02
### Artefact Discipline Is Strongly Evidenced

Authority finds that the following artefact behaviours are strongly evidenced (6/6 trails) and suitable for governance adoption:

```text
Role declaration (GP-02, form-invariant)
Locator-anchored citation (GP-03)
Rejection recording (GP-06)
Drift recording with disposition (GP-09)
Register artefacts (GP-07)
Open-question preservation and handoff (GP-39)
```

## AF-03
### The Binding Is Analytical, Not Observed

Authority finds that the artefact–lifecycle binding in ADR-GOV-0102 is an **analytical translation** performed by the draft: the trails recorded artefact production at their own recorded phases (D3 §6), never against the adopted 0101 position set. The draft review's MAJOR finding (F-1) was repaired by AMP-01 AM-01, and the repair held through ratification review. The adopted binding carries its analytical character with it; it shall not be represented as a recorded observation.

## AF-04
### Authority-Artefact Mechanics Are Evidenced; Authority Structure Is Not

Authority finds that the mechanics of authority artefacts — tiered input enumeration (GP-31), act referencing with enactment metadata (GP-30), consumed-baseline lists (GP-32), determination mechanics (GP-28/29/30) — are evidenced 6/6. Authority structure — who may act, delegation, continuity — is **not evidenced** in a single-authority population (GG-04, S-01; IC-A) and remains assigned to ADR-GOV-0104.

## AF-05
### The Identification Gradient Is Observed

Authority finds that artefact identification strength increases monotonically from the commission stage (weakest — chat-direction, no minted identifier, GG-13) to the act stage (strongest — disposition IDs, enactment metadata, GP-30), with entry-stage absence observed once (GG-14) and compensated by commission input verification (GP-12, D6 §3 interaction 4). The gradient inverts the intuitively expected pattern and is load-bearing for entry-stage risk (S-04, S-05).

## AF-06
### Artefact-Form Variations Remain Variations

Authority finds that act form (GG-20), preparation/enactment separation (GG-21), commit-governance form (GG-23) and evidence-honesty form (GG-25) are variant-dependent, with no recorded selection rule for any. No form is determined normative.

## AF-07
### The Register Is Complete Relative to the Draft's Citations

Authority finds that the DR-01 disposition repaired a genuine register-completeness defect: GG-23 was cited by the draft without a register entry. The repair (OQ-0102-09) was corrective, not expansive, and the register now stands at nine entries (OQ-0102-01…09), all carrying their evidence bases intact.

---

# 4. Authority Determination

Authority determines that:

```text
ADR-GOV-0102
Governance Artefact Model

is

ACCEPTED

subject to the limitations recorded within the ADR itself
```

---

# 5. Governance Adoption Scope

The following artefact-model concepts are adopted.

## AD-01
### The Governance Artefact Model

The governance artefact model shall comprise the nine artefact classes recorded in ADR-GOV-0102 §3.1 as an analytical organisation of recorded instances with recorded roles:

```text
Shared-understanding artefacts
Evidence-preparation artefacts
Commission records
Review artefacts
Amendment packages and amendment-verification records
Ratification packages, checklists and ratification records
Authority acts
Programme records
Open-question registers
```

## AD-02
### Role Declaration as Defining Property

An artefact without a declared role is not an instance of this model. Role declaration (GP-02) is adopted as the defining property of a governance artefact.

## AD-03
### Locator-Anchored Citation

Claims shall cite file + locator, with locators re-verified before reuse (GP-03).

## AD-04
### Recording Properties

Rejection recording (GP-06), drift recording with disposition (GP-09), and discipline records (GP-10) are adopted as governing properties of governance artefacts.

## AD-05
### Register Artefacts

Register artefacts (GP-07) and open-question preservation and handoff (GP-39) are adopted as the mechanism by which unresolved concerns remain visible across governance cycles.

## AD-06
### Status Invariance

Governed artefacts preserve status invariance until authority determination, per adopted ADR-GOV-0101 (AD-03). This is inherited, not newly determined.

## AD-07
### Artefact–Lifecycle Binding (Analytical)

The binding between artefact classes and the adopted lifecycle positions is adopted **as an analytical mapping**: production is observed (D3 §6); the position mapping is analytical. No claim of recorded position-level binding is adopted.

## AD-08
### Authority-Artefact Mechanics

The recorded mechanics of authority artefacts — tiered input enumeration (GP-31), act referencing with enactment metadata (GP-30), consumed-baseline lists with consumption loci (GP-32) — are adopted as artefact mechanics only.

## AD-09
### Identification Gradient

The identification gradient is adopted as recorded model content: an observed monotonic pattern from weakest entry identification to strongest act identification, with its recorded consequences carried (S-04, S-05; GG-14; GP-12 compensation). It is adopted as an observation within the model, not as a design requirement.

---

# 6. Explicit Non-Adoptions

Authority explicitly does not adopt the following.

```text
NA-01   Act-form selection rules (GG-20)
NA-02   Record-prepares/act-enacts transition rules (GG-21)
NA-03   Commit-governance form (GG-23 — OQ-0102-09)
NA-04   A normative evidence-honesty form (GG-25 — OQ-0102-05)
NA-05   Commission identifier minting (GG-13 — OQ-0102-03)
NA-06   Commission-artefact absence blocking rules (GG-14 — OQ-0102-04)
NA-07   Object-scale abstraction (AC-02 — OQ-0102-06, deferred toward ADR-GOV-0106)
NA-08   Artefact templates (FM-M4-D11-AUTHORITY-01 §9)
NA-09   Governance measurement (GG-08; IC-E)
NA-10   Authority structure, continuity, delegation (ADR-GOV-0104)
NA-11   Review and challenge behaviour (ADR-GOV-0103)
NA-12   Open-question destination governance (ADR-GOV-0105)
```

These concerns remain unresolved and visible. No adoption occurs by omission.

---

# 7. Open Question Disposition

Authority reviews the ADR-GOV-0102 open-question register.

Authority determines:

```text
OQ-0102-01 through OQ-0102-09
remain active
```

No open question is resolved by this act. All nine remain attached to ADR-GOV-0102.

---

# 8. Residual Risk Disposition

Authority records the following risks as active:

```text
S-04 / S-05        Entry identification weakness
GG-14 recurrence   Entry-stage artefact absence may go uncompensated
FR-05 echo         Variant-dependent forms without selection rules
External validity  One programme, one authority–executor pair, 2026-10-26 → 2026-10-28
Measurement absence  Variation recorded but unmeasured (IC-E)
```

Acceptance of ADR-GOV-0102 does not remove these risks. They remain visible governance concerns.

---

# 9. Relationship to Future ADRs

Authority determines:

```text
ADR-GOV-0102 establishes artefact governance only.
```

The following remain separate governance concerns:

```text
ADR-GOV-0103   Review and Challenge Process
ADR-GOV-0104   Ratification and Authority Model
ADR-GOV-0105   Open Question Governance
ADR-GOV-0106   Programme Governance and Closure
```

No future ADR scope is pre-decided by this act.

---

# 10. Effects

Per GP-15:

```text
Authority Determination → Governance Effect
```

The following effect now occurs:

```text
ADR-GOV-0102
STATUS = ACCEPTED GOVERNANCE
```

subject to the explicit limitations and non-adoptions recorded in this act.

---

# 11. Next Actions

Per authority direction (2026-11-02), the deferral on ADR-GOV-0103 drafting is **RELEASED**.

Authority directs:

```text
ADR-GOV-0103 — Review and Challenge Process
DRAFTING RELEASED
```

as the next ADR-GOV-T1 deliverable (T1-D6).

Authority further directs that:

```text
ADR-GOV-0102 remains available as adopted artefact governance
for the remainder of ADR-GOV-T1.
```

---

# Authority Conclusion

Authority accepts ADR-GOV-0102.

The evidence demonstrates a coherent, recurring, strongly disciplined artefact population suitable for governance adoption. Artefact discipline — role declaration, locator citation, recording properties, registers — is 6/6 evidenced. The binding is adopted as an analytical translation. Authority-artefact mechanics are adopted; authority structure remains fenced to ADR-GOV-0104. All nine open questions and all residual risks remain active and visible.

Accordingly:

```text
ADR-GOV-0102
ACCEPTED
STATUS = GOVERNANCE

ADR-GOV-T1
STATE = OPEN

Next:
ADR-GOV-0103 Drafting (RELEASED)
```

---

End of Authority Determination Act