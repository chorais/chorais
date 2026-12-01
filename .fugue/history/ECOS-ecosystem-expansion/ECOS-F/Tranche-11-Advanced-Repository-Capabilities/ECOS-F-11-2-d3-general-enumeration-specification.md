# ECOS-F:11:2 — D-3: General Enumeration Specification

> Work unit: ECOS-F:11:2 — Repository Capability Specification, executed
> under **AUTHORITY-ECOS-F-11-2-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Deliverable: D-3 General Enumeration Specification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: specification-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-2-REVIEW-01.

## 1. Scope and Mandate

This deliverable specifies **OP-3 (Enumeration/Query) via General
Enumeration** — the class-agnostic read-path listing capability of the
ratified F:11 operative baseline (AD-11-1). It extends — and does not
redefine — the certified F:6 Scoped Read-Path Enumeration contract
(`store.Enumerate(class)`, canonical `LessRecordRef` order, read-only
doctrine).

## 2. Grounding — the F:6 contract (consumed, not redefined)

- `Enumerate(class)` lists persisted record references of **one**
  contract class in canonical enumeration order (ascending byte-wise
  lexicographic by `RecordRef`; shared comparator `LessRecordRef`).
- Read-only: "it writes nothing, indexes nothing and paginates
  nothing". The only permitted write path remains validated `Persist`.
- Presence listing (resolution concern, not a conformance concern,
  matching `Exists`): stored documents are not revalidated by
  enumeration; retrieval revalidation still governs document access.
- A class with no persisted records yields an empty set — legitimate,
  deterministic; distinct from an undeclared capability (ET-2).
- Class-argument admission: empty or unsafe components are ET-1
  (`ValidateEnumerationClass`).
- The F:6 posture excludes indexing (OP-4) and pagination (OP-5) from
  the enumeration path; F:11 specifies those separately (D-1 §6/§7) —
  their composition with enumeration is specified here (GE-9/GE-10).

## 3. Definition

**General Enumeration** is the whole-repository read-path listing
capability: enumeration of persisted record references **across all
declared contract classes** (class-agnostic), and enumeration scoped to
any declared class, in the canonical enumeration order, under the
F:6 read-only doctrine.

## 4. Requirements

| Req | Requirement | Normative content |
|---|---|---|
| GE-1 | Class-agnostic listing | General enumeration lists persisted record references across all declared contract classes in one deterministic listing, ordered by the canonical comparator (`LessRecordRef` — Class, then ID). |
| GE-2 | Canonical order unchanged | The ordering doctrine is consumed unchanged from F:6: identical stored populations produce byte-identical listings on all three providers (three-provider equivalence; ECOS-F:6:1 AC-19 lineage). |
| GE-3 | Read-only doctrine | General enumeration writes nothing, mutates nothing, deletes nothing (F:6 doctrine preserved verbatim in scope). The only write path remains validated admission and its specified F:11 extensions (D-1 §4/§5). |
| GE-4 | Presence-listing posture | General enumeration is a presence listing: stored documents are not revalidated during enumeration; retrieval revalidation governs document access (F:6 resolution/conformance separation preserved). |
| GE-5 | Class validation | Per-class scopes validate the class argument through the existing admission rules (`ValidateEnumerationClass`): empty or unsafe components are ET-1 fail closed. The all-classes scope takes no class argument. |
| GE-6 | Declared classes only | The all-classes scope enumerates exactly the contract classes declared in the CCR in force that the store declares enumerable; undeclared or unknown classes contribute nothing and are never invented. Registry Mode (D-2) governs the class set in force. |
| GE-7 | Empty result | An empty repository (or a store with no enumerable classes) yields an empty listing — a legitimate, deterministic outcome, distinct from an undeclared capability, which is ET-2 explicit degradation (never success-shaped). |
| GE-8 | Retirement disclosure | Where delete semantics are declared (D-1 §5), enumeration listings disclose retirement state for retired records (DEL-4/DEL-10): retirement is visible, never collapsed into absence. |
| GE-9 | Composition with pagination | Pagination (OP-5, D-1 §7) may operate over a general-enumeration listing under PAG-1 (canonical-order basis) without altering enumeration semantics; the composed read remains write-free and index-free in the un-indexed posture. |
| GE-10 | Composition with indexing | Where index support is declared (OP-4, D-1 §6), an index may accelerate enumeration but never alters its outcome: enumerated output remains identical with or without an index (IDX-5 determinism; IDX-2 divergence fail-closed). Enumeration without an index must always be available as the primary read path. |
| GE-11 | Capability declaration | General enumeration support is declared via the `store.Capabilities` posture (declared, never implied); the F:6 per-class capability (`SupportsEnumeration`) is preserved and extended — not replaced — by a general-enumeration declaration. |
| GE-12 | Query separation | General enumeration is **not** query evaluation: predicate filtering, sorting and query semantics remain evaluation-layer responsibilities (IA-04 §13 SORT lineage; F:5 discovery lineage). The store supplies deterministic listings; it does not evaluate queries. |
| GE-13 | Single-node posture | Enumeration is single-node (SI-1); no distribution, federation or cross-estate listing semantics are specified (CC-11-3). |
| GE-14 | Fixtures not providers | General enumeration is provider-neutral, exercised through the generated fixture corpus on all three providers (TRANCHE-REFORMULATION-01 §3.4 closure criterion). |

## 5. Allowed / Refused Behaviour Summary

| Behaviour | Posture |
|---|---|
| Listing all declared classes / one declared class, canonical order | Allowed (read-only) |
| Empty-class / empty-repository listing | Allowed — empty set, deterministic (GE-7) |
| Unknown class argument | **Refused** ET-1 (GE-5) |
| Enumeration-triggered mutation, indexing or pagination side effects | **Refused** — no such behaviour exists (GE-3, GE-9/GE-10 composition rules) |
| Enumeration as a query engine (predicates, evaluation) | **Refused** — outside the store surface (GE-12) |
| Cross-estate / federated listing | **Refused** — CC-11-3 (GE-13) |

## 6. Failure Posture

- Structural refusals (unsafe class components, undeclared scopes) are
  **ET-1 fail closed**, uniform across providers (SSI-5).
- Absence of declared capability is **ET-2 explicit degradation**,
  never success-shaped.
- Empty listings are legitimate deterministic outcomes, not failures
  (GE-7).

## 7. Risk Linkage (act §9)

| Risk | Disposition |
|---|---|
| F11-R-2 Store-Seam Contract Drift | Mitigated — the F:6 contract is consumed unchanged; GE-11 extends declarations additively (SSI-1) |
| F11-R-3 Pause-Boundary Erosion | Constrained — GE-12/GE-13 refuse query-engine and topology semantics (OP-7..OP-11 concerns stay F:12-routed) |
| F11-R-4 IC-1 Reintroduction | Constrained — no collection/relationship semantics specified; enumeration is reference-level only |
| F11-R-6 Observability-to-Assessment Drift | Constrained — listings are operational-plane read paths; any derived operational records route per AUP-5 |

---
*End of D-3. PROVISIONAL pending AUTHORITY-ECOS-F-11-2-REVIEW-01.*
