# ECOS-F ADR Extraction — Deliverable Set

**Created:** 2026-11-11
**Source corpus:** `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/` (F:1–F:12 + Service Nomenclature addendum, 13 documents, ~24k lines)
**Extraction method:** Per-document extraction of every stated position, finding, decision, open question and future concern; cross-document synthesis with final-position precedence (later documents supersede earlier exploratory positions for Engrams, Relationships, Hydration, Placement, Federation, Bridge Lattices, Knowledge Lifecycle and Archive Model).

## Purpose

Identifies and rationalises the architectural decisions that have **already been made** throughout ECOS-F, in preparation for formal ADR authoring for the Lattice Knowledge Fabric. No new architecture is proposed; nothing is optimised; Shared Understanding is not replaced.

## Contents

| File | Output |
|---|---|
| `ECOS-F-01-adr-candidate-register.md` | Output 1 — complete ADR candidate register, grouped by concern area |
| `ECOS-F-02-adr-clustering.md` | Output 2 — merge / split / keep-independent recommendations |
| `ECOS-F-03-adr-dependency-graph.md` | Output 3 — foundational / dependent / optional / future tiers |
| `ECOS-F-04-adr-authoring-backlog.md` | Output 4 — recommended authoring order |
| `ECOS-F-05-architectural-understanding-review.md` | Architectural Understanding review — verification of Outputs 1–4 against F:1–F:12; closes the Architectural Understanding phase (not ECOS-F) |

## Candidate Numbering

Candidate numbers are pre-allocated from **CAND-0115** onward — `ADR-0114` (memory provider capability model) is the highest ratified corpus entry in `docs/adr/`. Numbers in the register follow the recommended authoring order (Output 4). Per the candidate-area rules (`CAND-` prefix, CM-1): numbers are working reservations; actual allocation is re-confirmed against `docs/adr/` at draft time, and no candidate here is an authoritative record. Formal CAND files are authored separately via the `adr-draft` skill.

## Confidence Vocabulary

- **Settled** — stated as a Principle/Finding or recorded in a document's Decisions Register (e.g. "Accepted").
- **Provisional** — stated as a Candidate Structure / Candidate Model / Provisional Position, or tentative ("Tentatively Accepted").
- **Open** — explicitly unresolved Open Question; the position exists but the mechanism does not.
- **Future-Concern** — recorded in a Future Concerns Register; explicitly deferred.

Document-level status informs confidence: F:12 (Operational Model) is "Discovery Complete" with a closure assessment and carries the FINAL positions for knowledge lifecycle and the archive model; F:4 is "In Progress"; F:1–F:11 are Discovery Drafts of varying firmness.

## Extraction Guardrails Applied

- No invented architecture: every register entry traces to source findings by document and section/finding ID.
- Final positions preferred: e.g. Engram participants are polymorphic (F:3.12), understanding inputs include External Context (F:6.3–6.4), "Evolved From" replaces "Merged From" (F:4.13), provenance is preserved *and* minimised (F:11.27 supersedes the absolute-preservation framing of F:11.8), exchange has five modes with the §16/§17/§18/§19 semantics as final, and the F:12 lifecycle/archive positions supersede earlier explorations.
- Supersession notes from each document are carried into the clustering output where they affect ADR boundaries.
