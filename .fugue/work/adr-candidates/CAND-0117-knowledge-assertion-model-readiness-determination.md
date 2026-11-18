**Candidate:** CAND-0117 — Knowledge Assertion Model
**Determination Type:** ADR Readiness Determination (adr-determine)
**Determined:** 2026-11-11
**Path Used:** A — quality only (No DECOR Assessment Present.)
**Inputs Consumed (by reference):**
  - Candidate ADR: `CAND-0117-knowledge-assertion-model.md`
  - Quality Assessment: `CAND-0117-knowledge-assertion-model-quality-review.md` (49/50, PASS, DR-01 PASS)
  - Ratified Foundation: `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md`
  - Supporting: ECOS-F extraction package (ECOS-F-01…05)

---

# Readiness Determination — CAND-0117

## Output Contract Fields

| Field | Content |
|---|---|
| Candidate | CAND-0117 — Knowledge Assertion Model |
| Path Used | **A** (quality only) |
| DECOR Status | No DECOR Assessment Present. |
| Quality Result | **PASS (Strong ADR)** — 49/50; DR-01 **PASS**; anti-patterns AP-01…AP-10 **none found**; no Critical or Major findings (two Minor, three Observations) |
| Readiness Recommendation | **READY** |

## Rationale

**Why READY.** Top-band quality (49/50) with DR-01 passed and zero anti-patterns. The two Minor findings are traceability/bookkeeping items with recorded remediation paths (F-1: anchor Determination 5's boundary ruling to F3-D3 at next touch; F-2: resolve the confidence-semantics attribution during CAND-0118 authoring) — the quality review itself recorded *Required Actions: None*. No re-drafting, re-analysis or boundary rework is required.

**What is missing.** Nothing material.

**What must change to remain on this path.** Nothing for determination. R-1 and R-2 should be applied at their natural touch points (next revision / CAND-0118 authoring).

## Determination Questions (commission D-01…D-06)

### D-01 Assertion Sufficiency — Sufficient without further foundational clarification

All five commissioned elements are established at decision grade: **Definition** (Determination 1 — smallest authoritative unit, single subject-verb-object concern, six origin classes); **Atomicity** (Determination 1 — one concern, no compound bundling); **Canonicality** (Determination 2 — exist once, One Assertion/Many Interpretations, the four prevented failure modes, invalidation-and-recompute); **Self-Containment** (Determination 4 — reference/embedding rule, service-mediated linkage); **Global Addressability** (Determination 4 — globally authoritative mesh objects, authorship/authority/stewardship/ownership separated per F:10.4). Nothing further is needed to author downstream ADRs.

### D-02 ADR-0115 Refinement Compliance — Compliant

Verified against every ADR-0115 definition the commission names:

- **Assertion** — restated per F1-D3/ADR-0115 Determination 2, unchanged in meaning.
- **Fact** — restated per F1-D5 (Assertion + Fact Status, not a separate object); the ladder is explicitly reserved to CAND-0118. Consistent.
- **Knowledge** — "not dependent upon Relationships" preserved (Determination 1, F:1 §12). Consistent.
- **Relationship** — the Lattice/Synaptic split (F:2.7) and independent lifecycle (F:2.11, F3-D4) are cited, not restated; formation/classification/confidence routed to Synaptic. Consistent.
- **Engram** — F:2.13's derive-not-replace position ratified verbatim; participation service-mediated. Consistent.
- **Perspective** — Registry Artefact, interprets rather than duplicates (ADR-0115 Determination 3); the interpretation model builds on this without altering it. Consistent.
- **Understanding** — process, never artefact (ADR-0115 Determination 2); the Assertion is not its output. Consistent.

The ADR adds one boundary ruling (reference vs embedding) that ADR-0115 deliberately left open — this is refinement, not redefinition, and is anchored to both source positions it reconciles.

### D-03 Dependency Readiness — All five successors may author against it

- **Fact Status Handoff → CAND-0118.** Ready. Fact Status, Canonical Confidence, Evidence and Behaviour fields are ratified as structure with Lattice ownership; CAND-0118 attaches ladder semantics, status-assignment governance (F1-OQ3) and behaviour profiles without redefining responsibilities. The F-2 confidence-semantics attribution is resolved during this authoring by design.
- **Relationship Handoff → CAND-0119.** Ready. The boundary table routes formation, classification, confidence, strength, decay and contradiction to Synaptic; Derived From and Supersedes are identified as the promotion-pipeline consumption points; support-as-structure is routed to Relationships. CAND-0119 needs no clarification from 0117 beyond what is written.
- **Engram Handoff → CAND-0123.** Ready. The derive-not-replace principle is ratified; "Referenced By Engrams" is deliberately not a stored field; participation is service-mediated — exactly the contract CAND-0123 authors against.
- **Understanding Handoff → CAND-0124.** Ready. The process/artefact boundary is respected; Understanding's output (the Engram) and the Assertion's independence from it are both fixed; CAND-0124 consumes this without needing more.
- **Perspective Handoff → CAND-0122** (authoring alignment, per the backlog pair). Ready. Perspective Interpretations and Perspective Confidence Profiles are hosted fields with the recompute mechanism explicitly reserved to CAND-0122.

### D-04 Boundary Integrity — Clean; no architectural leakage

Verified across all nine leak categories the commission names: fact governance (field ratified, semantics reserved), relationship lifecycle/classification/confidence (routed to Synaptic), engram structure (excluded), understanding behaviour (excluded), collection models (membership explicitly not an assertion field; reference-vs-membership distinction drawn), discovery models (excluded), implementation design (twice disclaimed). The quality review's Q-09 assessed each category individually: no leakage found.

### D-05 Assertion Ownership Integrity — Clear and aligned

All six information areas the commission names are owned by **Lattice**, aligned with ADR-0115's stewardship table (Lattice owns Assertions, Knowledge Lifecycle, Authority, Provenance, Fact Status, Knowledge Classification): Assertions (Lattice), Evidence (Lattice, refined by CAND-0118 evidence requirements), Authority (Lattice, refined by CAND-0126), Provenance (Lattice, refined by CAND-0126), Interpretation (hosted by Lattice; the interpretation layer is CAND-0122's), Metadata (Lattice, non-normative extension point). No ownership is ambiguous or shared without a named refinement path.

### D-06 Architectural Completeness — Complete

All five questions are answerable from CAND-0117 alone: *What is a Knowledge Assertion?* (Determination 1) · *Why is it canonical?* (Determination 2, with the four prevented failure modes) · *What information does it carry?* (Determination 3 table) · *What does it own?* (nothing beyond its concerns — the table plus the reference/embedding rule) · *What does it not own?* (Determination 6's six-part boundary table and Non-Goals). DR-01 PASS corroborates this: the decision is reconstructable from the record alone.

## Findings Review (impact on readiness)

| Severity | Count | Impact |
|---|---|---|
| Critical | 0 | — |
| Major | 0 | — |
| Minor | 2 (F-1 traceability anchor; F-2 confidence attribution) | None on readiness; remediation paths recorded with natural touch points |
| Observations | 3 (F-3…F-5) | Guidance only |

## Dependency Assessment

**Confirmed — CAND-0117 may serve as the authoritative assertion record for subsequent ADRs.** CAND-0118 (Fact Status & Behaviour) and CAND-0119 (Relationship Model) — the two ADRs the commission names for immediate proceed — may author against it now: both have ratified attachment points (fields and boundary routings respectively), and both hand-offs were validated at D-03. The remaining Wave 2–4 candidates (0122, 0123, 0124) are equally unblocked.

## Disposition Recommendation

**Recommend Ratification.**

Justification: architecture sound (49/50 PASS, DR-01 PASS), dependencies satisfied (all five successor hand-offs validated), boundaries clean (zero leakage across nine categories), quality passed with no Critical/Major findings, and no blocking findings exist. Category B was considered and rejected: neither Minor finding constitutes a mandatory correction, required amendment or blocking editorial action — both have recorded remediation at natural touch points, and the quality review recorded *Required Actions: None*. The conservative-preference rule is therefore not triggered.

## Promotion Readiness

**Suitable for promotion** from `.fugue/work/adr-candidates/` to `docs/adr/`, **subject to external authority and numbering validation** — with one numbering matter the authority must confirm:

- **Corpus numbering.** The highest ratified corpus ADR is ADR-0115, so the next free corpus number is **ADR-0116** — matching the commission's promotion target. Candidate numbering (CAND-0117) follows the reviewed backlog's authoring order and is a working reservation, per the backlog's numbering discipline (ECOS-F-04, note 5: candidate numbers are re-confirmed against `docs/adr/` at draft time).
- **Divergence consequence.** Promoting CAND-0117 as ADR-0116 creates a permanent candidate/corpus number offset: the optional-track candidate CAND-0116 (Declaration, Storage and Execution Independence — not yet drafted) would take corpus number ADR-0117 if later ratified. This is consistent with ratification-order corpus numbering, but the authority should confirm it accepts the offset rather than holding ADR-0116 for the optional candidate.
- **Promotion-time applications.** Apply R-1 (anchor Determination 5's boundary ruling to F3-D3) during the promotion touch, as with ADR-0115's authorised editorial correction; record disposition and evidence basis per the corpus header pattern.

Promotion is an external authority act and is not performed by this determination.

---

*Readiness-determination sidecar per CM-3/DN-3, retained beside the candidate. No candidate or review artefact was modified. This determination is advisory; authority remains external.*
