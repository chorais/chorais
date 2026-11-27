# ECOS-F:8:1 — D-1 Understanding Artefact Record-Class Specification

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-1-commission-authority-act.md`). Date: 2026-11-27.
>
> **REALISATION RECORD — SPECIFICATION ONLY.** This deliverable converts
> the approved specification (ECOS-F:8:0 D-8, as ratified by
> AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01) into a concrete registry
> record class: structure, contracts, identity binding, lifecycle
> representation and invariants. It implements no code, amends no
> doctrine, and reopens no settled determination (commission §4
> SP-1..SP-7; §6 EX-1..EX-19).

---

## 1. Commission question answered

**Q1 — Record-Class Structure.** How shall the approved Understanding
Artefact be represented as a Registry record class? This deliverable
produces the record-class structure, contract structure, record
lifecycle representation and invariants (invariants catalogued fully in
D-6).

## 2. Settled baseline consumed unchanged

The approved class definition is consumed verbatim (EX-1 — no
modification of the approved class definition):

- **Definition (SP-1, AD-2):** the durable, descriptive output record of
  an Understanding Event — the persisted realisation of the ACA-09 D-1
  output layer (Understanding Results / Candidates / Signals). May
  describe, characterise, organise, synthesise; shall not grant, govern,
  decide, authorise, or determine trust, identity, admission or
  resolution (:8:0 D-1 §2).
- **Definitive exclusions (AD-3):** not an Understanding Event, an
  Engram, an Engram Candidate, an Engram Construction mechanism, a
  Governance Record, a Trust Record, a Discovery Expression, an
  Authority Designation, or an Admission Decision.
- **Namespace (SP-2, AD-7):** `ecos/understanding`; canonical reference
  form `ecos/understanding/<name>@<version>` subject to ADR-0151/0152.
- **Engram Boundary (SP-4, AD-4):** B-1..B-5 binding.
- **Replay (SP-5, AD-5):** R-1..R-6 binding; replay is certification
  evidence, not a production path.
- **Consumption model (SP-6, AD-6):** admission Construct → Ingest →
  Validate → Arbitrate → Coerce; discovery candidate sets only; trust
  Layer-B only, evaluated at use, never cached, never propagated — no
  stored trust metadata (ADR-0157 controlling).
- **Boundary Clause (SP-7):** descriptive capability, never governance
  authority.

## 3. Record-class structure (semantic specification)

Per ADR-0151 D-8 (semantic conformance, never syntactic) and ADR-0157
D-11 (explicit format deferral), this specification is **semantic**: it
fixes what a record of the class must carry and guarantee, not a wire or
storage encoding. No serialisation format is adopted (routed concern
RC-3, D-8).

A record of the class comprises five semantic blocks:

| Block | Content | Governing authority |
|---|---|---|
| **Identity block** | The declared tuple `{namespace, name, version}`; namespace = `ecos/understanding` (SP-2); version is part of identity | ADR-0151 D-1 |
| **Descriptive content block** | The persisted output layer: **Understanding Results**, **Understanding Candidates**, **Understanding Signals** (ACA-09 D-1) — descriptive content only | :8:0 D-1 §2; ACA-09 D-1 |
| **Provenance block** | The PR-1..PR-6 canonical chain, complete and answerable (D-3) | ADR-0157 D-4/D-5 |
| **Reference block** | Typed references R-C1..R-C6 (D-2) | ADR-0151 D-4; ADR-0152 D-A |
| **Replay-evidence block** | Pinned-input carriage and canonical production digest (D-2 R-C5; D-7) | :8:0 D-7 (R-2) |

**Absence guarantees** (structurally enforced, machine-checked — D-6):

- No trust fields, trust metadata, trust verdicts or trust posture of
  any kind (AD-6; AN-1; INV-8-26).
- No discovery expressions persisted as fields or references
  (ADR-0152 D-I; INV-8-19).
- No Engram Construction, Engram Candidate or Engram fields (B-1;
  AD-3; INV-8-15).
- No governance fields — nothing that satisfies, replaces or alters a
  governance decision (Boundary Clause; INV-8-16).
- No lifecycle machinery of its own — no evolution, maturity,
  dissonance, dormancy or decay state (L-4; INV-8-17).

### 3.1 Classification dimension

Category never enters identity (ADR-0151 D-1; ADR-0152 D-B). The class
carries a classification dimension selecting its registry surface; the
recommended category value is **`understanding`**, rendering the
classified reference form `understanding:ecos/understanding/<name>@<version>`
as a supported L2 registry-reference rendering over the unchanged
identity. Category value adoption is a register declaration act within
:8:3 scope — recommended here, not normatively fixed (routed concern
RC-2).

## 4. Identity binding (Q1; S-2)

Realisation of ADR-0151 against the class:

| ADR-0151 determination | Class realisation |
|---|---|
| **D-1** Identity = `{namespace, name, version}`; new version = new identity | Namespace fixed `ecos/understanding` (SP-2); `name` names the artefact within the namespace; `version` non-empty; a new version is a new identity; the old identity persists and is never rewritten |
| **D-2** Ownership by reference only | The artefact records understanding *of* sources; sources remain authoritative (:8:0 D-1 §4); ownership participates by reference, never encoded into the tuple |
| **D-3** Declared-tuple stability | Namespace change, name change or version change are identity-constituting events producing a new identity; every such event records lineage (`supersedes` and/or `derived_from`) to the predecessor |
| **D-4** Loud failure + lineage bridge; no proactive repair | Stale or dangling references fail loudly and typed at use (D-2); no reference-repair obligation anywhere in the class |
| **D-5** Issuance posture | Identity exists by declaration; no issuance mechanics introduced by the class (EX-18/EX-19 posture preserved) |
| **D-6** Retirement is not an identity event | Retirement operates on availability/exercise conditions only; never on identity or provenance (INV-8-5) |
| **D-7** Identity does not cross federation boundaries | No federation surface is created by the class (GC-14); identity reading is local and equivalent |
| **D-8** Semantic conformance | This specification binds semantics only; any encoding conforming semantically conforms (RC-3) |

Canonical renderings:

```text
Identity rendering (semantic conformance target):
  ecos/understanding/<name>@<version>

Classified reference rendering (supported L2 surface):
  understanding:ecos/understanding/<name>@<version>
```

## 5. Contract structure

The class is governed by a five-contract family plus the invariant
catalogue, all under D-CON-1 stage discipline and contract-versioning
requirements (BC-7; CR-8):

| Contract | Specified in | Binds |
|---|---|---|
| Record-class contract | D-1 (this document) | Block structure; absence guarantees; classification dimension |
| Identity contract | D-1 §4 | Tuple; renderings; identity events; lineage obligation |
| Provenance carriage contract | D-3 | PR-1..PR-6 shape; extension; monotonicity; failure conditions |
| Admission contract | D-4 | Stage obligations; CR-9 deltas; failure classes |
| Resolution contract | D-5 | Seam pathways; reference handling; ambiguity; fail-closed |
| Invariant catalogue | D-6 | Machine-checkable I-A..I-F |

## 6. Record lifecycle representation

Consumed unchanged from the approved lifecycle posture (:8:0 D-1 §5;
D-8 §2), realised as the class's lifecycle representation:

```text
Production (Understanding Event execution — execution-scoped, M6-2)
   ↓ deterministic, provider-independent
Admission (Construct → Ingest → Validate → Arbitrate → Coerce — D-4)
   ↓ fail-closed; typed failures at earliest layer; denials persist nothing
Durable record (identity per ADR-0151 §4; provenance PR-1..PR-6 per D-3)
   ↓
Use (resolution via Registry Seam — D-5; trust Layer-B at use — D-6 I-F)
   ↓ chains extend only (CR-5); version change = new identity
Optional: consumed by Engram Construction as an input candidate
(separate governance-gated stage — B-1..B-5; the artefact never constructs)
```

Lifecycle rules L-1..L-5 bind unchanged: L-1 no self-promotion
(persistence only through admission); L-2 monotonic provenance; L-3
version = identity event; L-4 no evolution/maturity semantics of its
own; L-5 retirement is not an identity event.

## 7. Invariants

Machine-checkable invariants are catalogued in **D-6** (groups I-A..I-F,
INV-8-1..INV-8-27) with check mechanisms, failure classes and traces.

## 8. Restriction conformance

No settled determination reopened (S-9); no prohibited scope entered
(S-10): the class adds no admission, trust, provenance, identity or
resolution semantics — it consumes the certified surfaces exactly as
realised (EX-5..EX-7, EX-13..EX-19). Discovery-materialisation,
visibility-scope, retrieval-ranking and discoverability concerns are
out of scope per commission §7 (AC-08-2/ADR-C11 bar); any contact routes
immediately under D-CON-1 CR-3.

*End of D-1.*
