# ADR-GOV-0103 — Amendment Pack 01 [Amendment Artefact]

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Document Type | Amendment Pack |
| ADR | ADR-GOV-0103 — Review and Challenge Process |
| Subject Artefact | `ADR-GOV-0103-draft.md` |
| Status | EXECUTED — VERIFICATION PENDING |
| Record Class | Programme Record |
| Classification | Constitutional |
| Disposition Authority | User direction (authority), this session — AM-01…AM-04 all ACCEPT |
| Findings Basis | `ADR-GOV-0103-draft-review.md` (draft review verdict: PASS WITH AMENDMENTS) |
| Mutation Discipline | Minimal-diff (GP-45): lettered insertion or localised correction; no renumbering, no rewriting, no silent deletion |

---

# 1. Amendment Dispositions

| ID | Finding | Disposition |
|---|---|---|
| AM-01 | F-1 — §3.6/§5.1 [OBSERVED] tag on the INFERRED act-relative independence characterisation | **ACCEPTED** |
| AM-02 | F-2 — OQ-0103-03 bundles three independently-dispositionable Tier-3 behaviours | **ACCEPTED** |
| AM-03 | F-3 — §8 locator off-by-one (D8 S-06, S-07) | **ACCEPTED** |
| AM-04 | F-4 — §5.1 sufficiency criterion unstated; GP-25 trail-coverage unqualified | **ACCEPTED** |

No amendment was rejected, deferred or modified by the disposition direction.

---

# 2. Executed Mutations

Nine mutation loci were executed against `ADR-GOV-0103-draft.md`. Each is individually located per GP-22.

## AM-01 — Evidence-class relabelling (labelling only; no content change)

| Locus | Mutation |
|---|---|
| §3.6 heading | `[OBSERVED; independence character recorded]` → `[OBSERVED; independence facts OBSERVED, characterisation INFERRED]` |
| §3.6 body | The single tagged sentence was split into observed facts and derived characterisation: observed facts re-tagged `[OBSERVED: D8 S-02]` (same-role execution; the record never claims actor-relative independence); the act-relative characterisation re-tagged `[INFERRED: D8 S-07]`. The sentence "This draft adopts no independence form" replaces the equivalent prior clause. OQ-0103-02 reference preserved unchanged |
| §5.1 bullet (GP-23 entry) | "recorded exactly (act-relative, not actor-relative — S-07)" → "recorded — observed facts (same-role execution, S-02 [OBSERVED]) and inferred characterisation (act-relative, not actor-relative — S-07 [INFERRED])" |

## AM-02 — Register split (append-only; no renumbering)

| Locus | Mutation |
|---|---|
| §6 register, OQ-0103-03 row | Narrowed to a single behaviour: zero-drift recording as a verification result (GP-27). Handling updated: "2/6 (0105–0106); first appears at the standalone act; narrowed to a single behaviour per AM-02 (ADR-GOV-0103-draft-review.md F-2)" |
| §6 register, after OQ-0103-06 | Two rows appended (lettered insertion at register end, preserving numeric order): **OQ-0103-07** (verdict non-duplication, GP-38) and **OQ-0103-08** (cross-trail pattern invocation as a review method, GP-42), each with GG-09/D4 Tier 3 basis, 2/6 handling, and split provenance per AM-02 |
| §5.2 Tier-3 bullet | Carriage reference updated from OQ-0103-03 alone to the three split entries (OQ-0103-03/-07/-08), with split provenance noted |

## AM-03 — Locator correction (two characters)

| Locus | Mutation |
|---|---|
| §8, entry-adjacent verification row | `D8 S-06 (L47)` → `D8 S-06 (L46)` |
| §8, reviewer-singularity row | `S-07 (L48)` → `S-07 (L47)` |

## AM-04 — Codifiability criterion (one insertion, one qualification)

| Locus | Mutation |
|---|---|
| §5.1, after heading | Admission criterion inserted and labelled `[ANALYTICAL, stated per AM-04]`: admission at ≥4/6 recorded trails with continuous presence after first appearance (or effective full coverage combining catalogue and application records); 2/6 behaviours remain observed variation (§5.2). The label preserves AG-02 discipline — the criterion is this draft's analytical instrument, not an observed population artefact |
| §5.1, GP-25 bullet | Qualified: "(GP-25, 4/6 — recorded 0103–0106, absent from the 0101–0102 formative trails)" |

---

# 3. Drift Recording (GP-20)

No drift was discovered during execution. All mutation loci matched the amendment-pack plan; no collateral mutation, no under-application and no over-application were observed at execution time. Formal verification is recorded separately in `ADR-GOV-0103-amendment-verification-01.md`.

No DR-class defect (cross-reference or mapping defect of the 0102 DR-01 shape) was encountered during the execution mapping.

---

# 4. Boundary Preservation During Mutation

- OQ-0101-01…09 and OQ-0102-01…09 (adopted registers): untouched — GP-39 register invariance holds for adopted governance.
- §6 carried-by-reference list: untouched.
- §4 non-decisions, §9 boundary table: untouched.
- §7 residual risks: untouched (F-1's §7 framing was assessed acceptable at draft review).
- No content outside the nine loci was modified.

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
AMP-01 EXECUTED
(9 loci, 4 amendments, all dispositions ACCEPT)

Next:
Amendment Verification 01
```

---

End of ADR-GOV-0103 Amendment Pack 01