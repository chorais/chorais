# ECOS-F Architectural Understanding Review — ADR Extraction Verification

**Date:** 2026-11-11
**Scope:** Verification of the four ADR-extraction deliverables against the complete ECOS-F Shared Understanding corpus (F:1–F:12 + Service Nomenclature addendum). This review **closes the Architectural Understanding phase only. It does not close ECOS-F.**

---

## 1. Review Method

Eight independent read-only review passes, each auditing a partition of the source corpus in full against all four deliverables:

| Review | Source documents |
|---|---|
| R1 | F:1 Knowledge Ontology + Service Nomenclature & Stewardship Model |
| R2 | F:2 Knowledge Foundations |
| R3 | F:3 Synaptic Model |
| R4 | F:4 Perspective Model + F:5 Engram Model |
| R5 | F:6 Understanding Model + F:7 Governance Model |
| R6 | F:8 Collection Model + F:9 Discovery Model |
| R7 | F:10 Distributed Fabric Model |
| R8 | F:11 Knowledge Exchange Model + F:12 Operational Model |

Each pass checked six criteria: omissions, misrepresentation, misclustering, stewardship boundaries, confidence classification, and supersession handling. The extraction mandate (no invented architecture; open questions assigned to parent ADRs are not separate ADRs; final/later positions take precedence) was applied as the review baseline.

## 2. Verdict Matrix

| Source | Omissions | Misrepresentation | Misclustering | Stewardship | Confidence | Supersession |
|---|---|---|---|---|---|---|
| F:1 + N:1–3 | Minor only | ACCURATE | ACCURATE | ACCURATE | ACCURATE | ACCURATE |
| F:2 | Minor only | Minor only | ACCURATE | ACCURATE | Minor only | ACCURATE |
| F:3 | ACCURATE | Minor only | ACCURATE | ACCURATE | ACCURATE | Minor only |
| F:4 + F:5 | Minor only | Minor only | ACCURATE | ACCURATE | Minor only | ACCURATE |
| F:6 + F:7 | Minor only | Minor only | ACCURATE | ACCURATE | Minor only | ACCURATE |
| F:8 + F:9 | **1 Material**, minors | Minor only | ACCURATE | ACCURATE | ACCURATE | ACCURATE |
| F:10 | Minor only | Minor only | ACCURATE | ACCURATE | ACCURATE | ACCURATE |
| F:11 + F:12 | Minor only | Minor only | ACCURATE | ACCURATE | ACCURATE | ACCURATE |

**Overall:** every accepted decision register (F1-D1–D5, F3-D1–D10, F8-D1–D10, F:7-D1, F:12 final positions), every load-bearing principle, and every stewardship attribution in the corpus is represented faithfully across the four deliverables. No architectural concern was invented, no decision was distorted, no cluster contradicts the corpus's own framing, and no concept is assigned to the wrong steward. The defects found are completeness and cross-reference hygiene issues concentrated at the edges (future-concern register coverage, citation precision, dropped qualifiers).

## 3. Issues Found and Dispositions

### Material (1)

| Issue | Source | Disposition |
|---|---|---|
| Collection-level Stewardship concept absent from CAND-0128 (F:8 Addendum A: Collection Owner / Collection Curator / Knowledge Steward; stewardship ≠ governance) | F:8 Addendum A | **Corrected** — added to CAND-0128's decision summary |

### Minor — corrected (all applied)

- CAND-0123 dependency misreferenced CAND-0141 (Bridge Lattices) for preservation → corrected to CAND-0144. *(found independently by R4 and R8)*
- F7-OQ6–OQ8 overstated as "explicitly deferred to the GOV programme" (only OQ1–OQ5 carry the explicit deferral) → restated per source.
- F3-D8 rendering dropped "Relationship Preference" → restored.
- Future-Concern table double-assigned F:3 A.2/A.9 (simultaneously future and resolve-within-CAND-0119) and mis-scoped A.3 → table re-scoped to F3-FC1/A.1 governance framework; Output 4 note corrected to "A.1–A.2, A.4–A.7, A.9".
- CAND-0116 confidence implied Chord declaration-language positioning is Settled; source hedges it as "potential long-term direction" → restated.
- F:10.14 "Synaptic *should* support distributed deployment; no centralised service is *required*" was rendered as "must / no centralised service" → strength and polarity restored.
- CAND-0137 attributed "pipeline internals" to F10-OQ3 (which covers deployment model only) → corrected.
- Output 3 recorded a circular blocking dependency 0135 ↔ 0136 → resolved (0136→0135 blocking; 0135→0136 alignment; co-authored Wave 8).
- Output 2 §2.4 attributed the execution-flow taxonomy to F:6; its source is F4-OQ2 → citation corrected.
- Output 2 §2.16 titled "archive" although F:12.6's archive model lands in CAND-0144; Dark Tier glossed as "terminal lifecycle state" → retitled and glossed correctly (Delete terminates in a Dark Tier record).
- Output 2 §3 disposition-table citation inconsistencies (hydration finding range; exchange §14/§18 boundary; relationship-aggregates dual labelling) → aligned.
- F:11.24 second half dropped ("subscriptions imply neither ownership nor visibility") → restored.
- Output 4 said "eight waves" (says ten) and scheduled the CAND-0121/0143-0144 interplay as "late-wave 8" (Operations is Wave 10) → corrected.
- Missing future concerns restored: F2 (Additional Lattice Output Representations), F5-FC4/FC5/FC6, F6-FC1/FC3/FC4/FC6/FC7, F7-FC5, F8-FC1/FC2/FC5/FC6, F10-FC1/FC7/FC11, F11-FC2/FC4/FC8–FC12, F12-FC4.
- Missing decisions/principles restored: F:2.6 perspective-interpretation invalidation on assertion change (CAND-0117); F:1.9 engram divergence / Engram Conflict ≠ Assertion Conflict (CAND-0123); F:4.8/F:4.11 engram unpacking semantics (CAND-0123); F:6 §11 Understanding Governance purpose (CAND-0124); F:2.10 Chord candidate-artefact list (optional Chord entry); F:2-OQ1 Lattice regenerability (routed to CAND-0144); F:9 §2 "Discovery is not…" boundary (CAND-0130); F:9 §15 Weighted Decay noted (CAND-0131); F:10.9 discovery-mechanism exclusivity prohibition and capability-advertisement independence (CAND-0135); F:10.10/§16 fabric-capability optimisation invariant (CAND-0136); F:12 §2 "Preserve Understanding Where Practical" (CAND-0143); F:1.8/F:1.10 engram-relationship rationale (CAND-0119); F:3 A.6 bounded by F:12 Tier-1 must-persist (CAND-0119); F12-OQ2 reassigned to CAND-0121; N:1 Preservation Catalogues and F:1 §14 Knowledge ≠ Memory added (CAND-0115/CAND-0144).

### Minor — accepted with note (no correction warranted)

- CAND-0122/CAND-0123 "Settled" buckets include Provisionally Accepted / Candidate-Finding items from F:4 (In Progress) and F:5 (Discovery Draft) → a confidence-calibration clause was added to CAND-0122; authors should treat F:4/F:5-derived positions as settled-at-interview and re-affirm at ADR draft time.
- F:3 §3 engine-identity framing carries a Provisional Position marker → noted in CAND-0119.
- CAND-0130 user-namespace storage phrasing → corrected per F:9 §20 (see above).

### Notes recorded for authoring time (not register defects)

- Lens/Perspective changes must remain separately versioned/governed within the merged CAND-0122 (F:4.15/F:4.20) — recorded in Output 2 §2.5.
- F:9 §15 Weighted Decay vs Addendum decay modes to be reconciled during CAND-0131 authoring — recorded in the register.
- F12-OQ1 (perspective-specific confidence) originates in F:12 but is knowledge/understanding-modelling in nature; revisit its parent at draft time.
- Example taxonomies intentionally omitted from register entries (challenge reasons/outcomes, governance authority sources, Abyss analogy, provider governance-responsibility detail) — load-bearing principles are present; authors should return to source for enumerations.
- Iceberg preservation superseding F:2.7's provisional Lattice archival ownership added to the Output 2 supersession ledger.

## 4. Post-Review State

All corrections above have been applied to the four deliverables in place. The corrected deliverable set is:

- `ECOS-F-01-adr-candidate-register.md` — 23 numbered candidates, CAND-0115–0145, with corrected cross-references and restored findings/future concerns
- `ECOS-F-02-adr-clustering.md` — 20 cluster dispositions + supersession ledger (10 entries)
- `ECOS-F-03-adr-dependency-graph.md` — four-tier structure, no dependency cycles
- `ECOS-F-04-adr-authoring-backlog.md` — ten-wave authoring order

## 5. Phase Closure

**The Architectural Understanding phase is CLOSED.** The extracted architectural understanding derived from F:1–F:12 is confirmed to be an accurate, complete (at decision grade), correctly clustered and correctly stewarded representation of the ECOS-F Shared Understanding series, and is fit to serve as the sole input basis for formal ADR authoring (Output 4, Wave 1 = CAND-0115).

**ECOS-F itself remains open.** Nothing in this review closes, ratifies or supersedes any ECOS-F interview, document or tranche; the Shared Understanding series remains the authoritative record, and all candidate numbers remain working reservations pending re-confirmation against `docs/adr/` at draft time.
