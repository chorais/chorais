# Registry Family — v1

```text
Artefact:    registry-family-v1.md (RA-TAX:2 work stream WS-4 deliverable D-6)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-4 — Registry Taxonomy Specification
Status:      SUBMITTED — pending WS-4 Registry Taxonomy Specification Submission review
Date:        2026-11-25
Inputs:      FM-7 Registry Family Model (ADOPTED — AD-WS2-FAMILY-MODEL-01);
             TM-1 Two-Axis Model (ADOPTED — AD-WS1-TAXONOMY-FOUNDATIONS-01);
             TY-8 Declared-Type Model (ADOPTED — AD-WS3-TYPE-MODEL-01);
             registry-taxonomy-v1.md (companion D-5);
             Ratified RA-CORE:1 outputs (cited, never re-derived, R-TAX-3);
             WS-4 Authority Work Stream Commission (AB-1..AB-10).
Scope note:  This is the normative Registry Family specification (D-6). It
             consolidates the adopted Family doctrine — FM-1, FC-1..FC-7,
             FM-2, FM-3, FM-4, FM-5, FM-6, FM-7 — into specification form
             with provenance, and adds specification-level rules where the
             commission's SQ mandates require them. It creates NO new
             Families (AB-4), alters NO adopted finding (AB-10), and decides
             NO routed concern (AB-7). Companion: registry-taxonomy-v1.md
             (D-5), registry-type-v1.md (D-7).
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / WF-n / TF-n / TM-n / FM-n / TY-n / CR-n / SR-n]` | Formalises an adopted finding from the Authoritative Input Set, the ratified Registry Core, or the accepted WS-1..WS-3 outputs / D-5 rules. |
| `[F]` | New WS-4 specification formalisation — requires the Authority's WS-4 review acceptance. |
| `[E: source §loc]` | Evidence citation (advisory-grade), retained only where a rule's evidentiary ground is needed. |

---

## 1. Purpose and Method

D-6 is the normative specification of the Registry Family — the structural
holder layer of the Registry taxonomy. WS-4 is a specification work stream:
this document specifies, clarifies, and restates the adopted Family doctrine
(WS-2's FM-1..FM-7, confirmed and adopted by AD-WS2-FAMILY-MODEL-01). It
contains no discovery and overturns nothing (AB-2, AB-4, AB-10).

---

## 2. The Family Model (FM-7, specified)

### FA-1 — The Registry Family (normative definition) `[RA: FM-1, restated]`

```text
A Registry Family is a category registry of the
Registry: a unit of classification that holds
Registry Objects of one declared record class,
declares the scope it holds, and holds the meaning
of its class locally under its owning Domain's
authority.

A Family is owned by exactly one Registry Domain.

A Family is identified by the class it holds — never
by its implementation, location, runtime, or
population.
```

**Definition-ownership sense.** "Holds the meaning" is definition-ownership
per `[RA: registry-core C-2]`: the Family is where its record class's
meaning is *defined and kept*. Authority **over** that meaning is the
Domain's; the Family exercises it as delegated definition-authority
`[RA: TF-1; WF-T2]`.

### FA-2 — The Family Model posture `[RA: FM-7; FM-5, restated]`

```text
The Family layer is FLAT:

  - Families are the TOP classification layer;
  - no grouping level above Families exists or is
    adopted (FM-5 — evaluated and rejected);
  - Families are the ONLY structural holders
    (TA-2 Invariant 2, D-5 §2).

Family CRITERIA are closed; Family MEMBERSHIP is
open. New Families enter by Domain declaration
satisfying FC-1..FC-7 — not by this specification,
not by implementation, not by vocabulary
[RA: WF-F6; AB-4].
```

### FA-3 — Family vs Type `[RA: FM-2; TY-8; AD-WS3 §6, restated]`

```text
A Family names a HOLDER — a registry that holds a
class of Objects and declares scope.

A Type names a DIFFERENTIATION WITHIN a holder —
the declared record-class distinction the Objects
of one Family declare.

The Family holds the class. The Type differentiates
within it. Containment does not extend below the
Family layer.
```

The distinguishing tests (holder T-α / partition T-β / scope T-γ) remain
the classification instrument for candidate terms `[RA: FM-2]`. A candidate
that fails the holder test is not thereby a Type — it must additionally be
an evidenced declared differentiation (D-7 §4).

---

## 3. Family Qualification Criteria (FC-1..FC-7, restated)

`[RA: registry-family-model FC-1..FC-7 — restated verbatim in substance; these
criteria were ACCEPTED at WS-2 and are specification doctrine]`

```text
FC-1  CLASS-HOLDER
      It holds Registry Objects of one declared
      record class. A Family answers "what kind of
      thing is held here?" — never "where is it?"
      (S-3) or "who owns it?" (S-2).

FC-2  SCOPE DECLARATION
      It declares the scope it holds. The declaration
      is the Family-facing act that makes the Family
      advertiseable and its entries classifiable.

FC-3  SINGLE-DOMAIN OWNERSHIP
      It is owned by exactly one Registry Domain. No
      Family is co-owned; ownership nesting requires
      explicit recorded delegation.

FC-4  LOCAL MEANING
      It holds the meaning of its class locally, under
      its Domain's authority. It never absorbs,
      mirrors-by-default, or federates meaning.
      Meaning-transfer is the rejected absorption
      pattern.

FC-5  CONFORMANT PARTICIPATION
      Its entries are Registry Objects satisfying the
      participation contract P-1..P-6 — identity,
      contract, authority, evidence, lineage,
      governance.

FC-6  IMPLEMENTATION SILENCE
      It survives any change of implementation,
      runtime, storage, or ownership declaration. It
      is never named by, or derived from, an
      implementation construct.

FC-7  DISTINCT CLASS BOUNDARY
      Its record class is distinguishable from the
      classes of adjacent Families. Two distinct
      evidenced classes held in two distinct
      registries are two Families — not one mixed
      holder.
```

**Criteria posture.** FC-1..FC-7 are criteria for the Family *concept*, not
a per-Domain instantiation checklist. They impose no obligation on any
implementation to hold any particular Family (the optional-class posture,
`[RA: registry-core C-6]`). FC-7 plus D-5 CR-2 together yield the
specification-level disjointness of Family scopes.

---

## 4. Family Responsibilities (FM-3, specified)

`[RA: FM-3, restated as normative responsibilities]`

| # | Responsibility | Rule |
|---|---|---|
| FR-1 | **Classification — core** | Holding and classifying its record class is the Family's essence (FA-1, FC-1). The classification of an individual Object is declared on the Object and computed per D-5 CR-2. |
| FR-2 | **Meaning — local** | Definition-ownership of its class's meaning, kept local (C-2; RD-8). The Family holds meaning; the Domain owns authority over it. |
| FR-3 | **Authority — delegated, never autonomous** | Singular governance authority per concern is the Domain's (ADR-0093). The Family exercises delegated definition-authority for its class. A Family never aggregates authority — the Registry is not an authority aggregator (RD-8). |
| FR-4 | **Lifecycle — declared locally, executed elsewhere** | The lifecycle *rules* of its class are part of definition-ownership. Lifecycle *evaluation and admission* is the Domain's governance evaluation — never the resolution substrate (RD-3, RD-7). Lifecycle *state mechanics* are runtime concern (S-3/S-4). |
| FR-5 | **Allocation — basis declared** | The Family's scope declaration (FC-2) is the allocation criterion; the basis is declared meaning (FM-6); the mechanics are D-5 §3 (CR-1..CR-5). |
| FR-6 | **Advertisement — minimal, mandatory** | The Family MUST be advertiseable with minimum content A-1..A-4 (§6). |

**Overlap disposition** `[RA: FM-3, restated]` — removed vs Domain
(authority/meaning-authority sit with the Domain), vs Type (differentiation
is Type concern), vs Topology (location never classifies); recorded vs
Federation (advertiseability required; record class and mechanics open —
§6).

---

## 5. Family Rules — Boundaries and prohibitions

### FA-4 — What a Family is NOT `[RA: registry-family-model §6, restated normatively]`

```text
A Registry Family is NOT:

  1. An OWNER of governance authority
     — singular authority is the Domain's (FR-3).

  2. A DISCOVERY SURFACE
     — the Registry is not a discovery surface, and
       neither is any classification unit; discovery
       is a distinct fail-closed mode over identity
       and declared attributes [RA: registry-core §2;
       AI-23].

  3. AN IMPLEMENTATION COMPONENT
     — a Family survives implementation change; hubs,
       category enums, and registries-as-composed are
       realisations (S-4) [RA: C-4, C-6].

  4. A GROUPING CONTAINER
     — no classification level above Families exists
       (FA-2; FM-5).

  5. A REGISTER
     — a descriptive collection of governance records
       is a Register, never a Registry, never a Family
       [RA: registry-core C-3].

  6. A FEDERATION PARTICIPANT BY MEANING
     — what is federated about a Family is where and
       scope-of-advertisement only; meaning and
       authority stay local [RA: RD-8, RD-9].

  7. A TYPE
     — a Family holds a class; Types differentiate
       within it (FA-3).
```

### FA-5 — Allocation prohibition `[RA: FM-6, restated normatively]`

```text
Family membership is by DECLARED MEANING — the
record class an Object declares conformance to,
matched against the Family's declared scope.

The following may NEVER determine Family membership,
at any layer, in any implementation:

  BEHAVIOUR          varies at runtime; classification
                     must survive implementation,
                     storage, and runtime change.
  LOCALITY           where-facts never classify
                     (locator discipline).
  LIFECYCLE STATE    state is a condition of an
                     Object, not the kind of thing
                     it is.
  AUTHORITY          authority follows ownership
                     (RP-3) and is orthogonal to
                     classification.
  COMPOSITION        structural containment is not
                     semantic classification.

Mechanics: D-5 §3 (CR-1..CR-5). Stability: D-5 §6.
```

---

## 6. Family Advertisement Position (FM-4 · G-8, specified)

`[RA: FM-4, restated; G-8 remains open and routed]`

```text
A Family MUST be advertiseable. The advertisement's
minimum taxonomy-level content:

  A-1  FAMILY IDENTITY     the Family's declared name
                           (canonical form per D-5 VC-1).

  A-2  OWNING DOMAIN        the single Domain that owns
                           the Family (FC-3) — the
                           advertisement NAMES the owner;
                           it never confers or transfers
                           authority [RA: registry-identity
                           I-7; ADR-0143 D-4].

  A-3  HELD CLASS / SCOPE   the record class the Family
                           holds — its scope declaration
                           (FC-2).

  A-4  LOCATOR(S)           where the Family's
                           authoritative state is held —
                           where-only, never who/what/
                           authority [RA: RD-2; ADR-0143
                           D-4].
```

**Open space — unchanged and routed** `[RA: FM-4; AB-7]`:

| Dependency | Status | Route |
|---|---|---|
| Whether the advertisement is a Registry Object (a record class under O-1/P-1..P-6) or a non-object declaration | Undecided — no corpus evidence decides it | RA-REL:3 (with RA-FED:5) |
| Advertisement protocol, freshness, propagation (G-8; federation contract G-6) | Undefined | RA-FED:5 |
| Advertisement composition across families/domains | Undefined | RA-FED:5 |

D-6 adds nothing to this open space; it restates the requirement (A-1..A-4)
and the boundary (everything else routed).

---

## 7. Accepted Family Set and Canon

### FA-6 — The accepted set `[RA: registry-family-inventory; AD-WS2 §4, restated]`

```text
Chorais estate (13):

  Personas  Clusters  Pipes  Pipe Chains  Scenas
  Providers  Capabilities  Memory  Workspace
  Governors  Ingress  Safety  Interpolators

Lattice estate (4):

  Perspectives  Lenses  Collections  Contracts
```

**Standing caveats** `[RA: AD-WS2 §4; session-log §7]`:

```text
C-1  Acceptance of Family status does NOT disposition
     ownership. Recorded ownership tensions (TEN-1
     Perspectives/Lenses; TEN-2 Contracts; TEN-3
     Workspace) remain recorded, non-blocking, routed
     to owning authorities / WS-4 framing.

C-2  The set is the EVIDENCED acceptance at tranche
     time — never a closure of the catalogue. New
     Families enter by Domain declaration under
     FC-1..FC-7 (open membership, WF-F6).

C-3  The merges and rejections of the WS-2 inventory
     stand unchanged (Knowledge Objects, Provider
     Registry, Capability Registry merged; the
     rejected candidate clusters rejected with valid
     reopen conditions).

C-4  Canonical names per D-5 VC-1; implementation
     labels (T-7 vocabularies) are label surfaces
     per D-5 VC-2/VC-5.
```

### FA-7 — Domain nesting note (carried)

Domain nesting by recorded delegation remains condition-governed but
unmodelled — carried unchanged from WS-1, destination: later work stream /
authority records `[RA: taxonomy-foundations §11]`. This specification
neither models nor forecloses it (AB-6).

---

## 8. Consistency Statement

D-6 is consistent with the specification set and alters no adopted finding:

```text
- FA-1..FA-3 restate FM-1/FM-7/FM-2 with TM-1 and TY-8
  in force — no new Family or Type doctrine (AB-2, AB-4,
  AB-5).
- FR-1..FR-6 restate FM-3; FA-4/FA-5 restate the Family
  boundaries and FM-6 — allocation mechanics are cited
  from D-5, not duplicated.
- §6 restates FM-4 — G-8 remains open and routed (AB-7).
- §7 restates the accepted set with its caveats — no new
  Families (AB-4), no ownership determination.
- Every new rule in this document is a specification-
  level clarification of adopted doctrine, within the
  commission's SQ mandates (AB-10 honoured).
```

---

## 9. Acceptance Mapping

| Acceptance criterion | Contribution |
|---|---|
| AC-WS4-1 — no contradiction | §8 consistency statement; FA-3 aligned with TY-8 |
| AC-WS4-2 — coherent integrated model | FA-2 (flat model on the TM-1 spine under TY-8) |
| AC-WS4-3 — allocation mechanics | FA-5 basis + D-5 CR-1..CR-5 (construction in D-5) |
| AC-WS4-4 — stability rules | FC-6 + FA-5 exclusions + D-5 SR-1..SR-6 |
| AC-WS4-5 — vocabulary normalisation | FA-6 with D-5 VC-1/VC-2/VC-5 canon |
| AC-WS4-6 — compatibility placement | Family layer has no compatibility ownership — D-5 CP-1 governs; advertisement open space routed |
| AC-WS4-7 — authority boundaries explicit | AB-4/AB-6/AB-7 honoured throughout (§8) |
| AC-WS4-8 — suitable for closure review | Self-contained Family doctrine with provenance; reader contract satisfied (D-5 §10) |

---

```text
END OF ARTEFACT — registry-family-v1.md

Status:               SUBMITTED
Next authority event: WS-4 Registry Taxonomy Specification Submission
```
