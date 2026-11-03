# ADR-GOV-0103 — Amendment Verification 01 [Verification Artefact]

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | Amendment Application Verification |
| ADR | ADR-GOV-0103 — Review and Challenge Process |
| Subject Artefact | `ADR-GOV-0103-draft.md` (as mutated by AMP-01) |
| Status | COMPLETE — ALL AMENDMENTS VERIFIED APPLIED |
| Record Class | Programme Record |
| Classification | Constitutional |
| Verification Basis | `ADR-GOV-0103-amendment-pack-01.md` (9 executed loci); `ADR-GOV-0103-draft-review.md` (AM-01…AM-04) |
| Discipline | Per-amendment application verification at recorded loci (GP-22); structural verification after mutation (GP-21); baseline re-validation after mutation (GP-24) |

---

# 1. Per-Amendment Application Verification

Each amendment individually evidenced as applied, at its recorded locus.

## AM-01 — Evidence-class relabelling (3 loci) — VERIFIED

| Locus | Expected | Observed | Result |
|---|---|---|---|
| §3.6 heading | Independence facts OBSERVED / characterisation INFERRED in heading | Confirmed at L114: `[OBSERVED; independence facts OBSERVED, characterisation INFERRED]` | APPLIED |
| §3.6 body | Observed facts tagged `[OBSERVED: D8 S-02]`; characterisation tagged `[INFERRED: D8 S-07]`; OQ-0103-02 reference preserved | Confirmed at L118: both tags present; OQ-0103-02 reference intact; content otherwise preserved | APPLIED |
| §5.1 GP-23 bullet | Observed facts and inferred characterisation separately tagged | Confirmed: "observed facts (same-role execution, S-02 [OBSERVED]) and inferred characterisation (act-relative, not actor-relative — S-07 [INFERRED])" | APPLIED |

Negative check: no occurrence of the pre-amendment tag `[OBSERVED: D8 S-07]` remains; no occurrence of the pre-amendment §3.6 heading remains. Under-application: none. Over-application: none (no untagged restatement of the characterisation exists elsewhere — the §7 risk-table framing was assessed acceptable at draft review and was intentionally not mutated).

## AM-02 — Register split (3 loci) — VERIFIED

| Locus | Expected | Observed | Result |
|---|---|---|---|
| §6 OQ-0103-03 | Narrowed to zero-drift recording (GP-27) with AM-02 provenance | Confirmed at register: single-behaviour question; handling records "narrowed to a single behaviour per AM-02 (ADR-GOV-0103-draft-review.md F-2)" | APPLIED |
| §6 appended rows | OQ-0103-07 (GP-38) and OQ-0103-08 (GP-42) appended after OQ-0103-06, no renumbering | Confirmed: both rows present in numeric order; each carries GG-09/D4 Tier 3 basis, 2/6 (0105–0106) handling, split provenance per AM-02 | APPLIED |
| §5.2 Tier-3 bullet | Carriage references updated to the three split entries | Confirmed: "Carried as OQ-0103-03 (zero-drift recording), OQ-0103-07 (verdict non-duplication) and OQ-0103-08 (cross-trail pattern invocation), split per AM-02" | APPLIED |

Negative check: the pre-amendment triple-behaviour OQ-0103-03 text does not occur anywhere; OQ-0103-07 and OQ-0103-08 occur exactly twice each (register row + §5.2 reference) — no orphaned or duplicate references. Register numbering is sequential 01–08 with no gaps and no duplicates.

## AM-03 — Locator correction (2 loci) — VERIFIED

| Locus | Expected | Observed | Result |
|---|---|---|---|
| §8 entry-adjacent row | `D8 S-06 (L46)` | Confirmed | APPLIED |
| §8 reviewer-singularity row | `S-07 (L47)` | Confirmed | APPLIED |

Negative check: no `S-06 (L47)` and no `S-07 (L48)` remain. Corrected locators re-verified against the filed source (`fm-m4-governance-risk-analysis.md`): S-06 at L46, S-07 at L47 — both now exact.

## AM-04 — Codifiability criterion (2 loci) — VERIFIED

| Locus | Expected | Observed | Result |
|---|---|---|---|
| §5.1 admission criterion | Criterion inserted after the heading, labelled ANALYTICAL per AM-04 | Confirmed: "[ANALYTICAL, stated per AM-04]: a behaviour is admitted where it is recorded in at least four of six trails with continuous presence after first appearance (or effective full coverage when catalogue and application records are combined)" | APPLIED |
| §5.1 GP-25 bullet | Trail-coverage qualification added | Confirmed: "(GP-25, 4/6 — recorded 0103–0106, absent from the 0101–0102 formative trails)" | APPLIED |

---

# 2. Structural Verification After Mutation (GP-21)

| Check | Result |
|---|---|
| Numbering integrity (§3, §5, §6, §8 headings and register IDs) | INTACT — no renumbering occurred; register IDs sequential 01–08 |
| Duplicate content | NONE — OQ-0103-03's former triple-behaviour content exists nowhere in duplicate |
| Cross-references | RESOLVE — every §3/§4/§5 OQ reference resolves to the §6 register or the carried-by-reference list post-split; OQ-0103-07/-08 referenced in §5.2 and defined in §6 |
| Coherence | HELD — the §5.1 admission criterion is consistent with §5.1's actual contents (all admitted items ≥4/6 with post-introduction continuity or effective full coverage; all 2/6 items in §5.2) |
| Style fidelity | HELD — mutations match the document's table, label and register conventions |
| Minimal-diff discipline (GP-45) | HELD — lettered insertion (two register rows) and localised corrections only; no renumbering, no rewriting outside the nine loci, no deletion |

---

# 3. Baseline Re-Validation After Mutation (GP-24)

The mutated draft was re-checked against the ratified baseline for contradictions:

| Baseline element | Result |
|---|---|
| Adopted `ADR-GOV-0101-draft.md` register (OQ-0101-01…09) | UNTOUCHED — no adopted open question re-opened or altered; §6 carried-by-reference list intact |
| Adopted `ADR-GOV-0102-draft.md` register (OQ-0102-01…09) | UNTOUCHED — OQ-0102-05/-06 carriage intact |
| Adopted 0101 lifecycle positions (§3.2 binding) | UNTOUCHED — binding table unmutated |
| Evidence baseline (IC-A…IC-E visibility) | PRESERVED — §3.7, §4, §7 visibility unmutated |
| D8 source locators | CONSISTENT — corrected locators now exact against the filed source |
| AG-02 discipline | STRENGTHENED — the §3.6/§5.1 relabelling removes the tranche's recurring observed/inferred labelling defect; the new §5.1 criterion is explicitly labelled ANALYTICAL |

No contradiction with any ratified or adopted artefact was introduced by AMP-01.

---

# 4. Verification Result

```text
ADR-GOV-0103 AMP-01
APPLICATION VERIFICATION = COMPLETE

AM-01  APPLIED (3/3 loci verified)
AM-02  APPLIED (3/3 loci verified)
AM-03  APPLIED (2/2 loci verified)
AM-04  APPLIED (2/2 loci verified)

Drift:      NONE DETECTED (zero-drift result recorded)
Collateral: NONE
Under-application: NONE
Over-application: NONE
Baseline contradictions: NONE
```

Per GP-16 (status invariance): `ADR-GOV-0103-draft.md` remains **DRAFT — CANDIDATE FOR REVIEW** in status; the mutations amend content, not governed status. Status changes only at authority determination.

---

# ADR-GOV-T1 State

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T1

Stage:
T1-D7 — ADR-GOV-0103 Amendment Cycle

Status:
AMP-01 EXECUTED AND VERIFIED
(9 loci, 4 amendments, zero drift)

Next:
Ratification Review (independent second sweep)
```

---

End of ADR-GOV-0103 Amendment Verification 01