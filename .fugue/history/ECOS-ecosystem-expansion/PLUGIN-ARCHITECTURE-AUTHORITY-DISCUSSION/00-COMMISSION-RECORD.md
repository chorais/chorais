# 00 — COMMISSION RECORD — Plugin Architecture ADR: Authority Discussion Support Round

| Field | Value |
|---|---|
| Record type | Programme-level commissioned work unit — commission record and deliverable index |
| Work unit | Plugin Architecture ADR — Authority Discussion Support Round |
| Status | COMPLETE (2026-10-22) |
| Commissioned by | figurativelycthulhu (Tech Lead) — 2026-10-22 |
| Identifier | None assigned by authority (no AD- ID) — identified by descriptive title. Gap recorded in §4. |
| Programme | ECOS-ecosystem-expansion (branch ECOS) |
| Tranche context | No active tranche. Programme-level work unit, executed post-ECOS-D-closure. |
| Consumes | Plugin Architecture Evidence Preparation Review D1–D12 (`.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/`); AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 (`.fugue/history/governance/AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01_PLUGIN-ARCHITECTURE_PRE-ADR_DECISION_PACK_DISPOSITION.md`) |
| Standing direction | "Do not draft the ADR. Do not propose ADR wording. Do not attempt ratification positions." — honoured throughout. Recommended Directions are executor, evidence-based, non-binding. |

---

## §1 — Commission Summary (full text held in session record; structure below)

**Purpose (verbatim):** *"Apply the full evidence package and authority decision pack and identify where the major architectural decisions remain."* Focus: *"What choices exist? What consequences follow from each? What future ECOS tranches would consume those choices?"*

**Expected output (verbatim):** for each discussion area — *Current Evidence · Architectural Choices · Consequences · Recommended Direction · Questions Requiring Authority.*

**Discussion areas:** 1 Plugin Identity · 2 Capability-Based Dependencies · 3 Resource Declaration · 4 Plugin Provenance · 5 Exposure Model · 6 Trust & Integrity.

**Framing assumption (verbatim):** *"Assume the future ADR will become the long-term Chorais extension protocol."*

## §2 — Method & output discipline

- Every evidential claim carries a locator inherited from D1–D12 (re-verified where cited directly).
- Architectural Choices enumerate the option space (including pre-discarded options, labelled as such) — choosing among them is NOT done here.
- Recommended Direction sections are executor recommendations grounded in recorded evidence and the decision pack's provisional positions; they are non-binding and are not ADR wording.
- Questions Requiring Authority are surfaced, not answered.
- Consequences include the future-ECOS-tranche consumption map requested by the commission.

## §3 — Deliverable index

| File | Content | Status |
|---|---|---|
| `AUTHORITY-DISCUSSION-SUPPORT.md` | The six discussion areas: evidence, choices, consequences, recommended directions, authority questions; plus cross-cutting couplings and sequencing constraints | COMPLETE |

## §4 — Identifier gap note

As with the Evidence Preparation Review commission, this work unit carries no authority-minted identifier and no FM-M2 ID. Descriptive naming is used; no identifier is invented.

## §5 — Successor work units in this directory (post-dating this record)

This commission record covers the Authority Discussion Support Round only. Two successor work units have since populated this directory and the programme record; they are indexed here for traceability, not re-described:

1. **Six Shared Understanding documents** (authority-derived, pre-ADR, non-ratified — Status "Shared Understanding Reached" in each):
   - `PLUGIN-IDENTITY-SHARED-UNDERSTANDING-01.md`
   - `CAPABILITY-VOCABULARY-AND-DEPENDENCIES-SHARED-UNDERSTANDING-01.md`
   - `RESOURCES-AND-EXPOSURE-SHARED-UNDERSTANDING-01.md`
   - `PROVENANCE-TRUST-AND-INTEGRITY-SHARED-UNDERSTANDING-01.md`
   - `RESOLUTION-SELECTION-AND-RUNTIME-ADMISSION-SHARED-UNDERSTANDING-01.md`
   - `CANDIDATE-SETS-AND-QUERY-SURFACES-SHARED-UNDERSTANDING-01.md`
2. **ECOS-E Preparatory Evidence Review** (`.fugue/history/ECOS-ecosystem-expansion/ECOS-E-PREPARATORY-EVIDENCE-REVIEW/`, commission record + D1–D7): code-aware alignment, blast-radius, Chord-impact, ADR-boundary, sequencing and ECOS-E-readiness assessment of the six documents above, executed 2026-10-23/26 under authority chat commission. Its `00-COMMISSION-RECORD.md` is the authoritative index for that work unit.