# Registry Design Note: Future Alignment Register

Status: Mutable design baseline (ECOS-C:6 D7) — classification only; awaiting authority acceptance
Directive: ECOS-C:6 — Semantic Resolution Foundation Architecture & ADR Formation
Evidence base: ECOS-C:5 §4.12 FS-5 (twenty-entry register, AD-accepted) + ECOS-C:6 directive special-investigation themes
Rule: Classification of ownership fit only. No item is commissioned, approved, scheduled, or recommended for execution by this register. Disposition authority for every row belongs elsewhere (DECOR routing, charter evaluation, or a future authority act).

---

## 1) Purpose

The ECOS-C:6 directive requires a formal register for findings that (a) do not belong in current ECOS-C scope, (b) are not implementation work, and (c) require future programme consideration. Classes: **Future ECOS / Future RC / Future GOV / Future DX / Unassigned**.

**Current-ECOS items are out of register scope.** Opportunities classed Current ECOS by ECOS-C:5 §4.12 (the C-2 K.5-Q3 envelope-exit provenance remainder — DECOR Routed Items row 1, authorisation-in-waiting per C-R7; and the posture-bounding unknowns U-C1-1/2/3, U-C1A-2, U-C1B-1, U-C2-1/2/3/4, U-C3-1/2/4, U-C4-1/2) remain recorded in DECOR and the ECOS-C records. They are **not** re-routed or duplicated into this register.

## 2) Register

| # | Opportunity | Class | Basis |
|---|---|---|---|
| 1 | `chord/lowering/inheritance_sanity.py` retirement (standing RETIRE CANDIDATE) | **Future GOV Candidate** | DECOR Routed Items row 2 — successor consumption only; no retirement/archive/code-modification authority granted; retirement is an authority act; RET-1 preservation doctrine (Copy → Verify → Archive → Then Retire; preserved path `archive/retired/chord/lowering/inheritance_sanity.py`) applies if ever elected |
| 2 | `registry query` production usage share (U-C3-3) | **Future RC Candidate** | ECOS-C:3 §7 — operator-surface measurement/characterisation; no measurement instrument exists or is proposed |
| 3 | O8 discovery-model completion residual — one model across all six domains; blueprint referent absent; extension instances unknown | **Future ECOS Candidate** | O8 is "Cross-tranche; anchored in ECOS-C consolidation" (completion model §2 L30); ECOS-C anchors the consolidation; residual completion is programme-level, recorded not commissioned |
| 4 | Blueprint-domain referent (U-C5-1) | **Unassigned** | AD-ECOS-C-5 row 2: Blueprint Status = Undefined Domain Concept, pending future authority interpretation; executor definition obligation rejected; no follow-on activity authorised from this finding. Context (recorded, not resolved): ADR-0064/0065/0069 document blueprint concepts with zero code referents |
| 5 | P-5 upgrade chain + P-8 minor-chord expander (RETAIN PENDING) | **Future DX Candidate** | Recorded DX Programme routing (ECOS-B reconciliation rows 3–4; charter §7; DECOR Routed Items row 3) restated — not re-routed |
| 6 | NATOS envelope alignment (architectural relationship between resolution architecture and the NATOS envelope family) | **Unassigned** | ECOS-C:6 directive special-investigation theme: "The NATOs relationship may be discussed architecturally. No envelope implementation is in scope. No schema implementation is in scope. No runtime modification is in scope." No recorded programme classification exists for future envelope work; alignment classification reserved to authority |

## 3) Special-treatment note

The register contains **no cognition re-platform/generalisation/re-location candidates** — per the directive Cognition Protection Rule and VT-5, none may be created from this evidence base, and none was found independently (ECOS-C:5 FS-2: zero modification candidates).

## 4) Relationship to other baselines

- Tranche-frame consumption of ECOS-C foundations (ECOS-D/E/F/G/H) is recorded in [`ecos-resolution-alignment-guide.md`](./ecos-resolution-alignment-guide.md) — that guide classifies consumption of *existing findings*, while this register records *future opportunities*; neither commissions work.
- FS-4/FS-5 classifications in `ECOS-C-5-O3-POSTURE-ASSESSMENT-FUTURE-SCOPE-CLASSIFICATION.md` §4.11–4.12 remain the AD-accepted classification of record; this register restates the future-class rows and adds directive-theme rows 4 and 6 without amending any FS-5 classification.

---

*Mutable baseline — ECOS-C:6 D7. Classification only; no commissioning. Every row's disposition authority belongs elsewhere.*