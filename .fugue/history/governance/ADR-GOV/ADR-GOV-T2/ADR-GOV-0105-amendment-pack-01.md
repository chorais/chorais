# ADR-GOV-0105 — Amendment Pack 01

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T2 |
| Document Type | Amendment Pack |
| ADR | ADR-GOV-0105 — Open Question Record Governance |
| Status | APPROVED SET — APPLIED TO DRAFT |
| Record Class | Programme Record |
| Classification | Constitutional |
| Discipline | Governance |
| Authority Basis | ADR-GOV-0105 Draft Review (PASS WITH AMENDMENTS); ADR-GOV-0105 Amendment Disposition 01 (AM-01…AM-05 all ACCEPT); ADR-GOV-0105 Amendment Pack 01 Commission |
| Target Artefact | `ADR-GOV-0105-draft.md` |
| Application Discipline | Minimal-diff (AR-01, GP-45 lineage); corrective, not a redraft |

---

# 1. Purpose

This pack defines, applies and records the accepted amendment set for ADR-GOV-0105. The amendment cycle is corrective: it repairs labelling, traceability, scope clarity and checkability defects identified at draft review. It introduces no additional governance content and makes no additional determinations.

Constraints honoured (per commission):

```text
AR-01  minimal-diff — only amendment-required text mutates
AR-02  central determination unchanged
AR-03  register untouched — no resolution, transfer,
       renumbering, merge, split or new question
AR-04  adopted governance consumed, never re-adjudicated
       (0103 AD-07 consumed by reference per AM-03)
AR-05  evidence-class discipline preserved (§3.4, §3.11, §5.1)
```

# 2. Amendment Set Summary

| Amendment | Finding | Disposition | Mutation Loci |
|---|---|---|---|
| AM-01 | F-1 | ACCEPT | §3.4 heading; §5.1 item 2 |
| AM-02 | F-2 | ACCEPT | §2.1 (append); §8 (condition rows) |
| AM-03 | F-3 | ACCEPT | §5.1 item 6 |
| AM-04 | F-4 | ACCEPT | §5.1 items 1–8 (inline basis) |
| AM-05 | F-5 (+F-7 optional) | ACCEPT | §3.11 (ordering-constraint sentence); §7 external-validity locator; §8 risks locator |

---

# 3. AM-01 — Per-Part Labelling Correction

**Finding:** F-1 — analytical alignment content (status-invariance alignment to adopted 0101 AD-03) inside an [OBSERVED]-tagged section; inferential characterisation under an [OBSERVED basis] heading (§5.1 item 2).

**Disposition:** ACCEPT (Amendment Disposition 01).

**Mutation loci:** §3.4 heading; §5.1 item 2.

**Change description:**
1. §3.4 heading re-tagged to per-part form: `[OBSERVED persistence behaviour; ANALYTICAL alignment to adopted 0101 AD-03]` — the alignment is named analytical at the heading level.
2. §5.1 item 2's "attachment treated as an integrity property" characterisation tagged `[INFERRED: from the DR-01 repair behaviour, §3.7]`.

**Content change:** none — labelling only.

**Expected verification test (V-06):** §3.4 heading carries both class tags; no unlabeled alignment or inference remains inside observed-tagged content at the two loci.

# 4. AM-02 — D11 §6 Condition Traceability (Both Limbs)

**Finding:** F-2 — the D11 §6 condition ("Destination governance and execution responsibilities shall be explicitly reviewed.") is substantively covered by §3.9/§3.10 but its second limb is never explicitly traced.

**Disposition:** ACCEPT.

**Mutation loci:** §2.1 (append sentence); §8 (replace the single condition row with two limb rows).

**Change description:**
1. §2.1 gains one sentence explicitly mapping both limbs: destination governance reviewed on §3.9/§5.2 evidence; execution responsibilities reviewed on §3.9/§3.10 evidence.
2. §8's condition row splits into two rows citing the condition verbatim locus (`FM-M4-D11-AUTHORITY-01.md` §6 L274–275) and the discharging sections.

**Content change:** traceability only — no new governance, no destination governance created.

**Expected verification test (V-04):** both limbs traceable from condition verbatim locus through §2.1 to discharging sections; §5.2 exclusions unchanged.

# 5. AM-03 — §5.1 Item 6 Scope Repair (AD-07 Consumed by Reference)

**Finding:** F-3 — item 6 bundles already-adopted preservation behaviour (0103 AD-07) with genuinely new reconciliation/closure recording behaviour, risking re-adjudication by inclusion.

**Disposition:** ACCEPT.

**Mutation loci:** §5.1 item 6.

**Change description:** item 6 is retitled "Reconciliation and closure recording" and reworded to:
- consume preservation and carry-forward **by reference** from adopted 0103 AD-07 (dependency consumption, not re-codification — AR-04);
- admit as new codification only the observed recording chain: reconciliation consolidation → non-binding destination annotation → unchanged transfer (OB-8…OB-10);
- state explicitly that post-transfer and between-cycle behaviour remains adopted-0101 OQ-0101-06 territory and is not admitted.

**Content change:** scope clarification of one admission item. The central determination is untouched (AR-02).

**Expected verification test (V-05):** item 6 consumes AD-07 by reference; no preservation behaviour is restated as a new determination; between-cycle exclusion stated.

# 6. AM-04 — Per-Item Observed-Instance Basis

**Finding:** F-4 — §5.1 lacks per-item instance basis, leaving criterion condition (a) not mechanically checkable by the criterion's own condition (b) standard.

**Disposition:** ACCEPT.

**Mutation loci:** §5.1 items 1–8 (inline `(Basis: …)` appended per item).

**Change description:** each admission item gains an inline, evidence-linked, mechanically checkable basis:

| Item | Basis recorded |
|---|---|
| 1 Registration | 26 registered entries across 3 register artefacts |
| 2 Attachment | 3/3 registers in-owning-artefact; 1 repair instance (0102 DR-01) — **thin basis recorded** |
| 3 Persistence | 26/26 ACTIVE at T1 closure; 0 recorded question-status changes |
| 4 Non-resolution recording | 3/3 authority acts (0101 §6, 0102 §7, 0103 §6) |
| 5 Carry-by-reference | 1 carrying register (0103 §6) covering 9 questions; consolidated at T1 reconciliation §4.1 |
| 6 Reconciliation/closure recording | 1/1 consolidation (26 questions, §4.1–§4.4); 1/1 closure transfer (26/26 unchanged) |
| 7 Register-integrity correction | 2 instances (0103 AM-02 split; 0102 DR-01 repair) — **thin basis recorded** |
| 8 Locator-anchored citation | evidence-basis fields in all 26 register entries; form per adopted 0102 AD-03 |

**Content change:** checkability only — no admission added or removed.

**Expected verification test (V-09):** every §5.1 item carries a countable, traceable basis; both thin-basis items explicitly marked.

# 7. AM-05 — Chronology Classification and Citation Repair

**Finding:** F-5 — §3.11's ordering constraints tagged `[OBSERVED as chronology]` against a citation (Tier B table) that is not a sequence record.

**Disposition:** ACCEPT.

**Mutation loci:** §3.11 (ordering-constraint sentence); §7 external-validity locator; §8 risks locator (optional F-7 alignment).

**Change description:**
1. §3.11's constraints re-tagged `[INFERRED from the recorded artefact chronology]` with concrete recorded instances cited (registration loci in owning drafts; T1 reconciliation §4; T1-CLOSURE-01 Carry-Forward Record) instead of the abstract artefact table.
2. §7 and §8 locators aligned to the baseline-verified block forms (GG-08 per block GG-02…08 L41–51; GG-11 per block GG-09…12 L54–60) — F-7 rides this amendment.

**Content change:** classification and citation repair only; the non-normativity of §3.11 is unchanged.

**Expected verification test (V-06/V-02):** no `[OBSERVED as chronology` label remains; concrete instance citations present; no `L48–51` locator remains.

---

# 8. Non-Goals Honoured

- No redraft; no restructuring of unrelated sections (AR-01).
- No change to the central determination (AR-02).
- No register mutation of any kind (AR-03) — OQ-0105-01…08 and the 26 inherited questions untouched.
- No adopted governance re-adjudicated (AR-04).
- No new governance content or determinations.

---

# ADR-GOV-T2 State

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T2

Stage:
ADR-GOV-0105 Amendment Pack 01 — DEFINED AND APPLIED

Next Stage:
Amendment Verification 01
```

---

End of ADR-GOV-0105 Amendment Pack 01