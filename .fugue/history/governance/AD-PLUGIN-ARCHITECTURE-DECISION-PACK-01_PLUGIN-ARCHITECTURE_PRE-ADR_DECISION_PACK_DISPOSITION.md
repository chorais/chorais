# AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 — Plugin Architecture Pre-ADR Decision Pack

| Field | Value |
|---|---|
| Record type | Authority disposition record (executor receipt) |
| Disposition ID | AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 |
| Date | 2026-10-22 |
| Authority | figurativelycthulhu (Tech Lead) |
| Status | PRE-ADR DECISION PACKAGE — RECORDED |
| Recorded by | Fugue Executor |
| Consumes | Plugin Architecture Evidence Preparation Review (D1–D12) — `.fugue/history/ECOS-ecosystem-expansion/PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/` |
| Identifier gaps | None — this act carries its own disposition ID |
| Effect boundary | Records provisional positions only. No ADR commissioned. No position adopted into architecture. No evidence amended. |

---

## §1 — Verbatim authority text

AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01

AUTHORITY DECISION PACK
Plugin Architecture ADR
Pre-Drafting Authority Positions

Disposition ID:      AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01
Date:                2026-10-22
Authority:           figurativelycthulhu (Tech Lead)
Status:              PRE-ADR DECISION PACKAGE
Purpose:             Establish provisional authority positions for ADR drafting
                     using the completed Plugin Architecture Evidence
                     Preparation Review.

PURPOSE
-------

The Plugin Architecture ADR has not yet been commissioned.

The evidence-preparation review is complete.

Authority therefore records preliminary architectural positions to guide:

- ADR scoping
- ADR drafting
- Authority discussion
- Successor reviews

These positions are working authority positions.

They may be amended before ADR ratification.

EVIDENCE BASIS
--------------

Authority reviewed:

- D1 Plugin Identity Review
- D3 Capability Advertisement Review
- D4 Dependency Advertisement Review
- D5 Provenance Review
- D8 Governance Profile Review
- D11 Evidence Matrix
- D12 ADR Readiness Assessment

Authority notes that the evidence foundation is assessed READY FOR ADR DRAFTING.

No ADR is commissioned by this act.

----------------------------------------------------------------------
DECISION GROUP A
PLUGIN IDENTITY
----------------------------------------------------------------------

A1
Substrate Plugin Status

Authority position:

A substrate plugin is an architectural concern.

A substrate plugin is not merely a packaging mechanism.

A substrate plugin:

- participates in admission
- participates in capability advertisement
- participates in dependency declaration
- participates in execution
- participates in governance

Accordingly:

Substrate Plugin
is recognised as a first-class architectural concept.

A2
Plugin Identity Category

Authority position:

A future ADR should consider whether:

Plugin

becomes a formal ADR-0100 identity category.

Current leaning:

FAVOURABLE

No category is created by this act.

A3
Multiple Plugin Systems

Authority position:

The evidence does not support runtime unification.

Current interpretation:

Substrate Plugins
Runtime / ECOS concern

Web Plugins
DX / GOV concern

Editor Extensions
DX concern

Current leaning:

Shared vocabulary
YES

Shared runtime
NO

----------------------------------------------------------------------
DECISION GROUP B
CAPABILITIES
----------------------------------------------------------------------

B1
Capability Advertisement

Authority position:

Capabilities are already participating in:

- admission
- selection
- governance
- enforcement

The future ADR should treat capabilities as first-class plugin concepts.

B2
Capability-Based Requirements

Authority position:

Capability-class requirements appear:

- useful
- implementable
- architecturally consistent

Current leaning:

FAVOURABLE

Example shape:

Requires:

vector-storage

rather than:

Requires:

qdrant

No adoption occurs by this act.

B3
Capability Resolution

Authority position:

Capability declaration does not imply capability resolution.

A requirement:

vector-storage

does not automatically resolve to:

qdrant

or any other implementation.

No generic resolver is created.

ADR-0100 A5 remains binding.

----------------------------------------------------------------------
DECISION GROUP C
DEPENDENCIES
----------------------------------------------------------------------

C1
Dependency Classes

Authority position:

Dependencies and capabilities are not the same concern.

Current leaning:

Identity Dependencies

Capability Dependencies

Resource Dependencies

should remain separately representable.

C2
Plugin-to-Plugin Dependencies

Authority position:

Evidence indicates that no substrate plugin→plugin dependency model currently exists.

A future ADR should explicitly determine whether such a concept should exist.

Current position:

UNDECIDED

C3
Dependency Grammar

Authority position:

Dependency declaration remains an ADR concern.

The future ADR should determine:

- dependency classes
- range semantics
- compatibility semantics

using DE evidence.

----------------------------------------------------------------------
DECISION GROUP D
RESOURCES
----------------------------------------------------------------------

D1
Resource Declaration

Authority position:

Resource declaration appears materially absent.

Current leaning:

A future plugin architecture should support declaration of:

- required resources
- optional resources
- forbidden resources

D2
Resource Examples

Evidence suggests future declarations may describe:

- network
- filesystem
- databases
- message buses
- vector stores
- external APIs
- web exposure
- Sutarti exposure

No schema is adopted.

D3
Resource Independence

Authority position:

Resources are distinct from:

- identity
- capability
- dependency

Resources should not be collapsed into other models.

----------------------------------------------------------------------
DECISION GROUP E
PROVENANCE
----------------------------------------------------------------------

E1
Plugin Provenance

Authority position:

Plugin provenance is a first-class architectural concern.

The future ADR should include an explicit provenance section.

E2
Boundary Survival

Authority position:

The central provenance question is:

What provenance must survive
plugin boundaries?

This is an ADR-owned decision.

E3
Current Estate

Authority notes:

Provenance exists today.

The principal concern is not provenance creation.

The principal concern is provenance consistency.

----------------------------------------------------------------------
DECISION GROUP F
GOVERNANCE
----------------------------------------------------------------------

F1
Governance Participation

Authority position:

Governance already participates in:

- admission
- selection
- availability
- execution

The future ADR should consume these findings.

F2
Governance Profiles

Authority position:

Plugin-declared governance profiles appear absent.

Current leaning:

A future architecture should evaluate whether plugins may declare governance requirements.

No profile model is adopted.

F3
Governance Scope

Authority position:

The Plugin Architecture ADR should consume governance machinery.

It should not redesign governance machinery.

----------------------------------------------------------------------
DECISION GROUP G
TRUST & INTEGRITY
----------------------------------------------------------------------

G1
Trust

Authority position:

Trust already exists as a layered architecture:

Discovery

↓

Federation

↓

Execution

The future ADR should integrate with trust.

The ADR should not replace trust.

G2
Integrity

Authority position:

Evidence demonstrates multiple integrity models:

- hashes
- signatures
- deterministic validation
- authority admission
- replay equality
- XM8 byte identity

The future ADR should evaluate integrity participation.

No integrity model is selected by this act.

----------------------------------------------------------------------
DECISION GROUP H
EXPOSURE
----------------------------------------------------------------------

H1
Exposure Shape

Authority position:

Current exposure mechanisms appear to include:

- registry access
- CLI Mode B
- Sutarti integration
- web integration

H2
Plugin Exposure

Authority position:

A future ADR should determine:

- callable exposure
- API exposure
- Sutarti exposure
- plugin-to-plugin exposure

Current position:

OPEN

----------------------------------------------------------------------
DRAFTING GUIDANCE
----------------------------------------------------------------------

Authority directs that any future ADR should:

- consume the evidence review
- consume ECOS-D outputs
- consume the gap registers
- consume the U-C recommendations

The ADR should not:

- invent evidence
- redesign unrelated architecture
- violate ADR-0095 through ADR-0100
- introduce a generic capability resolver
- collapse identity, capability, dependency, resource,
  provenance, or governance into a single concept

----------------------------------------------------------------------
FINAL POSITION
----------------------------------------------------------------------

Authority determines that:

Evidence Gathering
COMPLETE

Architecture Questions
IDENTIFIED

ADR Drafting
PERMISSIBLE

ADR Ratification
PREMATURE

Further authority discussion is expected prior to ADR commissioning.

DISPOSITION
-----------

PLUGIN ARCHITECTURE

PRELIMINARY AUTHORITY POSITIONS

RECORDED

---

## §2 — Recorded effects

1. **Provisional positions recorded** for decision groups A–H. Each group carries its own non-adoption clause (A2, B2, D2, F2, G2) or open state (C2, H2); nothing is adopted, commissioned, or created by this act.
2. **Mapping to the D12 §3 decision inputs** (the 11 items D12 identified as requiring authority dispositions):

| D12 §3 item | Decision-pack position | State after this act |
|---|---|---|
| 1. Intake (a)/(b) | Not addressed | OPEN |
| 2. P-4 unification timing | Not addressed (remains deferred per AD-ECOS-D-CLOSURE-REVIEW-01 §P-4) | OPEN (deferred) |
| 3. Capability-operator adoption | B2 — FAVOURABLE leaning; no adoption | Provisional position recorded |
| 4. Dependency format + ranges (DE-4) | C3 — remains an ADR concern, using DE evidence | Provisional method direction |
| 5. Plugin identity model | A1 — Substrate Plugin first-class; A2 — ADR-0100 category FAVOURABLE leaning, no category created | Provisional position recorded |
| 6. System convergence (PG-7) | A3 — shared vocabulary YES / shared runtime NO | Provisional position recorded |
| 7. Trust layering depth | G1 — integrate with trust; do not replace | Provisional position recorded |
| 8. Exposure surface set | H2 — OPEN | OPEN |
| 9. Vocabulary unification (runtime string-sets vs ADR-0068 Proposed) | Not directly addressed (B1 first-class capabilities; B3 no resolver) | OPEN |
| 10. Integrity model selection | G2 — evaluate integrity participation; no model selected | Provisional method direction |
| 11. ADR commissioning | Not commissioned; drafting PERMISSIBLE, ratification PREMATURE | OPEN — with authority |

3. **Drafting guidance recorded verbatim** (§1): any future ADR consumes the evidence review, ECOS-D outputs, the gap registers, and the U-C recommendations; it does not invent evidence, redesign unrelated architecture, violate ADR-0095 through ADR-0100, introduce a generic capability resolver, or collapse identity / capability / dependency / resource / provenance / governance into a single concept.
4. **Effect on the evidence-preparation review:** none. The D1–D12 deliverables stand as filed (2026-10-22); this act consumes them and amends nothing. A cross-reference has been added to `00-COMMISSION-RECORD.md` (§6).

## §3 — Executor consistency observations (non-authoritative)

No contradictions identified between the provisional positions and:

- **ADR-0100 A5** (no generic Trait→Identity resolver) — reaffirmed by B3.
- **ADR-0100 §Decision 3 no-collapse rule** — reinforced by C1 and D3 (identity / capability / resource dependencies separately representable; resources not collapsed).
- **ADR-0096** (deterministic selection & identity freeze) — consistent with B1/B2: capability-class requirements already participate in deterministic selection before freeze (`chorais/runtime/admissibility.py` L452–482), and B3 requires no resolution into identity.
- **ADR-0093 EBA-P** (F3/G1 consume-not-redesign) — consistent with the D8 §1 finding that admission machinery exists at registry and execution layers.
- **D1–D12 evidence** — A1/A3, D1, E1–E3, F1–F2, G1–G2, H1 each restate recorded findings without extending them.

These observations are the executor's; the positions remain authority-owned and amendable per the pack's own terms.

## §4 — Disposition

AD-PLUGIN-ARCHITECTURE-DECISION-PACK-01 — **RECORDED**.

No ADR drafting has been undertaken by this recording. ADR drafting is PERMISSIBLE and ratification is PREMATURE per the pack; commissioning remains with authority, and further authority discussion is expected prior to commissioning.