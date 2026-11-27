# ECOS-F:8:1 — D-4 Admission Contract Specification

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01**. Date: 2026-11-27.
>
> **REALISATION RECORD — SPECIFICATION ONLY.** Commission question Q4.
> Produces the admission representation for
> `ecos/understanding/<name>@<version>`: admission obligations,
> validation obligations, CR-9 classification obligations, failure
> classes. No admission changes are authorised (commission EX-5); the
> named pipeline is consumed exactly as certified (ADR-0154; ECOS-CON-ADM-01
> per BC-1).

---

## 1. Governing rule (consumed unchanged)

The Understanding Artefact enters the system **exclusively** through the
named admission pipeline **Construct → Ingest → Validate → Arbitrate →
Coerce** (ADR-0154 D-2), staged as mapped by **ECOS-CON-ADM-01** §3
(BC-1; :8:0 D-5 §1.2). The class is a new artefact class: it consumes
certified pipeline machinery in full — it is **not** a seam extension
(ECOS-CON-ADM-01 §4 D1). Certified fail-closed behaviour is preserved
unchanged; denials persist nothing; no bypass exists
(INV-8-11..INV-8-13).

## 2. Stage-by-stage admission representation (Q4)

| Stage | Class obligation | Realisation |
|---|---|---|
| **Construct** | Identity binding per ADR-0151 | The candidate is constructed with its identity tuple `{ecos/understanding, name, version}` (SP-2); identity well-formedness checked here (INV-8-1..INV-8-3); a constructed candidate is a proposal, never a record |
| **Ingest** | Provenance carriage begins | PR-1..PR-6 carriage floor attached (D-3 §1); replay pins (R-C5) attached; the candidate travels with its provenance — provenance never becomes trust (ADR-0157 D-5) |
| **Validate** | Fail-closed validation; typed failures at the earliest layer | Validation obligations per §3 below; failures typed per FR-CAN-1 (ADR-0154 D-6); round-trip byte-identity posture inherited from the certified estate (R-5); denials persist nothing |
| **Arbitrate** | **Conformant-by-absence** | The class consults no authority at understanding time (ECOS-CON-ADM-01 §3; :8:0 D-5 §1.2 Arbitrate row). If any future class behaviour required authority consultation, that is new Realisation Activity under D-CON-1, authority-commissioned — not authorised here (routed concern RC-A, :8:0 D-5 §5) |
| **Coerce** | Output integrity; fail-closed output posture | The coerced output is the durable record exactly as specified (D-1): blocks complete, absence guarantees enforced (D-1 §3); no permission records persisted (ADR-0154 D-4) |

## 3. Validation obligations (Q4)

Validated at Validate (and construction-time where structural), in
order; first failure fails typed and loud:

| # | Obligation | Failure class | Trace |
|---|---|---|---|
| V-1 | Identity well-formed: tuple exact, namespace `ecos/understanding`, version non-empty, no category in identity | Typed (FR-CAN-1 class) | INV-8-1..INV-8-3 |
| V-2 | Carriage floor complete: all six PR elements present and answerable | **FF-9** fail closed | INV-8-6, INV-8-9; ADR-0157 D-5 |
| V-3 | Reference well-formedness: every R-C1..R-C6 reference is an L2 reference over an L1 identity; no discovery expression persisted; no locator persisted | Typed | INV-8-18, INV-8-19; ADR-0152 D-I/D-C |
| V-4 | Must-not-travel: no trust verdict/grant/interpretation/acceptance in any provenance element or field | Typed | INV-8-8; ADR-0157 D-5 |
| V-5 | Absence guarantees: no trust fields, no Engram machinery, no governance fields, no lifecycle machinery | Typed | INV-8-15..INV-8-17, INV-8-26 |
| V-6 | Lineage obligation: identity-constituting events carry `supersedes`/`derived_from` to the predecessor | Typed | INV-8-4; ADR-0151 D-4 |
| V-7 | Source completeness: at least one R-C1 source reference | Typed | D-2 §R-C1 |
| V-8 | Round-trip byte-identity: coerced record re-reads byte-identical | Typed | R-5; certified estate posture |
| V-9 | Integrity context: canonical production digest present and verifiable | Typed | PR-6; R-C5 |

## 4. CR-9 classification obligations (Q4; M6-5)

Every admission delta introduced by the class is classified through
**D-CON-1 CR-9** (conformance ≠ total realisation) as required by M6-5:

- The delta set is the mapping between the Store Seam admission model
  and the named pipeline as consumed by this class (ECOS-CON-ADM-01
  §3/§5): identity binding at Construct; provenance carriage at Ingest;
  validation surface at Validate; conformant-by-absence at Arbitrate;
  output integrity at Coerce.
- Each delta carries a classification record; the classification record
  set is a **certification-evidence obligation** (M6-5).
- The classification record set is **produced in :8:3 scope**
  (ECOS-F:8:3 Admission Integration — :8:0 D-5 §1.4); this work unit
  specifies the obligation and the obligation's traceability, and does
  not pre-classify on :8:3's behalf.

## 5. Failure classes (Q4)

| Failure | Class | Posture |
|---|---|---|
| Carriage-floor / provenance unanswerable | FF-9 | Fail closed; nothing persists |
| Identity/reference/structure validation failure | Typed per FR-CAN-1 (ADR-0154 D-6) | Earliest layer; loud; nothing persists |
| Denial at any stage | Denial condition | **Denials persist nothing**; no bypass; no default-admit |
| Trust content detected | Typed invariant failure | Record inadmissible; route per D-CON-1 CR-3 if the design intended it |

No new failure classes are created; all classification is into the
canonical failure registry FR-CAN-1 (ADR-0152 D-H posture, consumed).

## 6. Restriction conformance

Admission semantics unchanged (EX-5): the pipeline machinery, stage
order, fail-closed properties and denial behaviour are consumed exactly
as certified. The class introduces obligations *on the candidate*, not
changes *to the pipeline*. Trust persistence/propagation remain
prohibited (EX-13/EX-14). AC-08-2/ADR-C11 concerns untouched (commission
§7).

*End of D-4.*
