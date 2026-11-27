# ECOS-F:8:2 — D-2 Discovery Surface Classification Report

> Work unit: **ECOS-F:8:2** — Discovery Candidate-Set Consumption.
> Commission: **AUTHORITY-ECOS-F-8-2-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-2-commission-authority-act.md`; EFFECTUAL UPON
> ISSUE). Tranche: ECOS-F:8. Date: 2026-11-27.
>
> **CONSUMPTION/SPECIFICATION RECORD — IMPLEMENTS NO CODE.** This report
> creates no discovery runtime and no discovery grammar, touches no
> surface in the Lattice estate, and amends no doctrine. Every touched
> surface is classified **before use** (AC-8-2-6) under the binding
> ECOS-CON-DIS-01 §4 D2 discipline.

---

## 1. Discipline applied (binding, verbatim basis)

ECOS-CON-DIS-01 §4 D2
(`../POST-7-RESTART/ECOS-CON-DIS-01.md`, L52):

> Classification discipline for successor charters: any work touching
> discovery must first classify every touched surface against ADR-0156's
> layer model using this record's vocabulary ("registry-side discovery
> substrate" vs "discovery layer under ADR-0156"), and must not extend
> `internal/discovery` into ADR-0156 layer semantics without a fresh
> commission tracing to D-CON-1.

Consumed also through :8:0 D-5 §2.3 (L90–97), which carries the same
discipline into ECOS-F:8. This report applies that vocabulary to every
surface this work package touches — at specification level; no code
surface is entered or modified.

## 2. Touched surfaces — classified before use (AC-8-2-6)

| # | Surface | Locator | Classification (ECOS-CON-DIS-01 vocabulary) | Confidence | Basis | :8:2 consumption posture |
|---|---|---|---|---|---|---|
| S-1 | `internal/discovery` (Lattice) | ECOS-F:6 records; Tranche-6 directory | **Registry-side discovery substrate** — compatible with the ADR-0156 discovery layer's prohibitions (produces candidates; does not grant) | HIGH (behavioural) | ECOS-CON-DIS-01 §3 (Discovery Never Grants enforced at ECOS-F:6; no grant paths) | Consumed read-only as candidate producer; **not extended** into ADR-0156 layer semantics |
| S-2 | Estate candidate-set contract | ADR-0156 D-3 E-1 recorded conformance posture (`docs/adr/ADR-0156-…md` L282–290) | **Discovery layer output-class payload** (candidate set contract, specification-level) | HIGH (corpus) | "The estate's candidate-set contract is the recorded conformance posture (E-1); no change is authorised" | Consumed as specification; zero change authorised or made |
| S-3 | `internal/query` (Lattice) | ECOS-F:6:3 records | **Query layer — distinct from discovery** under ADR-0156's separation; compatible (Query Never Grants) | HIGH (behavioural) | ECOS-CON-DIS-01 §3; CP-3 certification; M-4 | **Not consumed by :8:2**; untouched; no query semantics consumed |
| S-4 | Registry Seam | `/Users/calum.shaw-mackay/dev/lattice/internal/registryseam/seam.go` | **Resolution machinery — outside the discovery/query vocabulary collision**; not a discovery surface | HIGH (certified) | D-REAL-LAT-13 (certified); register.yaml `registry_seam` declaration (L43–69) | Consumed as the sole resolution point (M6-7, path P-5); exact-designation evidence read-only |
| S-5 | Canonical Contract Register, Revision 14 | `/Users/calum.shaw-mackay/dev/lattice/contracts/register.yaml` (L29 `revision: 14`; changelog L43–69) | **Register authority — not a discovery surface** | HIGH (certified) | AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 (Revision 14 confirmed governing baseline; RC-1 CLOSED) | Consumed read-only; compatibility evidence for C-3 |
| S-6 | Understanding Artefact class specification surfaces | :8:1 D-1 (record class), D-2 (references R-C1..R-C6), D-3 (provenance carriage), D-4 (admission contract), D-6 (invariants, I-D boundary group) | **Consumer-side specification surfaces — not discovery surfaces** | HIGH (realised :8:1; approved baseline :8:0 D-8) | AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01 lineage | Consumed unchanged; :8:2 adds the consumption side only |
| S-7 | Understanding Event execution scope | :8:0 D-8 §2 lifecycle (Production → Admission → Durable → Use) | **Consumer execution scope — NOT an ADR-0156 discovery surface** | HIGH (corpus) | ADR-0156 D-9 (L408–450): a discovery surface is the execution scope of the canonical discovery pipeline; the Event owns no pipeline stage and creates no surface class | The Event consumes candidate sets; it executes no Governance/Collection/Execution stage and no surface is created by it |

## 3. Classification findings

1. **No extension into ADR-0156 layer semantics.** No touched surface is
   extended; the fresh-commission requirement of ECOS-CON-DIS-01 §4 D2
   is **not triggered**. S-1 remains a registry-side discovery substrate,
   consumed read-only.
2. **No equivalence exercise.** Whether S-1 realises ADR-0156
   expression-layer semantics (ECOS-CON-DIS-01 R-2) and the
   visibility-substrate consumption equivalence (R-3) remain
   UNDECIDABLE there and **moot for ECOS successor scope** by authority
   ruling (:8:0 D-5 §2.1, citing AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-
   REVIEW-01 §3 R-2/R-3): ECOS-F:8 consumes ADR-0156 doctrine exactly as
   certified — no equivalence exercise, no grammar work, no discovery
   runtime (GC-12/13). No classification beyond recorded evidence is
   asserted here.
3. **No new discovery surface class.** The Understanding Event (S-7) is
   a consumer, not a discovery surface: per ADR-0156 D-9, a discovery
   surface = execution scope of the canonical pipeline, and no new
   surface class may be established. The Event creates none.
4. **Naming-divergence observation carried, unchanged.** ADR-0156 D-9
   (L443–449) records that the estate's registry "discovery" module
   performs declaration-admission territory work as a conformance
   observation only; no implementation change is authorised — and none
   is made here.
5. **Revision 14 basis (C-3).** All register-touching evidence is read
   against Revision 14: `register.yaml` L29 (`revision: 14`) and the
   Revision 14 changelog entry (L43–69, "Machinery-level declaration
   only — no field or class contract change"); the seam refuses
   construction at any other revision (`seam.go` L52–58, L177–192).
   Revisions 1–13 remain supported for persisted records (register.yaml
   L68–69) — no compatibility obligation arises for this specification.

## 4. Untouched surfaces (explicit non-contact)

| Territory | Status |
|---|---|
| AC-08-2 / ADR-C11 (discovery-materialisation behaviour, visibility-scope behaviour, retrieval-ranking behaviour, discoverability policy) | **Zero contact.** No work product enters this territory (RC-4 bar held; commission §4) |
| Visibility substrate (ADR-0133) | Not touched; visibility remains consumed, never owned (ADR-0156 D-6 L349–351) |
| Admission pipeline (ADR-0154) | Not touched in this work unit; admission integration and CR-9 delta records are :8:3 scope |
| Trust surfaces (ADR-0157; ECOS-CON-TRUST-01) | Not touched; Layer-B consumption demonstrations are :8:7 scope |
| Federation (ADR-0155/0130) | Not touched; no exchange construct engaged |

## 5. Restriction conformance (commission §4)

The classification itself creates no grammar, no runtime, no visibility
policy, no ranking, no materialisation and no retrieval optimisation;
nothing proceeds against AC-08-2 or ADR-C11. Verification of the
underlying prohibitions is recorded in D-4.

*End of D-2.*
