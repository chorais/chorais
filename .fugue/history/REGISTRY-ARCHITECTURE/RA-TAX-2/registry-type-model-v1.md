# Registry Type Model — v1

```text
Artefact:    registry-type-model-v1.md (RA-TAX:2 work stream WS-3 deliverable)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-3 — Type Model & Vocabulary Reconciliation
Status:      SUBMITTED — pending WS-3 Type Model & Vocabulary Reconciliation Submission review
Date:        2026-11-25
Inputs:      Ratified RA-CORE:1 outputs (registry-core-v1, registry-object-v1,
             registry-identity-v1 — not re-derived, R-TAX-3);
             taxonomy-foundations-v1.md (ACCEPTED — AD-WS1-TAXONOMY-FOUNDATIONS-01;
             TM-1 ADOPTED);
             registry-family-model-v1.md and registry-family-inventory-v1.md
             (ACCEPTED — AD-WS2-FAMILY-MODEL-01; FM-7 ADOPTED);
             Authoritative Input Set v1 (corpus review — R-TAX-4);
             WS-3 Authority Work Stream Commission (Type Model & Vocabulary
             Reconciliation).
Scope note:  This document determines WHAT a Registry Type is: its definition,
             its form (structural layer vs classification attribute — the
             commission's highest-priority question, TQ-2), its separation from
             Family and Object, the declare-vs-realise question, the Instance
             hypothesis disposition, Type responsibilities, and the taxonomy
             side of compatibility (TQ-7 / T-8). It does NOT alter Domain or
             Family doctrine (TM-1, FM-7 stand), reopen the Family inventory,
             define allocation-rule mechanics (WS-4), cross-family reference
             semantics (RA-REL:3), compatibility rule selection (RA-API:4),
             or federation semantics (RA-FED:5). The vocabulary allocation
             ledger is filed separately as registry-vocabulary-reconciliation-v1.md.
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / AI-n / AF-n / WF-n / TF-n / TM-n / FM-n]` | Formalises a recovered decision or binding finding from the Authoritative Input Set, the ratified Registry Core, or the accepted WS-1/WS-2 outputs. |
| `[F]` | New WS-3 formalisation — requires the Authority's WS-3 review acceptance; acceptance of this document as a whole constitutes that acceptance unless the Authority excepts individual clauses. |
| `[E: source §loc]` | Evidence citation from the reviewed architecture corpus (advisory-grade sources consumed at their recorded grade). |

---

## 1. Purpose and Method

WS-3 answers the commission's governing question: **what is a Registry
Type?** The commission's guidance (§12) frames the problem precisely, and
this work stream adopts that framing as its method:

```text
The problem is not: Which Types exist?
The problem is:     What is a Type?
```

**Governing inputs** (commission §4 — treated as settled; not reopened):

- **TM-1, the Two-Axis Model** — classification spine × ownership axis;
  entrypoint is a role; topology is outside the taxonomy
  `[RA: taxonomy-foundations §7; AD-WS1 §9]`.
- **FM-7, the Family Model** — Families are the top classification layer,
  flat (no grouping above), category registries holding declared record
  classes `[RA: registry-family-model FM-1, FM-5, FM-7; AD-WS2 §8]`.
- **The Family → Type → Object spine** — chain order adopted; the internal
  form of the Type layer was explicitly **reserved to WS-3**
  `[RA: taxonomy-foundations §4.6, §6]`.
- **Family criteria closed, membership open** `[RA: WF-F6]`.
- **Registry Objects are the participating records** — not runtime
  instances, not storage rows, not projections `[RA: registry-object O-1]`.

Method: every determination below is grounded in the ratified Registry Core,
the accepted WS-1/WS-2 outputs, or corpus evidence. Authority hypotheses
(interview §4A–4E; commission §12) are tested from evidence and their
outcomes reported explicitly — never silently adopted (FM-M3). Vocabulary
reconciliation is treated as evidence supporting the Type determination,
not as the determination itself (commission §12) — the determination comes
from the architecture corpus; the ledger corroborates it.

---

## 2. Evidence Survey — the Type-Shaped Signal

Before determining what a Type is, WS-3 established what the corpus actually
contains at the Type layer. The survey examined the ratified Registry Core,
the accepted taxonomy and family outputs, and the implementation estate.

**What the corpus does NOT contain:**

```text
No type registries          — no evidence of any registry whose
                              holdings are Types rather than Objects.
No type entities            — no evidence of Type records that other
                              records instantiate or realise.
No per-family type
vocabularies                — the implementation estate carries
                              category (Family-layer) vocabularies
                              only; no family declares a sub-class
                              enum or type table.
                              [E: vocabulary reconciliation §2, §6]
No holder below Families    — FM-5 confirmed no grouping above
                              Families; the partition test T-β shows
                              the estate's classification partitioning
                              IS the Family set
                              [RA: registry-family-model FM-2, FM-5].
```

**What the corpus DOES contain — exactly one type-shaped signal:**

```text
The declared Contract.

  RP-2   Contract declaration is a REQUIRED property of every
         Registry Object [RA: registry-object RP-2].
  O-2    Meaning by contract — an Object possesses meaning by
         declaring the Contract it satisfies; consumers interpret
         an Object through its declared Contract, never through
         its storage shape or implementation class
         [RA: registry-object O-2].
  O-5    References between Objects carry only
         {ContractType, RecordId} — the Contract label is the
         class qualifier carried in every identity-bearing
         reference [RA: registry-object O-5].
```

**Supporting negative evidence from the implementation estate:**

```text
The three T-7 category vocabularies (canonical RegistryCategory
enum 8-value; Chorais hub built-ins 11; sutarti FAMILY_ORDER
closed 11) are all Family-layer vocabularies — they name
holders, not kinds-within-holders. The only type-shaped token
anywhere in the reconciliation ledger is ContractType.
[E: registry-vocabulary-reconciliation §2, §6]
```

This asymmetry — a rich Family-layer vocabulary and a Type layer with
exactly one evidenced signal — is the central evidence of this work stream.
It is consistent with a Type that is **carried by Objects** rather than
**held as structure**.

---

## 3. TY-1 — What Is a Registry Type (TQ-1) `[F]`

```text
TY-1 — DEFINITION

A Registry Type is the declared record-class differentiation
of a Registry Object within its Registry Family.

An Object's Type is what it DECLARES — the Contract it
satisfies (RP-2) — read within the declared scope of the
Family it participates in (FC-2).
```

**Decomposition of the definition:**

- **Differentiation** — a Type exists only relative to a holder. FM-2 fixed
  the boundary: a Family names a HOLDER; a Type names a DIFFERENTIATION
  WITHIN a holder `[RA: registry-family-model FM-2]`. TY-1 supplies the
  missing content of "differentiation": it is the record-class distinction
  the Object itself declares.
- **Declared** — the Type is not assigned, inferred, or derived from
  behaviour, locality, lifecycle state, authority, or composition (all
  excluded allocation criteria `[RA: registry-family-model FM-6]`). It is
  declared by the Object as its Contract.
- **Record-class** — Families hold "a declared record class" (FM-1); the
  Type is that class as it specialises within one Family's scope. The
  Family's scope partitions the estate's meaning (FC-2); the Type is the
  Object's declared position within that partition.
- **Within its Registry Family** — a Type has no existence outside a
  Family. There is no cross-Family Type space; the same Contract label
  means nothing until read against a Family's declared scope.

**What TY-1 does not say:** it does not say which Types exist (commission
§12 — explicitly not this work stream's problem); it does not create a Type
catalogue, a Type registry, or a Type naming authority.

---

## 4. TQ-2 — Type: Structural Layer or Classification Attribute `[F]`

This is the commission's highest-priority question. WS-1 reserved exactly
this determination (`taxonomy-foundations §4.6`: structural sub-layer vs
classification attribute — "RESERVED TO WS-3").

**Determination — TY-2:**

```text
TY-2 — THE TYPE IS A CLASSIFICATION ATTRIBUTE,
       NOT A STRUCTURAL LAYER.

Registry Types are carried by Registry Objects as a
declared attribute (the Contract declaration, RP-2).
Types are not held, stored, registered, or modelled
as a distinct structural tier. There is no Type
registry, no Type holder, and no Type entity in the
Registry architecture.
```

**Evidence:**

1. **The evidence survey (§2).** The corpus contains no type registries, no
   type entities, no per-family type vocabularies. A structural layer would
   leave exactly those traces; none exist anywhere in the ratified corpus or
   the implementation estate.
2. **The partition test (T-β).** The estate's classification partitioning IS
   the Family set — one registry per category `[E: topology §RA-2]`. A
   structural Type tier would require a second partitioning below Families;
   no evidence supports one, and FM-5 already found no structure above
   Families.
3. **The single positive signal (§2).** The only type-shaped signal in the
   entire corpus — the declared Contract — is an Object property (RP-2).
   Required Object properties are attributes of the participant, not
   structures of the registry `[RA: registry-object §2]`.
4. **O-2's interpretation rule.** Consumers interpret Objects through their
   declared Contract — never through storage shape or implementation class.
   Interpretation-through-declaration is attribute semantics; a structural
   tier would make the tier itself the object of interpretation, and no
   such tier exists to interpret.

**Reconciliation with the adopted spine — no contradiction:**

The classification spine **Family → Type → Object** is preserved, but its
semantic is clarified. Below Families, the spine is a **classification
reading order**, not entity containment:

```text
Family   →  the HOLDER — holds, declares scope, classifies
Type     →  the DIFFERENTIATION — declared by Objects, read
            within the Family's scope
Object   →  the PARTICIPANT — declares its Type, carries
            identity, authority, evidence, lineage [RA: O-1]

The Family holds. The Type differentiates. The Object
participates and declares. Containment dissolves below
the Family: nothing is held by a Type, and no Object is
contained in a Type — the Object carries its Type.
```

This is the WS-1 §4.6 reserved alternative realised: the spine's chain
order is retained (Families are still the top classification layer, Types
still sit between Family and Object as classification concepts), while the
form below Family is attribute-carrying rather than tier-containment.

---

## 5. TY-3 — The Evidenced Expression of Type is the Declared Contract `[F]`

**Determination — TY-3:**

```text
The declared Contract (RP-2, O-2) is the evidenced and
ratified expression channel of the Registry Type.

Every participating Object declares exactly one
Contract (P-2), and that declaration is its Type.
The ContractType label is the Type's name as carried
in identity-bearing references (O-5).
```

**Honesty boundary.** TY-3 does not collapse "Type" and "Contract" into one
concept wholesale. The architecture position is: **Type is the attribute;
the declared Contract is its evidenced expression.** Whether Type and
Contract are strictly co-extensive, or whether a future Domain could
evidence an additional Type-expression channel alongside the Contract, is
not decidable from the corpus and is NOT determined here (§13, carried
item). What WS-3 fixes is the channel the ratified corpus actually
evidences and requires: the Contract declaration is the only Type
expression with ratified standing, and it is a required property — so every
participating Object has a Type under this model, with no additional
mechanism.

**Contract definitions are themselves Registry Objects.** The Contracts
Family was accepted at WS-2 as a Family of the Lattice estate
`[RA: registry-family-inventory — accepted 17-family set]`. Contract
definitions participate as Objects (with identity, authority, evidence,
lineage per O-1) and are referenced by other Objects through O-5
identity-bearing references. This document records that placement; the
mechanics of how a Contract reference resolves are relationship semantics
and are **not defined here** — routed to RA-REL:3 (commission non-goals).

---

## 6. TQ-3 — Family vs Type, Precisely Separated `[F]`

FM-2 fixed the holder/differentiation boundary without pre-empting the Type
model. TY-1..TY-3 now supply the content. The full separation:

| Dimension | Registry Family | Registry Type |
|---|---|---|
| Ontological role | Holder — a category registry holding a declared record class (FM-1) | Differentiation — the declared record-class distinction within one Family (TY-1) |
| Exists as | A structural classification unit with declared scope (FC-2) | An attribute carried by Objects (TY-2) |
| Declared by | The Domain, by Family declaration (FC-1..FC-7; membership open, WF-F6) | Each Object, by Contract declaration (RP-2) |
| Meaning | Holds meaning locally under Domain authority (FM-3) | Specialises the Family's local meaning into the record class (interview §4C tested — §11 below) |
| Identity | None of its own — a Family is addressed as a registry, not as a Record | None of its own — contributes the class qualifier in O-5 references, owns no identity |
| Classification tests | Passes T-α (holder), T-β (partition), T-γ (scope) | Fails T-α by design — a Type holds nothing; it is what T-α calls "a kind of thing within one holder" |
| Grouping | Top classification layer; nothing above (FM-5) | Nothing below except the Objects that carry it |

**Boundary stability.** The distinction is now complete in both directions:
WS-2's tests classify any *candidate term* as Family or not-Family, and
TY-1/TY-2 classify what remains *below* the Family layer. A candidate that
fails the holder test is not thereby a Type — it must additionally be an
evidenced declared differentiation (§13 records this as the standing
two-step classification method).

---

## 7. TQ-4 — Objects DECLARE Their Types; They Do Not Realise Them `[F]`

**Determination — TY-4:**

```text
Registry Objects DECLARE their Types.
Objects do not REALISE Types.

There are no Type entities to realise. Realisation
semantics would require Type records that Objects
instantiate; the corpus contains none (§2), and the
only evidenced mechanism is declaration (RP-2, O-2).
```

**Corollary — TY-4a, the single-declaration result `[F]`:**

```text
Family allocation and Type assignment are ONE ACT.

The Object's single required declaration — its
Contract (RP-2) — simultaneously determines:

  1. its FAMILY  — by matching the declared record
     class against the Family's declared scope
     (FM-6 allocation by declared meaning); and
  2. its TYPE    — the declared record class itself,
     read within that Family's scope (TY-1).

There is no separate Type-level allocation mechanism,
and there cannot be one under this model: a Type is
assigned by declaration, never allocated.
```

This corollary is the architectural payoff of the attribute determination:
it removes an entire category of machinery (Type allocation rules, Type
assignment protocols, Type registries) that a structural model would have
required, while preserving every ratified obligation — allocation remains
by declared meaning (FM-6), versionable and extensible (the participation
contract remains so `[RA: registry-object O-3]`), and cross-implementation
consistent, because the declaration travels with the Object and interpretation
is contract-driven (O-2), never implementation-driven.

---

## 8. TQ-5 — Instance vs Registry Object: DISPOSITIONED `[F]`

The opening interview's hypothesis (§4C: "An Instance participates through
a Type"; "Instances realise meaning") and WS-1's reservation
(`taxonomy-foundations §4.6, §11`) required an explicit disposition here.

**Disposition: REJECTED.**

```text
TY-5 — "Instance" is REJECTED as a concept of the
       Registry taxonomy.

The participating record of the Registry is the
REGISTRY OBJECT (O-1). There is no additional
participation concept between Type and Object.
```

**Rationale:**

1. **O-1 excludes it directly.** "A Registry Object is not a runtime
   instance, not a storage row, not a cache entry, and not an in-memory
   projection. Projections derive from Registry Objects; they are never
   Registry Objects themselves" `[RA: registry-object O-1]`. Where the
   ratified Object model already names the participant and explicitly
   fences off the instance sense, a second participation concept would be
   either redundant (synonym of Object) or contradictory (a competing
   participant).
2. **No distinct-concept evidence.** For "Instance" to be accepted as
   distinct, the corpus would need to evidence a participation role that
   the Object model does not already cover. It does not (§2 evidence
   survey; the reconciliation ledger's instance-family tokens are
   implementation vocabulary — ledger items VR-12/VR-13/VR-14).
3. **The hypothesis fails on its own verb.** "Instances realise meaning."
   Under the ratified model, meaning is possessed by declaration (O-2) —
   the Object declares the Contract it satisfies; nothing needs to realise
   it, and nothing but the Object participates. The verb "realise" is
   replaced by "declare" (TY-4).

**Corpus senses allocated (none left unallocated — AC-WS3-4):**

| Corpus sense of "instance" | Disposition |
|---|---|
| Runtime instance (a live execution of a defined entity) | **Implementation** — a projection derived from a Registry Object (O-1 exclusion; projections are never Objects) |
| `instance_id` in the sutarti claim envelope | **Implementation** — a cross-estate participation projection token realising an identity's participation from another implementation `[RA: registry-object §4 row 2]` |
| "a (singular) Chorais instance" (deployment estate) | **Implementation** — a deployment-estate/locality reading (S-3/S-4); a where-fact, never a classification `[RA: RD-2; taxonomy-foundations TF-3]` |

**Reopen condition.** The rejection is evidence-bound, not permanent: if a
future Domain evidences a genuine participation concept between Type and
Object that the Object model cannot express, the question may be reopened
by that evidence. No present evidence supports reopening.

---

## 9. TQ-6 — Type Responsibilities `[F]`

The commission requires responsibilities evaluated across six dimensions.
TY-5 (rejection of Instance) is recorded first as a completed disposition;
the responsibility table follows.

```text
TY-6 — TYPE RESPONSIBILITY ALLOCATION
```

| Responsibility | Allocation | Rationale |
|---|---|---|
| **Identity** | **NO** — remains with the Object | Identity is an Object property (RP-1), fully specified by registry-identity I-1..I-11 `[RA: registry-identity]`. A Type owns no identity and is not addressable as a Record. The Type label appears as the class qualifier in identity-bearing references `{ContractType, RecordId}` (O-5) — a qualifier role, not identity ownership. |
| **Meaning** | **YES — specialisation** | The Family holds meaning locally (FM-3); the Type specialises that local meaning into the declared record class. This confirms the interview §4C guidance ("Meaning belongs to Families first; Types specialise meaning; Instances realise meaning") in its first two clauses, tested from evidence — the third clause is superseded by TY-5 (§8). |
| **Differentiation** | **YES — core role** | Differentiation is the Type's entire function (FM-2, TY-1). A Type that does not differentiate within its Family's scope is not a Type. |
| **Lifecycle** | **NO** | Lifecycle is declared locally by the Family (FM-3) and executed under the Object's Authority (RP-3). Lifecycle state never classifies (FM-6 exclusion); the Type must survive implementation, storage, runtime change and version progression (interview §4D — supported, §11). |
| **Allocation** | **NO — declaration replaces allocation** | TY-4a: there is no Type-level allocation mechanism; the single Contract declaration determines Family and Type together. Allocation rules in the taxonomy govern Family allocation (FM-6); their mechanics are WS-4 scope. |
| **Compatibility** | **INTERPRETED — not owned** | Compatibility is declared at the Object (OP-6) and interpreted against the declared Contract (the Type layer's role). Allocation detailed in §10 (TQ-7). |

---

## 10. TQ-7 — Compatibility Semantics: The Taxonomy Side of T-8 `[F]`

T-8 records the divergence between the canonical `CompatibilityPolicy` and
the sutarti same-major/minor≥ rule. The Authority's Phase-3 ruling (EP-7)
fixed the routing: RA-TAX:2 may resolve **the taxonomy side of T-8**; API
behaviour remains RA-API:4's. WS-3 makes that taxonomy-side determination.

**Determination — TY-7, three-layer compatibility allocation `[F]`:**

```text
TY-7 — COMPATIBILITY LIVES IN THREE LAYERS:

  DECLARED   at the OBJECT — compatibility semantics
             are a declared Object property (OP-6,
             Optional property). An Object with no
             declared compatibility policy is
             interpreted conservatively by consumers;
             the declaration is optional, the
             interpretation need is not.

  INTERPRETED at the TYPE — what compatibility MEANS
             for a record class is read against the
             declared Contract (O-2). The Contract is
             the record-class definition; compatibility
             rules are intelligible only relative to it.

  EVALUATED  BETWEEN OBJECTS — pairwise compatibility
             evaluation (does Object A accept Object
             B?) is between-object semantics and is
             RELATIONSHIP-layer concern. Not defined
             here — routed to RA-REL:3.
```

**What this resolves and what it routes:**

| T-8 element | Disposition |
|---|---|
| Where compatibility architecturally lives | **RESOLVED** — TY-7: Object-declared, Type-interpreted, Relationship-evaluated |
| Compatibility rule selection (Canonical `CompatibilityPolicy` vs sutarti same-major/minor≥) | **ROUTED** — both are candidate interpretation rules for the same declared/interpreted slot; selecting among them is contract and API semantics → RA-API:4. The divergence is allocated as implementation vocabulary (ledger VR-15/VR-16) and recorded as an unresolved rule-selection question, not a taxonomy defect |
| Capability-vs-Plugin-vs-ADR-0006 interaction (per ADR-0102) | **UNCHANGED** — outside taxonomy; remains recorded open space in the input set |
| Between-object compatibility evaluation semantics | **ROUTED** — RA-REL:3 |

AC-WS3-6 (compatibility semantics allocated or explicitly routed) is
satisfied: the taxonomy side is allocated (TY-7); everything else is
explicitly routed with destinations.

---

## 11. Candidate Type Models (Commission §7) `[F]`

### TM-TA — Structural Layer — REJECTED

```text
Family → Type (structural tier) → Object
```

Rejected. A structural tier requires Type holders, Type registries, or Type
entities; none are evidenced (§2). It would additionally contradict FM-2's
holder/differentiation boundary (a Type holder below Families would make
Types partitions of the estate's classification, which T-β assigns to
Families alone) and would require a second allocation mechanism, which
FM-6's declared-meaning basis leaves no work for.

### TM-TB — Attribute Model — ACCEPTED, WITH REFINEMENT

```text
Family → Object (carrying Type as a declared attribute)
```

Accepted as the evidenced form, with one refinement — **TY-3's
load-bearing qualification**: the Type attribute is not inert metadata. It
is semantically load-bearing:

```text
1. it is the class qualifier carried in every
   identity-bearing reference (O-5);
2. it is the channel through which consumers
   interpret the Object (O-2);
3. it is the term against which compatibility is
   interpreted (TY-7).
```

Without this refinement, "attribute" could be misread as advisory
decoration; the evidence shows the opposite.

### TM-TC — Hybrid Model — REJECTED

```text
Type participates in both classification and metadata
```

Rejected as unnecessary. Its structural half is unevidenced (§2) and is
exactly what TM-TA's rejection covers; its metadata half is absorbed into
TM-TB-with-TY-3. The hybrid adds no evidenced content and would reintroduce
the structural obligations TM-TA was rejected for.

### TM-TD — Alternative Models — ONE CONSIDERED, ABSORBED; NONE ADOPTED

The only alternative shape surfaced by the evidence is the
**Family-internal sub-holder** reading suggested by sutarti's
`memory_providers` / `ingress_providers` / `governor_providers` family
labels — provider kinds appearing as holders. Tested and **rejected as a
Type model**: these are Family-layer labels for the same accepted Families
(Memory, Ingress, Governors) in the sutarti vocabulary — a naming
convention that encodes provenance connotation, not a second holder tier
(ledger VR-9; the naming/classification difference between hub plural keys
and canonical singular values is likewise deliberate, not a fork
`[E: ECOS-C:1 §7 obs 6]`). No other alternative model is evidenced.

### Recommended Model — TY-8, the Declared-Type Model `[F]`

```text
TY-8 — THE DECLARED-TYPE MODEL

On the TM-1 spine with FM-7's flat Family set:

  Registry Family     holder — declared scope, local
                      meaning, top classification layer
        │
  Registry Type       attribute — the declared record-
                      class differentiation (TY-1),
                      carried by Objects, expressed by
                      the declared Contract (TY-3),
                      load-bearing (TY-3 refinement)
        │
  Registry Object     participant — declares its Type
                      (TY-4), holds identity, authority,
                      evidence, lineage [RA: O-1]

Classification spine preserved as a reading order;
containment dissolves below the Family (§4).
```

TY-8 is consistent with TM-1 (the spine order and ownership axis are
untouched), FM-7 (Families remain the top and only structural classification
layer), and the ratified Registry Core (no required property added or
removed — the Type is expressed through the already-required RP-2
declaration). It does not re-derive any settled output.

---

## 12. Success-Condition Demonstration `[F]`

The commission's success condition (§11): the Authority can consistently
explain **Persona = Family, ? = Type, Researcher = Object** using one
coherent model.

| Term | Allocation under TY-8 |
|---|---|
| **Persona** | **Registry Family** — a category registry of its Domain holding persona-class Registry Objects; holder (FM-1); scope declared (FC-2); accepted family #1 of the 17-family set `[RA: registry-family-inventory]` |
| **?** (the Type under Personas) | **The declared persona record-class differentiation** — whatever record classes the Personas Family's scope partitions, declared by persona Objects through their persona Contracts (RP-2). No persona-type catalogue is ratified here (commission §12: "which Types exist" is not this work stream's problem). The model fixes what such a Type IS, not which exist |
| **Researcher** | **Registry Object** — an identity-bearing record participating in the Personas Family; it DECLARES its persona Contract (its Type, RP-2/TY-4); its identity is per registry-identity (canonical form `namespace/name@version`); its Authority is named (RP-3); its meaning is interpreted through its declared Contract (O-2), never through its storage shape |

The same evaluation method yields consistent results across every
vocabulary item in the reconciliation ledger (companion document §4) — no
term requires a second model to place, satisfying the commission's
"without ambiguity" requirement.

**Authority-guidance outcomes (tested, reported per FM-M3):**

| Guidance | Outcome |
|---|---|
| §4A/§4B — Family > Type > Instance; containment | **MODIFIED** — spine order preserved as classification reading order; containment dissolves below Family (TY-2); "Instance" rejected (TY-5) |
| §4C — Meaning belongs to Families first; Types specialise; Instances realise | **PARTIALLY CONFIRMED** — first two clauses confirmed from evidence (FM-3 + TY-6); third clause superseded by TY-4/TY-5 (declaration, not realisation; no Instance) |
| §4D — Classification survives implementation/storage/runtime change and version progression | **SUPPORTED** — the Type travels with the Object as a declaration; FM-6 excludes behaviour/locality/state classification; nothing in TY-8 reclassifies on implementation change |
| §4E — Cross-implementation consistency | **SUPPORTED** — equivalent Objects classify identically because classification is by declared Contract (implementation-independent by construction, O-2); AC-T4 evidence chain completes at WS-4 with allocation-rule mechanics |
| ACX-T1 — taxonomy organises meaning, not implementation | **SUPPORTED** — TY-8 classifies by declared meaning; every implementation vocabulary item in the ledger is allocated to Implementation or read as Family-layer labelling |

---

## 13. Acceptance Mapping and Carried Items

### AC-WS3-1..AC-WS3-8

| Acceptance criterion | Satisfied by |
|---|---|
| AC-WS3-1 — formal Type definition exists; "What is a Registry Type?" answerable without ambiguity | TY-1 (§3) |
| AC-WS3-2 — Type model determined: structural / attributive / hybrid / other | TY-2 (§4): attributive, with TY-3 refinement; TM-TA/TM-TC rejected, TY-8 recommended (§11) |
| AC-WS3-3 — Family, Type, Object clearly distinguished; no category overlap | §6 separation table; TY-4a single-declaration result; §12 demonstration |
| AC-WS3-4 — Instance vs Registry Object dispositioned with rationale | TY-5 (§8): **REJECTED**, three corpus senses allocated, reopen condition recorded |
| AC-WS3-5 — vocabulary reconciliation complete; every examined term allocated | Companion document `registry-vocabulary-reconciliation-v1.md` §4 ledger — no item unallocated |
| AC-WS3-6 — compatibility semantics allocated or explicitly routed | TY-7 (§10): taxonomy side allocated; rule selection → RA-API:4; evaluation semantics → RA-REL:3; divergence recorded |
| AC-WS3-7 — model consistent with TM-1, FM-7, Registry Core, Registry Identity, Registry Object | §11 TY-8 consistency note; no settled output re-derived (R-TAX-3) |
| AC-WS3-8 — sufficient basis for WS-4 without additional foundation work | §14 forward set; no foundation question left open that WS-4 depends on |

### Carried items — intentionally unresolved, with destinations

| Item | Status | Destination |
|---|---|---|
| Type ↔ Contract co-extensivity (TY-3 honesty boundary) | Not decidable from corpus; model does not depend on resolving it | Later tranche / evidence-driven reopen |
| Which Types exist per Family; whether per-Family type vocabularies should be declared | Explicitly not WS-3's problem (commission §12); none evidenced today | Domain declarations under open criteria (WF-F6) |
| Allocation-rule mechanics (how declared meaning is matched against Family scope in practice) | Basis fixed (FM-6 + TY-4a); mechanics unconstructed | WS-4 (AC-T1) |
| Classification-stability and cross-implementation consistency rules (AC-T4 formalisation) | Principles supported (§12); formal rule set unconstructed | WS-4 |
| Compatibility rule selection (T-8 divergence) | Routed — RA-API:4 (EP-7); recorded as implementation vocabulary divergence | RA-API:4 |
| Between-object compatibility evaluation | Routed — relationship semantics | RA-REL:3 |
| Cross-family reference semantics (G-7) | Untouched — O-5 cited, not extended | RA-REL:3 |
| Family advertisement record class (G-8) | Untouched — FM-4 posture stands | RA-REL:3 / RA-FED:5 |
| Instance reopen condition | Recorded (§8) — dormant unless contrary evidence | Future evidence |

### What WS-3 did NOT do (commission §10 non-goals honoured)

No Domain definition altered; no Family definition altered; Family
inventory not reopened (TY-3's Contracts citation uses the accepted set as
filed); no federation protocol, cross-family exchange, discovery semantic,
or runtime topology defined. T-10 (Register/Registry naming) remains
unchanged per WS-1 §9 and is WS-4/authority-record territory.

---

## 14. Forward Set to WS-4

WS-4 (Registry Taxonomy Specification — deliverables D-5/D-6/D-7) receives
from WS-3, requiring no further foundation work:

```text
TY-1  the Type definition
TY-2  the attribute determination
TY-3  the Contract-expression channel (+ honesty boundary)
TY-4/TY-4a  declaration semantics and the single-declaration result
TY-5  the Instance rejection (+ corpus-sense allocations)
TY-6  the Type responsibility allocation
TY-7  the three-layer compatibility allocation
TY-8  the Declared-Type Model on the TM-1/FM-7 spine
§6    the complete Family/Type separation table
      (two-step candidate classification method)
companion ledger  full vocabulary allocation
                  (registry-vocabulary-reconciliation-v1.md)
```

WS-4 should specify: the D-5 taxonomy specification integrating TM-1, FM-7
and TY-8; D-6/D-7 as the Family and Type specifications; allocation-rule
mechanics over the FM-6/TY-4a basis; and the AC-T4 classification-stability
rule set.

---

```text
END OF ARTEFACT — registry-type-model-v1.md

Status:               SUBMITTED
Next authority event: WS-3 Type Model & Vocabulary Reconciliation Submission
```
