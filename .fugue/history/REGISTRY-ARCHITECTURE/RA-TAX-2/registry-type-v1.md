# Registry Type — v1

```text
Artefact:    registry-type-v1.md (RA-TAX:2 work stream WS-4 deliverable D-7)
Programme:   REGISTRY-ARCHITECTURE
Tranche:     RA-TAX:2 — Registry Taxonomy
Work stream: WS-4 — Registry Taxonomy Specification
Status:      SUBMITTED — pending WS-4 Registry Taxonomy Specification Submission review
Date:        2026-11-25
Inputs:      TY-8 Declared-Type Model (ADOPTED — AD-WS3-TYPE-MODEL-01);
             TY-1..TY-7 (ACCEPTED — AD-WS3-TYPE-MODEL-01);
             TM-1 Two-Axis Model (ADOPTED — AD-WS1-TAXONOMY-FOUNDATIONS-01);
             FM-7 Registry Family Model (ADOPTED — AD-WS2-FAMILY-MODEL-01);
             registry-taxonomy-v1.md (companion D-5);
             registry-family-v1.md (companion D-6);
             Ratified RA-CORE:1 outputs (cited, never re-derived, R-TAX-3);
             WS-4 Authority Work Stream Commission (AB-1..AB-10).
Scope note:  This is the normative Registry Type specification (D-7). It
             consolidates the adopted Type doctrine — TY-1..TY-8 including
             TY-4a — into specification form with provenance, and derives
             the resulting normative rules. It creates NO new Type doctrine
             (AB-3, AB-5), alters NO adopted finding (AB-10), and decides NO
             routed concern (AB-7). Companion: registry-taxonomy-v1.md
             (D-5), registry-family-v1.md (D-6).
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA: source]` | Restates ratified or executed authority. Binding already. |
| `[R: RD-n / WF-n / TF-n / TM-n / FM-n / TY-n / CR-n / SR-n]` | Formalises an adopted finding from the Authoritative Input Set, the ratified Registry Core, or the accepted WS-1..WS-3 outputs / D-5 rules. |
| `[F]` | New WS-4 specification formalisation — requires the Authority's WS-4 review acceptance. |

---

## 1. Purpose and Method

D-7 is the normative specification of the Registry Type — the declared
attribute layer of the Registry taxonomy. Type doctrine was settled at WS-3
and adopted as TY-8 `[RA: AD-WS3-TYPE-MODEL-01 §6]`; this document
specifies, clarifies, and restates it (AB-3, AB-5, AB-10). It contains no
discovery and no new doctrine.

---

## 2. The Adopted Type Doctrine (TY-1..TY-8, restated)

### TY-D1 — Definition `[RA: TY-1; WF-TY1, restated]`

```text
A Registry Type is the declared record-class
differentiation of a Registry Object within its
Registry Family.

An Object's Type is what it DECLARES — the Contract
it satisfies (RP-2) — read within the declared scope
of the Family it participates in (FC-2).
```

A Type exists only relative to a Family; there is no cross-Family Type
space.

### TY-D2 — Attribute, not structure `[RA: TY-2; WF-TY2, restated]`

```text
Registry Types are carried by Registry Objects as a
declared attribute (the Contract declaration).

Types are not held, stored, registered, or modelled
as a distinct structural tier. There is no Type
registry, no Type holder, and no Type entity in the
Registry architecture.
```

The classification spine **Family → Type → Object** is preserved as a
classification READING ORDER, not entity containment: the Family holds,
the Type differentiates, the Object participates and declares. Containment
dissolves below the Family layer `[RA: AD-WS3 §6]`.

### TY-D3 — Expression channel `[RA: TY-3; WF-TY3, restated]`

```text
The declared Contract (RP-2, O-2) is the evidenced
and ratified expression channel of the Registry
Type. Every participating Object declares exactly
one Contract (P-2), and that declaration is its
Type. The ContractType label is the Type's name as
carried in identity-bearing references (O-5).

HONESTY BOUNDARY [RA: AD-WS3 §3 WF-TY3 clarification]:
"Type expressed through Contract" does not imply
"Type and Contract are permanently identical
concepts." Co-extensivity is not determined; the
model does not depend on resolving it
[RA: AD-WS3 §9].
```

**Contract definitions are themselves Registry Objects** — participating
records in the Contracts Family (accepted set, FA-6/D-6 §7), referenced
through O-5 identity-bearing references. Reference-resolution mechanics
route to RA-REL:3 (AB-7).

### TY-D4 — Declaration, not realisation `[RA: TY-4; WF-TY4, restated]`

```text
Registry Objects DECLARE their Types. Objects do
not REALISE Types. There are no Type entities to
realise; the only evidenced mechanism is the
declaration (RP-2, O-2).
```

### TY-D5 — The single-declaration result `[RA: TY-4a; WF-TY5, restated]`

```text
Family allocation and Type assignment are ONE ACT.

The Object's single required declaration — its
Contract — simultaneously determines:

  1. its FAMILY — by matching the declared record
     class against the Family's declared scope
     (FM-6; D-5 CR-2); and

  2. its TYPE — the declared record class itself,
     read within that Family's scope.

There is no separate Type-level allocation
mechanism, and there cannot be one under this
model: a Type is assigned by declaration, never
allocated.
```

### TY-D6 — Instance rejected `[RA: TY-5; WF-TY6, restated]`

```text
"Instance" is REJECTED as a concept of the Registry
taxonomy. The participating record of the Registry
is the REGISTRY OBJECT (O-1). There is no additional
participation concept between Type and Object.

Observed corpus senses of "instance" are
implementation-level vocabulary allocations:

  runtime instance        → projection (O-1 exclusion)
  claim-envelope
  instance_id             → cross-estate participation
                            projection token
  "a Chorais instance"    → deployment-estate/locality
                            reading (S-3/S-4) — a
                            where-fact, never a
                            classification

Reopen condition: dormant unless a future Domain
evidences a genuine participation concept between
Type and Object that the Object model cannot express.
```

### TY-D7 — Responsibilities `[RA: TY-6, restated normatively]`

```text
TY-R1  IDENTITY            NO — identity remains with
                           the Object (RP-1; registry-
                           identity I-1..I-11). The Type
                           contributes the class
                           qualifier in identity-bearing
                           references (O-5); it owns no
                           identity.

TY-R2  MEANING             YES — specialisation. The
                           Type specialises the Family's
                           local meaning (FM-3) into the
                           declared record class.

TY-R3  DIFFERENTIATION     YES — the Type's entire
                           function (FM-2, TY-D1). A
                           Type that does not
                           differentiate within its
                           Family's scope is not a Type.

TY-R4  LIFECYCLE           NO — declared locally by the
                           Family (FR-4); state never
                           classifies (FA-5).

TY-R5  ALLOCATION          NO — declaration replaces
                           allocation (TY-D5).

TY-R6  COMPATIBILITY       INTERPRETED — the Type layer
                           is where compatibility is
                           interpreted against the
                           declared Contract; the
                           declaration belongs to the
                           Object (OP-6); evaluation is
                           relationship concern (D-5 CP-1).
```

### TY-D8 — The Declared-Type Model `[RA: TY-8; AD-WS3 §6, restated]`

```text
On the TM-1 spine with FM-7's flat Family set:

  Registry Family     holder — declared scope, local
                      meaning, top classification layer
        │
  Registry Type       attribute — the declared record-
                      class differentiation (TY-D1),
                      carried by Objects, expressed by
                      the declared Contract (TY-D3),
                      load-bearing (TY-D9 below)
        │
  Registry Object     participant — declares its Type
                      (TY-D4), holds identity, authority,
                      evidence, lineage [RA: O-1]
```

### TY-D9 — The load-bearing refinement `[RA: TY-3 refinement, restated]`

The Type attribute is not inert metadata. It is semantically load-bearing:

```text
1. it is the class qualifier carried in every
   identity-bearing reference {ContractType, RecordId}
   (O-5);
2. it is the channel through which consumers interpret
   the Object (O-2);
3. it is the term against which compatibility is
   interpreted (D-5 CP-1).
```

---

## 3. Normative Type Rules

The rules the adopted doctrine yields at specification level:

### TR-1 — The declaration rule `[F]`, specifying TY-D4/TY-D5

```text
A participating Object declares exactly one Contract
(P-2). That declaration IS its Type. An Object's
Type is never assigned, inferred, computed from
behaviour, or derived from storage, location,
authority, or population (D-5 CR-1, CR-5).
```

### TR-2 — No Type structures `[F]`, specifying TY-D2

```text
The Registry architecture contains no Type registry,
no Type holder, no Type entity, no Type catalogue,
and no Type-level allocation mechanism. Any
implementation construct presenting itself as one is
an implementation projection, never taxonomy.
```

### TR-3 — The qualifier rule `[F]`, specifying TY-R1

```text
A Type label may appear in an identity-bearing
reference only as the class qualifier of the pair
{ContractType, RecordId} (O-5). A Type is never a
Record, never independently addressable as an
Object, and never a resolution target. Resolution
of references is substrate concern at use time
[RA: O-5].
```

### TR-4 — The differentiation rule `[F]`, specifying TY-R3

```text
Within a Family, two Objects may share a Type or
differ in Type; both postures are well-formed.
Across Families, Type labels have no meaning
independent of the Family scope they are read
within (TY-D1). A Type label compared across
Families without Family context is not
architecture-meaningful.
```

### TR-5 — The stability rule `[F]`, specifying TY-R4 + D-5 SR-5

```text
An Object's Type survives implementation change,
storage change, runtime change, and version
progression within its declared Contract. It changes
ONLY when the Object's declaration changes — a
governed, lineage-tracked mutation (RP-6), never a
silent reclassification.
```

### TR-6 — The compatibility-interpretation rule `[F]`, specifying TY-R6

```text
Compatibility semantics are interpreted against the
declared Contract at the Type layer (D-5 CP-1).
The Type layer owns the interpretation ROLE; it owns
no compatibility RULE. Rule selection → RA-API:4
(EP-7); between-object evaluation → RA-REL:3 (AB-7).
```

### TR-7 — The two-step candidate method `[F]`, specifying the classification instrument

```text
To classify any candidate term:

  Step 1  run the Family tests T-α/T-β/T-γ (D-6 FA-3,
          FM-2). A holder passes → Family candidate,
          evaluated under FC-1..FC-7.

  Step 2  a non-holder is a Type candidate ONLY IF it
          is an evidenced declared differentiation
          within one Family (TY-D1). Otherwise it is
          not a taxonomy term at all.

Failure at the Family level never implies Type
[RA: FM-2]; rejection as a Family never implies
acceptance as a Type.
```

---

## 4. Type Boundaries — What a Type is Not

```text
A Registry Type is NOT:                                [F]

  1. A HOLDER       — Types hold nothing; the Family
                      is the only holder (TA-2).
  2. A REGISTRY     — no type registry exists or may
                      be inferred (TR-2).
  3. AN ENTITY      — Types are not Records; they are
                      not Objects and cannot participate
                      (O-1; TR-3).
  4. AN INSTANCE    — "Instance" is rejected taxonomy
                      vocabulary (TY-D6).
  5. AN IDENTITY    — Types own no identity (TY-R1).
  6. A FAMILY       — a Family holds; a Type
                      differentiates (FA-3).
  7. AN ATTRIBUTE OF A FAMILY — Types are carried by
                      Objects, declared against Family
                      scope (TY-D1, TY-D2).
  8. A COMPATIBILITY RULE SOURCE — the Type layer
                      interprets compatibility; rules
                      live elsewhere (TR-6).
```

---

## 5. Interaction with Family and Object

```text
FAMILY → TYPE    the Family's declared scope (FC-2)
                 is the space within which the
                 Type is read (TY-D1). Family scope
                 and Object declaration together
                 determine both classification
                 results (TY-D5; D-5 CR-3).

TYPE → OBJECT    the Object declares its Type (TR-1)
                 and carries it (TY-D2). The
                 declaration is required (P-2) — an
                 Object with no declared Contract
                 cannot participate (O-2).

OBJECT → FAMILY  classification into the Family is
                 the same single act (TY-D5). The
                 Object's identity, authority,
                 evidence, and lineage are untouched
                 by classification [RA: RP-1..RP-6].
```

**Specified example posture** (per the WS-3 success condition, restated
`[RA: registry-type-model §12]`): *Persona* is a Family (holder, accepted
set); the Type under Personas is whatever record-class differentiations
persona Objects declare through their persona Contracts — no catalogue of
which is created here (AB-5); *Researcher* is a Registry Object in the
Personas Family declaring its persona Contract (its Type), with identity per
registry-identity and Authority per RP-3.

---

## 6. Consistency Statement

D-7 alters no adopted finding and creates no new doctrine:

```text
- TY-D1..TY-D9 restate TY-1..TY-8 (all ACCEPTED/ADOPTED
  at AD-WS3-TYPE-MODEL-01) — faithfully, with the WF-TY3
  honesty boundary preserved verbatim in substance.
- TR-1..TR-7 are specification-level rules derived from
  the adopted doctrine and D-5's CR/SR/CP rules — within
  the commission's SQ mandates (SQ-2/SQ-3/SQ-5).
- §4 boundaries are restatements and compositions of
  adopted positions — no new prohibitions invented.
- Routed concerns remain routed (AB-7): Type↔Contract
  co-extensivity (AD-WS3 §9), per-Family type catalogues
  (Domain declarations), compatibility rule selection
  (RA-API:4), reference resolution (RA-REL:3).
```

---

## 7. Acceptance Mapping

| Acceptance criterion | Contribution |
|---|---|
| AC-WS4-1 — no contradiction | §6 consistency statement; TY-D2/D8 aligned with FM-7 and D-5 TA-2 |
| AC-WS4-2 — coherent integrated model | TY-D8 on the TM-1/FM-7 spine |
| AC-WS4-3 — allocation mechanics | TY-D5 + TR-1 (declaration rule; mechanics in D-5 CR-1..CR-5) |
| AC-WS4-4 — stability rules | TR-5 + D-5 SR-1..SR-6 |
| AC-WS4-5 — vocabulary normalisation | TR-3/VC-3 ContractType canon; TR-4 cross-Family label rule |
| AC-WS4-6 — compatibility placement | TY-R6 + TR-6 + D-5 CP-1..CP-3 |
| AC-WS4-7 — authority boundaries explicit | AB-3/AB-5/AB-7 honoured throughout (§6) |
| AC-WS4-8 — suitable for closure review | Self-contained Type doctrine with provenance; reader contract satisfied (D-5 §10) |

---

```text
END OF ARTEFACT — registry-type-v1.md

Status:               SUBMITTED
Next authority event: WS-4 Registry Taxonomy Specification Submission
```
