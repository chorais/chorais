# ECOS-F:8:1 — D-6 Invariant Catalogue

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01**. Date: 2026-11-27.
>
> **REALISATION RECORD — SPECIFICATION ONLY.** Commission question Q6.
> Machine-checkable invariants, groups I-A..I-F (INV-8-1..INV-8-29).
> Each invariant states a formal check, its failure classification and
> its trace. Machine-checkability follows the certified Layer-2 Invariant
> Engine pattern (B-12 precedent, :8:0 D-6 §4 — pattern consumption, not
> machinery-reuse claims beyond what is certified). Demonstration
> evidence obligations are :8:3/:8:4/:8:5/:8:6/:8:7/:8:8 scope.

---

## Check-mechanism classes

| Class | Meaning |
|---|---|
| **S** | Structural check — evaluates record/admission-contract structure (field presence, absence guarantees, reference well-formedness) |
| **C** | Chain check — evaluates provenance chain state (completeness, append-only, content classes) |
| **B** | Behavioural check — evaluates execution/run behaviour (pipeline path taken, evaluation timing, propagation absence) |
| **D** | Determinism check — evaluates replay identity (byte-identity of pinned re-production) |

All invariant failures are typed and fail closed; none weakens any
certified fail-closed property.

## I-A — Identity invariants

| ID | Invariant (formal check) | Mech | Failure | Trace |
|---|---|---|---|---|
| INV-8-1 | `identity == {ecos/understanding, name, version}` — tuple exactness; `name` non-empty; `version` non-empty | S | Typed (FR-CAN-1) | ADR-0151 D-1; SP-2; D-1 §4 |
| INV-8-2 | `namespace(record) == "ecos/understanding"` for every record of the class | S | Typed | SP-2 (AD-7) |
| INV-8-3 | Category never appears in the identity tuple; identity rendering is `ecos/understanding/<name>@<version>` | S | Typed | ADR-0151 D-1; ADR-0152 D-B |
| INV-8-4 | Every identity-constituting event (namespace/name/version change) carries lineage (`supersedes` and/or `derived_from`) to the predecessor identity | S | Typed | ADR-0151 D-3/D-4; V-6 |
| INV-8-5 | Retirement/availability transitions never alter identity or provenance | B | Typed | ADR-0151 D-6; L-5 |
| INV-8-6 | The identity of an admitted record is never rewritten (declared tuple immutable) | C | Typed | ADR-0151 D-3; IP-2; L-3 |

## I-B — Provenance invariants

| ID | Invariant | Mech | Failure | Trace |
|---|---|---|---|---|
| INV-8-7 | Provenance chains are append-only: for every admitted identity, no element is rewritten, reordered or deleted after admission | C | Typed (CR-5 violation) | ADR-0157 D-6; CR-5; M6-4 |
| INV-8-8 | No trust verdict, grant, interpretation or acceptance decision appears in any provenance element or any record field | C | Typed | ADR-0157 D-5 MUST-NOT-travel |
| INV-8-9 | A required provenance element that is unanswerable at admission or replay fails closed (FF-9); partial lineage never lowers the carriage floor | C | **FF-9** | ADR-0157 D-5; :8:0 D-2 #17 |
| INV-8-10 | Carried provenance is consumed read-only; no consumer mutates the chain | B | Typed | ADR-0157 D-5/D-6 |

## I-C — Admission invariants

| ID | Invariant | Mech | Failure | Trace |
|---|---|---|---|---|
| INV-8-11 | Every durable record entered the system exclusively via Construct → Ingest → Validate → Arbitrate → Coerce; no record persists outside the pipeline | B | Typed | ADR-0154 D-2; ECOS-CON-ADM-01; M6-5 |
| INV-8-12 | Validation failures surface typed at the earliest failing stage | B | Typed (FR-CAN-1) | ADR-0154 D-6; D-4 §3 |
| INV-8-13 | Denied candidates persist nothing | B | Typed | ECOS-CON-ADM-01; D-4 §5 |
| INV-8-14 | Every admission delta introduced by the class carries a CR-9 classification record | S | Typed | D-CON-1 CR-9; M6-5 (:8:3 produces) |

## I-D — Boundary invariants

| ID | Invariant | Mech | Failure | Trace |
|---|---|---|---|---|
| INV-8-15 | The record structure contains no Engram Construction, Engram Candidate, Engram, or construction-staging field or machinery | S | Typed | B-1; AD-3; ACA-09 D-1 |
| INV-8-16 | No field, output or method of the record satisfies, replaces or alters a governance decision; the record exercises no authority | S+B | Typed | Understanding Boundary Clause (SP-7); AD-2; M6-3 |
| INV-8-17 | The record carries no evolution, maturity, dissonance, dormancy or decay machinery of its own | S | Typed | L-4; ACA-09 D-4/D-5 (IA-08 ownership) |
| INV-8-18 | All external linkage is by typed L2 references; no embedded copy of any referenced record | S | Typed | B-4; reference-not-copy; ADR-0151 D-2 |
| INV-8-19 | No discovery expression is persisted in any field or reference (no wildcard/filter/expansion form stored) | S | Typed | ADR-0152 D-I; M6-6 |
| INV-8-20 | No persisted reference is a locator (L3); all persisted references are deterministic in intent (0..1) | S | Typed | ADR-0152 D-C/D-I |

## I-E — Replay invariants

| ID | Invariant | Mech | Failure | Trace |
|---|---|---|---|---|
| INV-8-21 | Replay inputs are fully pinned: every replay-required input is carried as provenance (PR-3/PR-4) or canonical digest; no unpinned ambient input exists | C | Typed (FF-9 class on unpinable) | R-2; :8:0 D-7 |
| INV-8-22 | Re-execution of an Understanding Event with pinned inputs produces a byte-identical artefact (same content, same provenance chain structure, same identity semantics) | D | Typed | R-1/R-5; M6-2; M6-10 |
| INV-8-23 | A replay that cannot pin a required input fails closed, typed; it never approximates or substitutes inputs | B | Typed (FF-9) | R-6 |
| INV-8-24 | Replay is provider-independent: replay outcomes do not depend on which provider persistence rides on | B | Typed | R-3; M6-9 |
| INV-8-25 | Replay produces no governance effect and never converts a replayed artefact into an Engram; replay is an Understanding concern only | B | Typed | R-4; B-1..B-3; :8:0 D-7 §4 |

## I-F — Trust-consumption invariants

| ID | Invariant | Mech | Failure | Trace |
|---|---|---|---|---|
| INV-8-26 | Zero trust storage: no trust field, trust metadata, trust verdict or trust posture of any kind exists on the record or any cache of it | S+B | Typed | AD-6; AN-1; ADR-0157 |
| INV-8-27 | Trust relevant to the class is evaluated only at use (Layer B, INV-2-owned); never before, never at production, never cached | B | Typed | M6-8; ECOS-CON-TRUST-01 §5; CP4-C3 lineage |
| INV-8-28 | Zero trust-propagation paths: Layer-B outcomes never travel with the artefact, in provenance, or across boundaries | B | Typed | ADR-0157 D-7; GC-8; BC-4 |
| INV-8-29 | No Layer-A surface is created by the class; Layer A remains admission-side and absent from the record | S | Typed | ECOS-CON-TRUST-01 §3 (conformant-by-absence) |

## Catalogue totals

29 invariants: I-A ×6, I-B ×4, I-C ×4, I-D ×6, I-E ×5, I-F ×4
(INV-8-1..INV-8-29, contiguous). Every invariant is machine-checkable
by its mechanism class; every failure is typed; every trace resolves to
a certified authority or a ratified :8:0 determination.

*End of D-6.*
