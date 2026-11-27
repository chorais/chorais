# ECOS-F:8:1 — D-3 Provenance Carriage Specification

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01**. Date: 2026-11-27.
>
> **REALISATION RECORD — SPECIFICATION ONLY.** Commission question Q3.
> Realises PR-1..PR-6 on the class: carriage shape, extension rules,
> monotonicity rules, failure conditions. No provenance simplification
> is authorised (commission EX-7); ADR-0157 prevails wherever trust and
> provenance contact (AN-1).

---

## 1. Carriage shape (Q3)

Every durable Understanding Artefact record carries the complete
six-element canonical chain (ADR-0157 D-4) as the carriage floor
(ADR-0157 D-5 "MUST travel"). Element-by-element realisation against
the class:

| Element | Question | Class realisation |
|---|---|---|
| **PR-1 Authority Origin** | "Who asserts this?" | The producing Understanding Event's authority declaration — the executor/authority under whose declaration the Event ran. Executed understanding is asserted by its producing authority; the artefact records that origin and never asserts knowledge itself (:8:0 D-1 §4) |
| **PR-2 Authority Domain** | "Which Domain stands behind the claim?" | The ECOS-governed authority domain within which the namespace `ecos/understanding` is declared (SP-2; ADR-0152 D-G — namespace participates by reference; the domain designation is carried in provenance, never encoded in the namespace string) |
| **PR-3 Lineage** | "How did the declaration reach its present state?" | Reference category **R-C4**: production → admission → identity chain; `supersedes`/`derived_from` on identity-constituting events (ADR-0151 D-3/D-4) |
| **PR-4 Evidence** | "What supports the claim?" | Reference category **R-C3**: source knowledge references (R-C1), producing-event evidence, supporting records |
| **PR-5 Delegation** | "Is authority direct or delegated?" | Direct authority declaration: the class operates within the ECOS-governed namespace family under the Programme Authority's charter/grant lineage (AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01 AD-8; ACA-09 D-3..D-6 pattern). No delegation relationship is created by the class; any future delegation of understanding-production authority would be a separate authority act recorded here — none exists (routed concern RC-5) |
| **PR-6 Integrity Context** | "Can participants determine whether the declaration has changed?" | Canonical production digest + canonical input digests (R-C5), satisfying change-detectability as a **requirement** (ADR-0157 D-4: Integrity Context participates as the change-detectability requirement, never the mechanism) |

Carriage begins at **Ingest** (admission stage 2, D-4 §2): provenance
travels with the record from admission onward and is consumed read-only
(ADR-0157 D-5/D-6).

## 2. Extension rules

- **Floor first.** The six-element floor is present and answerable on
  every record before any enrichment (ADR-0157 D-5).
- **MAY-travel enrichment.** Advisory enrichment beyond the floor
  (deeper lineage, supplementary evidence, governance metadata context)
  is permitted; it is **preserved and extended, never replacing floor
  elements**; consumed read-only; never a substitute for trust
  evaluation (ADR-0157 D-5).
- **Replay pins are provenance.** Replay-required inputs (R-C5) travel
  as provenance or canonical digests, never as unpinned ambient state
  (R-2).
- **No format mandate.** No serialisation, envelope or transport format
  is selected (ADR-0157 D-11); carriage is semantic (routed concern
  RC-3).

## 3. Monotonicity rules (Q3; M6-4; CR-5)

- **Extend only, never rewrite** (ADR-0157 D-6; D-CON-1 CR-5): the
  provenance chain of an admitted identity is append-only for the life
  of that identity (INV-8-7).
- **Versioning creates, never mutates.** A new version is a new identity
  (L-3) with its own chain, linked to the predecessor chain by R-C2
  lineage references; the predecessor's chain is never rewritten, never
  merged, never deleted.
- **Replay re-derives, never rewrites.** A replay run produces evidence
  of determinism (R-1..R-6); it does not amend the original record's
  chain; replay evidence records enter through admission themselves if
  persisted (:8:0 D-7 §4).
- **CR-5 verification is machine-checkable** (INV-8-7, D-6): any
  observed chain rewrite is a typed invariant failure.

## 4. Failure conditions (Q3)

| Condition | Behaviour | Trace |
|---|---|---|
| Required provenance element unanswerable at admission | **FF-9 — Typed Failure, Fail Closed**; nothing persists | ADR-0157 D-5; INV-8-9 |
| Required provenance element unanswerable at replay | Replay fails closed, typed; no approximation, no substitution | R-6; INV-8-23 |
| Trust verdict, grant, interpretation or acceptance detected in any provenance element | Typed invariant failure; the record is inadmissible | ADR-0157 D-5 MUST-NOT-travel; INV-8-8 |
| Provenance rewrite detected on an admitted identity | Typed invariant failure (CR-5 violation) | INV-8-7 |
| Partial lineage offered where the floor demands an element | The historical "partial lineage is valid" principle **never lowers the carriage floor** — FF-9 | :8:0 D-2 #17; INV-8-6 |

**Carried ≠ trusted.** The carriage floor establishes evaluability, not
acceptance, authority or trust (ADR-0157 D-5 Sufficiency
Clarification); favourable provenance never writes a trust outcome
(ADR-0157 D-6). The class stores no trust metadata of any kind (AD-6;
AN-1; INV-8-24).

## 5. Restriction conformance

No provenance semantics amended (EX-7); no simplification (commission
Q3); no trust content introduced (EX-6/EX-13/EX-14); ADR-0157 consumed
unchanged. Discovery-materialisation / visibility / ranking concerns
untouched (commission §7 AC-08-2/ADR-C11 bar).

*End of D-3.*
