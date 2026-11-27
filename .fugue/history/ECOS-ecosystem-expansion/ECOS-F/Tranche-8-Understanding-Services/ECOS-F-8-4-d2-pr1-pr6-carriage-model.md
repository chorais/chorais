# ECOS-F:8:4 — D-2 PR-1..PR-6 Carriage Model

> Work unit: **ECOS-F:8:4** — Provenance Carriage.
> Commission: **AUTHORITY-ECOS-F-8-4-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-4-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION / SPECIFICATION RECORD.** This deliverable is the
> realised carriage model: where PR-1..PR-6 attach, how they travel,
> how chains extend, and what the model never does. It implements no
> code, creates no trust records, amends no doctrine. Semantic-only:
> no serialisation format is adopted (ADR-0157 D-11; RC-3 routed, :8:1 D-8).

---

## 1. Model overview

Provenance is attached once at production, carried through admission,
held immutable-plus-extendable on the durable record, and consumed
read-only at use. Trust is evaluated at use, separately, by the
consuming side (Layer B) — it never travels in this model.

```text
Understanding Event execution (deterministic, M6-2)
   │ PR-1..PR-6 attached to the candidate (production attachment)
   ▼
ADMISSION: Construct → Ingest → Validate → Arbitrate → Coerce
   │ floor completeness validated at Validate (V-2, :8:1 D-4 §3; FF-9)
   ▼
Durable record `ecos/understanding/<name>@<version>`
   │ provenance block (five blocks, :8:1 D-1 §3): floor + extensions
   │ chains extend only (CR-5; INV-8-7); consumed read-only (INV-8-10)
   ▼
USE: resolution via Registry Seam (M6-7); provenance read-only input;
     trust = Layer B evaluated at use (M6-8) — never carried in this model
```

## 2. Element-by-element carriage realisation

| Element | Produced by | Attached at | Carried as | Extends when |
|---|---|---|---|---|
| **PR-1 Authority Origin** | The producing Understanding Event's authority declaration | Production; verified at Ingest | Provenance block (R-C4 producing-event identifier) | Never mutated; a re-assertion by a later authority is a new record's element, never an edit |
| **PR-2 Authority Domain** | The ECOS-governed domain designation for the namespace family (SP-2) | Production; verified at Ingest | Provenance block (domain designation by reference — ADR-0152 D-C/D-G: references authority, never confers it) | Never mutated |
| **PR-3 Lineage** | The production → admission transformation chain; identity-constituting events | Production; extended at admission completion and at identity-constituting events | R-C4 lineage references (`supersedes`/`derived_from`) | Append-only extension at identity-constituting events (INV-8-4) |
| **PR-4 Evidence** | The Understanding Event's derivation basis | Production; verified at Ingest | R-C3 evidence references (source knowledge R-C1, execution evidence, supporting records) | Append-only; enrichment may add evidence, never remove |
| **PR-5 Delegation** | The authority posture of the class — direct authority under the Programme Authority's charter/grant lineage (RC-5 routed, :8:1 D-8; not proceeded against) | Production | Provenance block (direct-authority declaration; a valid answer per `register.yaml` PR-5 surface_note L290–294) | Only by a separate authority act creating a delegation relationship — none exists |
| **PR-6 Integrity Context** | Canonical production digest + canonical input digests (R-C5) | Production; verified at Validate (V-9, :8:1 D-4 §3) | Replay-evidence block digests; change-detectability requirement, never a mechanism (ADR-0157 D-4/D-11) | Never mutated; a new version carries its own digests |

All six surfaces are the class's realisation of the register-declared
`provenance_chain` machinery (Revision 13 declaration carried at
Revision 14; `register.yaml` L222–307): each element's question is
answerable from the declared surfaces of the record as received.

## 3. Extension model

- **Floor first.** The six-element floor is present and answerable on
  every record before any enrichment (ADR-0157 D-5; :8:1 D-3 §2).
- **MAY-travel enrichment is preserved and extended, never replacing
  floor elements** (ADR-0157 D-5). No concrete enrichment field is
  specified by this work unit; any future enrichment field approaching
  a trust surface routes under D-CON-1 CR-3 before design (commission §5).
- **Versioning creates, never mutates.** A new version is a new identity
  (L-3) with its own chain, linked to the predecessor chain by R-C2
  lineage references; the predecessor's chain is never rewritten, merged
  or deleted (:8:1 D-3 §3).
- **Replay re-derives, never rewrites.** A replay run produces evidence
  of determinism (R-1..R-6); it never amends the original record's chain;
  replay evidence records, if persisted, enter through admission
  themselves (:8:0 D-7 §4).
- **Replay pins are provenance.** Replay-required inputs travel as
  provenance (PR-3/PR-4) or canonical digests, never as unpinned ambient
  state (R-2; INV-8-21).

## 4. Carriage-stage obligations (aligned to the named pipeline)

| Stage | Carriage obligation | Trace |
|---|---|---|
| Construct | Candidate carries its intended identity and provenance draft; a constructed candidate is a proposal, never a record | :8:1 D-4 §2 |
| Ingest | **Carriage begins**: PR-1..PR-6 floor attached (D-1 §3); replay pins (R-C5) attached; provenance travels with the record, never becomes trust | :8:1 D-4 §2 Ingest row; ADR-0157 D-5 |
| Validate | Floor completeness (V-2, FF-9); must-not-travel scan (V-4); digest verification (V-9); failures typed at the earliest layer | :8:1 D-4 §3; ADR-0154 D-6 |
| Arbitrate | Conformant-by-absence for the class; no authority consultation; no provenance mutation | :8:1 D-4 §2; RC-6 routed (:8:1 D-8) |
| Coerce | Durable record exactly as specified — blocks complete, absence guarantees enforced; chain frozen as the record's baseline chain | :8:1 D-4 §2; D-1 §3 |

## 5. Monotonicity binding

The chain of an admitted identity is append-only for the life of that
identity (**CR-5**; INV-8-7); no consumer mutates the chain
(**INV-8-10**, read-only consumption). Extension without rewrite is
verified in **D-3**; the failure behaviour for unanswerable elements is
specified in **D-4**. Any observed chain rewrite is a typed invariant
failure (CR-5 violation), never a corrected state.

## 6. What the model does not do

- Does not carry, store, derive or propagate any trust verdict, grant,
  interpretation or acceptance decision (ADR-0157 D-5; INV-8-8/8-28).
- Does not adopt a serialisation, envelope or transport format
  (ADR-0157 D-11; RC-3 routed).
- Does not weaken the carriage floor, introduce partial-lineage
  exceptions, or make provenance optional at any stage (C-4; D-4).
- Does not alter admission, identity, resolution or discovery semantics
  (EX-5..EX-7; commission §4).

## 7. Certification contact (C-5)

| Claim | Contact |
|---|---|
| **M6-4** | §2 element carriage + §3 extension model + §5 monotonicity binding (evidence package: D-6 of this work unit) |
| **M6-8** | §1/§6 — trust never travels in this model; evaluated at use only |
| **CP4-C3** | Floor claim consumed unchanged; the model adds carriage, never trust behaviour |
| **CP4-C6** | PR-6 digests are provider-independent; replay pins make re-production provider-stable (R-3; INV-8-24) |

*End of D-2.*
