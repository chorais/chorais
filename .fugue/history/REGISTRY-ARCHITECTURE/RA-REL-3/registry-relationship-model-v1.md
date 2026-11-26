# Registry Relationship Model — v1

```text
Artefact:     D-8 — registry-relationship-model-v1.md
Programme:    REGISTRY-ARCHITECTURE
Tranche:      RA-REL:3 — Registry Relationships
Work stream:  Whole-tranche (commissioned directly by TRANCHE COMMISSION RA-REL:3 §13)
Status:       SUBMITTED
Date:         2026-11-25
Executor:     ZED
Tech Lead:    Authority
Inputs:       TRANCHE COMMISSION RA-REL:3
              AD-RA-TAX-2-CLOSURE-01
              AD-WS1-TAXONOMY-FOUNDATIONS-01 / AD-WS2-FAMILY-MODEL-01 / AD-WS3-TYPE-MODEL-01
              TM-1 (ADOPTED) / FM-7 (ADOPTED) / TY-8 (ADOPTED)
              registry-core-v1.md / registry-object-v1.md / registry-identity-v1.md
              registry-taxonomy-v1.md (D-5) / registry-family-v1.md (D-6) / registry-type-v1.md (D-7)
              registry-architecture-corpus-review-v1.md
Authority-recorded deferrals: CRI-1 (Registry Locality & Resolution), CRI-2 (Lattice Validation) — RECORDED, DEFERRED (commission §11)
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA]` | Restates ratified RA-CORE:1 / RA-TAX:2 doctrine. Cited, not re-derived (R-REL pattern per R-TAX-3) |
| `[R]` | Recovered corpus finding from the Authoritative Input Set v1 (Recover Once, Reuse Many Times) |
| `[F]` | New formalisation of RA-REL:3 — requires Authority review acceptance |
| `[E]` | Direct corpus evidence citation |
| `[O]` | Open item / routed concern — recorded, not resolved here |

---

## 1. Purpose and Settled Position

RA-CORE:1 established what participates: the Registry Object, holding
identity, Contract, Authority, Evidence, Lineage, and declared
attributes `[RA: registry-object-v1 RP-1..RP-6]`.

RA-TAX:2 established how participation is classified: Families hold,
Types differentiate (as declared attributes), Objects participate,
Domains own `[RA: TM-1, FM-7, TY-8, TP-1..TP-9]`.

RA-REL:3 establishes how participation connects. This document (D-8)
answers commission questions RQ-1, RQ-2, RQ-6 and resolves the carried
matter G-7 (cross-family reference semantics). The companion documents
D-9 (reference/addressability/resolution) and D-10 (advertisement)
complete the tranche.

The following are treated as settled and are not reopened:

```text
TM-1    Ownership axis orthogonal to classification
FM-7    Family = structural holder; flat; open by declaration
TY-8    Type = declared attribute, expressed by Contract
        Instance is not a taxonomy concept
TP-1..TP-9  Established principles, including:
        only Families hold; Objects participate;
        classification solely by declared meaning;
        implementation, topology, lifecycle and authority
        never classify
O-5     References are identity-bearing {ContractType, RecordId}
I-4/I-5 Identity / Locator / Discovery distinct; Address →
        Reference → Record
```

---

## 2. Evidence Survey

### 2.1 Negative evidence (what the corpus does not contain) `[E]`

The corpus review and the ratified Core/Taxonomy specifications contain:

```text
No relationship record class.
No relationship registry or edge table.
No relationship identity scheme.
No relationship lifecycle state set.
No first-class "link" artefact anywhere in the estate.
```

The sutarti claim envelope — the only cross-instance participation
projection in evidence — carries the participating Object's own fields
(identity, version, instance, rank, capabilities, privacy, metadata)
plus a claim hash and signature. It projects *the Object*, not
connections between Objects `[E: registry-object-v1 §4]`.

DistributedRegistryTier peer-hash convergence is federation mechanics —
concern state propagation, not object connection — and is routed to
RA-FED:5 `[RA: RD-2 routing; commission §4]`.

### 2.2 Positive evidence (what the corpus does contain) `[E]`

Connection-shaped material exists in exactly four places:

```text
1. O-5 references      {ContractType, RecordId} — identity-only,
                       persisted between Objects. Four distinct
                       classes: identity references, locator
                       references, registry references, discovery
                       expressions. Not interchangeable.
                       [RA: registry-object-v1 O-5; R: RD-4]

2. I-5 chain           Address → Reference → Record. Meaning
                       attaches to Records and their Contracts,
                       never to Addresses or Locators.
                       [RA: registry-identity-v1 I-5]

3. Lineage/provenance  Object-carried chains (RP-4/RP-5). The
                       relationship between a Record and its
                       prior version is recorded ON the Record,
                       not as a separate edge artefact.
                       [RA: registry-object-v1 RP-4, RP-5]

4. Claim envelope      participation projection carrying the
                       Object's own declared state across
                       instance boundaries. [E: registry-object-v1 §4]
```

### 2.3 Reading

The evidence pattern parallels the Type-layer finding of WS-3: the
estate connects Objects through declarations carried BY Objects, not
through a separate structural tier of connection entities.

---

## 3. RL-1 — Definition of a Registry Relationship `[F]`, answering RQ-1

```text
A Registry Relationship is the interpreted connection fact
established when a Registry Object declares a Reference to
another Registry Object, Family, or Domain, with meaning
read in the declaring Object's Contract context.

A relationship is not stored. It is not an entity. It has
no identity, no lifecycle, and no authority of its own.

What exists are:

  1. The declared Reference      the connection primitive,
                                 persisted by the declaring
                                 Object (O-5).
  2. The interpretation          the connection fact, arising
                                 when the Reference is read
                                 in the declaring Contract's
                                 context.
```

**Rationale.** This is the only definition the evidence supports. The
corpus contains references carried by Objects and nothing else; any
stronger definition (stored edges, relationship entities) would be
invention. The definition is deliberately symmetrical with TY-8: as
Types are declared attributes carried by Objects, Relationships are
declared references carried by Objects. In both cases the Registry's
structure is expressed through what Objects declare about themselves.

### RL-1a — Consequences `[F]`

```text
RL-1a-1  A relationship exists only where a Reference is declared.
         No declaration, no relationship.

RL-1a-2  A relationship has no independent existence from its
         declaring Object. Deleting or superseding the declaring
         Object removes the declaration; the Reference is
         object-carried state (RP-1..RP-6 participation model).

RL-1a-3  A relationship is directed. The Reference names a
         source implicitly (its carrying Object) and a target
         explicitly (ContractType, RecordId). No undirected
         edge concept is evidenced.

RL-1a-4  The interpretation of a relationship belongs to the
         declaring Contract's context. The Registry classifies
         connections; it does not dictate their meaning.
         Consistent with TP-5 (classification by declared
         meaning) and RD-2 (locators/references carry no
         meaning of their own).
```

---

## 4. RL-2 — Relationship versus Registry Object `[F]`, answering RQ-2

Commission RQ-2 asks whether a relationship is a Registry Object or a
distinct concept. The evidence answer is: **neither, as posed**.

```text
RL-2-1  A relationship is NOT a Registry Object.
        [F] from evidence survey §2.1

        An Object requires identity (RP-1), a Contract
        declaration (RP-2), an Authority (RP-3), Evidence
        (RP-4) and Lineage (RP-5). No corpus artefact carries
        these as a connection. Fabricating a relationship
        Object would introduce an entity class with no
        evidence, no issuance story, and no holding Family
        (see RL-2-3).

RL-2-2  A relationship is NOT a distinct entity either.
        [F] from evidence survey §2.2

        Every connection fact in evidence arises from a
        declared Reference (O-5) plus interpretation. There is
        no residual connection concept requiring its own
        entity.

RL-2-3  RELATIONSHIP DOCTRINE is a distinct concern.
        [F]

        The word "relationship" names a doctrine of this
        tranche — how declared references are formed,
        interpreted, validated, resolved and advertised
        around — not a kind of thing that exists in the
        Registry. The tranche produces relationship doctrine;
        the Registry produces no relationship records.

        Consistency note: this mirrors the TY-2 outcome
        (Types are carried by Objects, not modelled as a
        structural layer) and the FM-5 outcome (no grouping
        layer above Family). The estate's recurring shape is
        minimal: structure lives in Families; everything
        Objects declare lives on Objects.
```

**Dispositions affected.** This answers RQ-2 (relationship is neither
Object nor distinct entity; it is interpreted connection fact, and
relationship doctrine is the tranche's product). RM-B (first-class
relationship records) is rejected on this basis — see §5.

---

## 5. Candidate Relationship Models `[F]`, commission §8

### RM-A — Reference Model

```text
Relationships exist only as references.
```

**Assessment.** Supported by the full evidence survey (§2). Every
connection fact in the estate is a declared Reference interpreted in
context. Requires refinement only: RM-A as stated could be read as
"relationship ≡ reference, wholesale". The correct refinement is
RL-1's two-layer reading — the Reference is the connection *primitive*;
the relationship is the *interpreted fact* arising from it. With that
refinement, RM-A is the evidenced model.

### RM-B — Object Relationship Model

```text
Relationships are first-class records.
```

**Assessment.** REJECTED. No corpus evidence of relationship records
(§2.1). Would require a relationship record class, a holding Family
(under TP-1 only Families hold — none exists, none evidenced), a
relationship identity scheme (none evidenced), and relationship
lifecycle states (none evidenced). Every requirement would be
invention. Also generates the advertisement regress noted in D-10 §2:
records must be held, and a self-referential holding problem follows.

### RM-C — Hybrid Model

```text
Relationships and references coexist.
```

**Assessment.** REJECTED. The hybrid requires at least one evidenced
connection fact that a declared Reference cannot express. The evidence
survey found none: lineage (RP-4/RP-5) is object-carried; participation
projection (claim envelope) is object-carried; addressing (I-5) passes
through References. There is nothing for the "relationship record" half
of the hybrid to hold.

### RM-D — Alternative Models

**Assessment.** No alternative model is supported by evidence. The only
connection-shaped material outside O-5 is federation mechanics
(peer-hash convergence), which is topology/propagation doctrine routed
to RA-FED:5, and the addressability boundary (I-6), which is a role,
not a connection entity.

### RL-M — Recommended Model: the Declared-Reference Model `[F]`

```text
RLM-1    The Registry's connection primitive is the declared,
         identity-bearing Reference (O-5) and its sibling
         reference classes (identity, locator, registry,
         discovery expressions).

RLM-2    A relationship is the interpreted connection fact
         arising from a declared Reference read in the
         declaring Contract's context (RL-1).

RLM-3    Relationship doctrine governs the formation,
         interpretation, validation, resolution and
         advertisement of declared references. It creates
         no records.

RLM-4    Classification and connection are orthogonal:
         a Reference classifies nothing and a Family/Type
         assignment connects nothing. References carry
         {ContractType, RecordId} — never family membership,
         never meaning, never authority (RD-2, RD-4).
```

---

## 6. RL-3 — Relationship Topology `[F]`, answering RQ-6

Each commissioned topology form is dispositioned against the evidence.

| Form | Disposition | Basis |
|---|---|---|
| Object → Object | **SUPPORTED** `[F]` | The evidenced case. Identity references `{ContractType, RecordId}` between Records (O-5; I-5 chain). Full semantics in D-9. |
| Object → Family | **SUPPORTED — as registry addressing, not relationship** `[F]` | Registry references are a distinct O-5 class: an Object addresses the Family that holds a class of Records. Families are addressed as registries, not as Records — Families hold; they do not participate (TP-1, TP-3). This is addressing doctrine (D-9), not an Object-to-entity relationship. |
| Object → Domain | **PARTIALLY SUPPORTED — routed** `[F]` | Discovery expressions and the advertisement surface give Objects/Families a Domain-facing expression channel (AI-23, FM-4). But Domain-level semantics — how meaning and authority face across Domains — are inter-Domain concerns. The connection mechanics route to RA-FED:5 (commission §4: no federation in RA-REL:3). |
| Family → Family | **REJECTED** `[F]` | No mechanism evidenced. Families hold; they do not declare references (RL-2-2: only Objects declare). Where two Families' contents relate, the relation is expressed Object → Object across Families — which §7 disposes as permitted by default (G-7). A Family-to-Family edge would be an un-evidenced grouping-layer analogue (cf. FM-5: no grouping above Family). |
| Domain → Domain | **ROUTED to RA-FED:5** `[F]` | Inter-Domain relationship is federation semantics by definition: distinct ownership and authority boundaries facing one another. RA-REL:3 defines no cross-Domain connection doctrine; it records only that Domains face each other through advertisement (D-10) and federation (RA-FED:5). |

---

## 7. RL-4 — Relationship Responsibilities `[F]`

```text
Concern             Allocated to          Basis
─────────────────────────────────────────────────────────
Connection          Declaring Object      References are
  (formation)       (carried state)       object-carried (O-5,
                                          RP-1..RP-6) [RA+F]

Interpretation      Declaring Object's    Meaning attaches to
                    Contract context      Records and Contracts,
                                          never addresses/
                                          locators [RA: I-5]

Identification      The Reference         {ContractType,
                                          RecordId}; identity-
                                          only (RD-4) [RA]

Resolution          Resolution substrate  At use time; a
                    at use time           separate concern
                                          [RA: O-5; D-9]

Validation          Reference validation  ContractType match
                    rule (G-7, §8)        at resolution [F]

Compatibility       Evaluated as          Use-time, reference-
                    relationship (§9)     context evaluation;
                                          rule content →
                                          RA-API:4 [F+routing]

Advertisement       Owning Domain         By declaration,
                    declaration           not record (D-10) [F]

Connection meaning  NOT centrally owned   No meaning registry;
                                          TP-5/RD-2 [RA]
Lifecycle of the    Inherited from the    A relationship has
connection          declaring Object      none of its own [F]
```

**Overlap removal.** None of these responsibilities overlap Domain
(ownership), Type (differentiation of declared record-class), Topology
(where things are), or Federation (how estates propagate). Ownership
questions about referenced content remain with the target Record's
Authority (RP-3); a Reference transfers no authority `[F]`, consistent
with RD-2 and RD-8/RD-9 (no meaning mirroring, no ownership transfer).

---

## 8. RL-5 — Cross-Family Relationships: G-7 Resolved `[F]`, answering RQ-7

The carried matter G-7 ("cross-family reference semantics" — open in
registry-identity-v1 §7, routed to RA-REL:3) is resolved as follows.

```text
RL-5-1  Cross-family references are PERMITTED BY DEFAULT.
        [F]

        The taxonomy imposes no barrier between Families,
        because References do not carry family membership.
        A Reference carries {ContractType, RecordId}
        (RD-4); classification of the target is determined
        by the target's own declared meaning (CR-1..CR-5,
        TP-5). Connection and classification are orthogonal
        axes (RLM-4). There is no evidence of, and no
        doctrine requiring, a family-scoping constraint on
        references.

RL-5-2  The validation rule for a resolved reference is
        Contract-type matching.
        [F]

        A resolved Reference is valid when the target
        Record's declared Contract satisfies the
        Reference's ContractType (cf. a type check across
        a reference). Validation failure is loud and typed
        (G-1 posture [RA: G-1]).

RL-5-3  References land in Families naturally, without
        addressing Families.
        [F]

        Because ContractType corresponds to the target's
        declared record-class, and record-class determines
        Family membership (FM-7; CR-1..CR-5), a valid
        reference necessarily resolves into the Family
        whose scope covers the target's declared class.
        No reference ever names a Family for validation
        purposes; the Family is an outcome of correct
        resolution, not an input to it.

RL-5-4  Cross-family references imply no ownership change
        and no meaning mirroring.
        [F]

        The target Record remains owned by its own
        Authority (RP-3); the declaring Object gains no
        authority over it (RD-2, RD-8, RD-9). A Persona
        referencing a Cluster does not own the Cluster and
        does not re-define what Cluster means.
```

**Worked reading.** A Persona (`personas/analyst@1.0.0`) declaring an
identity reference to a Cluster (`clusters/prod-cluster@2.1.0`) is
permitted by default; on resolution, the validator checks that the
Cluster's declared Contract satisfies the reference's ContractType;
the resolved Record participates in the Clusters Family by its own
declared classification. Nothing in the exchange reclassifies, re-owns,
or re-means either Record.

**Destination note.** G-7's taxonomy-side treatment (RA-TAX:2) and this
relationship-side resolution together discharge the carried matter. The
API-side mechanics of validation (error classes, check ordering)
remain RA-API:4 `[O]`.

---

## 9. RL-6 — Compatibility Evaluation: RQ-9 `[F]`

RA-TAX:2 fixed compatibility placement (TY-7, CP-1..CP-3):

```text
Declared     at Object
Interpreted  at Type
Evaluated    as Relationship
```

The relationship-side meaning of "Evaluated" is determined here:

```text
RL-6-1  Compatibility evaluation is a USE-TIME,
        REFERENCE-CONTEXT ACT.
        [F]

        Evaluation occurs when a declared Reference is
        resolved and used — never as stored relationship
        state, never as registry-wide precomputation, never
        at classification time.

RL-6-2  The evaluation is performed against the TARGET's
        declared compatibility policy (OP-6 [RA]),
        interpreted through the target's declared Contract
        (TY-3 [RA]), in the context of the REFERENCING
        side's requirements as expressed by its own
        declared Contract and the Reference's ContractType.

RL-6-3  The ACT of evaluation belongs to relationship
        doctrine (this tranche). The RULES of evaluation
        belong to RA-API:4, under EP-7 as carried by
        CP-3 [RA].
        [F + routing]

        RA-REL:3 specifies where evaluation happens and
        what it reads; it selects no rule content.
```

**Discharges AC-REL-6** (compatibility evaluation posture allocated or
routed): allocated as use-time reference-context evaluation; rule
selection routed to RA-API:4.

---

## 10. Authority Hypotheses — Outcomes `[F]`, commission §6

| Hypothesis | Outcome | Basis |
|---|---|---|
| RH-1 Reference identifies participation | **SUPPORTED, refined** | References identify `{ContractType, RecordId}` (O-5). Refinement: a Reference identifies its target; participation remains a property of the Record itself (P-1..P-6). The Reference is the identifier of connection, not the carrier of participation. |
| RH-2 Relationships connect Objects rather than Families | **SUPPORTED** | Object→Object is the sole evidenced relationship form (§6). Object→Family exists only as registry addressing; Family→Family rejected. |
| RH-3 Relationship semantics are independent of implementation | **SUPPORTED** | RL-1..RL-6 contain no implementation, storage, runtime or language commitment (cf. IP-8, SR-series stability posture). References survive implementation migration because they are identity-bearing (IP-4, IP-8) and object-carried. |
| RH-4 Resolution and location remain separate | **SUPPORTED** | I-4 (Identity/Locator/Discovery distinct), IP-4 (location-independent identity), O-5 (resolution by substrate at use time). Full treatment in D-9. |
| RH-5 Advertisement is relationship doctrine, not taxonomy doctrine | **PARTIALLY CONFIRMED** | The advertisement *requirement and minimum content* are already taxonomy doctrine (FM-4, A-1..A-4 — adopted in RA-TAX:2). The advertisement *model* — its ontological status, participation, identity and routing — is relationship doctrine and is determined in D-10. |

Per commission §6, no hypothesis was assumed; each is dispositioned
above against evidence.

---

## 11. Boundaries — What Relationship Doctrine Is Not `[F]`

```text
RL-B1  Relationship doctrine creates no records. No
       relationship record class exists; none may be
       inferred from this specification.

RL-B2  Relationship doctrine creates no Family. No
       "Relationships" Family exists or is proposed;
       Family creation remains a Domain declaration
       under FC-1..FC-7 [RA: FM-7].

RL-B3  Relationship doctrine defines no federation
       protocol, propagation rule, or convergence
       mechanism. Inter-Domain and cross-estate
       connection route to RA-FED:5 (§6, Domain→Domain).

RL-B4  Relationship doctrine defines no API contract,
       transport, or resolution protocol. Resolution is
       specified as a use-time substrate responsibility
       (D-9); its mechanics route to RA-API:4.

RL-B5  Relationship doctrine selects no compatibility
       rule content (§9; RA-API:4).

RL-B6  Relationship doctrine does not classify. No
       reference, relationship, or connection state ever
       determines Family or Type (TP-5..TP-9).

RL-B7  Relationship doctrine does not reopen TM-1, FM-7
       or TY-8 (commission §4).
```

---

## 12. Acceptance Mapping

| Criterion | Satisfied by |
|---|---|
| AC-REL-1 formal relationship definition | §3 (RL-1, RL-1a) |
| AC-REL-2 reference semantics determined | D-9 in full (O-5 restated + RF-series) |
| AC-REL-3 resolution semantics determined | D-9 (resolution position), within federation non-scope |
| AC-REL-4 cross-family semantics dispositioned | §8 (RL-5-1..RL-5-4) — G-7 resolved |
| AC-REL-5 advertisement position determined | D-10 (advertisement = Declaration; G-8 resolved) |
| AC-REL-6 compatibility posture allocated or routed | §9 (RL-6-1..RL-6-3) |
| AC-REL-7 consistency with Core / TM-1 / FM-7 / TY-8 | §1 settled inputs; §11 boundaries; no settled doctrine re-derived or altered |
| AC-REL-8 basis for RA-API:4 | §9 rule-selection routing; D-9 resolution substrate; no further foundational relationship work required |

## 13. Carried and Routed Items `[O]`

| Item | Status | Destination |
|---|---|---|
| API-side validation mechanics for RL-5-2 (error classes, check ordering) | Open — relationship-side rule fixed; mechanics not | RA-API:4 |
| Compatibility rule content (RL-6-3) | Routed (CP-3, EP-7) | RA-API:4 |
| Inter-Domain connection semantics (§6 Domain→Domain) | Routed | RA-FED:5 |
| Cross-estate resolution, propagation, convergence | Routed (commission §4) | RA-FED:5 |
| CRI-1 Registry Locality & Resolution | RECORDED, DEFERRED (commission §11) | Closure reconciliation framework |
| CRI-2 Lattice Validation | RECORDED, DEFERRED (commission §11) | Closure reconciliation framework |
| Relationship doctrine vs any future evidenced connection entity | Reopen condition: evidence of a connection fact not expressible as a declared Reference + interpretation | Future authority |

Findings herein remain compatible with future evaluation of CRI-1 and
CRI-2: resolution is specified as a use-time substrate responsibility
without presupposing any locality model, and no finding depends on a
particular Lattice structure.

---

```text
END OF ARTEFACT

────────────────────────────────────────────
Status:                  SUBMITTED
Tranche:                 RA-REL:3 — Registry Relationships
Programme:               REGISTRY-ARCHITECTURE
Next authority event:    RA-REL:3 Submission Review
Companion deliverables:  D-9 registry-reference-model-v1.md
                         D-10 registry-advertisement-model-v1.md
────────────────────────────────────────────
```
