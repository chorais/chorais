# Successor Tranche Charter — DRAFT

```text
Artefact:   SUCCESSOR_TRANCHE_CHARTER.md
            (successor-charter-formation.md v1.0; fugue-tranche-closure
            v1.1 Phase 9)
Origin:     Generated from RA-CORE:1 closure evidence
Originating tranche: RA-CORE:1 — Registry Core
Date:       2026-11-25
```

## 1. Charter Status

```text
Status:     DRAFT

Authority:  NOT APPROVED
```

This charter is successor-planning evidence. It does not create, open, or
approve a successor tranche; it grants no authority. It remains draft
material until explicitly approved by the Authority. The successor tranche
comes into existence only through an Authority commission (expected form:
RA-TAX-2-COMMISSION-01) and a lawful fugue-tranche-open transition.

## 2. Proposed Successor Identity

```text
Proposed tranche identifier: RA-TAX:2
Proposed tranche name:       Registry Taxonomy
```

Source: programme tranche sequence (tranche-map.md; programme-map.md §Expected
Tranches; AD-RA-CORE-1-REVIEW-01 §8 "READY TO CHARTER"). Not invented —
recorded in the programme estate.

## 3. Strategic Objective

Define the registry taxonomy — families, types, and their allocation rules —
as the second layer of the canonical Registry Architecture, so that the
single logical registry surface established by RA-CORE:1 acquires its
classification system independent of any implementation. The successor
solves the programme problem that the Registry currently has a semantic
surface and object/identity contracts but no ratified vocabulary for how
registry objects are organised into families and types.

## 4. Capability Objective

Close the capability gap between a defined Registry Core (DEMONSTRATED —
four ratified specifications) and a classified Registry: no family model,
type model, or allocation rules exist in the architecture. Traceable to:
RA-CORE-1-CAPABILITY-ASSESSMENT.md §3 (taxonomy/families/types NOT ACHIEVED
— reserved to RA-TAX:2); reconciliation routing table (T-7/T-10, G-7, G-8,
G-10, T-8 → RA-TAX:2); CC-6 (Amendment A2).

## 5. Evidence Basis

- Capability findings: RA-CORE-1-CAPABILITY-ASSESSMENT.md §2–§3.
- Deferred work: reconciliation-report.md §7 routing table.
- Routed work: T-7/T-10 (vocabularies/naming), G-7 (cross-family
  references), G-8 (family advertisement class), G-10 (family dual sense),
  T-8 (compatibility interaction, shared with RA-API:4).
- Authority decisions: AD-RA-CORE-1-REVIEW-01 §8 (READY TO CHARTER; §10
  directs RA-TAX-2-COMMISSION-01 preparation); CC-6 (AD-REGISTRY-ARCHITECTURE-A1
  §3); AD-WS2 §4 (Q-8 reservation confirms taxonomy is in scope for RA-TAX:2).
- Closure findings: closure-record.md Strategic Outcome (Programme Vision
  PARTIAL — taxonomy is the next required layer).

## 6. Proposed Scope

IN SCOPE (evidence-supported only):

- Top-level registry families: definition, justification, ratification
  (CC-6)
- Family-allocation rules (CC-6)
- Cross-family relationship rules (CC-6; G-7)
- Registry type model and its relation to families (ACX-2 — type must not
  be assumed to be the highest-level classification without analysis)
- Resolution of family dual sense (G-10) and family advertisement class
  (G-8)
- Reconciliation of category vocabulary and naming divergences (T-7/T-10)
  into a ratified taxonomy
- Compatibility-model interaction as it affects classification (T-8 —
  taxonomy side only)

Proposed outputs (programme tranche design, RA-TAX:2 row):
`registry-taxonomy-v1.md`, `registry-family-v1.md`, `registry-type-v1.md`.

Acceptance focus (programme estate): Registry families, types and
allocation rules fully defined.

## 7. Proposed Non-Goals

OUT OF SCOPE:

- Federation and convergence (reserved to RA-FED:5 — programme structure;
  AD-WS2 §4)
- API contract design (reserved to RA-API:4; R-2 lineage)
- Relationship semantics beyond family-allocation rules (reserved to
  RA-REL:3)
- Any implementation (Go code, RegistryHub modification, Lattice —
  programme non-goals; B1 pause in force)
- Runtime work; replication; RegistryHub replacement; runtime migration
  (programme-charter §8)
- ADR status reconciliation / remediation (T-1, G-13, T-13 — routed to
  FCQR / GOV-DEBT-1; programme observes only)
- Identity issuance mechanics and retirement (routed to later tranche /
  successor authority — OC-4)
- Provenance durability mechanism design (T-4 — later tranche / ADR stream)

## 8. Authority Requirements

- Authority Required: an Authority commission opening RA-TAX:2 (no such
  commission exists — the next expected authority event is
  RA-TAX-2-COMMISSION-01, per AD-RA-CORE-1-REVIEW-01 §10).
- Authority Already Present: programme-level authority to specify taxonomy
  (programme-charter §7 RA:2 tranche definition; CC-6; tranche sequence);
  ratified foundations bind successor work (R-7 input set; WF-6..8).
- Authority Missing: none identified beyond the commission itself. Any
  amendment to tranche outputs, structure, or completion conditions remains
  an Authority act (precedent: AD-REGISTRY-ARCHITECTURE-A1).
- Unknown authority: none recorded.

## 9. Entry Preconditions

| # | Precondition | Class | Evidence |
|---|---|---|---|
| EP-1 | Predecessor tranche closed with preserved evidence | MET | RA-CORE:1 CLOSED; state/ preserved; prior-tranche.md created |
| EP-2 | TIER-1 charter provenance available | MET | Four ratified outputs + DECOR + SUCCESSOR_INPUTS.md |
| EP-3 | Authoritative input set current | MET | R-7 — Authoritative Input Set v1; no materially contradictory evidence |
| EP-4 | Programme in inter-tranche state | MET (upon closure execution) | Registry INDEX transition to INTER-TRANCHE accompanies this closure |
| EP-5 | Authority commission issued | UNMET | RA-TAX-2-COMMISSION-01 not yet issued (expected next authority event) |
| EP-6 | Standing pauses compatible with tranche scope | MET | B1..B9 constrain implementation, not specification; none names taxonomy work |
| EP-7 | T-8 taxonomy-side dependency from RA-API:4 direction | UNKNOWN | T-8 is shared with RA-API:4; sequencing of its API-side resolution is an Authority sequencing decision |

No automatic conversion of UNMET/UNKNOWN entries is permitted.

## 10. Candidate Work Streams

Recommendations only — not approved work units:

```text
WS-1 Taxonomy Foundations
Purpose:   define family and type as architectural concepts; resolve
           family dual sense (G-10) and advertisement class (G-8)
Evidence:  corpus review §8; ACX-2; registry-object-v1 §2.3/§4

WS-2 Family Model
Purpose:   define, justify, and ratify top-level families; allocation
           rules; cross-family relationship rules (CC-6, G-7)
Evidence:  CC-6; RD-8 (families keep meaning and authority local)

WS-3 Type Model & Vocabulary Reconciliation
Purpose:   define the type model; reconcile T-7/T-10 vocabulary and
           naming divergences into a ratified taxonomy
Evidence:  corpus review §6; registry-object-v1 §4

WS-4 Taxonomy Specification
Purpose:   author registry-taxonomy-v1.md, registry-family-v1.md,
           registry-type-v1.md
Evidence:  programme tranche design (RA-TAX:2 outputs)
```

## 11. Success Criteria

```text
Strategic Success:  the Registry architecture acquires a ratified,
                    implementation-neutral classification system such that
                    any conforming implementation can organise registry
                    objects into families and types without
                    implementation-specific behaviour.

Capability Success: registry-taxonomy-v1.md, registry-family-v1.md, and
                    registry-type-v1.md produced and accepted; CC-6
                    satisfied (families defined, justified, related,
                    ratified; allocation rules exist); families/types
                    consistent with the ratified identity model and the
                    C-6 concept separation.
```

Measurable without implementation details.

## 12. Deferred Work Consumed

| Deferred item | Source | Rationale | Expected destination |
|---|---|---|---|
| T-7 / T-10 vocabulary + naming divergences | reconciliation routing table | Core taxonomy raw material | Absorbed by WS-3 |
| G-7 cross-family reference semantics | reconciliation routing table | CC-6 cross-family rules | Absorbed by WS-2 |
| G-8 family advertisement class | reconciliation routing table | Family definition completeness | Absorbed by WS-1 |
| G-10 family dual sense | reconciliation routing table | Coherent "family" definition | Absorbed by WS-1 |
| T-8 compatibility interaction (taxonomy side) | reconciliation routing table | Classification/versioning interaction | Partially absorbed (taxonomy side); API side remains routed to RA-API:4 |
| CC-2 taxonomy share (3 of 12 artefacts) | DECOR Design L77–84 | Programme tranche sequence | Absorbed by WS-4 |

## 13. Risks

- **Authority risk:** the successor cannot open without a commission;
  pre-opening work beyond drafting would breach authority discipline.
- **Capability risk:** none recorded — the capability gap is well-evidenced
  and bounded (CC-6).
- **Dependency risk:** T-8 spans RA-TAX:2 and RA-API:4; its API-side
  resolution order is an Authority sequencing decision (EP-7 UNKNOWN).
- **Governance risk:** ACX-2 warns that the current RegistryHub
  organisation (Type as de-facto top level) may not correspond to the
  future architecture — the tranche must not treat implementation
  classification as normative (same class of risk as RA-CORE:1 AP-3).

## 14. Recommended DECOR Seed

Advisory only; the opening DECOR remains a separate artefact.

```text
Proposed DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2
Proposed mandate:      define the registry taxonomy — families, types,
                       and allocation rules — as an implementation-neutral
                       architectural layer over the ratified Registry Core
Proposed routing themes:
  - T-8 (API side) → RA-API:4
  - family/type relationship material beyond allocation rules → RA-REL:3
  - anything surfacing federation/convergence implications → RA-FED:5
  - FCQR / ADR-governance observations → FCQR / GOV-DEBT-1 (observe only)
Proposed binding inputs: Authoritative Input Set v1 (R-7); registry-core-v1
  C-1/C-3/C-5/C-6; registry-object-v1 §2.3/§4; registry-identity-v1 I-1..I-11;
  RD-8; ACX-2; CC-6; WF-6..8; AF-1..4
```

## Confidence Assessment

```text
Tier 1 (explicit approved successor charter inputs): PARTIAL — the
  programme tranche design and CC-6 are approved authority acts, but no
  RA-TAX:2 commission exists yet.
Tier 2 (closure evidence): STRONG — ratified outputs, routing table,
  capability assessment, and the Authority's READY TO CHARTER
  determination all align.
Tier 3 (indirect substitutes): LIMITED USE — ACX-2 is context only,
  non-authoritative.

Overall: 55 (MEDIUM-HIGH) — charter formation stands on ratified
foundations and a recorded Authority direction (AD-RA-CORE-1-REVIEW-01
§8/§10), but remains DRAFT pending the commission. Decoupled from
lawfulness: approval is a separate Authority decision.
```

## Approval Model

Possible outcomes (Authority only): APPROVED / APPROVED WITH AMENDMENTS /
REJECTED / SUPERSEDED. This procedure always produces DRAFT.

---

```text
END OF SUCCESSOR TRANCHE CHARTER (DRAFT)

SUCCESSOR_TRANCHE_CHARTER.md — successor-charter-formation.md v1.0
Status: DRAFT · Authority: NOT APPROVED
```
