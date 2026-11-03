# ADR-GOV-0102 DR-01 Authority Disposition

---

# Disposition Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | ADR-GOV-T1 |
| Disposition Record | ADR-GOV-0102-DR-01-disposition.md |
| Subject | DR-01 — GG-23 register-mapping defect in ADR-GOV-0102 draft (§5.2) |
| Origin | ADR-GOV-0102-amendment-pack-01.md §4 (referred to authority) |
| Decision Type | Authority Disposition — Register-Completeness Repair |
| Status | ENACTED |
| Date | 2026-11-02 |

---

# 1. Finding Accepted

DR-01 is **ACCEPTED** as recorded: the §5.2 commit-governance (GG-23) bullet carried an incorrect register mapping in the pre-amendment draft (it referenced the commission-identification question), and GG-23 had no register entry. The defect predates ADR-GOV-0102-AMP-01 and was not detected by the draft review.

---

# 2. Authority Determination

Authority determines that:

1. DR-01 is accepted as a recorded drift finding.
2. The correct repair is a **register-completeness repair**, not a content amendment: GG-23 receives its own dedicated open-question register entry.
3. A new register entry **OQ-0102-09** (commit-governance form question) is authorised for addition to the ADR-GOV-0102 register.
4. The §5.2 DR-01 drift annotation is replaced by the corrected register mapping, retaining a traceability note to AMP-01 DR-01.
5. No other content of the draft is altered by this repair. The codifiability boundary is unchanged: GG-23 remains carried as an open question, not codified.

---

# 3. Repair Scope

| Locus | Mutation |
|---|---|
| Draft §5.2 GG-23 bullet | DR-01 annotation → `Carried as OQ-0102-09` with traceability note to the DR-01 disposition and AMP-01 DR-01 |
| Draft §6 register | New entry OQ-0102-09 — commit-governance form question (basis: GG-23; D6 §2.4); handling: Carried, cross-trail inconsistency, no selection rule observed |

Non-mutations: register entries OQ-0102-01…08 unchanged; §9 boundary table unchanged (IC-D OQ-0102-08, IC-E OQ-0102-07 unaffected); status field remains `DRAFT — CANDIDATE FOR REVIEW` (GP-16).

---

# 4. Evidence Note

The question's substantive basis is GG-23 (D6 §2.4) and the recorded cross-trail inconsistency (0101 pending post-act vs in-act authorisation 0102–0106). AMP-01 DR-01 is cited as repair provenance, not as population evidence. The repair adds no new evidence to the baseline.

---

# 5. Effect

```text
ADR-GOV-0102 register
ENTRIES = 9 (OQ-0102-01 … OQ-0102-09)

DR-01
STATUS = DISPOSED (ACCEPTED; repair executed)

GG-23
STATUS = CARRIED AS OQ-0102-09
```

---

End of Disposition Record