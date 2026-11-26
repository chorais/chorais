# Registry Family Model — v1

```text
Artefact:    registry-family-model-v1.md (RA-TAX:2 work stream WS-2 deliverable)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-2 — Family Model & Candidate Inventory
Status:      SUBMITTED — pending WS-2 Family Model & Candidate Inventory Submission review
Date:        2026-11-25
Inputs:      Ratified RA-CORE:1 outputs (registry-core-v1, registry-object-v1,
             registry-identity-v1 — not re-derived, R-TAX-3);
             taxonomy-foundations-v1.md (ACCEPTED — AD-WS1-TAXONOMY-FOUNDATIONS-01;
             TM-1 ADOPTED — §9 WF-T5);
             Authoritative Input Set v1 (corpus review — R-TAX-4);
             ECOS-F platform-decision analyses (families pre-concern; RegistryHub
             topology node-vs-implementation; nested lattice registry hierarchy;
             registry identity addressability);
             WS-2 Authority Work Stream Commission (Family Model & Candidate Inventory).
Scope note:  This document defines WHAT a Registry Family is: its definition,
             qualification criteria, responsibilities, boundaries, advertisement
             posture, grouping posture, allocation basis, and the recommended
             family model. It does NOT define Registry Types (WS-3), allocation
             rules (WS-3/WS-4), cross-family reference semantics (RA-REL:3), or
             federation semantics (RA-FED:5). The candidate inventory and its
             disposition ledger are filed separately as
             registry-family-inventory-v1.md.
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / AI-n / AF-n / WF-n / TF-n / TM-n]` | Formalises a recovered decision or binding finding from the Authoritative Input Set, the ratified Registry Core, or the accepted WS-1 foundations. |
| `[F]` | New WS-2 formalisation — requires the Authority's WS-2 review acceptance; acceptance of this document as a whole constitutes that acceptance unless the Authority excepts individual clauses. |
| `[E: source §loc]` | Evidence citation from the reviewed architecture corpus (advisory-grade sources consumed at their recorded grade). |

---

## 1. Purpose and Method

WS-2 answers the commission's governing question: **what is a Registry
Family?** — and equips the Authority to classify any candidate as Family or
not-Family by one consistent method.

**Governing inputs** (commission §3 — treated as settled):

- The **Registry Domain** is the ownership axis; Domains own, they do not
  classify `[RA: taxonomy-foundations TF-1, TF-4; WF-T2, WF-T3]`.
- The **Registry Entrypoint is a role**, not a layer or component
  `[RA: registry-identity I-6; WF-T4]`.
- The **classification spine is Family → Type → Object**
  `[RA: taxonomy-foundations §6 Model B; AD-WS1 §6]`.
- **TM-1, the Two-Axis Model, is adopted** as the foundation model for the
  remainder of RA-TAX:2 `[RA: taxonomy-foundations §7; AD-WS1 §9]`.

Method: every determination below is grounded in the ratified Registry Core,
the accepted WS-1 foundations, or corpus evidence. Authority hypotheses are
tested, never silently adopted (FM-M3). No candidate is ratified here —
WS-2 produces the model and the dispositioned inventory as submission-grade
recommendations; ratification is the Authority's act.

---

## 2. Definition of a Registry Family

### FM-1 — The Registry Family (normative definition) `[F]`, extending the accepted WS-1 §4.5 assessment

```text
A Registry Family is a category registry of the Registry:
a unit of classification (S-1) that holds Registry
Objects of one declared record class, declares the
scope it holds, and holds the meaning of its class
locally under its owning Domain's authority.

A Family is owned by exactly one Registry Domain.
A Family is identified by the class it holds — never
by its implementation, location, runtime, or
population.
```

**Definition-ownership sense.** "Holds the meaning" is definition-ownership
per `[RA: registry-core C-2]`: the Family is where the meaning of its record
class is *defined and kept* — what the class means, what satisfies its
Contract, what its lifecycle rules are. The **authority over** that meaning
is the Domain's; the Family exercises it as delegated definition-authority
(TF-1 amended 4C, accepted `[RA: AD-WS1 §3 WF-T2]`).

**Concept vs population.** This document defines the Family *concept* and
its qualification criteria. The *population* of Families is per-Domain:
a Domain declares the Families it holds, and an implementation realises a
subset of them (the reference estate's `extra_registries` extension point is
exactly this posture at implementation level
`[E: topology analysis §RA-2 ECOS-C census]`). The taxonomy therefore defines
criteria, not a closed catalogue — the commission's naming-catalogue
non-goal is honoured by carrying criteria and evidenced candidates (the
inventory), never a closure claim.

**Grounding.** WS-1 §4.5 (accepted); `[R: RD-8]` (families keep meaning and
authority local; single-ownership taxonomy); `[E: families analysis §RA-06]`
(local meaning/authority, federated where-only); `[RA: registry-object O-2]`
(meaning by contract — the class a Family holds is a class of
contract-declaring Objects).

---

## 3. Family Qualification Criteria

### FC-1..FC-7 — Minimum characteristics for Family qualification `[F]`

A candidate qualifies as a Registry Family if and only if all of the
following hold:

```text
FC-1  CLASS-HOLDER
      It holds Registry Objects of one declared record
      class. A Family answers "what kind of thing is
      held here?" — never "where is it?" (S-3) or
      "who owns it?" (S-2).                    [TL-1; TF-1]

FC-2  SCOPE DECLARATION
      It declares the scope it holds. The declaration
      is the Family-facing act that makes the Family
      advertiseable and its entries classifiable.
      [E: topology §RA-5 — categories are
       family/domain-declared scope; §RA-7]

FC-3  SINGLE-DOMAIN OWNERSHIP
      It is owned by exactly one Registry Domain. No
      Family is co-owned; ownership nesting requires
      explicit recorded delegation.
      [RA: TM-1 R-2; RD-8; E: nested-lattice
       Condition 2a/2b]

FC-4  LOCAL MEANING
      It holds the meaning of its class locally, under
      its Domain's authority. It never absorbs,
      mirrors-by-default, or federates meaning.
      Meaning-transfer is the rejected absorption
      pattern.                     [RA: RD-8, RD-9;
                                    E: families §RA-06]

FC-5  CONFORMANT PARTICIPATION
      Its entries are Registry Objects satisfying the
      participation contract P-1..P-6 — identity,
      contract, authority, evidence, lineage,
      governance.
      [RA: registry-object O-1, O-3]

FC-6  IMPLEMENTATION SILENCE
      It survives any change of implementation,
      runtime, storage, or ownership declaration. It
      is never named by, or derived from, an
      implementation construct (facade, loader,
      precedence layer, storage key).
      [RA: TM-1 R-5; registry-core C-4; TL-1
       survival test]

FC-7  DISTINCT CLASS BOUNDARY
      Its record class is distinguishable from the
      classes of adjacent Families. Where a corpus
      evidences two distinct classes held in two
      distinct registries, they are two Families —
      not one mixed holder.
      [E: topology §RA-2 — pipes and pipe_chains
       are distinct evidenced categories]
```

FC-1..FC-7 are the working instrument of the candidate inventory
(registry-family-inventory-v1.md §1). They are criteria for the *concept*;
they are not a per-Domain instantiation checklist and impose no obligation
on any implementation to hold any particular Family (registry-core C-6
optional-class posture).

---

## 4. Family vs Type (FQ-2)

### FM-2 — The distinguishing boundary `[F]`

The commission requires the boundary sufficient to classify candidates
consistently — not the Type model itself (WS-3). WS-2 fixes exactly this
much:

```text
A Family names a HOLDER — a registry that holds a
class of Objects and declares scope.

A Type names a DIFFERENTIATION WITHIN a holder — a
declared distinction among the Objects of one
Family.
```

**Three distinguishing tests** `[F]`:

```text
T-α  HOLDER TEST
     Does the term name a registry/category that
     holds objects, or a kind of thing within one
     such holder? A holder passes; a kind does not.

T-β  PARTITION TEST
     Would adopting the term subdivide the estate's
     classification partitioning (→ Family) or
     subdivide one existing partition (→ Type)?
     [E: topology §RA-2 — one registry per category;
      categories are the estate's partitioning]

T-γ  SCOPE TEST
     Does the term declare scope (what the registry
     holds → Family) or refine declared scope (which
     of the held things → Type)?
```

**Boundary discipline** `[F]`:

```text
1. A candidate that fails Family qualification is
   NOT thereby a Type. The reasons candidates fail
   FC-1..FC-7 (property-words, function-words,
   substrate-words, packaging-words, no-evidence —
   inventory §3) do not imply Type-layer membership.

2. No candidate is assigned to the Type layer in
   this work stream. Whether any rejected vocabulary
   reappears at Type layer is WS-3's determination,
   made against the WS-3 type model.

3. The distinction is consistent with the ratified
   corpus's only Type-shaped signals: ContractType
   as within-class differentiation in references
   [RA: registry-object O-5], and category-filterable
   discovery attributes [RA: AI-23] — both refine
   within a held class; neither names a holder.
```

Rationale: WS-1 §4.6 fixed the Type *layer* (below Family, above/upon
Object; model reserved to WS-3). FM-2 supplies the classification
instrument AC-WS2-2 requires without preempting WS-3.

---

## 5. Family Responsibilities (FQ-3)

### FM-3 — Responsibility allocation `[F]`

The commission requires explicit allocation of six candidate
responsibilities, with overlap against Domain, Type, Topology, and
Federation removed or recorded.

| Responsibility | Family? | Allocation and basis |
|---|---|---|
| **Classification** | **YES — core** | Holding and classifying its record class is the Family's essence (FM-1, FC-1). Classification of an Object (which Family) is declared on the Object `[RA: WS-1 §4.7]`. |
| **Meaning** | **YES — local** | Definition-ownership of its class's meaning, kept local (C-2; RD-8). The Family holds meaning; the Domain owns authority over meaning (TF-1 amended 4C). |
| **Authority** | **DELEGATED — never autonomous** | Singular governance authority per concern is the Domain's `[RA: ADR-0093; TF-1 table]`. The Family exercises delegated definition-authority for its class under that authority. A Family never aggregates authority (the Registry is not an authority aggregator `[RA: registry-core §2, RD-8]`). |
| **Lifecycle** | **DECLARED locally — executed elsewhere** | The lifecycle *rules* of its class are part of definition-ownership (C-2). Lifecycle *evaluation and admission* is the Domain's governance evaluation — never the resolution substrate `[R: RD-3, RD-7]`; lifecycle *state mechanics* are runtime concern (S-3/S-4). |
| **Allocation** | **BASIS declared — rules deferred** | The Family's scope declaration (FC-2) is the allocation criterion; the allocation *basis* is determined at §9. Construction of allocation *rules* is reserved (commission §10 non-goal; WS-3/WS-4). |
| **Advertisement** | **YES — minimal** | Declares existence, owning Domain, held class/scope, and locator(s) — where-only (§7). |

**Overlap disposition (AC-WS2-4)** `[F]`:

- **vs Domain** — removed: governance authority and meaning-authority sit
  with the Domain; the Family holds definition and classification only.
- **vs Type** — removed: differentiation among a Family's Objects is Type
  concern (FM-2); the Family holds the class, not the kinds within it.
- **vs Topology** — removed: location, runtime boundaries, and locality are
  S-3 facts and locator discipline; they never classify
  `[R: RD-2; RA: ADR-0143 D-4; TL-1]`.
- **vs Federation** — **recorded, not removed**: the Family must be
  *advertiseable* for cross-implementation discovery, but the advertisement
  record class and all federation mechanics are unresolved (G-8) and are
  RA-REL:3 / RA-FED:5 territory (§7).

---

## 6. Family Boundaries — What a Family Is Not

```text
A Registry Family is NOT:                            [F]

  1. An owner of governance authority
     — singular authority is the Domain's.
     [RA: ADR-0093; TF-1]

  2. A discovery surface
     — the Registry is not a discovery surface, and
     neither is any of its classification units;
     discovery is a distinct fail-closed mode over
     identity and declared attributes.
     [RA: registry-core §2; AI-23]

  3. An implementation component
     — a Family survives implementation change; the
     hub, its category enums, and its registries-as-
     composed are realisations (S-4).
     [RA: registry-core C-4, C-6; E: topology §RA-2]

  4. A grouping container
     — no classification level above Families is
     evidenced or adopted (§8).

  5. A Register
     — a descriptive collection of programme or
     governance records is a Register, not a
     Registry, and never a Family.
     [RA: registry-core C-3]

  6. A federation participant by meaning
     — what is federated about a Family is where and
     scope-of-advertisement only; meaning and
     authority stay local.
     [RA: RD-8, RD-9; E: families §RA-06]

  7. A Type
     — a Family holds a class; Types differentiate
     within it (FM-2).
```

---

## 7. Family Advertisement Assessment (FQ-4 · G-8)

### FM-4 — Advertisement posture `[F]`

**Determination: a Family MUST be advertiseable, and the advertisement's
minimum taxonomy-level content is fixed. The advertisement record class and
all mechanics remain open (G-8).**

```text
Minimum advertisement content (taxonomy-level):     [F]

  A-1  Family identity        the Family's name/
       designation as a declared category of its
       Domain.

  A-2  Owning Domain          the single Domain that
       owns the Family (FC-3) — advertisement names
       the owner; it never confers or transfers
       authority.               [RA: registry-identity
                                 I-7; ADR-0143 D-4]

  A-3  Held class / scope     the record class the
       Family holds — its scope declaration (FC-2).

  A-4  Locator(s)             where the Family's
       authoritative state is held — where-only,
       never who/what/authority.
       [RA: RD-2; ADR-0143 D-4; E: families §RA-06
        — "family-level advertisement of what each
        holds; entry content stays local"]
```

**Basis.** The families-boundary analysis fixes the discipline: what is
federated is exactly "where" and scope-of-advertisement; what is local is
exactly "meaning and authority" `[E: families §RA-06]`. The topology
analysis ratifies advertisement as the family-facing analog of capability
advertisement `[E: topology §RA-7]`. WS-1 §4.5 recorded the record class as
undefined (G-8) and routed assessment here.

**Unresolved federation dependencies — recorded, dispositioned to route:**

| Dependency | Status | Route |
|---|---|---|
| Whether the advertisement is a Registry Object (a new record class under O-1/P-1..P-6) or a non-object declaration | Undecided — no corpus evidence decides it | RA-REL:3 (participation/relationship model) with RA-FED:5 |
| Advertisement protocol, freshness, and propagation | Undefined (G-8; federation contract unratified — G-6) | RA-FED:5 |
| Advertisement composition across families/domains | Undefined | RA-FED:5 |

**G-8 disposition:** advanced, not closed. WS-2 fixes the taxonomy-level
requirement (what must be advertiseable — A-1..A-4) and records the record
class as the open space. G-8 remains open for RA-REL:3/RA-FED:5 with this
scope assessment as their input.

---

## 8. Family Grouping Assessment (FQ-5)

### FM-5 — No grouping level `[F]`

**Determination: no classification level above Families exists in the
evidence, and none is adopted. Families are the top evidenced
classification level** — the position WS-1 established
`[RA: taxonomy-foundations §5]`, here completed by explicit evaluation of
the grouping candidates.

**Grouping test** `[F]`: a concept is a grouping level above Families only
if it partitions the Family set itself into evidenced sub-collections *as
classification*. Every grouping candidate fails it:

| Grouping candidate | Why it fails |
|---|---|
| **Capability** | Spans families by a property Objects carry (OP-5 capability advertisement); no evidenced partition of Families. (The census category *Capabilities* is a Family — a different referent; inventory #7/#27.) |
| **Governance** | Governance is a function and a contract (C-7); its records are descriptive Registers (C-3); it partitions nothing. |
| **Execution** | A runtime function (S-3); execution compositions are already held by the Scenas Family. |
| **Observation** | Evidence-adjacent property space (RP-4); no evidenced Family partition. |
| **Knowledge** | Spans families (Lattice record classes hold knowledge records); a domain of meaning, not a partition. |
| **Topology** | Settled S-3 structure — outside the taxonomy entirely (TL-1). |
| **Sense-1 structural registries** (Canonical / Runtime / Federation) | Substrate strata of the resolution estate, not classification partitions (inventory §3.4). |

**Consequences** `[F]`:

1. The flat posture is adopted (FM-A, §10) — `Family → Type → Object` with
   no level above Family.
2. Rejection *as grouping* is independent of family membership: a word may
   fail as a grouping and still name an evidenced Family (Capabilities
   does). The two evaluations never substitute for each other.
3. The Family set is **open by declaration**: a Domain may declare new
   Families meeting FC-1..FC-7; the taxonomy defines criteria, not a closed
   catalogue (§2). New groupings would require new evidence and a future
   authority act — none is implied by this assessment.

---

## 9. Family Allocation Basis (FQ-6)

### FM-6 — Allocation is by declared meaning `[F]`

**Determination: allocation of Registry Objects into Families is by
DECLARED MEANING** — the record class an Object declares conformance to
`[RA: registry-object O-2]`, matched against the Family's declared scope
(FC-2). A Family holds what its class *means to be*, and an Object
participates in a Family by being of that class.

**Excluded allocation criteria** `[F]` — none of the following may ever
determine Family membership:

```text
BEHAVIOUR      — behaviour varies at runtime; classification
               must survive implementation, storage, and
               runtime change (interview §4D direction;
               AC-T4 cross-implementation consistency).
               [RA: registry-object O-1 — an Object is
                not a runtime instance]

LOCALITY       — where-facts never classify; locator
               discipline holds where, never what.
               [RA: RD-2; ADR-0143 D-4]

LIFECYCLE
STATE          — state is a condition of an Object, not
               the kind of thing it is; state changes
               without reclassification (interview §4D).

AUTHORITY      — authority follows ownership (RP-3) and is
               orthogonal to classification (TF-4,
               accepted WF-T3); allocating by authority
               would collapse the two axes TM-1 separates.

COMPOSITION    — that Objects contain or compose other
               Objects (pipes in pipe chains) is a
               relationship between Objects, not a family
               criterion. Distinct evidenced classes get
               distinct Families (FC-7); composition
               semantics are RA-REL:3's.
```

**Basis grounding.** `[RA: O-2]` (meaning by contract — consumers interpret
an Object through its declared Contract, never its storage shape or
implementation class); `[R: RD-8]` (meaning local, single-ownership);
`[E: topology §RA-5]` (ownership domains and categories are the surviving
architecture; behaviour mechanics are not).

**Boundary.** The *mechanics* of allocation — how a declaration is made,
validated, and kept stable, and the full rule set — are allocation rules
and are reserved (commission §10 non-goal): WS-3 (type model and vocabulary
reconciliation) and WS-4 (taxonomy specification) construct them on this
basis determination.

---

## 10. Candidate Family Models (commission §8)

| Model | Statement | Assessment |
|---|---|---|
| **FM-A** — Flat Family Model: `Family → Type → Object`, no grouping layer | Families are the top classification level | **ADOPTED.** No grouping level is evidenced or required (FM-5); Families are the top evidenced classification level `[RA: WS-1 §5]`. |
| **FM-B** — Grouped Family Model: `Grouping → Family → Type` | Families participate in a larger classification structure | **REJECTED.** Every grouping candidate fails the grouping test (FM-5); no corpus evidence partitions Families; adopting a grouping would introduce an unevidenced classification level contrary to AC-T3/AC-T4 stability. |
| **FM-C** — Domain-Shaped Family Model: ownership-driven grouping of Families | Families grouped under their Domains as classification | **REJECTED as classification.** The Domain is the ownership axis, not a classification level — settled at WS-1 and confirmed `[RA: WF-T2, WF-T3; TF-1, TF-4]`. Note preserved: Families *attach* to exactly one Domain (FC-3) — that attachment is ownership (S-2), not grouping (S-1). FM-C's truth is already carried by TM-1's axis. |
| **FM-D** — Alternative models | Any evidence-supported model | **RECOMMENDED — the flat Family set instantiated under TM-1**, stated as FM-7 below. It is FM-A made concrete: no alternative evidence-supported structure exists in the corpus. |

### FM-7 — The recommended Family Model `[F]`

```text
FM-7 — FLAT FAMILY SET ON THE TM-1 SPINE

CLASSIFICATION (S-1):          OWNERSHIP (S-2):

  Registry Family  ◄────────── owned by exactly one
   │  │  │  │  │                Registry Domain (FC-3)
   │  │  │  │  └─ holds ONE declared record class
   │  │  │  │     (FC-1), declares scope (FC-2),
   │  │  │  │     keeps meaning local (FC-4)
   │  │  │  │
   │  │  │  └─ Registry Type      differentiation within
   │  │  │                        a Family (model: WS-3)
   │  │  │
   │  │  └─ Registry Object       the classified
   │  │                           participant [RA: O-1]
   │  │
   │  └─ NO level above Families (FM-5)
   │
   └─ Families are open by Domain declaration (§2)

ADVERTISES (where-only):
  A-1 identity · A-2 owning Domain ·
  A-3 held class/scope · A-4 locator(s)   (FM-4)
```

Model rules: FM-7 inherits TM-1's rules R-1..R-5 in full
`[RA: taxonomy-foundations §7]` — single classification spine, singular
ownership attachment, single-ownership of meaning, meaning stays local,
implementation silence — and adds the Family-specific criteria FC-1..FC-7
and the advertisement posture FM-4. Nothing in FM-7 re-derives settled
architecture (AC-WS2-6): the spine, the axis, the entrypoint role, and the
Object model are cited, not restated as new claims.

---

## 11. Success-Condition Demonstrations (commission §11)

One method — FC-1..FC-7 plus the FM-2 tests — applied consistently. Full
ledgers: registry-family-inventory-v1.md.

```text
WHY PERSONA IS A FAMILY
  Evidenced category registry holding persona-class
  Objects [E: topology §RA-2 census; §RA-6]. Passes
  FC-1..FC-7: one class (FC-1); declares scope (FC-2);
  single Domain (FC-3); local meaning (FC-4); entries
  are Registry Objects (FC-5); survives any
  implementation change — "persona" names meaning, not
  mechanism (FC-6); distinct from clusters, providers,
  etc. (FC-7).

WHY PERSPECTIVE IS A FAMILY
  Evidenced category registry of the Lattice estate
  [E: families §RA-01/§RA-02; topology §RA-6]. Same
  criteria pass. WHICH Domain owns it is an S-2
  declaration question — a recorded tension (inventory
  §5), not a classification doubt.

WHY CONTRACT IS A FAMILY
  Evidenced Contract Registry [E: families §RA-02;
  nested-lattice PSU-001 grounding]. Contract-class
  Records are evidenced Registry Objects; the class is
  distinct (FC-7); the criteria pass. The PSU-001
  Core-owned posture is an ownership concentration
  fact (S-2) — recorded, not resolved here.

WHY GOVERNANCE IS NOT A FAMILY
  No evidenced governance-Objects category registry.
  Governance is a function whose behavioural contract
  is C-7 and whose records are descriptive Registers —
  explicitly not the Registry, never Families
  [RA: registry-core C-3]. Fails FC-1 (no held class
  of Registry Objects), FC-5, FC-6 (evaluation is a
  service — [R: RD-3]). Fails as a grouping also
  (FM-5).
```

The same evaluation method yields the same result shape for every candidate:
the inventory dispositions all 38 ledger entries through the identical
procedure (inventory §1, §3) — satisfying the commission §11 consistency
condition.

---

## 12. Acceptance Mapping

| AC | Requirement | Satisfied by |
|---|---|---|
| AC-WS2-1 | Formal Family definition; "What is a Registry Family?" unambiguous | FM-1 (§2) + criteria FC-1..FC-7 (§3) |
| AC-WS2-2 | Family vs Type consistently determinable | FM-2 tests T-α/T-β/T-γ (§4); applied across the inventory |
| AC-WS2-3 | Every candidate dispositioned | Inventory ledger — 38 entries, none unclassified (inventory §2) |
| AC-WS2-4 | Responsibilities explicitly allocated; overlaps removed or recorded | FM-3 table + overlap disposition (§5) |
| AC-WS2-5 | Grouping level existence determined | FM-5 — none exists; all candidates rejected (§8) |
| AC-WS2-6 | Consistency with TM-1, Registry Core, Identity, Object; nothing re-derived | FM-7 inherits TM-1 R-1..R-5; citations to C-1..C-7, O-1..O-6, I-1..I-11 throughout (R-TAX-3) |
| AC-WS2-7 | Sufficient foundation for WS-3 | FM-2 boundary + §9 basis + open-item routing (§13); no additional foundation work required |

---

## 13. Open Items Carried

| Item | Status | Destination |
|---|---|---|
| Registry Type model (structural sub-layer vs classification attribute; Instance vs Registry Object) | Undetermined — WS-2 fixed the boundary only (FM-2) | WS-3 |
| Allocation rules (declaration, validation, stability mechanics) | Basis determined (FM-6); rules reserved | WS-3 / WS-4 |
| Family advertisement record class; protocol; composition | Taxonomy-level content fixed (FM-4 A-1..A-4); record class open (G-8) | RA-REL:3 / RA-FED:5 |
| Cross-family reference semantics (G-7 taxonomy side) | Model creates no contradiction: references are identity-bearing between Objects `{ContractType, RecordId}` and never traverse Family boundaries semantically `[RA: registry-object O-5]` — full semantics out of scope (commission §10) | RA-REL:3 |
| Per-Domain ownership assignment of evidenced Families (Perspectives/Lenses Chorais-vs-Lattice; Contracts Core-owned posture) | Tensions recorded (inventory §5); S-2 declaration matter | Owning-authority records / WS-4 framing |
| Category vocabulary reconciliation (T-7 — three implementation vocabularies) | Implementation-class raw material reconciled against the accepted Family set | WS-3 |
| Compatibility semantics — taxonomy side (T-8 per A3) | Not touched in WS-2 | WS-3 / WS-4 |
| Classification stability and cross-implementation consistency semantics | Direction fixed (FM-6 exclusions); formal semantics reserved | WS-4 (AC-T4) |

---

```text
END OF ARTEFACT

registry-family-model-v1.md
RA-TAX:2 work stream WS-2 deliverable — SUBMITTED
Next authority event: WS-2 Family Model & Candidate Inventory Submission review
```
