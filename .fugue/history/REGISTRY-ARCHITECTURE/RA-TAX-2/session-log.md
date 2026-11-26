# RA-TAX:2 — Registry Taxonomy — Session Log

```text
Tranche:      RA-TAX:2 — Registry Taxonomy
Programme:    REGISTRY-ARCHITECTURE
Session ID:   RA-TAX-2-OPEN-01
Date opened:  2026-11-25
Mode:         REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + Taxonomy Specification
Status:       ACTIVE
DECOR anchor: DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2
Executor:     ZED
Tech Lead:    Authority
```

---

## 1. Tranche Identity & DECOR Anchor

| Attribute | Value |
|---|---|
| Tranche | RA-TAX:2 |
| Formal name | Registry Taxonomy |
| Parent programme | REGISTRY-ARCHITECTURE (OPEN · ACTIVE-TRANCHE as of this opening) |
| Tech lead | Authority |
| Executor | ZED |
| Mode | REGISTRY-ARCHITECTURE — Governance + Corpus Reuse + Taxonomy Specification |
| Location (programme records) | `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/` |
| Results location | `tests/results/REGISTRY-ARCHITECTURE/RA-TAX-2/` |
| Purpose | Define the registry taxonomy — Families, Types, Instances, Allocation Rules, Classification Semantics — implementation-neutral, over the ratified Registry Core (commission §1–§2, §4) |
| DECOR anchor | DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2 (confirmed, interview §6) |
| Charter provenance | TIER-1 — `RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md` (origin RA-CORE:1, 2026-11-25; Status: DRAFT / Authority: NOT APPROVED — verified). Planning evidence only; **RA-TAX-2-COMMISSION-01 GOVERNS where differences exist** (interview §3) |
| Lineage | Programme opened AD-REGISTRY-ARCHITECTURE-OPEN-01 (amended AD-REGISTRY-ARCHITECTURE-A1); predecessor RA-CORE:1 opened RA-1-COMMISSION-01, closed AD-RA-CORE-1-REVIEW-01 §7 (2026-11-25) |
| Predecessor | RA-CORE:1 — Registry Core — CLOSED 2026-11-25; closure evidence: `RA-CORE-1/closure-record.md`; closure authority: `programme-history/AUTHORITY-AD-RA-CORE-1-REVIEW-01.md` §7; inter-tranche reference: `.fugue/state/REGISTRY-ARCHITECTURE/prior-tranche.md` |
| Successor | RA-REL:3 — Registry Relationships — NOT OPENED; enablement required by AC-T7 |

## 2. Governance Rulings (recorded at activation, binding)

| # | Ruling | Content | Source |
|---|---|---|---|
| R-TAX-1 | Programme principles bind | RA-P1..RA-P5 bind all RA-TAX:2 work | APPROVED — interview §5 |
| R-TAX-2 | Non-goals bind | Commission §10 non-goals bind, including the naming-catalogue clause | APPROVED — interview §5 |
| R-TAX-3 | Core outputs not re-derived | Ratified RA-CORE:1 outputs are governing inputs; shall not be re-derived | APPROVED — interview §5 |
| R-TAX-4 | Corpus reuse discipline | Authoritative Input Set v1 carried; Recover Once, Reuse Many Times | APPROVED — interview §5 |
| R-TAX-5 | Findings bind | WF-6..WF-8 and AF-1..AF-4 are binding architectural context | APPROVED — interview §5 |
| R-TAX-6 | Candidate disposition discipline | Every family candidate receives an explicit disposition with rationale (AC-T6) | APPROVED — interview §5 |

## 3. Entry Preconditions Disposition

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| EP-1 | Predecessor closed, evidence preserved | MET | `RA-CORE-1/closure-record.md`; `RA-CORE-1/state/`; `prior-tranche.md` |
| EP-2 | TIER-1 charter provenance available | MET | `RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md` §2; `RA-CORE-1/SUCCESSOR_INPUTS.md` |
| EP-3 | Authoritative input set current | MET | R-7 (AD-WS1-CORPUS-REVIEW-01 §AD-2); no materially contradictory evidence |
| EP-4 | Programme inter-tranche | MET | Registry refresh 49; state domain pre-open |
| EP-5 | Authority commission issued | MET (evidence change from charter's UNMET — act issued; not a silent conversion) | `programme-history/AUTHORITY-RA-TAX-2-COMMISSION-01.md` |
| EP-6 | Standing pauses compatible | MET | B1–B9; commission §11; interview §2 A1 |
| EP-7 | T-8 API-side sequencing | RESOLVED BY DECISION (A3) | Interview §2 A3 — verbatim: "RA-TAX:2 may resolve the taxonomy side of T-8. RA-TAX:2 shall not attempt to resolve API behaviour. That work remains routed to RA-API:4." |

Assumptions recorded (MEDIUM-band behaviour): (a) Authority Context items
(interview §4A–4F/§11; Phase 3A ACX-T2..ACX-T6) are hypotheses to be
validated or rejected from evidence, not predetermined outcomes (FM-M3
position); (b) the stale programme-record status text noted at startup is
documentation drift carried as an observation, never silently corrected.

## 4. Initial Scope & Non-Goals

**In scope:** top-level Registry Families (definition, justification,
ratification — CC-6); family-allocation rules; Family/Type/Instance
hierarchy and Registry Object participation (Q-A2A); type model and its
relation to families; cross-family reference rules at taxonomy level;
taxonomy aspects of T-7/T-10/G-7/G-8/G-10/T-8; Candidate Family Inventory
(minimum: Runtime, Authority, Evidence, Knowledge, Observation, Execution,
Extension, Cognition; additionally Governance, Capability, Topology —
interview §4F) with explicit dispositions (AC-T6). Deliverables D-5
`registry-taxonomy-v1.md`, D-6 `registry-family-v1.md`, D-7
`registry-type-v1.md`.

**Non-goals:** commission §10 in full (implement Go code; modify
RegistryHub; implement Lattice; define APIs; define federation; define
convergence; define runtime behaviour; define issuance protocols; define
identity retirement; repair ADR status drift; naming catalogue without
ownership/allocation/authority/classification semantics) plus A3-boundary
(no API behaviour — RA-API:4) and interview §7 (relationship semantics
beyond allocation rules — RA-REL:3; federation — RA-FED:5; FCQR/GOV-DEBT
disposition — observe only).

## 5. Opening Record

**Authority grants (verbatim; filed:
`programme-history/AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`).**

- **A1 — Standing-pause lifts:** "None Required" — "B1–B9 remain in force.
  No standing pause names RA-TAX:2 directly. No pause lift is required.
  Existing constraints are carried forward unchanged."
- **A2 — Opening authorisation:** "Confirmed. The Authority adopts verbatim:
  RA-TAX-2-COMMISSION-01 §16 — specifically: 'RA-TAX:2 APPROVED TO OPEN' and
  'Directs execution of the tranche-open transition process.' No alternate
  wording supplied." (Underlying act:
  `programme-history/AUTHORITY-RA-TAX-2-COMMISSION-01.md` §16.)
- **A3 — Per-precondition decisions:** EP-7 RESOLVED BY DECISION —
  "CONFIRMED. Taxonomy ownership: RA-TAX:2. API ownership: RA-API:4.
  Relationship ownership: RA-REL:3. Any federation implications: RA-FED:5.
  RA-TAX:2 may resolve the taxonomy side of T-8. RA-TAX:2 shall not attempt
  to resolve API behaviour. That work remains routed to RA-API:4."

**DECOR anchor:** DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2 (interview §6).

**Standing pauses carried forward (none lifted):** B1–B9 in force per
`prior-tranche.md` §Standing Pauses, plus the A6/R-4 FCQR boundary — full
list in `.fugue/state/REGISTRY-ARCHITECTURE/active-tranche.md` §Standing
Pauses.

**Authority Context (FM-M3 — informational, non-authoritative):** interview
context (Family > Type > Instance expectation; meaning owned by Families
first; classification stability; cross-implementation consistency; extended
inventory; ACX-T1 semantic-vs-structural) and Phase 3A context (ACX-T2
Domain/Family distinction; ACX-T3 five-layer working interpretation with
RegistryHub as entrypoint realisation; ACX-T4 topology ≠ taxonomy; ACX-T5
federation compatibility; ACX-T6 primary question: Family or Type for
Personas/Clusters/Pipes/Filters/Perspectives/Lenses). Verbatim records:
`programme-history/AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`;
`programme-history/AUTHORITY-RA-TAX-2-PHASE-3A-CONTEXT.md`. Hypotheses to be
validated or rejected from evidence — never silently adopted.

**Transition confidence:** 75 (MEDIUM) — all six positive signals applied
once (TIER-1 charter +15; predecessor closure +15; grants complete +10;
preconditions MET/resolved +15; consistent lineage +10; startup agreement
+10); no negative signals; lawfulness gates pass independently (decoupling
rule). Working-state marker:
`.fugue/state/REGISTRY-ARCHITECTURE/active-tranche.md`.

**Artefacts created at opening:** working state — `active-tranche.md`,
`tranche-decor.md`, `tranche-open-report.md`, tranche-map.md updated; progs
records — this session log, `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`; results —
`tests/results/REGISTRY-ARCHITECTURE/RA-TAX-2/`. Startup artefacts
(`startup-report.md`, `initial-decor.md`) are session-scoped and untouched.

```text
END OF OPENING SESSION LOG ENTRY — RA-TAX-2-OPEN-01
```

---

## 6. WS-1 Taxonomy Foundations

**Date:** 2026-11-25
**Authority commission:** `WS-1 TAXONOMY FOUNDATIONS` — APPROVED (Authority
Work Stream Commission; deliverable `taxonomy-foundations-v1.md`; "NEXT
AUTHORITY EVENT: WS-1 Taxonomy Foundations Submission")
**Deliverable:** `RA-TAX-2/taxonomy-foundations-v1.md` — Status SUBMITTED,
pending WS-1 Submission review
**Provenance discipline:** [RA] ratified-source citations, [R] recovered
decisions, [F] formalisations (bounded to WS-1 foundations scope),
[E] ECOS-F platform-decision evidence citations throughout.

**Evidence consumed (per commission §5):**

- Ratified RA-CORE:1 outputs — `registry-core-v1.md`, `registry-object-v1.md`,
  `registry-identity-v1.md` (cited, not re-derived — R-TAX-3);
  Authoritative Input Set v1 (`registry-architecture-corpus-review-v1.md`) —
  R-TAX-4 Recover Once Reuse Many Times.
- Four ECOS-F platform-decision analyses
  (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/`):
  `registry-families-pre-concern-analysis-2026-11.md`,
  `registryhub-topology-node-vs-implementation-analysis-2026-11.md`,
  `nested-lattice-registry-hierarchy-analysis-2026-11.md`,
  `registry-identity-addressability-pre-concern-analysis-2026-11.md`.

**Foundation answers (TF-1..TF-6, all dispositioned from evidence):**

- **TF-1:** Registry Domain ≠ Registry Family — DISTINCT concepts. Resolves
  the corpus's dual sense of "family" (Sense 2 ownership-domain = Domain;
  Sense 1 category-registry = Family). ACX-T2 hypothesis VALIDATED.
- **TF-2:** Personas, Clusters, Pipes, Perspectives, Lenses = FAMILIES
  (ACX-T6 validated for evidenced names). Filters = NOT EVIDENCED as a
  family — unallocated, routed to WS-2 candidate inventory.
- **TF-3:** Topology ≠ Taxonomy — Chorais, Lattice, Synaptic are Registry
  Domains (ownership axis), NOT taxonomy elements. ACX-T4 VALIDATED.
- **TF-4:** Ownership ≠ Classification — independent dimensions; a structure
  may Own Meaning without being a Taxonomy Element. CONFIRMED.
- **TF-5:** One Registry Domain may contain many Registry Families — YES;
  no other shape evidenced.
- **TF-6:** RegistryHub = Registry Entrypoint realisation, NOT a taxonomy
  or topology concept (aligns I-6). CONFIRMED.

**Recommended model — Model D (TM-1 Two-Axis Model):** classification spine
(Family > Type > Object — Model B adopted as spine only) × ownership axis
(Registry Domain, non-classification), with Registry Entrypoint as a role
not a layer, and topology/federation outside the taxonomy. Model A rejected
(Domain-as-classification conflation); Model C rejected as taxonomy,
validated as stack description. Authority §12 six-level stack hypothesis:
VALIDATED with three amendments (three structures, not one taxonomy;
Entrypoint = role; Domain = ownership axis not top classification layer).

**Hypothesis dispositions reported (FM-M3 — no silent adoption):**
ACX-T2 and ACX-T6 validated; interview §4C "Families own meaning" adopted
only in amended form (Domain owns authority for meaning; Family holds
meaning locally); §4A/4B Family > Type > Instance spine adopted;
Filters unallocated. **Reserved to WS-3:** Type layer-vs-attribute
question; Instance vs Registry Object (interview §4C second reading
recorded, not adopted).

**Scope discipline held:** Candidate Family Inventory (Runtime, Authority,
Evidence, Knowledge, Observation, Execution, Extension, Cognition,
Governance, Capability, Topology) NOT evaluated — WS-2 scope per
commission §10 non-goal. T-7/T-10/G-7/G-8/G-10 and T-8 not resolved —
foundation only.

**Next authority event:** WS-1 Taxonomy Foundations Submission review.
Acceptance of the deliverable constitutes acceptance of its [F] clauses
unless individually excepted. WS-2 shall not proceed until WS-1 is
accepted (commission §11).

```text
END OF WS-1 SESSION LOG ENTRY — RA-TAX-2-OPEN-01
```

---

## 7. WS-2 Family Model & Candidate Inventory

**Date:** 2026-11-25
**Authority basis:** AD-WS1-TAXONOMY-FOUNDATIONS-01 (WS-1 COMPLETE;
taxonomy-foundations-v1.md ACCEPTED; [F] clauses ACCEPTED; TM-1 ADOPTED —
WF-T1..WF-T5 CONFIRMED) + `WS-2 FAMILY MODEL & CANDIDATE INVENTORY` work
stream commission (APPROVED; deliverables registry-family-model-v1.md and
registry-family-inventory-v1.md; "NEXT AUTHORITY EVENT: WS-2 Family Model &
Candidate Inventory Submission").
**Deliverables:** `RA-TAX-2/registry-family-model-v1.md` and
`RA-TAX-2/registry-family-inventory-v1.md` — both Status SUBMITTED, pending
WS-2 Submission review.

**Model content (FM-1..FM-7):** normative Family definition extending the
accepted WS-1 §4.5 assessment; qualification criteria FC-1..FC-7
(class-holder, scope declaration, single-Domain ownership, local meaning,
conformant participation, implementation silence, distinct class boundary);
Family-vs-Type boundary FM-2 (holder/partition/scope tests T-α/T-β/T-γ —
no candidate transferred to Type layer; WS-3 owns that model);
responsibility allocation FM-3 (classification YES; meaning local YES;
authority DELEGATED under Domain; lifecycle declared-local/executed-elsewhere;
allocation basis declared, rules deferred; advertisement minimal YES);
family boundaries (not authority-owner, not discovery surface, not
implementation, not grouping container, not a Register per C-3, not a
federation participant by meaning, not a Type); advertisement posture FM-4
(minimum content A-1..A-4; G-8 record class explicitly open → RA-REL:3/
RA-FED:5); grouping assessment FM-5 — NO level above Families; allocation
basis FM-6 — declared meaning (O-2 contract conformance), never
behaviour/locality/lifecycle-state/authority/composition; model evaluation
FM-A adopted, FM-B/FM-C rejected, FM-D recommended as FM-7 (flat family set
on the TM-1 spine, inheriting TM-1 R-1..R-5).

**Inventory ledger (38 entries — AC-T6, none unclassified):**
17 ACCEPTED — Personas, Clusters, Pipes, Pipe Chains, Scenas, Providers,
Capabilities, Memory, Workspace, Governors, Ingress, Safety, Interpolators
(Chorais estate); Perspectives, Lenses, Collections, Contracts (Lattice
estate). 3 MERGED — Knowledge Objects (→ Lattice record-class Families);
Sense-1 Provider Registry (→ Providers); Sense-1 Capability Registry (→
Capabilities). 18 REJECTED in five evidence-shaped clusters (property words,
function words, substrate words, packaging words, no-evidence words):
Runtime, Authority/Authorities, Evidence, Knowledge, Observation, Execution,
Extension, Cognition, Governance, Topology, Capability-as-grouping, Plugins,
Tools, Runtime Components, Filters, Canonical/Runtime/Federation Registries
(Sense-1 strata). No-evidence rejections carry explicit reopen conditions
(Family set open by Domain declaration — criteria, not a closed catalogue;
naming-catalogue non-goal honoured).

**Hypothesis dispositions:** commission §12 "Families are compositional
categories of meaning" — SUPPORTED with precision (compositional =
class-holders of declared record classes; meaning local under Domain
authority). Authority-guidance grouping candidates (Capability, Governance,
Execution, Observation, Knowledge) all REJECTED as groupings — note
Capabilities IS a Family while "Capability" fails as a grouping (independent
evaluations). 4C "Families own meaning" remains in its WS-1 amended form
(Domain owns authority; Family holds meaning locally).

**Recorded tensions (S-2, unresolved):** TEN-1 Perspectives/Lenses
Chorais-vs-Lattice ownership conflict between sources (families §RA-02 vs
topology §RA-6); TEN-2 Contracts Core-owned concentration (PSU-001);
TEN-3 Workspace dual stratum (registry vs precedence layer). Classification
unaffected; ownership declarations routed to owning authorities / WS-4
framing.

**Scope discipline held:** no Types defined (FM-2 boundary only); no
allocation rules constructed (basis FM-6 only — WS-3/WS-4); no cross-family
reference semantics (G-7 taxonomy side: model creates no contradiction,
O-5 identity-bearing references cited; semantics → RA-REL:3); no federation
semantics; G-8 advanced not closed. T-7 vocabulary reconciliation and T-8
taxonomy side remain WS-3/WS-4.

**Next authority event:** WS-2 Family Model & Candidate Inventory review.
Acceptance of the deliverables constitutes acceptance of their [F] clauses
unless individually excepted. WS-3 (Type Model & Vocabulary Reconciliation)
awaits WS-2 acceptance.

```text
END OF WS-2 SESSION LOG ENTRY — RA-TAX-2-OPEN-01
```

---

## 8. WS-2 Review Determination — AD-WS2-FAMILY-MODEL-01

**Date:** 2026-11-25
**Authority determination:** AD-WS2-FAMILY-MODEL-01 — EFFECTUAL UPON ISSUE.
Review conducted against the submitted artefacts themselves (confirmed by
the Authority), not solely against completion-report summaries.

**Outcomes recorded:**

- `registry-family-model-v1.md` — **ACCEPTED**
- `registry-family-inventory-v1.md` — **ACCEPTED**
- All `[F]` clauses in both deliverables — **ACCEPTED** (except where
  superseded by future authority determination)
- FM-1 definition — **CONFIRMED** (WF-F1): a Registry Family is "a category
  registry holding a declared record class"
- FC-1..FC-7 — **CONFIRMED** as repeatable, auditable, evidence-based,
  implementation-independent qualification criteria (WF-F2)
- FM-2 Family/Type boundary — **CONFIRMED**; boundary question SETTLED;
  Type model remains unresolved for WS-3 (WF-F3)
- FM-3 responsibility allocation — **CONFIRMED** (WF-F4)
- FM-5 no grouping layer — **CONFIRMED**; FM-A accepted, FM-B rejected,
  FM-C rejected as classification (WF-F5)
- Open-catalogue posture — **CONFIRMED** (WF-F6): "Family Criteria are
  closed; Family Membership is open" — new Families by future Domain
  declaration satisfying FC-1..FC-7
- **FM-7 ADOPTED** as the current Registry Family model (§8)

**Inventory dispositions accepted in full:** the 17-family Accepted set
(Personas, Clusters, Pipes, Pipe Chains, Scenas, Providers, Capabilities,
Memory, Workspace, Governors, Ingress, Safety, Interpolators; Perspectives,
Lenses, Collections, Contracts); the 3 merges (Knowledge Objects, Provider
Registry, Capability Registry); the rejections including Authority,
Evidence, Governance, Execution, Topology, Runtime, Plugins, Extension,
Knowledge, Cognition, Filters — with reopen conditions valid and no name
reserved, banned, or prohibited. The Authority notes explicitly that Family
acceptance does NOT disposition ownership questions.

**Tensions TEN-1/TEN-2/TEN-3** — RECORDED, NON-BLOCKING.

**AC-WS2-1..AC-WS2-7 — all SATISFIED. 38/38 candidates dispositioned.**

**Authority's framing note:** the primary enduring output of WS-2 is the
repeatable evidence-driven classification method (FM-1 + FC-1..FC-7 + FM-2 +
FM-5), not the catalogue — accepted as such.

**Classification spine unchanged:** Family → Type → Object under TM-1;
Domain remains the ownership axis; Registry Object remains the participating
record.

**Next authority event:** WS-3 Type Model & Vocabulary Reconciliation
Commission. WS-3 execution awaits that commission — no work commenced.

```text
END OF WS-2 REVIEW ENTRY — RA-TAX-2-OPEN-01
```

---

## 9. WS-3 Type Model & Vocabulary Reconciliation

**Date:** 2026-11-25
**Authority basis:** AD-WS2-FAMILY-MODEL-01 (WS-2 COMPLETE; both
deliverables ACCEPTED; [F] clauses ACCEPTED; FM-7 ADOPTED; FM-1/FC-1..FC-7/
FM-2/FM-5 CONFIRMED) + `WS-3 TYPE MODEL & VOCABULARY RECONCILIATION` work
stream commission (APPROVED TO COMMENCE; deliverables
registry-type-model-v1.md and registry-vocabulary-reconciliation-v1.md;
"NEXT AUTHORITY EVENT: WS-3 Type Model & Vocabulary Reconciliation Submission").
**Deliverables:** `RA-TAX-2/registry-type-model-v1.md` and
`RA-TAX-2/registry-vocabulary-reconciliation-v1.md` — both Status SUBMITTED,
pending WS-3 Submission review.

**Evidence recovery:** the T-7 vocabularies recovered at source by direct
read (RA-P1 grade, verified this session): canonical `RegistryCategory`
8-value enum (canonical_registry_contract.py L39–49; identical deliberate
boundary-adapter shadow), Chorais hub built-ins 11 plural keys (hub.py
L143–156, core 9 + optional ingress/governors + extra_registries), sutarti
closed `FAMILY_ORDER` 11 (contracts.py L10–22) with FAMILY_ALIASES and
FAMILY_ID_KEYS. All three cover the same 11 accepted Families — vocabulary
difference, not classification difference (T-7 confirmed as raw material,
not defect). Six accepted Families absent from all three enums (open
membership, WF-F6). Evidence survey: no type registries, no type entities,
no per-family type vocabularies anywhere in the corpus; exactly one
type-shaped signal — the declared Contract (RP-2/O-2/O-5).

**Type model (TY-1..TY-8):** TY-1 formal Type definition (the declared
record-class differentiation of an Object within its Family); TY-2 the
commission's highest-priority TQ-2 determination — **Type is a
classification attribute, not a structural layer**; spine preserved as
classification reading order, containment dissolves below Family; TY-3 the
declared Contract is the evidenced Type-expression channel (with explicit
honesty boundary — Type/Contract co-extensivity not decided); TY-4/TY-4a
Objects DECLARE Types, never realise them, and Family allocation + Type
assignment are ONE act (single Contract declaration; no Type-level
allocation mechanism can exist); TY-5 **Instance REJECTED** as a taxonomy
concept per O-1, with three corpus senses allocated (runtime instance →
projection; claim-envelope instance_id → participation projection;
deployment-estate "Chorais instance" → locality fact) and reopen condition
recorded; TY-6 responsibility table (identity NO — qualifier role in O-5
references; meaning YES-specialisation; differentiation YES-core;
lifecycle NO; allocation NO — declaration replaces allocation;
compatibility INTERPRETED); TY-7 three-layer compatibility allocation —
Object-declared (OP-6), Type-interpreted (against declared Contract),
Relationship-evaluated (→ RA-REL:3); rule selection (T-8 divergence) →
RA-API:4 per EP-7; TY-8 the Declared-Type Model on the TM-1/FM-7 spine.
Model evaluation: TM-TA structural REJECTED, TM-TB attribute ACCEPTED with
TY-3 load-bearing refinement, TM-TC hybrid REJECTED (unevidenced
structural half), TM-TD sub-holder alternative tested and absorbed
(sutarti provider-suffix labels = Family-layer naming convention).

**Vocabulary ledger:** 20 items examined under VR-2 — 19 allocated + 1
examined-and-carried (VR-20 = T-10 residual, explicitly out of WS-3 scope
per WS-1 §9, destination WS-4/authority records). Ledger categories Family
/ Type / Object / Attribute / Relationship / Implementation / Unknown /
Rejected, with a recorded placement note reconciling VR-2's list against
the commission §11 success condition (Family used as a ledger category).
Key allocations: all three T-7 vocabularies → Family-layer labels;
ContractType → the sole Type-layer token; compatibility vocabularies →
Object-declared/Type-interpreted slot; instance tokens → Implementation;
Filters → Rejected (WS-2 disposition stands); Sense-1 strata names →
Rejected as standalone terms (WS-2 merges stand).

**Hypothesis outcomes (tested per FM-M3):** interview §4A/§4B containment —
MODIFIED (reading order, not containment); §4C meaning guidance — first two
clauses CONFIRMED, "Instances realise" superseded by TY-4/TY-5 (declare,
not realise); §4D classification stability — SUPPORTED; §4E
cross-implementation consistency — SUPPORTED (declaration is
implementation-independent by construction); ACX-T1 semantic-not-structural
taxonomy — SUPPORTED.

**Scope discipline held:** no Domain or Family definition altered; Family
inventory not reopened; Contracts Family cited via accepted set only —
reference-resolution mechanics routed RA-REL:3; no allocation-rule
mechanics (basis FM-6 + TY-4a only — WS-4); no discovery/federation/runtime
semantics; T-8 taxonomy side resolved (TY-7), everything else routed with
destinations; T-10 untouched.

**Next authority event:** WS-3 Type Model & Vocabulary Reconciliation
review. Acceptance of the deliverables constitutes acceptance of their [F]
clauses unless individually excepted. On acceptance, WS-4 (Registry
Taxonomy Specification — D-5/D-6/D-7) awaits its commission.

```text
END OF WS-3 SESSION LOG ENTRY — RA-TAX-2-OPEN-01
```

---

## 10. WS-3 Review Determination — AD-WS3-TYPE-MODEL-01

**Date:** 2026-11-25
**Authority determination:** AD-WS3-TYPE-MODEL-01 — EFFECTUAL UPON ISSUE.
Review conducted against the submitted artefacts themselves (confirmed by
the Authority), not solely against completion summaries.

**Outcomes recorded:**

- `registry-type-model-v1.md` — **ACCEPTED**
- `registry-vocabulary-reconciliation-v1.md` — **ACCEPTED**
- All `[F]` clauses in both deliverables — **ACCEPTED** (except where
  superseded by future authority determination)
- TY-1 Type definition — **CONFIRMED** (WF-TY1): Registry Type = declared
  record-class differentiation within a Registry Family
- TY-2 attribute determination — **CONFIRMED** (WF-TY2): Types are carried
  by Registry Objects; not held, registered, or modelled as a structural
  layer — the Authority names this the strongest outcome of the work stream
- TY-3 Contract-as-expression — **CONFIRMED** (WF-TY3); the honesty
  boundary accepted with the clarification that Type-expressed-through-
  Contract does not imply permanent Type/Contract identity; no further
  determination made
- TY-4 declare-not-realise — **CONFIRMED** (WF-TY4)
- TY-4a single-declaration result — **CONFIRMED** (WF-TY5): Family
  allocation and Type assignment occur through one declaration; no
  Type-allocation mechanism required
- TY-5 Instance REJECTED — **CONFIRMED** (WF-TY6): the Registry Object
  remains the sole participating taxonomy entity; all instance usages
  accepted as implementation-level vocabulary allocations
- TY-7 compatibility allocation — **CONFIRMED** (WF-TY7): Object-declared /
  Type-interpreted / Relationship-evaluated; rule selection routed
  RA-API:4 under EP-7
- Vocabulary ledger — **COMPLETE** (§4): every examined item dispositioned;
  T-7 accepted as **vocabulary divergence, not taxonomy divergence**
  (WF-TY8); ContractType accepted as the estate's sole evidenced Type-layer
  token
- Model evaluation accepted: TM-TA REJECTED, TM-TB ACCEPTED, TM-TC
  REJECTED, TM-TD REJECTED (§5)
- **TY-8 ADOPTED** as the current Registry Type model (§6): Family =
  structural holder, Type = declared attribute, Object = participating
  record; spine ordering valid as classification reading order; containment
  does not extend below the Family layer

**AC-WS3-1..AC-WS3-8 — all SATISFIED.**

**Carried matters confirmed unchanged:** Type↔Contract co-extensivity;
per-family type catalogues; allocation-rule mechanics; compatibility rule
selection; between-object compatibility evaluation; cross-family reference
semantics; family advertisement record class; T-10 residual naming — all
routed exactly as recorded in the submitted artefacts.

**Authority position (§10):** TM-1 + FM-7 + TY-8 collectively establish the
foundational taxonomy architecture — **foundational taxonomy discovery is
COMPLETE for RA-TAX:2**.

**Authority direction (§11):** WS-3 COMPLETE; WS-4 (Registry Taxonomy
Specification) authorised for production of D-5 `registry-taxonomy-v1.md`,
D-6 `registry-family-v1.md`, D-7 `registry-type-v1.md`, using TM-1, FM-7,
TY-8 as normative inputs. The determination's NEXT AUTHORITY EVENT names
the WS-4 Registry Taxonomy Specification Commission.

**Next authority event:** WS-4 Registry Taxonomy Specification Commission.
Consistent with the established tranche pattern (WS-2 and WS-3 each
commenced only upon their work-stream commissions), WS-4 execution awaits
that commission — no work commenced.

```text
END OF WS-3 REVIEW ENTRY — RA-TAX-2-OPEN-01
```

---

## 11. WS-4 Registry Taxonomy Specification

**Date:** 2026-11-25
**Authority basis:** AD-WS3-TYPE-MODEL-01 (WS-3 COMPLETE; both deliverables
ACCEPTED; TY-1..TY-7 ACCEPTED; TY-8 ADOPTED; foundational taxonomy discovery
COMPLETE) + `WS-4 REGISTRY TAXONOMY SPECIFICATION` work stream commission
(APPROVED TO COMMENCE; deliverables D-5/D-6/D-7; authority boundaries
AB-1..AB-10; "NEXT AUTHORITY EVENT: WS-4 Registry Taxonomy Specification
Submission").
**Deliverables:** `RA-TAX-2/registry-taxonomy-v1.md` (D-5),
`RA-TAX-2/registry-family-v1.md` (D-6), `RA-TAX-2/registry-type-v1.md`
(D-7) — all Status SUBMITTED, pending WS-4 Submission review.

**Specification content (discovery-free; AB-10 honoured):**

- **D-5 (master specification):** TA-1 integrated taxonomy model (TM-1 +
  FM-7 + TY-8 in one diagram, with the two invariants — axes do not mix;
  only Families hold); DO-1 normative Domain restatement (ownership axis
  with owned/not-owned allocation); **allocation mechanics CR-1..CR-5**
  (SQ-2): classification as pure function `classify(Object) = unique F
  where decl(Object) ∈ scope(F)`, with the disjoint-scope requirement
  (implied by FM-6 + TY-4a + AC-T4 — ambiguous classification would break
  cross-implementation consistency), the one-act-two-results event, and
  validation rules V-1..V-4 with enumerated failure modes (no-scope →
  non-participation via open-catalogue route; two-scope → declaration
  defect, never Object defect); **stability rules SR-1..SR-6** (SQ-3):
  implementation/storage/runtime independence, cross-implementation
  consistency (the AC-T4 taxonomy-side discharge), version-stable
  classification (reclassification only by governed declaration change),
  and stability-under-Family-evolution (no silent reclassification; scope
  orphaning = governance event); **vocabulary canon VC-1..VC-5** (SQ-4):
  canonical singular Family names, implementation vocabularies as label
  surfaces (T-7 interpreted going forward as vocabulary divergence —
  WF-TY8), ContractType as the sole Type token, term discipline (incl.
  Instance excluded), canonical-name precedence; **compatibility placement
  CP-1..CP-3** (SQ-5): Object-declared / Type-interpreted /
  Relationship-evaluated, with the routing table (rule selection →
  RA-API:4 per EP-7; evaluation → RA-REL:3); AB-1..AB-10 restated as
  standing doctrine; **CRI framework** (commission §7): CRI-x record format
  (Source / Concern / Affected Determinations / Required Reconciliation /
  Resolution Impact) with rules CF-1..CF-4 — no CRI invented, none accepted
  automatically; reader's answers table (commission §10 success condition).
- **D-6 (Family specification):** FM-1/FM-7/FM-2 restated as FA-1..FA-3;
  FC-1..FC-7 restated verbatim-in-substance; FM-3 responsibilities as
  FR-1..FR-6; Family boundaries ("not" list) as FA-4; FM-6 allocation
  prohibition as FA-5; FM-4 advertisement position with A-1..A-4 and the
  G-8 open space routed unchanged; accepted 17-family set with the four
  standing caveats (ownership not dispositioned; open membership; WS-2
  merges/rejections stand; canon per D-5 VC).
- **D-7 (Type specification):** TY-1..TY-8 restated as TY-D1..TY-D9
  (including the WF-TY3 honesty boundary and the load-bearing refinement);
  normative rules TR-1..TR-7 (declaration rule; no-Type-structures;
  qualifier-only in O-5 references; no cross-Family Type meaning;
  stability; compatibility-interpretation role; the two-step candidate
  classification method — Family tests first, Type only on evidenced
  declared differentiation); Type boundaries ("not" list); interaction
  model; consistency statement.

**Scope discipline held:** AB-1..AB-10 honoured — no adopted finding
overturned; no new Families; no new Type doctrine; ownership doctrine
unchanged; RA-REL:3 / RA-FED:5 / RA-API:4 concerns cited and routed only;
no federation protocols or runtime topology doctrine; accepted findings
specified/clarified/restated, never overturned. Ratified Core cited by
locator (R-TAX-3), never re-derived.

**Tranche position after WS-4:** D-1..D-7 all exist; the tranche
deliverables D-5/D-6/D-7 are filed. The tranche is positioned for
Closure Reconciliation, Final Review, and Closure Determination, subject to
any CRIs recorded by the Authority.

**Next authority event:** WS-4 Registry Taxonomy Specification review.
Acceptance of the deliverables constitutes acceptance of their [F] clauses
unless individually excepted.

```text
END OF WS-4 SESSION LOG ENTRY — RA-TAX-2-OPEN-01
```

---

## 12. Tranche Closure Determination — AD-RA-TAX-2-CLOSURE-01

**Date:** 2026-11-25
**Authority determination:** AD-RA-TAX-2-CLOSURE-01 — EFFECTUAL UPON ISSUE.
**RECORD NOTE — ACT RECEIVED TRUNCATED:** the determination as received
cuts off mid-sentence in §9 (Closure Reconciliation Position — at "No
Closure Reconciliation Inputs are dispositioned by this"). Everything
following that point (the remainder of §9, and any §10+/final determination
block — including possible successor-tranche direction) is NOT in the
recorded act. Only the visibly effectual content below is recorded. No
content has been inferred or fabricated; the executor awaits the
Authority's confirmation of whether a continuation exists.

**Outcomes recorded as effectual (from the received text):**

- **Deliverables ACCEPTED (§7):** D-5 `registry-taxonomy-v1.md`,
  D-6 `registry-family-v1.md`, D-7 `registry-type-v1.md`.
- **Specification baseline ADOPTED (§6):** the three-document set is the
  current Registry Taxonomy specification baseline.
- **Work streams COMPLETE (§8):** WS-1, WS-2, WS-3, WS-4 — all accepted
  work-stream acceptance criteria satisfied.
- **Tranche outcomes CONFIRMED (§3):** TO-1 TM-1 ownership/classification
  separation (Domain ≠ Classification; Family ≠ Ownership); TO-2 FM-7
  Family model (structural holder; top layer; flat; non-grouped; open by
  declaration under FC-1..FC-7); TO-3 TY-8 Type model (declared attribute,
  not structural tier); TO-4 Registry Object as sole participating entity
  (Instance rejected absent future evidence under the recorded reopen
  condition).
- **Final taxonomy architecture ADOPTED (§4):** ownership axis (Registry
  Domain) orthogonal to classification reading order Family → Type →
  Object (Family = structural holder, Type = declared attribute, Object =
  participating record); reading order, not containment; containment does
  not extend below the Family layer.
- **Settled principles TP-1..TP-10 (§5):** only Families hold; Types
  differentiate; Objects participate; Domains own; classification solely
  by declared meaning; implementation, topology, lifecycle state, and
  authority never classify; compatibility is Object-declared /
  Type-interpreted / Relationship-evaluated.
- **Tranche review finding (§2):** the WS-1..WS-4 deliverables with their
  determinations and session record are Consistent, Coherent, Internally
  Aligned, Complete within approved scope.
- **§9 (Closure Reconciliation Position) — INCOMPLETE IN RECORD:** the
  section confirms the specification set includes the CRI-x framework; the
  text truncates at the statement that no Closure Reconciliation Inputs
  are dispositioned by this act. Whether any CRI dispositions, closure
  transition direction, successor-tranche readiness, or commission
  direction follow in the complete act is UNKNOWN.

**Executor position:** the tranche's substantive closure determination is
recorded to the extent received. The closure TRANSITION (inter-tranche
movement, tranche-map/programme-record updates, closure package) and any
successor-tranche action AWAIT either (a) the complete act, or (b) explicit
Authority direction — no transition executed, no successor assumed.

**Next authority event:** confirmation of the complete AD-RA-TAX-2-CLOSURE-01
(and thereafter, per its complete content).

```text
END OF CLOSURE DETERMINATION RECORD — RA-TAX-2-OPEN-01 (PARTIAL — ACT TRUNCATED)
```

---

## 12A. AD-RA-TAX-2-CLOSURE-01 — COMPLETE ACT RECEIVED

**Date:** 2026-11-25
The Authority reissued AD-RA-TAX-2-CLOSURE-01 in complete form. The §12
partial-record note is hereby RESOLVED: the truncation was a transmission
artifact, not a defect in the act. The remainder of the determination is
recorded below; read together with §12, this constitutes the complete
record of the closure determination.

**Additional outcomes now recorded (completing §12):**

- **§9 completed:** no Closure Reconciliation Inputs are dispositioned by
  this determination; any future CRI is recorded and reviewed under the
  D-5 CRI-x framework; **"Accepted Findings Stand"** unless and until a
  future Authority act determines otherwise.
- **§10 — Open spaces preserved and routed:** Cross-Family Reference
  Semantics → RA-REL:3; Advertisement Record Class and Federation
  Semantics → RA-FED:5; Compatibility Rule Selection → RA-API:4.
  Acknowledged, preserved, routed exactly as recorded; RA-TAX:2 makes no
  further claims.
- **§11 — Authority assessment:** Domain, Family, and Type each DEFINED;
  Object POSITIONED; relationships determined; classification mechanics,
  stability requirements, vocabulary doctrine, and authority boundaries
  SPECIFIED. **No unresolved foundational taxonomy question remains within
  the tranche remit.**
- **§12 — Final position:** Foundational Taxonomy Discovery COMPLETE;
  Foundational Taxonomy Specification COMPLETE; **RA-TAX:2 COMPLETE**.
- **§13 — Closure:** the Registry Taxonomy tranche is HEREBY CLOSED; the
  adopted outcomes become standing architecture of the REGISTRY-
  ARCHITECTURE programme, subject only to explicit future Authority action.
- **§14 — Final determinations:** TM-1 ADOPTED; FM-7 ADOPTED; TY-8 ADOPTED;
  D-5/D-6/D-7 ACCEPTED; RA-TAX:2 COMPLETE; **REGISTRY TAXONOMY
  ESTABLISHED**.

**Trailer (complete act):** TRANCHE STATUS: CLOSED — AUTHORITY POSITION:
TM-1 + FM-7 + TY-8 ESTABLISHED — PROGRAMME EFFECT: FOUNDATIONAL TAXONOMY
COMPLETE — NEXT AUTHORITY EVENT: TO BE DETERMINED BY SUCCESSOR TRANCHE
COMMISSION.

**Executor position:** the closure determination is fully recorded. The
programme enters the inter-tranche state. No successor tranche is
authorised by this act and none is assumed. Standing taxonomy architecture
of the programme is now: TM-1 (ownership/classification separation) + FM-7
(Family = structural holder; flat; open by declaration) + TY-8 (Type =
declared attribute) + the D-5/D-6/D-7 specification baseline, with
principles TP-1..TP-10 as settled doctrine.

**Next authority event:** successor tranche commission (expected successor
per RA-TAX-2-COMMISSION-01 §15: RA-REL:3 Registry Relationships — noting
that act authorised no successor; commissioning awaits the Authority).

```text
END OF CLOSURE DETERMINATION RECORD — RA-TAX-2-OPEN-01 (COMPLETE)
```
