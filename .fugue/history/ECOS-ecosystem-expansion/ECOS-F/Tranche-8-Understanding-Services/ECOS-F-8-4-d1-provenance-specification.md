# ECOS-F:8:4 — D-1 Understanding Artefact Provenance Specification

> Work unit: **ECOS-F:8:4** — Provenance Carriage.
> Commission: **AUTHORITY-ECOS-F-8-4-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-4-commission-authority-act.md`). Date: 2026-11-27.
>
> **CONSUMPTION / SPECIFICATION RECORD.** This deliverable realises
> PR-1..PR-6 as the mandatory provenance carriage model for the approved
> Understanding Artefact class (`ecos/understanding/<name>@<version>`).
> It implements no code, creates no trust records, persists no trust
> metadata, amends no doctrine, and alters no ADR-0157 semantics
> (commission §4). Semantic-only specification: no serialisation format
> is adopted (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

Realise PR-1..PR-6 as the mandatory provenance carriage model for the
Understanding Artefact (commission §2), preserving **CR-5** append-only
lineage and establishing **FF-9** unanswerable-provenance behaviour
(commission §6; D-2..D-4 realise the model, verification and failure
behaviour in depth).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| ADR-0157 D-4 | Canonical six-element chain PR-1..PR-6; five/six-element reconciliation (Integrity Context participates as the change-detectability **requirement**, never the mechanism); provenance federates, trust is local; preserved and extended, never replaced | `docs/adr/ADR-0157-registry-trust-and-provenance-model.md` D-4 L287–318 |
| ADR-0157 D-5 | Carriage floor TR-5/CL-9: MUST travel such that every element's question is answerable at the receiving domain; MAY-travel enrichment preserved/extended; trust verdicts, grants, interpretations, acceptance decisions MUST NOT travel; **carried provenance ≠ trusted provenance** — the floor establishes evaluability, not acceptance, authority or trust | same, D-5 L319–367 |
| ADR-0157 D-6 | Provenance consumed read-only; favourable provenance never writes a trust outcome; outputs are conditions-not-records | same, D-6 L367–394 |
| ADR-0157 D-8 | Failure classes FF-3/FF-8/FF-9/FF-10 through FR-CAN-1; **no new classes** | same, D-8 L425–454 |
| ADR-0157 D-11 | No serialisation/envelope/transport format selected; requirement-form only | same, D-11 L515–538 |
| D-CON-1 CR-5 | Provenance chains extend only; never rewritten | D-CON-1 CR-5 (consumed via :8:1 D-3 §3; D-6 INV-8-7) |
| ECOS-CON-TRUST-01 §3 | Consumption rule: any new ECOS artefact class carries PR-1..PR-6 as the carriage model; chains extend only (CR-5) | `ECOS-F/POST-7-RESTART/ECOS-CON-TRUST-01.md` §3 mapping table |
| :8:1 D-3 | The realised carriage specification this work unit consummates: carriage shape, extension rules, monotonicity rules, failure conditions | `ECOS-F-8-1-d3-provenance-carriage-specification.md` §§1–4 |

## 3. Per-element carriage specification

Every durable Understanding Artefact record carries the complete
six-element canonical chain as the carriage floor (ADR-0157 D-5 "MUST
travel"; :8:1 D-3 §1). Element-by-element realisation against the class,
each with its answering surfaces and binding:

| Element | Question | Answering surfaces on the class | Binding |
|---|---|---|---|
| **PR-1 Authority Origin** | "Who asserts this?" | The producing Understanding Event's authority declaration — the executor/authority under whose declaration the Event ran | Reference category R-C4 (producing-event identifier); :8:1 D-2 §R-C4; :8:1 D-3 §1 |
| **PR-2 Authority Domain** | "Which Domain stands behind the claim?" | The ECOS-governed authority domain within which the namespace `ecos/understanding` is declared (SP-2); carried in provenance, never encoded in the namespace string | ADR-0152 D-G (namespace participates by reference; designation references authority, never confers it); :8:1 D-3 §1 |
| **PR-3 Lineage** | "How did the declaration reach its present state?" | Reference category **R-C4** lineage references: production → admission transformation chain; `supersedes`/`derived_from` on identity-constituting events | ADR-0151 D-3/D-4; :8:1 D-2 §R-C4 |
| **PR-4 Evidence** | "What supports the claim?" | Reference category **R-C3** evidence references: source knowledge references (R-C1), producing-event execution evidence, supporting records | :8:1 D-2 §R-C3 |
| **PR-5 Delegation** | "Is authority direct or delegated?" | Direct-authority declaration: the class operates within the ECOS-governed namespace family under the Programme Authority's charter/grant lineage (AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01 AD-8; ACA-09 D-3..D-6 pattern). No delegation relationship is created by the class; any future delegation of understanding-production authority would be a separate authority act recorded here — none exists (**routed concern RC-5**, :8:1 D-8; remains routed, not proceeded against) | :8:1 D-3 §1; ADR-0157 register-declared posture (`register.yaml` PR-5 surface_note L290–294: "Direct authority is a valid answer") |
| **PR-6 Integrity Context** | "Can participants determine whether the declaration has changed?" | Canonical production digest + canonical input digests (R-C5), satisfying change-detectability as a **requirement** — never an integrity mechanism; no cryptographic or other mechanism is adopted | ADR-0157 D-4 five/six-element reconciliation; D-11; :8:1 D-2 §R-C5 |

The realised answering surfaces are consistent with the register-declared
provenance machinery of the certified Registry Architecture: the
Canonical Contract Register at **Revision 14** declares
`provenance_chain` with per-element `must-answer` carriage and declared
answering surfaces (`/Users/calum.shaw-mackay/dev/lattice/contracts/register.yaml`
`provenance_chain` L222–307; machinery introduced at Revision 13,
changelog comment L70–91, and carried unchanged at Revision 14). This
work unit adopts no new surface; it realises the class's answering
surfaces semantically over the :8:1 record blocks (D-1 §3 provenance
block, D-1 §4 identity binding).

## 4. Carriage floor — requirement form

Per ADR-0157 D-5, carriage is determined in requirement form:

| Class | Content for the Understanding Artefact |
|---|---|
| **MUST answer** | All six elements present and answerable on every durable record, from Ingest onward (:8:1 D-4 §2 Ingest row); an unanswerable required element is **FF-9 — Typed Failure, Fail Closed** (D-4 of this work unit; INV-8-9) |
| **MAY travel** | Advisory enrichment beyond the floor (deeper lineage, supplementary evidence, governance-metadata context) — preserved and extended, never replacing floor elements; consumed read-only; never a substitute for trust evaluation (:8:1 D-3 §2). This work unit specifies **no concrete enrichment field**; any future enrichment field whose design approaches a trust surface routes under D-CON-1 CR-3 before design proceeds (commission §5; see D-5 §7) |
| **MUST NOT travel** | Trust verdicts, authority grants, interpretations, acceptance decisions — in any provenance element or any record field (ADR-0157 D-5; INV-8-8; validation obligation V-4, :8:1 D-4 §3) |

**Answerability.** An element is answerable when its question can be
answered from the record's declared surfaces as received — the same
register-declared standard (`register.yaml` `provenance_chain`
`carriage_model` `must_answer` L234–240). Answerability is a floor
condition, not a sufficiency condition: a complete floor establishes
**evaluability**, never acceptance, authority or trust (ADR-0157 D-5
Sufficiency Clarification).

**Carriage timing.** Provenance carriage begins at **Ingest** (admission
stage 2; :8:1 D-4 §2) and travels with the record for its life. Provenance
is consumed read-only by every consumer (ADR-0157 D-6; INV-8-10).

## 5. Certification contact (C-5)

| Claim | Contact |
|---|---|
| **M6-4** (PR-1..PR-6 provenance + monotonicity) | §3 element realisation + §4 floor; evidence work unit :8:4 (D-2/D-3/D-6 of this work unit) |
| **M6-8** (Layer-B only; evaluated at use, never cached, never propagated) | §4 MUST-NOT-travel row; D-5 of this work unit |
| **CP4-C3** (trust consumption certified) | Floor claim consumed unchanged — the extension carries provenance only; no trust surface created (D-5 §4) |
| **CP4-C6** (provider and restart certification) | PR-6 digests and R-C5 pins are provider-independent integrity context; no provider semantics added (D-2 §5; :8:1 D-2 §R-C5) |

## 6. Restriction conformance

No trust records created, no trust metadata persisted, no trust outcomes
propagated (commission §4; INV-8-8/8-26..8-29); no provenance-floor
weakening (the floor is restated at certified strength, §4); no
partial-lineage exceptions (INV-8-9; the historical "partial lineage is
valid" principle never lowers the floor — :8:0 D-2 #17); no ADR-0157
semantics alteration (D-4..D-8, D-11 consumed verbatim).

*End of D-1.*
