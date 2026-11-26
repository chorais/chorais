# D-REAL-LAT-9 — Provenance Chain Design (PR-1..PR-6 as Contract-System Structures)

**Deliverable:** D-REAL-LAT-9
**Commission:** AUTHORITY-REAL-LAT-03-COMMISSION-01 (REAL-LAT-03)
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-03 (PL-4 Trust Layer A And Provenance Chain)
**Repository:** `/Users/calum.shaw-mackay/dev/lattice` (uncommitted working-tree diff; this commission's changes inventoried in D-REAL-LAT-10)
**Register revision:** 13 (`contracts/register.yaml`, `register.revision`)
**Date:** 2026-11-26

This document describes how the six provenance-chain elements are represented **through the contract system** (RLQ-6) and how provenance links to identity while remaining a distinct concern (RLQ-8), as implemented.

---

## 1. Representation strategy: declare in the register, generate into the contract layer, resolve mechanically

The estate's contract-derivation rule is that contract change enters via the owning record → register amendment → regeneration (S-4; D2-5; WP-02 §6.1 V-2), never by hand-editing generated artefacts. The provenance chain follows it exactly:

1. **Register declaration (revision 13).** `contracts/register.yaml` gains the machinery-level block `provenance_chain` (after `enumeration_authority`, before `families_dir`): a `carriage_model` (`must_answer` / `may_travel` / `must_not`) and the six `elements`, each with `id`, `name`, `question` (transcribed **verbatim** from the owning determination ADR-0157 D-4), `carriage: must-answer`, `surfaces`, and per-element `surface_note` disclosures. No field or class contract changes; **no source record is amended** (ADR-0157 D-4) — the chain is declared over surfaces that already exist in the class contracts.
2. **Generator support.** `internal/registergen/model.go` adds the declaration types (`ProvenanceChainElement`, `ProvenanceChainDeclaration`) with fail-closed accessors; `internal/registergen/generate.go` renders them via `emitMachineryDeclarations` into the `@@CHAIN@@` slot of the engine template and extends `validateRegister` (chain must be exactly PR-1..PR-6 in canonical order, every element `must-answer` with a non-empty name and question, surfaces or envelope answer declared).
3. **Generated contract data.** `internal/contract/gen/latticecontracts_gen.go` (regenerated) exposes `ProvenanceChainElement{ID, Name, Question, Carriage, Surfaces, AnsweredByEnvelope}` and `ProvenanceChain() []ProvenanceChainElement` (defensive copy, canonical order).
4. **Mechanical resolver.** `internal/provenance/chain.go` — `Resolve(document []byte) (Chain, error)`. The package adds **no surface of its own**; it resolves the register-declared questions over the register-declared surfaces of the document as received.

## 2. The six elements as implemented

| Element | Name | Question (verbatim) | Answered by (this working tree) |
|---|---|---|---|
| **PR-1** | Authority Origin | "Who asserts this?" | The `Authority` structured surface (FA-ASSERTION, FA-ENGRAM, FA-RELATIONSHIP all carry it) |
| **PR-2** | Authority Domain | "Which Domain stands behind the claim?" | Same single `Authority` surface (disclosed substrate choice — see §4) |
| **PR-3** | Lineage | "How did the declaration reach its present state?" | `Provenance` / `Lineage` / `Derived From` / `Evolved From` — first determinate surface answers |
| **PR-4** | Evidence | "What supports the claim?" | `Evidence` / `Source Knowledge` — first determinate surface answers |
| **PR-5** | Delegation | "Is authority direct or delegated?" | `Authority` (its instrument/delegation content) / `Governing Instrument` — direct authority is a valid answer |
| **PR-6** | Integrity Context | "Can participants determine whether the declaration has changed?" | **The canonical document envelope itself** (`AnsweredByEnvelope: true`): register revision, class, PL-1 identity triple |

Surface resolution is per-element, in register-declared surface order; the **first determinate surface answers** the element.

### 2.1 The determinacy predicate (meaning-free, structural)

An answer that carries no content is not an answer. `determinateAnswer` (`internal/provenance/chain.go`) is purely structural:

- **scalar**: determinate iff trimmed text non-empty;
- **mapping**: determinate iff at least one entry's value is determinate (recursive) — an empty or all-vacuous mapping (`{regime: "", authority_ref: ""}`, `{note: ""}`, `{}`) is indeterminate;
- **sequence**: determinate iff at least one determinate item — `[]` is indeterminate;
- **null**: indeterminate.

This is exactly the tightening surface: layer-1 contract validation accepts vacuous-but-present surfaces (a `StructuredRecord` must be a non-empty *mapping*; empty scalar *values* inside it pass), so a claim can be contract-valid while its provenance chain is unanswerable. Layer A refuses exactly those (`TestVacuousSurfaceIsIndeterminate`, `TestEvaluateRefusesUnestablishableOrigin`).

### 2.2 The resolver's outputs and fail-closed posture

`Resolve` yields:

- `Chain{ClassID, Revision, Identity, IdentityKnown, RecordRef, Elements []Resolution}` — canonical order PR-1..PR-6, deterministic (byte-identical re-execution, tested);
- per element: `{ElementID, Name, Question, AnsweredBy, Value, Answerable}` — `AnsweredBy` is the contract surface that answered (or `"envelope"` for PR-6); `Value` is the verbatim answer text, never interpreted;
- `Answerable()` / `Unanswered()` — the D-5 carriage-floor predicates consumed by the Layer A gate;
- a document that cannot be parsed or lacks a resolvable envelope yields an **error** — the caller classifies the refusal (Layer A classifies it FF-3/PR-1).

The resolver never evaluates meaning, never scores answers, and never becomes trust (ADR-0157 D-6: provenance is evaluated read-only and never converts into a trust posture). `RecordRef` is extracted for observability only; record keying remains contract class + ULID (store-layer concern).

## 3. RLQ-6 — How are the chain elements represented through the contract system?

The chain is represented at **three contract-system depths**, each separately amendment-gated:

1. **Owning determination** — the element questions live in ADR-0157 D-4 and are transcribed verbatim (register note states the transcription; the register itself is never the source of the questions' authority).
2. **Register machinery declaration** — `provenance_chain` in the Canonical Contract Register: the surface *names* (which fields answer which element), the carriage model (must-answer/may-travel/must-not), and the disclosures. This is the amendment surface: adding a surface to an element, or changing carriage, is a register amendment with regeneration.
3. **Generated contract layer + mechanical resolver** — `gen.ProvenanceChain()` is generated data consumed by `internal/provenance`; the resolver and gate are estate code wired through the register-declared names only. Any drift between register and code is caught by `registergen -verify` (regeneration gate) — the same discipline that polices every other contract surface.

The `must-answer` carriage model is enforced at two depths: structurally (the register validator requires every element to be `must-answer` and answerable) and operationally (Layer A refuses FF-3/FF-9 where an element is unanswered). `may_travel` is enforced negatively: nothing in the estate serialises a chain element into a trust verdict; `Value` is never interpreted by any consumer (the gate reads only `Answerable`).

## 4. Disclosed substrate choices (Authority-routed)

| ID | Choice | Rationale and disclosure |
|---|---|---|
| RQ-RLAT3-4 | **PR-1 and PR-2 share the single `Authority` structured surface.** | The authority-claim classes carry exactly one authority surface today; declaring two elements over it (as the document states it) is honest substrate representation, recorded in the register per-element `surface_note` ("Same single surface as PR-1 … disclosed substrate choice"). They are **separately amendment-gated**: if a future owning record splits origin from domain into distinct surfaces, PR-2's surface list is amended independently of PR-1's. |
| RQ-RLAT3-6 | **PR-6 is answered structurally by the canonical envelope + PL-1 identity; no integrity mechanism is adopted.** | Per ADR-0157 D-11, PR-6 is a change-*detectability* requirement, never a mechanism: a receiving domain can always determine whether a declaration changed by comparing canonical envelopes, register revision, and identity triples (`envelopeAnswer` renders exactly `register revision 13; class FA-ASSERTION; identity FA/ASSERTION@13`). No cryptographic or other integrity mechanism is introduced. Declared `answered_by_envelope: true` in the register; enforced by `validateRegister`. |
| RQ-RLAT3-2 | **`FB-GOVERNANCE-RECORDS` is outside chain-gating scope** (it carries an `"Authority Class"` enum, not the claim surface) — though it still *resolves* a chain if resolved directly. | Disclosed in D-REAL-LAT-8 §1.2; the register's `claim_surface_note` covers it. The chain resolver is class-agnostic (it resolves over any WP-04 document); only Layer A gating is scope-restricted. |

## 5. RLQ-8 — How are provenance and identity linked while remaining distinct concerns?

The linkage is made at exactly one point and kept one-directional:

- **The chain carries the identity; the identity is not the chain.** `Chain.Identity` is the PL-1 canonical identity triple (`{namespace, name, version}`, already realised as register-derived, fail-closed, not-a-storage-key — REAL-LAT-01). `Resolve` fills it through the same machinery: `gen.IdentityOf(classID, revision)`, `ok=false` → `IdentityKnown=false`, **never an invented identity** (unknown class or unsupported revision leaves the chain identity-less; nothing downstream assumes it).
- **PR-1 (Authority Origin) cites canonical identities, not invented ones.** The origin is read from the document's `Authority` surface as the document states it; where the document's *class* is concerned, the only identity vocabulary used is the register-derived triple. The register `surface_note` for PR-6 makes the identity linkage explicit: the envelope answer includes the PL-1 identity triple so change detection composes with origin knowledge.
- **Distinct concerns by consumption pattern.** Provenance is *read-only resolution over the document as received* (`internal/provenance` — no store access, no persistence); identity is *derivation over class + declared revision* (`internal/contract/gen` — no document parsing beyond the envelope fields it needs). They share zero mutable state: provenance never amends an identity, identity never amends an answer. The store-layer keying (contract class + ULID `RecordRef`) is a third, separate surface; the chain reports it for observability only (`Chain.RecordRef`), and `TestProvenanceChainPersistenceRoundTrip` (`tests/trust_layer_test.go`) verifies all three agree on a persisted record without collapsing into each other.
- **Linkage is fail-closed in both directions.** A chain over an unknown class resolves answers but reports `IdentityKnown=false`; an identity can be derived for any known class+revision whether or not the document answers any chain element. Neither surface can fabricate the other.

---

*Closed items: RLQ-6 answered (§3, three-depth contract-system representation); RLQ-8 answered (§5, one-way fail-closed linkage). Layer A design (RLQ-5/7/9) in D-REAL-LAT-8. Implementation inventory in D-REAL-LAT-10; validation evidence in D-REAL-LAT-11.*
