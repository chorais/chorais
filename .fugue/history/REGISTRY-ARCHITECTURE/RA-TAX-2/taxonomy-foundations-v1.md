# Taxonomy Foundations — v1

```text
Artefact:    taxonomy-foundations-v1.md (RA-TAX:2 work stream WS-1 deliverable)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-1 — Taxonomy Foundations
Status:      SUBMITTED — pending WS-1 Taxonomy Foundations Submission review
Date:        2026-11-25
Inputs:      Ratified RA-CORE:1 outputs (registry-core-v1, registry-object-v1,
             registry-identity-v1 — not re-derived, R-TAX-3); Authoritative
             Input Set v1 (corpus review, R-TAX-4); ECOS-F platform-decision
             analyses (families pre-concern; RegistryHub topology
             node-vs-implementation; nested lattice registry hierarchy;
             identity/addressability pre-concern) — primary architecture
             evidence per commission §5.
Scope note:  This document establishes WHAT LAYER IS BEING CLASSIFIED before
             taxonomy construction begins (commission §1). It defines no
             family inventory, no type model, no allocation rules, and no
             API/federation behaviour (commission §10; R-TAX-2). Authority
             Context ACX-T2..T6 and interview §4A–4F are treated as
             hypotheses to validate or reject from evidence (FM-M3) — this
             document reports which way the evidence fell.
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / AI-n / AF-n / WF-n]` | Formalises a recovered decision or binding finding from the Authoritative Input Set / ratified Registry Core. |
| `[F]` | New WS-1 formalisation — requires the Authority's WS-1 review acceptance; acceptance of this document as a whole constitutes that acceptance unless the Authority excepts individual clauses. |
| `[E: source §loc]` | Evidence citation from the reviewed architecture corpus (advisory-grade sources consumed at their recorded grade). |

---

## 1. Purpose and Method

WS-1 answers one question before any taxonomy is built:

```text
What architectural layer is being classified?
```

Method: concept separation over the ratified Registry Core and the four
primary architecture analyses `[E: families-pre-concern; topology-node-vs-
implementation; nested-lattice-hierarchy; identity-addressability]`. No new
historical recovery was performed (R-TAX-4); every conclusion below cites
the recovered record or the reviewed analyses. Where the evidence contradicts
an Authority-context hypothesis, the contradiction is recorded explicitly —
context is never silently adopted (FM-M3).

The governing risk this work stream was commissioned against:

```text
Taxonomy being mistaken for Topology.   [E: ACX-T4; topology analysis §1]
```

---

## 2. Architectural Layers

### TL-1 — Three structures, not one hierarchy `[F]`, composed from `[R: AF-1..AF-4, RD-7..RD-9]` and `[E: topology analysis §RA-1..§RA-5]`

The evidence separates the registry architecture into **three structures**
plus one implementation stratum. They are frequently intertwined in corpus
usage and in the reference implementation; the intertwining — not any single
concept — is the root cause of the dual-sense and category-overlap hazards
the commission identifies.

```text
S-1  CLASSIFICATION STRUCTURE  (the taxonomy proper)

     What kind of thing is this?
     Family · Type · Object.
     Semantic organisation of participation.

S-2  OWNERSHIP STRUCTURE  (an orthogonal axis, not a level)

     Who owns this meaning? Who is answerable?
     Registry Domain · definition-ownership ·
     single-ownership discipline.

S-3  TOPOLOGY / FEDERATION STRUCTURE  (outside the taxonomy)

     Where is it? How is it discovered? Where do
     boundaries run?
     Distributed/Federated Registry · runtime
     boundaries · locality facts · the Registry
     Entrypoint ROLE.

S-4  IMPLEMENTATION STRATUM  (accidental — never architecture)

     Which component realises a role.
     RegistryHub, precedence layers, category enums,
     storage keys.   [RA: registry-core C-4/C-6; RA-P1, RA-P5]
```

**The test that separates the structures** is the topology analysis's
survival rule, generalised here to all three structures `[F]` from
`[E: topology analysis §RA-5]`:

```text
A concept belongs to S-1 (taxonomy) if it classifies
participation and would survive any change of
ownership or implementation.

A concept belongs to S-2 (ownership) if it answers
who owns/answers for meaning and would survive any
change of classification vocabulary or implementation.

A concept belongs to S-3 (topology) if it is an
ownership, boundary, discovery, or locality fact and
would survive any change of implementation.

A concept belongs to S-4 (implementation) if it fails
the survival test for all three — it is realisation.
```

**Consequence.** The Authority's working stack (commission §12 —
Distributed Registry → Registry Domain → Registry Entrypoint → Registry
Family → Registry Type → Registry Object) is **validated as a description of
the full architecture, with three amendments** `[F]`:

1. It is **three structures**, not one taxonomy (S-1..S-3 above). Reading it
   as a single classification hierarchy is precisely the taxonomy/topology
   conflation the commission warns against (ACX-T4 — validated).
2. The **Registry Entrypoint is a role, not a layer** (TF-6 below).
3. The **Registry Domain sits outside the classification spine** as the
   ownership axis on which every classification element and object depends —
   it is not the top taxonomic class (TF-1, TF-4 below).

---

## 3. Foundation Questions

### TF-1 — Registry Domain vs Registry Family

**Determination: DISTINCT concepts — and the distinction resolves the
corpus's "registry family" dual sense.** `[F]`

```text
Registry Domain

  An ownership, authority, and meaning boundary.
  A Domain answers: who owns this meaning? who
  governs it? who is answerable for its lifecycle?
  Domains own; they do not classify.
  Examples on evidence: Chorais, Lattice, Synaptic.
  [E: families analysis §Sense 2; topology analysis §RA-5
   "Registry Families ... are ownership constructs"; ACX-T2]

Registry Family

  A category registry holding a particular class of
  Registry Objects — the unit of classification.
  A Family answers: what kind of thing is held here?
  Families classify; they do not own in the governance
  sense — the meaning held by a Family is owned by its
  Domain, kept LOCAL to the Family (never absorbed,
  never federated by meaning-transfer).
  [RA: RD-8; ADR-0140 D-6 via E: RA-06; RA: ADR-0093]
```

**Evidence.** The families pre-concern analysis records the dual sense
explicitly: Sense 1 (intra-instance registries — Canonical / Runtime /
Federation / Provider / Capability) vs Sense 2 (cross-system — Chorais /
Lattice / Synaptic "Families" each owning runtime registries) `[E: families
analysis §Terminology Disambiguation]`. The corpus review dispositioned the
dual sense as *Modified — must be disambiguated in the taxonomy* (input set
§5.2; gap G-10). The evidence shows the two senses are not two senses of one
concept but **two different concepts sharing a name**: Sense 2 is
ownership structure (S-2 — a Registry Domain); Sense 1 is the population of
category registries within one domain (S-1 — candidate Families/family
groups). The topology analysis reaches the same separation from an
independent direction: ownership domains are the federation's primary
citizens; categories are family/domain-declared scope `[E: topology analysis
§RA-5, §RA-6]`.

**Responsibility separation** `[F]`, composed from `[RA: registry-core C-2;
RD-3, RD-8]`:

| Responsibility | Held by | Basis |
|---|---|---|
| Definition-ownership of a Record class (what it means, what satisfies its Contract, lifecycle rules) | the **Family** locally, under Domain authority | `[RA: C-2; RD-8 — families keep meaning and authority local]` |
| Authority (singular, per concern) over the meaning and its entries | the **Domain** | `[RA: ADR-0093; RD-3]` |
| Governance of lifecycle and admission | the **Domain's** governance evaluation — never the resolution substrate | `[RA: RD-3, RD-7]` |
| Federation of location/reachability | **never** the Family or Domain — the federation layer holds where only | `[RA: RD-9; ADR-0142; ADR-0143 D-4 via E: RA-06]` |

This validates the interview's 4C hypothesis ("meaning belongs to Families
first; Domains …") in amended form: **Domains own meaning in the authority
sense; Families hold meaning locally in the definition sense.** The
interview's simpler "Families own meaning" reading would place governance
authority at classification level — the exact drift RD-8 and ADR-0142
prohibit. (Hypothesis tested; adopted only as amended. FM-M3 honoured.)

### TF-2 — Persona / Cluster / Pipe / Filter / Perspective / Lens: Family or Type?

**Determination: FAMILY level, where evidenced; one name unallocated.** `[F]`

Evidence: the reference implementation's hub holds **one registry per
category** — providers, memory, safety, personas, clusters, pipes,
pipe_chains, workspace, scenas (+ optional ingress, governors, extensible)
`[E: topology analysis §RA-2 (ECOS-C census); corpus review §2.6]`. The
topology analyses consistently render Personas, Providers, Interpolators,
Perspectives, Lenses, Collections as **categories hanging directly from
ownership domains** — category = declared scope of the owner
`[E: topology analysis §RA-6 revised diagram; ADR-0142 advertisement
discipline via E: §RA-7]`. A category registry is exactly what a Registry
Family is under TF-1.

```text
Personas        → Registry Family (evidenced category registry)
Clusters        → Registry Family (evidenced category registry)
Pipes           → Registry Family (evidenced; with pipe_chains as an
                  adjacent category — grouping question for WS-2)
Perspectives    → Registry Family (evidenced category registry — Lattice side)
Lenses          → Registry Family (evidenced category registry — Lattice side)
Filters         → NOT EVIDENCED as a category registry in the corpus
                  consumed. Recorded as unallocated vocabulary; WS-2's
                  candidate inventory must disposition it explicitly
                  (AC-T6 discipline). No layer assignment is made here.
```

This **validates** the ACX-T6 expectation (Personas/Clusters/… are Families,
not Types) — and correspondingly **rejects** the "Type = highest-level
classification" posture, already rejected in the input set (§5.3). Whether
*Types* exist beneath these Families, and what they are, is TF-4/§4.6 and
WS-3's question — this work stream assigns the layer only.

### TF-3 — Registry Topology vs Registry Taxonomy

**Determination: SEPARATE — with an explicit allocation table.** `[F]`,
composed from `[E: topology analysis §RA-5; nested-lattice analysis §Verdict
C-1; addressability analysis §RIA-08]` and `[RA: RD-7, RD-9]`

```text
TOPOLOGY answers:  where?  who owns?  how discovered?
TAXONOMY answers:  what kind of thing is this?
```

| Concept | Layer | Rationale |
|---|---|---|
| Distributed / Federated Registry | S-3 topology (RA-FED:5 authority) | Discovery/federation surface; holds where, never who/what/authority `[RA: RD-9; ADR-0143 D-4]` |
| Registry Domain (Chorais, Lattice, Synaptic) | S-2 ownership — **not a taxonomy element** | Ownership/authority/meaning boundary (TF-1); topology nodes represent ownership first `[E: topology analysis §RA-5]` |
| Runtime boundaries (e.g. Lattice A) | S-3 topology | Where resolution/lifecycle/availability run; stable architectural fact `[E: topology analysis §RA-5; nested-lattice Reading 1]` |
| Locality / deployment partitions | **Neither** — locator/placement fact | Excluded from hierarchy at any depth `[E: nested-lattice Reading 3, Verdict C-1]` |
| Registry Entrypoint | **Role** — S-3-adjacent; realisations are S-4 | TF-6 below |
| Registry Family | S-1 taxonomy | Classification unit (TF-1) |
| Registry Type | S-1 taxonomy (model: WS-3) | §4.6 |
| Registry Object | S-1 taxonomy — the classified participant | `[RA: registry-object O-1]` |
| RegistryHub | S-4 implementation | TF-6 below |
| Category enums / precedence layers / storage keys | S-4 implementation | `[RA: registry-core C-6; E: topology analysis §RA-2]` |

**Chorais / Lattice / Synaptic — the commission's governing question:** they
are **Registry Domains (S-2 ownership structure), not elements of the
Registry Taxonomy**. They may legitimately appear in ownership-aware
addresses and topology material; they must not appear as a taxonomic
classification of any object. An object is not "a Chorais" the way it is "a
Persona"; it is *owned by* Chorais and *classified as* a Persona.

### TF-4 — Ownership vs Classification

**Determination: INDEPENDENT dimensions — confirmed on evidence.** `[F]`,
composed from `[RA: registry-identity I-3, I-7; RD-2]` and
`[E: addressability analysis §RIA-02]`

```text
A structure may Own Meaning without being a
Taxonomy Element.   [F] — TESTED AND CONFIRMED
```

Evidence:

1. **Identity/namespace ≠ ownership.** Namespaces are identity-scoping
   constructs; they are not ownership domains and confer no authority
   `[RA: registry-identity I-3 (Namespaces), I-7]`. Classification-adjacent
   structure (the namespace) therefore already exists independently of
   ownership in ratified doctrine.
2. **Locator ≠ ownership/meaning** `[RA: RD-2]` — the where-dimension is
   fully decoupled from the what-dimension.
3. **Single-ownership discipline binds the two axes without merging them.**
   A taxonomy is registry meaning; meaning has exactly one owning entry;
   taxonomy ownership is single-ownership by default and multi-family
   taxonomies require explicit authority `[E: addressability analysis
   §RIA-02; ADR-0140 D-6; nested-lattice Condition 2a]`. The axes are
   independent; the discipline constrains their intersection.

**Consequence for the taxonomy model:** the Family → Type → Object spine
stands alone as classification; ownership (Domain) attaches to every element
of the spine as a **declared, singular axis** — not as a nesting level.
Model evaluation §6 applies this.

### TF-5 — Registry Domain Composition

**Determination: YES — one Registry Domain legitimately contains many
Registry Families; the evidence shows no other shape.** `[F]`

Evidence:

1. The reference implementation (Chorais domain) holds one registry per
   category — ≥9 core categories plus optionals — i.e. many Families under
   one domain `[E: topology analysis §RA-2 census; corpus review §2.6]`.
2. Lattice (a second domain) likewise owns multiple registries (Contract
   Registry, Record Management, Validation, Reference Resolution, …)
   `[E: nested-lattice §Grounding (PSU-001)]`.
3. The families analysis's future-state model: each first-class system's
   family holds *multiple* runtime registries (Chorais: Perspective, Lens,
   Scena; Lattice: Collection, Contract) `[E: families analysis §RA-02]`.
4. Ratified doctrine presupposes it: family advertisement declares the
   *scope* (set of categories) a family/domain holds
   `[E: topology analysis §RA-7; ADR-0142]`.

The inverse (one Family spanning many Domains) is prohibited by default:
single-ownership per taxonomy; a shared taxonomy across families requires an
explicit authority act creating an owned shared surface
`[E: addressability analysis §RIA-02]`. Nesting domains is possible only as
explicit ownership delegation, never by default of containment
`[E: nested-lattice Condition 2b, W-5]`.

### TF-6 — Registry Entrypoint Role

**Determination: RegistryHub is a REGISTRY ENTRYPOINT REALISATION — not a
taxonomy concept, not a topology node.** `[F]`, composed from
`[RA: registry-core C-4/C-6; registry-identity I-6; RD-7]` and
`[E: topology analysis §Verdict]`

```text
The ENTRYPOINT ROLE is architectural (S-3-adjacent):
  one addressable place where a Domain's registry
  entries resolve under governed semantics.

The HUB COMPONENT is implementation (S-4):
  a facade composing category registries and a
  resolution pipeline — one realisation of the role.

RegistryHub appears in NEITHER layer of the taxonomy
model. Model C's "Entrypoint" level is therefore
adopted only as a ROLE carried by the Domain — never
as a classification or containment level.
```

Evidence: RC-5 classified RegistryHub as a composite responsibility surface
and explicitly *not* a registry-of-registries, discovery surface, or
authority; the Chorais/Lattice hub-position asymmetry is the behaviour of an
implementation; the topology verdict is "NO — not as a topology node";
registry-identity I-6 fixes the same role/component split for the
addressability boundary. Four independent records converge.

---

## 4. Layer Assessments

### 4.1 Taxonomy Layer Assessment (S-1)

What belongs in the taxonomy proper:

```text
  Registry Family       the classification unit — category
                        class-registry (TF-1, TF-2)
  Registry Type         classification within a Family —
                        layer position asserted here, model
                        reserved to WS-3 (§4.6)
  Registry Object       the classified participant
                        [RA: registry-object O-1]
  Allocation rules      how objects allocate to Families
                        (WS-2 — not defined here)
  Classification
  semantics             stability and cross-implementation
                        consistency rules (WS-3/WS-4)
```

What does **not** belong: Domains, entrypoints, runtime boundaries, locality,
federation surfaces (S-2/S-3); category enums, hub structure (S-4 — T-7 raw
material, Implementation-class `[RA: registry-core C-6]`).

**Top-level posture.** Families are the **top evidenced classification
level**. The corpus contains no ratified structural classification level
above Families. Candidate groupings above Families (e.g. the interview's
§4F inventory — Governance/Capability/Topology — and the intra-instance
Sense-1 groupings Canonical/Runtime/Federation/Provider/Capability
`[E: families analysis §Sense 1]`) are recorded as **WS-2 inventory input
only** — evaluated there under AC-T6, not ratified here (commission §10).

### 4.2 Topology Layer Assessment (S-3)

Belongs: Distributed/Federated Registry (definition reserved to RA-FED:5);
Registry Domains as ownership citizens; runtime boundaries; the Registry
Entrypoint **role**; locality as a *locator/placement fact consumed by*
topology, never a node of it `[E: nested-lattice Reading 3]`. Excluded:
implementation components (topology verdict: hub hidden
`[E: topology analysis §Verdict]`); classification vocabulary.

### 4.3 Ownership Assessment (S-2)

```text
  Ownership means definition-ownership, never custody,
  never governance execution.        [RA: registry-core C-2]

  Registry authority is singular per surface; exactly
  one owner per authority concern.   [RA: ADR-0093; RD-3]

  Meaning and authority stay local to the owning
  structure; absorption of meaning is not acquisition
  of authority; the fabric routes and does not decide.
                                     [RA: RD-8, RD-9]

  Exactly one owning registry per category entry, per
  level — split ownership is refused; mirrored or
  cached entries are replication/caching (operational
  choices), never dual ownership.     [E: nested-lattice
                                       Condition 2a]
```

The ownership axis binds to the taxonomy as follows `[F]`: **every taxonomy
element (Family) and every Object declares exactly one owning Domain**
(Object-level: RP-3 Authority `[RA: registry-object RP-3]`; Family-level:
single-ownership per taxonomy `[E: RIA-02]`). Ownership is declared data on
the classification spine — not a level of it.

### 4.4 Registry Domain Assessment

```text
What is a Registry Domain?                    [F]

  A Registry Domain is an ownership, authority,
  and meaning boundary of the Registry: a
  first-class system (or explicitly delegated
  sub-structure) that owns the meaning of its
  registry categories, is the singular authority
  for their lifecycle, and carries the Registry
  Entrypoint role for its estate.

  A Domain is not a classification of anything;
  it is not a storage system; it is not a
  federation participant-role (that is the
  Distributed Registry's concern, RA-FED:5).
```

Rationale: composition of TF-1, TF-4, TF-6; grounded in `[RA: C-2, RD-3,
RD-7, RD-8]` and `[E: families §Sense 2; topology §RA-5; nested-lattice
§Verdict]`. Domains may nest only by explicit recorded ownership delegation
(Condition 2b) — nesting never invents authority.

### 4.5 Registry Family Assessment

```text
What is a Registry Family?                    [F]

  A Registry Family is a category registry of the
  Registry: the unit of classification that holds
  a particular class of Registry Objects, declares
  the scope it holds, and holds the meaning of its
  entries locally under its Domain's authority.

  A Family is owned by exactly one Domain. A Family
  is not an owner of governance authority; it is
  not a discovery surface; it is not an
  implementation component.
```

Rationale: TF-1/TF-2/TF-5; `[RA: RD-8]` (families keep meaning and authority
local; taxonomy is single-ownership); `[E: families §RA-06 boundary — local
meaning/authority, federated where-only; topology §RA-5]`. Family
**advertisement** (declaring scope) is the family-facing analog of
capability advertisement `[E: topology analysis §RA-7]` — its record class
is undefined (gap G-8) and is WS-2/RA-FED:5 territory; noted, not defined.

### 4.6 Registry Type Assessment

```text
What is a Registry Type?                      [F]

  A Registry Type is a classification WITHIN a
  Family: a declared differentiation among the
  Objects of one Family, specialising the meaning
  the Family holds.

  Layer position: below Family, above/upon Object.
  The FORM of Type — a structural sub-layer
  (Family contains Types contain Objects) versus a
  classification attribute of Objects (Family holds
  Objects; each Object declares its Type) — is NOT
  determined by the evidence consumed and is
  RESERVED TO WS-3.
```

Rationale and honesty: the interview hypothesis (§4A–4C: Family > Type >
Instance) is **carried as the working expectation, not adopted as
foundation** — the corpus contains no formal type model; the concept appears
only as usage (ContractType in references `[RA: registry-object O-5]`;
category filters in discovery `[RA: AI-23]`; implementation category
vocabularies, T-7 raw material). WS-1's mandate (§1) is to determine the
*layer*, and the evidence fixes only this: whatever Types are, they are
taxonomy-layer (S-1), they specialise within a Family, and they are not
Domains, entrypoints, or implementation enums. The Instance question (§4C:
"Instances realise meaning") interacts with the ratified Object model —
Registry Objects *are* the participating records `[RA: O-1]`; whether
"Instance" is a synonym of Registry Object or a distinct participation
concept is explicitly reserved to WS-3 (recorded in §11).

### 4.7 Registry Object

Not re-derived (R-TAX-3). By citation: a Registry Object is the unit of
participation in a Registry — typed, identity-bearing, governed, evidenced,
lineage-connected record `[RA: registry-object O-1]`, participating under
P-1..P-6 `[RA: O-3]`. Its classification (which Family, which Type) is
taxonomy participation; its ownership (which Domain) is the S-2 axis. Both
are declared on the Object; neither is derivable from its identity
`[RA: registry-identity I-3, I-7]`.

---

## 5. Above and Below Families (commission §7 outputs)

```text
What sits ABOVE Registry Families?

  In the CLASSIFICATION structure: nothing is
  evidenced. Families are the top evidenced
  classification level; candidate groupings are
  WS-2 inventory input (§4.1).

  In the ARCHITECTURE: the Registry Domain
  (ownership axis) stands above/around Families;
  above the Domain, the Distributed Registry
  (federation/discovery — RA-FED:5). Neither is a
  taxonomic level.

What sits BELOW Registry Families?

  Registry Types (position asserted; model WS-3)
  and Registry Objects (the classified
  participants).
```

Rationale: §4.1, §4.4, §4.6; the commission's Model B/C distinction turns on
exactly this — and the evidence (§3) shows the Domain is real but not a
classification, while Type is real but unmodelled.

---

## 6. Candidate Architectural Models (commission §8)

| Model | Statement | Assessment |
|---|---|---|
| **A** — Domain → Family → Type → Object | One hierarchy, Domain on top | **Partially supported.** Correctly separates Domain from implementation, but makes Domain the top *classification* level — contradicting TF-1/TF-3/TF-4 (Domain is ownership structure, not taxonomy). Reads ownership as classification: the ACX-T4 conflation, in mild form. Rejected as a *taxonomy* model; its content survives inside Model D as the ownership axis. |
| **B** — Family → Type → Object (no Domain) | Pure classification spine | **Supported as the taxonomy core.** Matches the evidence that classification is Family-down. Insufficient *alone*: it leaves ownership unanchored, and the ratified corpus requires singular authority and single-ownership per category `[RA: ADR-0093; RD-8; E: RIA-02]` — so Domain must attach to the spine somewhere. Adopted as the spine of Model D. |
| **C** — Domain → Entrypoint → Family → Type → Object | Full stack with explicit entrypoint | **Supported as a full-stack *architecture* description with one amendment**: the Entrypoint is a role carried by the Domain, not a containment layer (TF-6). As a *taxonomy* model it fails: it mixes all three structures into one hierarchy. Rejected as taxonomy; validated as the stack-shaped reading of the Authority's §12 hypothesis. |
| **D** — alternative | *See §7 — the recommended model.* | Two structures plus an axis, wrapped by topology: classification spine × ownership axis, entrypoint as role, topology outside. |

---

## 7. Recommended Taxonomy Model

### TM-1 — The Two-Axis Model `[F]`

```text
CLASSIFICATION STRUCTURE (the taxonomy proper — S-1)

  Registry Family ─────────── top evidenced level
        │
    Registry Type ─────────── classification within a
        │                     Family (model: WS-3)
    Registry Object ────────── the classified participant
                              [RA: O-1]

OWNERSHIP AXIS (S-2 — orthogonal, never a level)

  Registry Domain ─────────── singular authority and
      │                       meaning boundary; owns every
      │                       Family and Object exactly once
      │                       (single-ownership)
      └── declares ────────── the scope of Families it holds
                              (TF-5: one Domain, many Families)

TOPOLOGY / FEDERATION STRUCTURE (S-3 — outside the taxonomy)

  Distributed Registry ────── discovery/federation surface
                              (RA-FED:5 authority; holds where)
  Registry Entrypoint ─────── ROLE carried by a Domain,
                              realised by an implementation
                              (RegistryHub today — S-4)
  Runtime boundaries ──────── where resolution/lifecycle run
  Locality ─────────────────── locator/placement fact — no layer

IMPLEMENTATION STRATUM (S-4 — never architecture)

  RegistryHub · precedence layers · category enums ·
  storage keys                    [RA: C-4/C-6; RA-P1]
```

Full-stack reading (the Authority's §12 hypothesis, as amended by TL-1):

```text
Distributed Registry          S-3  federation/discovery
  Registry Domain             S-2  ownership boundary
    (Registry Entrypoint)     role — carried, not a layer
      Registry Family         S-1  classification
        Registry Type         S-1  classification (WS-3)
          Registry Object     S-1  participant [RA: O-1]
```

**Model rules** `[F]`:

1. **R-1 Single classification spine.** Family → Type → Object is the only
   containment/classification chain. No Domain, entrypoint, runtime
   boundary, or locality fact appears in it.
2. **R-2 Singular ownership attachment.** Every Family is owned by exactly
   one Domain; every Object names exactly one Authority
   `[RA: RP-3; ADR-0093]`. Ownership nesting requires explicit recorded
   delegation `[E: nested-lattice Condition 2b]`.
3. **R-3 Single-ownership of meaning.** Exactly one owning registry per
   category entry per level; split ownership refused; mirrors/caches are
   operational choices `[RA: RD-8; E: Condition 2a]`.
4. **R-4 Meaning stays local.** Family meaning is never federated by
   absorption; the federation layer holds where only
   `[RA: RD-8, RD-9]`.
5. **R-5 Implementation silence.** No taxonomy element derives from, or is
   named by, an implementation construct `[RA: RA-P1, RA-P5; C-4]`
   (ACX-T1 honoured: structural reflection is suspect absent architectural
   justification).

---

## 8. Success-Condition Concept Allocation

The commission §9 test — explain **Chorais, Lattice, RegistryHub, Persona,
Researcher** without category overlap or ambiguity:

| Term | Allocation | One-line explanation |
|---|---|---|
| **Chorais** | Registry Domain (S-2) | The ownership/authority/meaning boundary whose registry estate RegistryHub realises. |
| **Lattice** | Registry Domain (S-2) | A second ownership boundary — same concept as Chorais, different estate; may contain runtime boundaries (e.g. Lattice A). |
| **RegistryHub** | Implementation (S-4) realising the Registry Entrypoint role | The component that today realises Chorais's local registry entrypoint role; not a layer, not a taxonomy element. |
| **Persona** | Registry Family (S-1) | A category registry of the Chorais domain holding persona-class Registry Objects. |
| **Researcher** | Registry Object (S-1), participating in the Personas Family | A single identity-bearing record classified in the Personas Family; owned by Chorais (RP-3); its Type, if any, is a WS-3 determination. |

No term is claimed by two layers. The overlap hazards of the corpus (dual
"family" sense; hub-in-topology; type-as-top-class) are each resolved by an
explicit allocation above.

---

## 9. What WS-1 Does Not Resolve

Per commission §10, the following are **not** resolved here and carry
forward:

| Item | Disposition |
|---|---|
| Family candidates (Runtime, Authority, Evidence, Knowledge, Observation, Execution, Extension, Cognition; + Governance, Capability, Topology; + intra-instance Sense-1 groupings; + Filters unallocated) | WS-2 inventory under AC-T6 — nothing ratified here |
| Type model (layer vs attribute); Instance vs Registry Object | WS-3 |
| Allocation rules; classification stability; cross-implementation classification consistency | WS-2/WS-3/WS-4 (AC-T1, AC-T4) |
| T-7 category vocabularies | Remain Implementation-class raw material; their *disposition* into the taxonomy is WS-2/WS-3 work |
| T-8 (both sides), T-10 Register/Registry naming beyond `[RA: registry-core C-3]`, G-7 cross-family references, G-8 family advertisement record class, G-10 formal vocabulary allocation | Unchanged; G-10's conceptual separation is achieved by TF-1 but the corpus vocabulary allocation remains WS-2 |
| Federation, convergence, distributed runtime | RA-FED:5 / FCQR ownership (T-12 boundary `[RA: AD-WS1-CORPUS-REVIEW-01 §6]`) |

---

## 10. Acceptance Mapping

| WS-1 success criterion (commission §9) | Satisfied by |
|---|---|
| Ownership structure and classification structure clearly separated | TL-1 (S-1 vs S-2); TF-1; TF-4; §7 model rules R-1/R-2 |
| Authority can explain Chorais / Lattice / RegistryHub / Persona / Researcher without overlap | §8 allocation table |
| What is a Registry Domain? | §4.4 |
| What is a Registry Family? | §4.5 |
| What is a Registry Type? | §4.6 (layer fixed; model reserved to WS-3) |
| What is a Registry Object? | §4.7 by citation (not re-derived) |
| What sits above / below Families? | §5 |
| TF-1..TF-6 each answered from evidence | §3 |
| Models A–D evaluated | §6; Model D recommended (§7) |

Foundation questions answered for the architecture layer only — no family
candidates ratified, no taxonomy constructed (commission §1, §10).

---

## 11. Open Items Carried

| Item | Status | Destination |
|---|---|---|
| Type: structural sub-layer vs classification attribute | Undetermined — evidence silent | WS-3 |
| Instance vs Registry Object (interview §4C hypothesis vs `[RA: O-1]`) | Undetermined — hypothesis recorded, not adopted | WS-3 |
| "Filters" and other unallocated vocabulary | No evidenced registry | WS-2 inventory |
| Family-grouping level above Families (candidate inventory incl. Sense-1 groupings) | Unevaluated by design | WS-2 (AC-T6) |
| Family advertisement record class (G-8) | Undefined | WS-2 scope assessment / RA-FED:5 |
| Domain nesting by delegation — semantics of recorded delegation | Condition 2b applies; no model defined here | Later work stream / authority records |

---

```text
END OF ARTEFACT

taxonomy-foundations-v1.md
RA-TAX:2 work stream WS-1 deliverable — SUBMITTED
Next authority event: WS-1 Taxonomy Foundations Submission review
```
