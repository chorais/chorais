# ADR-GOV-0102 Amendment Pack 01

---

# Amendment Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Amendment Pack | ADR-GOV-0102-AMP-01 |
| Subject | ADR-GOV-0102 — Governance Artefact Model (Draft Candidate) |
| Basis | ADR-GOV-0102-draft-review.md — verdict PASS WITH AMENDMENTS |
| Authority Basis | Amendment acceptance AM-01…AM-03 accepted by authority direction (2026-11-02 session) |
| Status | EXECUTED — WITH ONE RECORDED DRIFT (DR-01) REFERRED TO AUTHORITY |
| Mutation Discipline | Status invariance maintained (GP-16) — document status remains Draft Candidate |

---

# 1. Purpose

This amendment package records the disposition and execution of the three amendments produced by the ADR-GOV-0102 Draft Review. All three were accepted by authority direction. None is substantive: all are labelling, citation-anchoring, or register-integrity repairs.

---

# 2. Amendment Dispositions

| Amendment | Finding | Class | Disposition | Target |
|---|---|---|---|---|
| AM-01 | F-1 — §3.2 binding table labelled `[OBSERVED bindings]`; mapping is analytical translation | MAJOR | ACCEPTED | Draft §3.2 (heading, intro, table header); §5.1 bullet |
| AM-02 | F-2 — evidence-preparation row carries GP-01 behaviour frequency as class-production frequency | MINOR | ACCEPTED | Draft §3.1 row |
| AM-03 | F-3 — OQ-0102-03 double-barrelled | MINOR | ACCEPTED (split option) | Draft §6 register; cross-references §3.5, §3.7, §3.8, §5.2 |

Rejected amendments: none. Deferred amendments: none.

---

# 3. Executed Mutations

## AM-01 — §3.2 relabel and translation declaration

- Heading changed to `[OBSERVED production, ANALYTICAL binding to adopted positions]`.
- One sentence added to the intro: the class→position mapping is an analytical translation performed by this draft; the trails recorded artefact production at their own recorded phases (D3 §6), never against 0101's position set; both schemes describe the same recorded production sequence.
- Table header annotation changed from `[OBSERVED: D3 §6; D5 §4.2 bindings]` to `[production OBSERVED: D3 §6; position mapping ANALYTICAL]` — within AM-01's relabel scope.
- §5.1 bullet aligned: "The artefact–lifecycle binding as an analytical translation of the recorded per-trail production inventories into the adopted 0101 position vocabulary."

## AM-02 — Evidence-preparation row re-anchored

- §3.1 row citation changed from "6/6 trails (GP-01 evidence-first, 6/6); FM-M4 Programme Record §6" to: "GP-01 evidence-first behaviour (6/6); evidence tables embedded in trail artefacts; standalone catalogue/inventory artefacts recorded at FM-M4 programme level (FM-M4 Programme Record §6)". "6/6 trails" is no longer carried as a standalone-artefact production frequency.

## AM-03 — Open-question register split and renumbering

- OQ-0102-03 split into two entries:
  - **OQ-0102-03** — Should commissions carry minted identifiers? (GG-13; S-04, S-05)
  - **OQ-0102-04** — Should commission-artefact absence block lifecycle entry? (GG-14; S-04, S-05; one recorded instance, 0106, compensated by GP-12)
- Subsequent entries renumbered: evidence-honesty 04→05; object scales 05→06; measurement 06→07; completeness 07→08. Register now holds eight entries.
- Cross-references updated: §3.5 (04→05); §3.7 GG-14 bullet (03→04); §3.8 (05→06); §5.2 commission-identification bullet (now cites OQ-0102-03, OQ-0102-04); §5.2 evidence-honesty (04→05); §5.2 programme-object (05→06); §5.2 measurement (06→07).
- §3.6 references to OQ-0102-01/02 are unchanged (no renumbering impact).

---

# 4. Recorded Drift — DR-01 (referred to authority; NOT resolved by this pack)

**Discovery (GP-09 discipline):** During AM-03 execution mapping, the following pre-existing defect was identified in the draft as reviewed — it predates this pack and was not detected by the draft review:

> §5.2's commit-governance bullet (GG-23 — 0101 pending post-act vs in-act commit authorisation) carried the cross-reference "Carried as OQ-0102-03 (with commission identification, below)". OQ-0102-03 covered commission identification (GG-13/GG-14), not commit governance. The mapping was incorrect, and GG-23 has no register entry of its own.

**Disposition taken by this pack (recorded, not resolved):**

- The bullet's incorrect reference has been replaced with an explicit drift-recording annotation: `[DRIFT RECORDED — AMP-01 DR-01: this bullet's register mapping was incorrect in the pre-amendment draft (it referenced the commission-identification question); correct register mapping pending authority disposition.]`
- No new register entry was created — that would exceed the accepted amendment scope.
- The defect is referred to authority for disposition. Recommended option: add a dedicated register entry for GG-23 commit-governance form (e.g. OQ-0102-09) by authority direction, restoring a clean cross-reference.

This pack does not resolve, reframe, or silently repair GG-23's governance content (R6: constraint visibility).

---

# 5. Non-Mutations

| Content | Reason |
|---|---|
| Decision content (§3 substance beyond declared loci) | No finding required substantive change |
| Codifiability split (§5.1/§5.2) | Review confirmed RQ-0102-08 clean |
| Residual risks (§7) | Review confirmed sound |
| Evidence Traceability (§8) | No OQ references; no change required |
| Document status field | Status invariance (GP-16) — remains Draft Candidate |
| Register entries OQ-0102-01/02 | Unaffected by the split |

---

# 6. Evidence Impact Assessment

- No new evidence was introduced by any amendment. AM-01 and AM-02 re-label or re-anchor existing citations; AM-03 restructures the register without changing any question's evidence basis.
- Baseline re-validation required: confirm no citation now resolves to an unadmitted source, and that the renumbered register preserves all seven original questions (now eight entries) with their bases intact.

---

# 7. Verification Requirement

Per the observed lifecycle (GP-21/22/24) and the dual-verification discipline (GG-31 precedent):

1. **Amendment-loci verification (GP-22)** — each mutation applied at its declared locus and only there; renumbering complete and consistent across all cross-references.
2. **Structural verification (GP-21/24)** — document structure intact; no non-mutation altered; register integrity (8 entries, all questions preserved); baseline re-validation.

Verification record: `ADR-GOV-0102-amendment-verification-01.md`.

---

# ADR-GOV-T1 State

```text
ADR-GOV
STATE = OPEN

Tranche:
ADR-GOV-T1

Stage:
T1 — ADR-GOV-0102 Amendment Cycle

Amendment Pack:
ADR-GOV-0102-AMP-01
EXECUTED (with DR-01 recorded, referred to authority)

Verification:
PENDING

Constraint:
ADR-GOV-0103 drafting deferred until
ADR-GOV-0102 reaches READY FOR AUTHORITY
(authority direction, 2026-11-02 session)
```

---

End of Amendment Pack