# Tranche DECOR — RA-TAX:2

> Programme record — promoted from working state
> (`.fugue/state/REGISTRY-ARCHITECTURE/tranche-decor.md`) by
> `fugue-tranche-open` v1.9 Phase 6, 2026-11-25. Faithful promotion; the
> authoritative copy lives here. Mutable while RA-TAX:2 is open; protected
> on ratification and closure.

Status: ACTIVE
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2 (Registry Taxonomy Tranche
Activation) — activated 2026-11-25 by RA-TAX-2-COMMISSION-01 + Phase 3
Opening Interview grants (A1/A2/A3) + Phase 3A context
Charter provenance: TIER-1 (`RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md` DRAFT /
NOT APPROVED — planning evidence; RA-TAX-2-COMMISSION-01 GOVERNS where
differences exist — interview §3)
Structure: five sections per fugue-governance/decor-model.md §3

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| R-TAX-1 | Programme principles bind | RA-P1..RA-P5 bind all RA-TAX:2 work (APPROVED, interview §5) |
| R-TAX-2 | Non-goals bind | Commission §10 non-goals bind, including the naming-catalogue clause: no naming catalogue without ownership, allocation, authority, and classification semantics (APPROVED, interview §5) |
| R-TAX-3 | Core outputs not re-derived | Ratified RA-CORE:1 outputs (`registry-core-v1.md`, `registry-object-v1.md`, `registry-identity-v1.md`) are governing inputs and shall not be re-derived (APPROVED, interview §5; commission §4) |
| R-TAX-4 | Corpus reuse discipline | Authoritative Input Set v1 (`registry-architecture-corpus-review-v1.md`) carried; Recover Once, Reuse Many Times (APPROVED, interview §5; AD-WS1-CORPUS-REVIEW-01 §AD-2) |
| R-TAX-5 | Findings bind | WF-6..WF-8 and AF-1..AF-4 are binding architectural context (APPROVED, interview §5) |
| R-TAX-6 | Candidate disposition discipline | Every family candidate receives an explicit disposition — Accepted / Modified / Split / Merged / Rejected — with rationale (AC-T6) (APPROVED, interview §5) |

## Design

**Mandate.** Define the registry taxonomy — Families, Types, Instances,
Allocation Rules, Classification Semantics — as an implementation-neutral
architectural layer over the ratified Registry Core (commission §1–§2, §4;
interview §4). The taxonomy organises **meaning, not implementation**
(ACX-T1): semantic classification, never structural reflection of code,
file, or repository layout absent architectural justification.

**Scope boundaries.** In scope: top-level Registry Families — definition,
justification, ratification (CC-6); family-allocation rules (CC-6); the
Family/Type/Instance hierarchy and how Registry Objects participate in it
(Q-A2A, AC-T2); type model and its relation to families (Q-A2; ACX-2 — Type
must not be assumed the highest classification without analysis);
cross-family reference rules at taxonomy level (Q-A5, AC-T5); taxonomy
aspects of T-7/T-10/G-7/G-8/G-10/T-8; Candidate Family Inventory production
and disposition (commission §7; AC-T6). Deliverables: D-5
`registry-taxonomy-v1.md`, D-6 `registry-family-v1.md`, D-7
`registry-type-v1.md` (commission §8).

**Exit expectations (acceptance framework AC-T1..AC-T7, commission §9).**
Closure/ratification will require: AC-T1 families Defined · Justified ·
Related · Ratified with allocation rules (satisfies CC-6 at tranche level);
AC-T2 Family/Type/Instance distinction explicit and internally consistent;
AC-T3 implementation-neutral; AC-T4 equivalent objects classify consistently
across implementations; AC-T5 cross-family references defined without
architecture contradictions; AC-T6 every candidate dispositioned with
rationale; AC-T7 outputs sufficient to enable RA-REL:3 without additional
recovery work. Answers required to Q-A1..Q-A7 (commission §5).

**Programme outcomes supported.** CC-6 (Registry Families Defined — primary;
tranche-level via AC-T1); CC-2 (Tranche Outputs Complete — 3 of 12
artefacts: registry-taxonomy-v1, registry-family-v1, registry-type-v1);
CC-3 contribution (Discovery/Query classification semantics groundwork;
foundation established by RA-CORE:1). Supports programme acceptance criteria
AC-1/AC-2 of `programme-completion-model.md` §3.

**Guiding statement** (`programme-charter.md` §2): The Registry — not
A Registry.

### Non-Goals

- Implement Go code (programme non-goals; B1)
- Modify RegistryHub (commission §10)
- Implement Lattice (commission §10; programme-charter §8)
- Define APIs (commission §10 — reserved to RA-API:4)
- Define Federation (commission §10 — reserved to RA-FED:5)
- Define Convergence (commission §10 — reserved to RA-FED:5)
- Define Runtime Behaviour (commission §10)
- Define Issuance Protocols (commission §10)
- Define Identity Retirement (commission §10)
- Repair ADR Status Drift (commission §10 — observe only; T-1/G-13/T-13)
- Produce a naming catalogue without ownership, allocation, authority, and
  classification semantics (commission §10)
- Resolve the API side of T-8 (A3: "RA-TAX:2 shall not attempt to resolve
  API behaviour. That work remains routed to RA-API:4")
- Relationship semantics beyond family-allocation rules (interview §7;
  reserved to RA-REL:3)

## Extensions

**Work streams authorised** (adapted from charter §10 candidate streams to
the commission's Q-A/AC-T framework; source: Authorised — commission +
TIER-1 charter as planning evidence):

- **WS-1 Taxonomy Foundations** — define Family, Type, and Instance as
  architectural concepts; establish the Family/Type/Instance hierarchy and
  object participation (Q-A1, Q-A2, Q-A2A); resolve family dual sense (G-10)
  and family advertisement class (G-8); test the Authority hypotheses
  (Family > Type > Instance; meaning owned by Families first — 4A/4B/4C;
  ACX-T2 Domain-vs-Family distinction; ACX-T6 Family-or-Type question).
- **WS-2 Family Model & Candidate Inventory** — produce and evaluate the
  Candidate Family Inventory (minimum: Runtime, Authority, Evidence,
  Knowledge, Observation, Execution, Extension, Cognition; plus Governance,
  Capability, Topology per interview §4F); define, justify, and ratify
  top-level families; allocation rules; cross-family reference rules (CC-6;
  Q-A3, Q-A4, Q-A5, Q-A7; AC-T1, AC-T5, AC-T6).
- **WS-3 Type Model & Vocabulary Reconciliation** — define the type model
  and instance participation; reconcile T-7/T-10 vocabulary and naming
  divergences into a ratified taxonomy (Q-A2, Q-A6; AC-T2, AC-T4).
- **WS-4 Taxonomy Specification** — author D-5/D-6/D-7 against AC-T1..AC-T7.

### Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| `RA-CORE-1/reconciliation-report.md` §7 routing table; `prior-tranche.md` §Deferred Items | T-7 (vocabulary divergence) | RA-TAX:2 — absorbed by WS-3 | Adopted |
| same | T-10 (naming divergence) | RA-TAX:2 — absorbed by WS-3 | Adopted |
| same | G-7 (cross-family reference semantics — taxonomy side) | RA-TAX:2 — absorbed by WS-2 | Adopted |
| same | G-8 (family advertisement class) | RA-TAX:2 — absorbed by WS-1 | Adopted |
| same | G-10 (family dual sense) | RA-TAX:2 — absorbed by WS-1 | Adopted |
| same | T-8 (compatibility interaction) — taxonomy side only | RA-TAX:2 (A3: "RA-TAX:2 may resolve the taxonomy side of T-8") | Adopted (taxonomy side) |
| same | T-8 API side | RA-API:4 | Still Open elsewhere — out of scope (A3; interview §7) |
| `RA-CORE-1/closure-record.md` CC-2 remainder | CC-2 taxonomy share — 3 of 12 artefacts | RA-TAX:2 | Adopted |
| same routing table | Federation/convergence implications (if surfaced) | RA-FED:5 | Deferred (route-out on discovery) |
| same routing table | Relationship semantics beyond allocation rules | RA-REL:3 | Deferred (route-out) |
| same routing table | FCQR / ADR-governance observations (T-1, G-13, T-13) | FCQR / GOV-DEBT-1 | Deferred — observe only, disposition is not permitted (interview §7) |

### Inherited Programme Obligations

- CC-6 at tranche level via AC-T1 — families defined, justified, related,
  ratified; family-allocation rules exist (`programme-completion-model.md`
  §CC-6; commission §9 AC-T1).
- CC-2 tranche share — three versioned artefacts produced and ratified
  (`programme-completion-model.md` §CC-2; commission §8).
- Resolution set §6 — resolve the taxonomy aspects of G-7, G-8, G-10, T-7,
  T-8, T-10; route items outside taxonomy scope (commission §6).
- Enablement — outputs sufficient to charter RA-REL:3 without additional
  recovery work (AC-T7; AD-RA-CORE-1-REVIEW-01 §8).

## Constraints

- **RA-P1..RA-P5** — programme principles bind (`programme-charter.md` §6;
  R-TAX-1). RA-P1: RegistryHub is the reference implementation, not the
  specification.
- **B1** — ADR-RX-01 no-implementation pause, in force unlifted
  (`prior-tranche.md`; A1 "None Required").
- **B2, B4** — recorded in force and adjacent (post-closure activation
  authority; provider-validation claim boundary).
- **B3** — O-R10 consensus-before-arbitration.
- **B5** — XM8 freeze discipline (authoritative digest `c9561e06…93`).
- **B6** — HITL-3 reference corpus sentinels.
- **B7** — protected areas: `docs/adr/`, `docs/design/`, `docs/architecture/`
  approval-gated; `archive/` always protected. Interview §10: no direct
  writes to those areas expected during tranche execution.
- **B8** — thirteen ECOS-F standing pauses carried unlifted; Lattice
  DF-B/DF-C uncommissioned (ADR-0142 AD-05).
- **B9** — additive baseline discipline; historical records never edited.
- **A6/R-4** — FCQR concerns are not inherited debt; FCQR concerns remain
  FCQR concerns; disposition authority remains with FCQR and successor
  authorities.
- **R-7** — Authoritative Input Set v1 is the single architecture input set
  (R-TAX-4).
- **R-8** — WF-6..WF-8, AF-1..AF-4 binding (R-TAX-5).
- **Commission §10 non-goals** — binding (R-TAX-2).
- **A3 ownership boundaries** — taxonomy side of T-8 only; API behaviour →
  RA-API:4; relationship semantics → RA-REL:3; federation implications →
  RA-FED:5 (interview §2 A3, §7).
- **Activation boundaries** — this DECOR governs tranche scope only;
  programme-level records (`programme-charter.md`, `programme-map.md`,
  completion model) are not mutated by tranche work; opening records follow
  `fugue-tranche-open` v1.9; Governance Core record-class and mutation rules
  apply in full.
- **FM-M3 position** — Authority Context (interview 4A–4F, ACX-T1; Phase 3A
  ACX-T2..ACX-T6) is informational and non-authoritative: hypotheses to be
  validated or rejected from evidence, never silently adopted as
  architecture.

## Opportunities

- Evaluate additional candidate families beyond the mandated eleven if
  corpus or Core-specification evidence supports them — opportunity, not
  obligation (commission §7: inventory is a review input; AC-T6 governs
  dispositions for whatever is evaluated).
- Observe FCQR / GOV-DEBT-1 items (T-1, G-13, T-13) for taxonomy-relevant
  signals — observation permitted, disposition not (interview §7).
- Surface early federation/convergence or relationship-model implications as
  route-ahead notes for RA-FED:5 / RA-REL:3, improving successor charters
  (charter §14 DECOR seed routing themes).
- Advisory: charter §10's WS numbering may be cited as historical planning
  evidence where useful; no obligation to preserve it (commission governs).

## Risks

- **Implementation-reconstruction risk (AP-1..AP-4, RA-CORE:1 Phase 3A
  record):** reconstructing RegistryHub instead of discovering Registry
  Architecture; confusing implementation behaviour with architecture;
  treating the Python structure as normative; premature federation design.
  Mitigation: RA-P1 (R-TAX-1); commission §10 non-goals (R-TAX-2).
- **Structural-classification risk (ACX-T1):** a taxonomy that merely
  mirrors code/file/repository layout. Mitigation: semantic-classification
  requirement; architectural justification required for any structural
  correspondence.
- **Topology/taxonomy conflation risk (ACX-T4):** Registry Domains and
  Registry Families occupying the same taxonomic layer by implication of
  federation. Mitigation: ACX-T2/ACX-T3 hypotheses to be tested explicitly
  in WS-1; ACX-T5 independence from mesh/node/deployment/runtime.
- **Naming-catalogue risk:** producing family names without ownership,
  allocation, authority, and classification semantics — explicit commission
  §10 non-goal (R-TAX-2).
- **Dependency risk (T-8):** spans RA-TAX:2 and RA-API:4; only the taxonomy
  side is owned here; the API-side resolution order is reserved to the
  Authority (A3; charter §13).
- **Hypothesis-validation risk:** Authority expectations (Family > Type >
  Instance; Families own meaning; Domain/Family split) are hypotheses, not
  determinations — the tranche must validate or reject from evidence
  (interview §4A–4C "unless analysis disproves this"; ACX-T6; FM-M3
  non-authoritative position). Risk of treating guidance as predetermined
  outcome is mitigated by the explicit "not required to preserve if evidence
  contradicts" framing.
- **Governance drift risk (observational):** stale status text in
  `programme-charter.md` §1/§7 and `programme-map.md` (RA-CORE:1 shown NOT
  OPENED; "next event: RA-1 COMMISSION") predates RA-CORE:1 closure and this
  commission. State domain and registry are authoritative; surfaced at
  startup-report §Risks; correction occurs through the appropriate
  state-changing act, never silently (Governance Core §5/§10).
- **Consistency risk (AC-T4):** classification rules that cannot guarantee
  identical classification of equivalent objects across independent
  implementations. Mitigation: AC-T4 as an explicit acceptance condition
  tested in WS-3; identity model (`registry-identity-v1.md` I-1..I-11) as
  the stability anchor.

```text
END OF TRANCHE DECOR — DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2 (ACTIVE)
```
