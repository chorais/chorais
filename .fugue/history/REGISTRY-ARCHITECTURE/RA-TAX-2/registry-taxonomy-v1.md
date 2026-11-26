# Registry Taxonomy — v1

```text
Artefact:    registry-taxonomy-v1.md (RA-TAX:2 work stream WS-4 deliverable D-5)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-4 — Registry Taxonomy Specification
Status:      SUBMITTED — pending WS-4 Registry Taxonomy Specification Submission review
Date:        2026-11-25
Inputs:      TM-1 Two-Axis Model (ADOPTED — AD-WS1-TAXONOMY-FOUNDATIONS-01);
             FM-7 Registry Family Model (ADOPTED — AD-WS2-FAMILY-MODEL-01);
             TY-8 Declared-Type Model (ADOPTED — AD-WS3-TYPE-MODEL-01);
             Ratified RA-CORE:1 outputs (registry-core-v1, registry-object-v1,
             registry-identity-v1 — cited, never re-derived, R-TAX-3);
             Authoritative Input Set v1 (corpus review — R-TAX-4);
             WS-4 Authority Work Stream Commission (Registry Taxonomy
             Specification; authority boundaries AB-1..AB-10).
Scope note:  This is the normative taxonomy specification of the Registry.
             It integrates TM-1, FM-7 and TY-8 into one coherent model,
             constructs the allocation mechanics implied by FM-6 + TY-4a
             (SQ-2), the classification-stability framework required by
             AC-T4 (SQ-3), the vocabulary canon governing T-7 interpretation
             going forward (SQ-4), and the compatibility placement (SQ-5).
             It is discovery-free: nothing here overturns an accepted
             finding (AB-10); accepted doctrine is specified, clarified,
             and restated with provenance. Companion specifications:
             registry-family-v1.md (D-6) and registry-type-v1.md (D-7).
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / AF-n / WF-n / TF-n / TM-n / FM-n / TY-n]` | Formalises an adopted finding from the Authoritative Input Set, the ratified Registry Core, or the accepted WS-1..WS-3 outputs. |
| `[F]` | New WS-4 specification formalisation — requires the Authority's WS-4 review acceptance; acceptance of this document as a whole constitutes that acceptance unless the Authority excepts individual clauses. |
| `[E: source §loc]` | Evidence citation (advisory-grade), retained only where a specification rule needs its evidentiary ground made visible. |

---

## 1. Purpose and Method

WS-4 transforms the accepted taxonomy architecture into a coherent normative
specification set. Its purpose is **specification, consolidation,
normalisation, and rule construction** over the already adopted foundation —
not discovery `[RA: WS-4 commission §1]`.

**Adopted inputs — closed, not re-litigated** (commission §2, AB-1..AB-3):

- **TM-1** — the Two-Axis Model: a classification structure and an
  orthogonal ownership axis `[RA: taxonomy-foundations §7]`.
- **FM-7** — the Family Model: a flat Family set on the TM-1 spine; no
  grouping level above Families `[RA: registry-family-model FM-7]`.
- **TY-8** — the Declared-Type Model: Families are structural holders,
  Types are declared attributes, Objects are participating records
  `[RA: registry-type-model TY-8]`.

**Method.** Every normative rule below either restates an adopted position
with provenance, or is a new `[F]` rule explicitly implied by adopted
positions and constructed under the commission's SQ mandates. Where a
concern belongs to another work stream or tranche, this specification cites
and routes — it does not decide (AB-7).

**Reader contract** (commission §10). This specification set (D-5/D-6/D-7)
is written to be self-sufficient: a reader can answer what a Domain, Family,
Type, and Object are, how they relate, how classification is determined, how
stability is preserved, and how compatibility is understood, using these
three documents alone. §10 provides the consolidated answers.

---

## 2. Taxonomy Architecture

### TA-1 — The integrated model `[F]`, specifying TM-1 + FM-7 + TY-8

```text
THE REGISTRY TAXONOMY

OWNERSHIP AXIS (S-2 — orthogonal, never a level)

  Registry Domain        the ownership, authority, and
                         meaning boundary. Domains OWN;
                         they do not classify.
                         [RA: TM-1; TF-1; WF-T2, WF-T3]
                         Full specification: §4.

CLASSIFICATION STRUCTURE (S-1 — the taxonomy proper)

  Registry Family        structural holder — a category
        │                registry holding one declared
        │                record class, with declared
        │                scope, holding its class's
        │                meaning locally under Domain
        │                authority. The TOP and ONLY
        │                structural classification layer.
        │                [RA: FM-1, FM-5, FM-7]
        │                Full specification: D-6.
        │
  Registry Type          declared attribute — the declared
        │                record-class differentiation of
        │                an Object within its Family,
        │                expressed through the declared
        │                Contract. Not held, registered,
        │                or modelled as a structure.
        │                [RA: TY-1, TY-2, TY-3, TY-8]
        │                Full specification: D-7.
        │
  Registry Object        participating record — identity-
                         bearing, governed, evidenced,
                         lineage-connected; declares its
                         Contract (its Type) and thereby
                         participates in its Family.
                         [RA: registry-object O-1, O-3]
                         Not re-specified here — cited
                         (R-TAX-3).

OUTSIDE THE TAXONOMY

  Registry Entrypoint    a ROLE (not a layer), realised
                         by implementations (S-4).
                         [RA: registry-identity I-6; WF-T4]

  Distributed Registry   S-3 topology — discovery and
                         federation surface. RA-FED:5.
                         [RA: RD-9; AF-4]

  Implementations        S-4 — realisations. RegistryHub
                         realises the entrypoint role for
                         the Chorais Domain today.
                         [RA: WF-T4]
```

### TA-2 — The two invariants `[RA: TM-1 R-1..R-5, restated]`

```text
INVARIANT 1 — AXES DO NOT MIX
  Ownership (S-2) never appears as a classification
  level; classification (S-1) never confers ownership.

INVARIANT 2 — ONLY FAMILIES HOLD
  The Family is the only structural holder in the
  taxonomy. Nothing holds above a Family (FM-5);
  nothing holds below one (TY-2). Containment does
  not extend below the Family layer
  [RA: AD-WS3 §6].
```

### TA-3 — Domain topology layering `[RA: taxonomy-foundations §7, restated]`

```text
Distributed Registry      S-3   federation/discovery
  Registry Domain         S-2   ownership boundary
    (Registry Entrypoint) role  carried, not a layer
      Registry Family     S-1   classification
        Registry Type     S-1   classification attribute
          Registry Object S-1   participant
```

---

## 3. Classification Rules and Allocation Mechanics (SQ-2)

The allocation mechanics implied by FM-6 (allocation by declared meaning)
and TY-4a (single-declaration result), constructed at specification level.

### CR-1 — The classification input `[F]`, specifying FM-6

```text
The sole input to classification is the Object's
DECLARED CONTRACT (RP-2).

Nothing else classifies. Behaviour, locality,
lifecycle state, authority, and composition are
excluded classification inputs — permanently and at
every layer [RA: FM-6 exclusions; O-2].
```

### CR-2 — Deterministic classification `[F]`, implied by FM-6 + TY-4a + AC-T4

```text
Classification is a PURE FUNCTION:

    classify(Object) = the unique Family F such that
                       decl(Object) ∈ scope(F)

where decl(Object) is the Object's declared Contract
and scope(F) is the Family's declared scope (FC-2).

For the function to be well-defined, Family scopes
shall be DISJOINT at the record-class level: no
record class falls within the scope of two Families.

An Object's Type is the same declaration read within
the classified Family's scope (TY-1) — no second
mechanism exists (TY-4a).
```

**Grounding.** Disjointness is required by AC-T4: if two Family scopes
claimed one declaration, classification would be ambiguous and
implementations could resolve it differently — breaking cross-implementation
consistency. FC-7 (distinct class boundary) already requires distinguishable
classes; CR-2 makes the consequence explicit at specification level. This
rule is new specification, not new doctrine: it constructs the mechanics
FM-6 and TY-4a imply.

### CR-3 — The classification event `[F]`, specifying TY-4a

```text
Classification is ONE ACT with TWO RESULTS:

  1. FAMILY  — determined by matching the declared
     record class against Family scopes (CR-2).

  2. TYPE    — the declared record class itself, read
     within that Family's scope.

There is no Type-assignment step, no Type registry,
and no Type-level allocation mechanism. A Type is
assigned by declaration, never allocated
[RA: TY-4, TY-4a].
```

### CR-4 — Validation `[F]`, specifying the participation boundary

An Object's classification is VALID when all of the following hold;
otherwise it fails validation and cannot participate in a Registry:

```text
V-1  the declaration is well-formed — the Object
     declares exactly one Contract (P-2)
     [RA: registry-object O-3];

V-2  exactly one Family scope claims the declared
     record class (CR-2 disjointness);

V-3  the classified Family satisfies FC-1..FC-7 and
     is declared by its Domain (D-6 §3, §5);

V-4  the Object satisfies the participation contract
     P-1..P-6 — identity, contract, authority,
     evidence, lineage, governance
     [RA: registry-object O-3].
```

**Failure modes** `[F]`:

```text
No scope claims the declaration      → the Object is
  well-formed as an Object but cannot participate in
  a Registry until a Family claiming the class is
  declared (the open-catalogue route: D-6 §5).
  [RA: WF-F6; O-2 — no declared contract, no
   participation]

Two scopes claim the declaration     → taxonomy defect
  in the Family declarations (scope overlap). The
  defect is in the Domains' declarations, never in
  the Object; it is resolved by correcting the
  scope declarations, not by reclassifying Objects.
  [F — consequence of CR-2]

Declaration malformed or absent      → participation
  failure at P-2; not a classification event.
  [RA: registry-object O-2, O-3]
```

### CR-5 — Who classifies `[F]`

```text
Classification is performed by the classification
function (CR-2) — a specification-level operation,
not an implementation component.

Implementations may COMPUTE the classification; they
may never DEFINE it. The definition lives in the
Family scope declarations (Domain-declared) and the
Object's declaration (RP-2) — both of which travel
independently of any implementation
[RA: O-2; FM-6; FC-6].
```

---

## 4. Ownership Model

### DO-1 — The Registry Domain `[RA: taxonomy-foundations TF-1/§4.4, restated normatively]`

```text
A Registry Domain is an ownership, authority, and
meaning boundary of the Registry.

A Domain answers: who owns this meaning? who governs
this meaning? who is authoritative for this meaning?

A Domain OWNS; it does not classify. The Domain is
an orthogonal axis to the classification structure —
never a level within it [RA: TM-1; TF-4; WF-T3].
```

**What a Domain owns** `[RA: TF-1; FM-3; ADR-0093]`:

```text
O-1  governance authority — singular per concern
O-2  meaning-authority over the Families it declares
     (the Families hold that meaning locally, as
     delegated definition-authority)
O-3  the declaration of its Family set — which
     Families exist within its estate (open
     membership under FC-1..FC-7)
```

**What a Domain is not** `[RA: TF-1, TF-3, TF-4]`:

```text
Not a taxonomy element — Domains never classify.
Not a runtime boundary — where-things-run is S-3.
Not a deployment partition — locality is a locator
  fact, excluded at every depth.
Not a Registry Family — the concepts are distinct
  (WF-T2).
```

**Delegation.** Ownership nesting is possible only by explicit recorded
delegation `[RA: nested-lattice Condition 2b; FC-3]`. Delegation semantics
are not specified here — recorded as carried (§9, D-6 §7).

---

## 5. Vocabulary Canon (SQ-4)

The normative vocabulary of the Registry taxonomy, and the standing
interpretation of the T-7 divergence. This canon does not reopen T-7 —
it specifies how T-7 is interpreted going forward `[RA: WS-4 commission §5 SQ-4]`.

### VC-1 — Canonical Family names `[F]`

```text
The normative name of a Registry Family is its
declared Family name, held in the taxonomy's
canonical singular form.

The current canon (accepted set — ownership not
dispositioned by classification [RA: AD-WS2 §4]):

  Personas  Clusters  Pipes  Pipe Chains  Scenas
  Providers  Capabilities  Memory  Workspace
  Governors  Ingress  Safety  Interpolators
  Perspectives  Lenses  Collections  Contracts

The canon is OPEN: new Family names enter only by
Domain declaration satisfying FC-1..FC-7
[RA: WF-F6].
```

### VC-2 — Implementation vocabularies are label surfaces `[F]`

```text
Implementation vocabularies (the T-7 set — the
canonical RegistryCategory enum, the Chorais hub
built-in keys, the sutarti FAMILY_ORDER, and their
aliases) are LABEL SURFACES over the classification
partition. They are:

  - mapped to Families via the coverage matrix
    [RA: registry-vocabulary-reconciliation §3];
  - never taxonomy-creating: a new implementation
    label does not create a Family;
  - never taxonomy-modifying: an implementation label
    change does not rename or redefine a Family;
  - interpreted, going forward, as vocabulary
    divergence — never as taxonomy divergence
    [RA: WF-TY8].
```

### VC-3 — The Type token `[RA: TY-3; O-5, restated]`

```text
ContractType is the sole evidenced Type-layer
vocabulary token. Type vocabulary enters the canon
only through declared Contracts (RP-2); there is no
per-Family type catalogue and none is created by
this specification [RA: TY-1; AD-WS3 §9].
```

### VC-4 — Term discipline `[F]`

```text
Within the specification set:

  "Registry"     the semantic surface (architecture)
  "a Registry"   an implementation of that surface
  "Register"     a descriptive collection of
                 governance records — never a Registry,
                 never a Family [RA: registry-core C-3]
  "Domain"       ownership axis (DO-1)
  "Family"       classification holder (D-6)
  "Type"         declared attribute (D-7)
  "Object"/"Record"  the participating record
                 [RA: registry-object O-1]
  "Instance"     NOT a taxonomy term — implementation
                 vocabulary only [RA: TY-5; WF-TY6]
```

### VC-5 — Precedence `[F]`

```text
Where an implementation label and a canonical Family
name diverge, the canonical name governs
specification text; the implementation label
describes the implementation. Specifications,
determinations, and lineage records use canonical
names.
```

---

## 6. Classification Stability Rules (SQ-3 · AC-T4)

The framework by which classification survives change. These rules specify
the stability the accepted doctrine already requires (interview §4D;
AC-T4; FM-6 exclusions; TY-6) as enforceable statements.

### SR-1 — Implementation independence `[F]`

```text
Classification is invariant under implementation
change. No implementation construct (facade, loader,
enum, precedence layer, storage key, runtime) is an
input to classify() (CR-1/CR-5) [RA: FC-6; C-4;
registry-object O-2].
```

### SR-2 — Storage independence `[F]`

```text
Classification is invariant under storage change.
Consumers interpret Objects through their declared
Contract, never through storage shape [RA: O-2].
```

### SR-3 — Runtime independence `[F]`

```text
Classification is invariant under runtime state.
Behaviour, lifecycle state, and execution posture
are excluded inputs (CR-1) [RA: FM-6 exclusions;
O-1 — an Object is not a runtime instance].
```

### SR-4 — Cross-implementation consistency `[F]`

```text
Two implementations holding the same Object — same
Registry Identity, same declaration — classify it
IDENTICALLY.

Proof sketch: classify() is a pure function of
(declaration, Family scope set) (CR-2). The
declaration travels with the Object (RP-2); Family
scopes are Domain declarations (FC-2), independent
of implementation. Therefore equivalent inputs
yield equivalent classifications — regardless of
Python, Go, RegistryHub, Lattice, or any future
implementation.
```

This rule discharges the taxonomy-side obligation of AC-T4.

### SR-5 — Version progression `[F]`

```text
Classification is by RECORD CLASS, not by version.
Progression within a declared Contract's versions
does not reclassify.

Reclassification occurs ONLY when the declaration
itself changes — the Object declares a different
Contract. A declaration change is a governed,
lineage-tracked mutation (RP-6); it is never silent.
[RA: interview §4D, tested and supported
 [RA: AD-WS3 §3]; RP-2 records the participated
 contract version [RA: registry-object O-3]]
```

### SR-6 — Stability under Family evolution `[F]`

```text
Families may be declared or retired by Domains (open
membership, WF-F6). Existing classifications are
never silently changed by such acts:

  - a NEW Family whose scope would claim already-
    classified declarations must respect CR-2
    disjointness — if it cannot, the scope
    declarations are defective (CR-4 failure mode 2),
    not the classifications;

  - a scope change that would orphan an existing
    classification is a GOVERNANCE EVENT requiring
    explicit reconciliation — never a silent
    reclassification.

Classification stability outranks implementation
convenience in every conflict [RA: ACX-T1].
```

---

## 7. Compatibility Placement (SQ-5)

TY-7 integrated into the specification set. WS-4 specifies **where
compatibility belongs**; it does not select compatibility **rules**
(routed — AB-7).

### CP-1 — The three-layer placement `[RA: TY-7; WF-TY7, restated normatively]`

```text
Compatibility lives in three layers:

  DECLARED     at the OBJECT — compatibility
               semantics are a declared Object
               property (OP-6, Optional). An Object
               without a declared policy is
               interpreted conservatively; the
               declaration is optional, the
               interpretation need is not.

  INTERPRETED  at the TYPE — what compatibility
               MEANS for a record class is read
               against the declared Contract (O-2).
               The Contract is the record-class
               definition; compatibility rules are
               intelligible only relative to it.

  EVALUATED    BETWEEN OBJECTS — pairwise evaluation
               is between-object semantics:
               RELATIONSHIP-layer concern.
```

### CP-2 — The taxonomy boundary `[F]`

```text
The taxonomy's entire compatibility obligation is
CP-1's placement. The taxonomy:

  - owns the PLACEMENT (which layer holds which role);
  - does NOT own any compatibility RULE.

Rule selection (the T-8 divergence: canonical
CompatibilityPolicy vs same-major/minor≥) is
contract and API semantics → RA-API:4, per EP-7
[RA: AD-RA-CORE-1-OPEN-ACCEPTANCE-01 interview
 ruling; WF-TY7].

Between-object evaluation semantics → RA-REL:3
[RA: TY-7].
```

### CP-3 — Routing table `[F]`

| Concern | Placement | Owner |
|---|---|---|
| Where compatibility architecturally lives | **RESOLVED — CP-1** | RA-TAX:2 (this specification) |
| Compatibility rule content and selection | Routed | RA-API:4 (EP-7) |
| Between-object evaluation semantics | Routed | RA-REL:3 |
| Capability-vs-Plugin interaction (ADR-0102) | Unchanged open space | Input set record; RA-API:4 estate |
| Distributed-tier compatibility posture | Out of scope (T-12 boundary) | FCQR |

---

## 8. Authority Boundaries

The specification's own limits, restating the commission's AB-1..AB-10 as
standing doctrine `[F]`:

```text
AB-1  TM-1 is not reopened.            [RA: AD-WS1]
AB-2  FM-7 is not reopened.            [RA: AD-WS2]
AB-3  TY-8 is not reopened.            [RA: AD-WS3]
AB-4  No new Families are created here.
      The Family inventory is closed for
      specification purposes; membership
      remains open ONLY via Domain
      declaration (D-6 §5).            [RA: WF-F6]
AB-5  No new Type doctrine. Type doctrine
      was settled at WS-3; D-7 specifies
      and restates it.                 [RA: AD-WS3]
AB-6  Ownership doctrine unchanged: the
      Registry Domain remains the
      ownership axis (§4).             [RA: TM-1]
AB-7  RA-REL:3, RA-FED:5, RA-API:4 concerns
      are cited and routed, never decided.
AB-8  No federation protocols.         [RA: RA-FED:5]
AB-9  No runtime topology doctrine.    [RA: TF-3]
AB-10 Accepted work-stream findings are
      specified, clarified, restated —
      never overturned without explicit
      authority action.
```

**Reserved to later work (cited, not decided):** cross-family reference
semantics (G-7 → RA-REL:3); family advertisement record class (G-8 →
RA-REL:3/RA-FED:5); discovery semantics (AI-23 posture stands); allocation
of meaning across Domains (RD-8/RD-9 stand); T-10 residual naming (authority
records); Type↔Contract co-extensivity (AD-WS3 §9).

---

## 9. Closure Reconciliation Input Framework (Commission §7)

RA-TAX:2 closure may surface additional design concerns. This framework
defines how such items are recorded. No CRI is invented here; none is
accepted automatically; closure review dispositions each individually
`[F]`.

### CRI-x record format `[F]`

```text
CRI-x

  Source                    the authority act, review,
                            or evidence that raised the
                            concern.

  Concern                   the design question or
                            conflict, stated precisely.

  Affected Determinations   the adopted clauses touched
                            (TM-1 / FM-7 / TY-8 clauses,
                            CR/SR/VC/CP rules, FC rules,
                            ratified Core clauses) — by
                            locator.

  Required Reconciliation   what would have to change,
                            at specification level, for
                            the concern to be absorbed —
                            or "none" if it is
                            non-blocking.

  Resolution Impact         the tranche-level effect:
                            BLOCKING / NON-BLOCKING for
                            closure; and whether
                            resolution requires authority
                            action (AB-10) or
                            specification work.
```

**Rules** `[F]`:

```text
CF-1  CRIs are recorded by locator reference into
      closure material; they never mutate accepted
      artefacts (B9; AB-10).
CF-2  No CRI is accepted automatically — closure
      review dispositions each individually.
CF-3  A CRI that would overturn an accepted finding
      requires explicit authority action before any
      specification change.
CF-4  CRIs may be introduced by the Authority, by
      closure review, or by successor-tranche
      discovery — the framework is destination-
      neutral.
```

---

## 10. The Reader's Answers (Commission §10)

Consolidated from this specification set alone:

| Question | Answer | Where |
|---|---|---|
| What is a Domain? | The ownership, authority, and meaning boundary. Domains own; they do not classify. | §4 (DO-1) |
| What is a Family? | A category registry holding one declared record class, with declared scope, holding meaning locally under Domain authority — the only structural classification layer. | D-6 §2 |
| What is a Type? | The declared record-class differentiation of an Object within its Family, expressed through the declared Contract — an attribute, never a structure. | D-7 §2 |
| What is an Object? | The identity-bearing, governed, evidenced, lineage-connected participating record — cited from the ratified Registry Core. | §2; `[RA: registry-object O-1]` |
| How are they related? | Family → Type → Object as a classification reading order: the Family holds, the Type differentiates, the Object participates and declares. Containment dissolves below the Family. Ownership (Domain) is orthogonal. | §2 (TA-1/TA-2) |
| How is classification determined? | Pure function of the Object's single declared Contract matched against disjoint Family scopes: one act, two results (Family + Type). | §3 (CR-1..CR-5) |
| How is stability preserved? | Six stability rules: implementation, storage, and runtime independence; cross-implementation consistency; version-stable classification; governed evolution. | §6 (SR-1..SR-6) |
| How is compatibility understood? | Object-declared, Type-interpreted, Relationship-evaluated — the taxonomy owns the placement, never the rules. | §7 (CP-1..CP-3) |

---

## 11. Acceptance Mapping

| Acceptance criterion | Satisfied by |
|---|---|
| AC-WS4-1 — no contradiction | TA-1/TA-2 integrate TM-1+FM-7+TY-8 explicitly; §11 of this table; cross-checked against D-6/D-7 consistency sections |
| AC-WS4-2 — one coherent taxonomy model | §2 (TA-1..TA-3) |
| AC-WS4-3 — allocation mechanics defined | §3 (CR-1..CR-5, incl. validation and failure modes) |
| AC-WS4-4 — stability rules defined | §6 (SR-1..SR-6; discharges AC-T4 taxonomy side) |
| AC-WS4-5 — vocabulary normalisation complete | §5 (VC-1..VC-5) + D-6 §6 (accepted set as canon) |
| AC-WS4-6 — compatibility placement specified, unresolved concerns routed | §7 (CP-1..CP-3 with routing table) |
| AC-WS4-7 — authority boundaries explicit | §8 (AB-1..AB-10 restated as doctrine) |
| AC-WS4-8 — suitable for tranche closure review | §9 (CRI framework); §10 (reader's answers); companions D-6/D-7 |

---

```text
END OF ARTEFACT — registry-taxonomy-v1.md

Status:               SUBMITTED
Next authority event: WS-4 Registry Taxonomy Specification Submission
```
