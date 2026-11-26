# Registry Capability Model — v1

```text
Artefact:     D-11 — registry-capability-model-v1.md
Programme:    REGISTRY-ARCHITECTURE
Tranche:      RA-API:4 — Registry API Architecture
Work stream:  Whole-tranche (commissioned directly by TRANCHE COMMISSION RA-API:4 §14)
Status:       SUBMITTED
Date:         2026-11-25
Executor:     ZED
Tech Lead:    Authority
Inputs:       TRANCHE COMMISSION RA-API:4
              AD-RA-REL-3-CLOSURE-01 / AD-RA-TAX-2-CLOSURE-01 / AD-RA-CORE-1-CLOSURE-01
              TM-1 (ADOPTED) / FM-7 (ADOPTED) / TY-8 (ADOPTED)
              RL-M (ADOPTED) / RF-2 (ADOPTED) / AD-1 (ADOPTED)
              registry-core-v1.md / registry-object-v1.md / registry-identity-v1.md
              registry-taxonomy-v1.md (D-5, CP-1..CP-3) / registry-type-v1.md (D-7)
              registry-relationship-model-v1.md (D-8) / registry-reference-model-v1.md (D-9)
              registry-advertisement-model-v1.md (D-10)
              registry-architecture-corpus-review-v1.md (T-8, G-9, G-11, RD-9)
Authority-recorded deferrals: CRI-1 (Registry Locality & Resolution), CRI-2 (Lattice Validation) — RECORDED, DEFERRED (commission §11)
Routed concerns landing in this tranche: G-9 (discovery-expression grammar), G-11 (Capability/Plugin/ADR-0006/sutarti compatibility interaction), CP-3 rule-content routing, T-8 rule selection
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA]` | Restates ratified RA-CORE:1 / RA-TAX:2 / RA-REL:3 doctrine. Cited, not re-derived |
| `[R]` | Recovered corpus finding from the Authoritative Input Set v1 |
| `[F]` | New formalisation of RA-API:4 — requires Authority review acceptance |
| `[E]` | Direct corpus evidence citation |
| `[O]` | Open item / routed concern |

---

## 1. Purpose and Settled Position

RA-API:4 determines how participation is **exercised**. The governing
question (commission §3):

```text
What declarations must every Registry implementation be able
to understand, validate, honour and exercise?
```

The working hypothesis under validation is **Shape C — Declaration and
Validation Contract** (commission §2). This document (D-11) answers
AQ-1 (what a capability is), AQ-2 (how capabilities are declared), AQ-6
(provider architecture), evaluates the candidate API models (AM-A..AM-D),
and reports the authority-hypothesis outcomes. D-12 resolves the
compatibility rule concern (AQ-4); D-13 specifies invocation and the
discovery boundary (AQ-5, AQ-7, AQ-8).

Settled inputs, not reopened `[RA]`:

```text
TM-1    Domains own; classification orthogonal
FM-7    Families hold; Providers and Capabilities are
        accepted Families (WS-2 accepted set)
TY-8    Type = declared attribute, expressed by Contract;
        ContractType is the sole Type-layer token
RL-M    Connection primitive = Declared Reference; a
        relationship is the interpreted connection fact
RF-2    RecordId is version-pinned; version-agnostic
        selection is Discovery, not Reference
AD-1    Advertisement = Declaration by the Owning Domain
C-1     Every Record possesses Meaning by declaring the
        Contract it satisfies (clause 2)
C-7     Governance contract: G-1 loud typed failure,
        G-2 fail-closed, G-3 availability may degrade,
        G-4 evidence-true, G-5 trust at use
OP-5    Capability advertisement — declared capabilities
        of the Object for consumer selection
OP-6    Compatibility policy — declared compatibility
        semantics
CP-1..CP-3  Compatibility placement: Declared at Object,
        Interpreted at Type, Evaluated as Relationship;
        rule content routed to RA-API:4
RL-5-2  Reference validation = ContractType match at
        resolution
RL-6    Compatibility evaluation = use-time,
        reference-context act
```

---

## 2. Evidence Survey

### 2.1 Capability-shaped signals `[E]`

```text
1. OP-5                "Capability advertisement — declared
                       capabilities of the Object for consumer
                       selection." Grounded in the sutarti claim
                       envelope, whose fields include capabilities
                       alongside authoritative_rank, privacy and
                       metadata. [RA: registry-object-v1 §2.2;
                       E: §4]

2. Accepted Families   Providers and Capabilities both passed
                       FC-1..FC-7 and are in the accepted Family
                       set; the corpus "Provider Registry" and
                       "Capability Registry" entries were MERGED
                       into them (WS-2 disposition ledger).
                       [RA: FM-7; D-6 §7]

3. RD-8 dual sense     The intra-instance family senses included
                       "Provider / Capability" — the taxonomy
                       disambiguation was completed by RA-TAX:2:
                       they are Families holding record-classes,
                       not ownership senses. [R: RD-8; RA: FM-7]

4. Plugin positions    Historical plugin-architecture records:
                       "registry access = recognised exposure
                       mechanism, all positions OPEN." Plugins
                       were REJECTED as a Family in the WS-2
                       inventory. [E: corpus review §2.4]

5. ADR-0102            Capability-vs-Plugin compatibility
                       interaction open per ADR-0102 (×3
                       reaffirmation of deprecation semantics).
                       [E: T-8, G-11]

6. ADR-0006 / sutarti  Canonical CompatibilityPolicy (de facto
   rule                authoritative) vs sutarti same-major/
                       minor≥ rule — the T-8 divergence; rule
                       content routed here (CP-3). [E: T-8]

7. Precedence order    stdlib→plugins→workspace→scena carrier
                       precedence is implementation-observed.
                       [E: corpus review §2.6]
```

### 2.2 Reading

The estate already declares capabilities on Objects (OP-5), holds
capability records in a Family, and carries provider semantics in the
claim envelope. No capability *service*, *endpoint*, or *protocol*
exists anywhere in the corpus. This is the same signature that produced
TY-8 and RL-M: the declaration is the architecture; the machinery is
implementation.

---

## 3. CAP-1 — Definition of a Capability `[F]`, answering AQ-1

```text
A Registry Capability is a declared property of a
Registry Object, advertised by that Object for
consumer selection, describing something the Object
declares itself able to do, provide, or honour.

The word "capability" names two related but distinct
things, and this specification fixes both:

  1. The capability DECLARATION — object-carried
     declared state (OP-5), analogous to the Type
     attribute (TY-8) and the Reference (O-5). It has
     no existence independent of its declaring Object.

  2. The capability RECORD — a Registry Object
     participating in the Capabilities Family (FM-7
     accepted set), holding the identity, Contract,
     Authority, Evidence and Lineage of a capability
     as a first-class record where a Domain declares
     one.

Every capability record is a capability. A capability
declaration exists wherever an Object declares one;
it becomes a record only where the owning Domain has
declared the Capabilities Family and issued records
into it.
```

### CAP-1a — Consequences `[F]`

```text
CAP-1a-1  A capability declaration is not an entity. It has
          no identity, lifecycle or participation of its
          own — the same settled shape as Type (TY-8) and
          Relationship (RL-M). The Registry's structure
          lives in Families; what Objects declare lives on
          Objects.

CAP-1a-2  A capability record IS an entity — a Registry
          Object with full participant properties
          (RP-1..RP-6), held by the Capabilities Family
          where declared. It may be referenced via
          {ContractType, RecordId} like any Record (O-5).

CAP-1a-3  Capabilities are not invoked. What is invoked is
          the declaring Object's exercised capability — the
          invocation acts on the Object through its
          resolved, validated declared state (D-13). "The
          capability is invoked" is consumer shorthand for
          "the Object is exercised through a declared
          capability it advertises."

CAP-1a-4  Capabilities classify nothing. Capability
          declaration never determines Family or Type
          (TP-5..TP-9); classification is the single
          Contract declaration (CR-1..CR-5). A capability
          is exercise-facing; a Contract is meaning-facing.

CAP-1a-5  Capability semantics are read in the declaring
          Object's Contract context — the same
          interpretation rule as Relationship (RL-1) and
          Compatibility (CP-1). The Registry selects
          capabilities; it does not author their meaning.
```

---

## 4. CAP-2 — Capability, Provider, Plugin, Contract `[F]`, completing AQ-1

### CAP-2-1 — Provider `[F]`, answering AQ-6

```text
A Provider is a Registry Object.

  AH-2 is tested and SUPPORTED. Providers is an
  accepted Family (FM-7); a provider record is a
  participating Object with full participant
  properties, referable via {ContractType, RecordId}.

  Provider SEMANTICS — what makes a provider a
  provider rather than any other record — are
  declared by the provider's own Contract and
  attributes, including its capability declarations
  (OP-5). The claim envelope's authoritative_rank
  field is an implementation-observed projection of
  provider standing; it is Implementation-class and
  is not elevated to architecture.

  A Provider is NOT a capability carrier as a
  distinct architectural role: a provider carries
  capabilities exactly as every Object does — by
  declaring them (OP-5). "Provider" names a
  record-class whose declared meaning includes
  providing; it adds no second declaration channel.

  A Provider is NOT an advertisement surface:
  advertisement is Family-level declaration by the
  Owning Domain (AD-1). Object-level capability
  advertisement (OP-5) and Family-level advertisement
  (FM-4) are distinct declaration acts by distinct
  actors with distinct content. Vocabulary collision
  risk is recorded and resolved: OP-5 is capability
  advertisement; FM-4/AD-1 is Family advertisement;
  they are never conflated.
```

### CAP-2-2 — Plugin `[F]`

```text
A Plugin is implementation-class vocabulary.

  Plugins were rejected as a Family (WS-2 inventory);
  the historical record holds only that registry
  access is a recognised exposure mechanism with all
  plugin-architecture positions OPEN.

  Architecturally, a plugin is one realisation of a
  capability carrier — an implementation fact about
  HOW a declared capability is exercised, never a
  Registry concept. An implementation may expose
  Objects' declared capabilities through plugins;
  the architecture sees only the declarations.

  The carrier precedence stdlib→plugins→workspace→
  scena is implementation-observed ordering, not
  architecture.

  Consequence for ADR-0102 (resolved with G-11 in
  D-12): capability-vs-plugin compatibility is not a
  second compatibility doctrine. Plugin versioning
  and deprecation remain implementation posture,
  consistent with ADR-0102's reaffirmed deprecation
  semantics, except where an implementation surfaces
  them through the declared compatibility policy
  (OP-6) — at which point they are evaluated by the
  one compatibility framework (D-12 CMP-2).
```

### CAP-2-3 — Capability versus Contract `[F]`

```text
The Contract and the capability declaration are both
object-carried declarations, and they are distinct:

  Contract (RP-2)   the meaning declaration — what the
                    Object IS, read as its Type (TY-D3).
                    Exactly one per Object (P-2).

  Capability (OP-5) the exercise declaration — what the
                    Object declares itself able to do,
                    for consumer selection. Possibly
                    many per Object.

A capability's validity is always read against the
Contract context: a declared capability is meaningful
only as an exercise of what the Object's declared
record-class means. A capability cannot widen the
Contract — declaring a capability never re-means the
Object, never reclassifies it, and never transfers
authority (RD-2, RD-8, RD-9; TP-5..TP-9).
```

---

## 5. CAP-3 — Capability Declaration Model `[F]`, answering AQ-2

| Model | Disposition | Basis |
|---|---|---|
| **Object-carried** | **SUPPORTED** `[F]` | The evidenced channel. OP-5 is object-carried declared state; the claim envelope realises it in projection. Consistent with the settled pattern (Type, Reference, Lineage all object-carried). |
| **Provider-carried** | **SUPPORTED — as a special case of object-carried** `[F]` | Providers are Objects (CAP-2-1); a provider's capabilities are its own OP-5 declarations. No second channel exists or is needed. |
| **Contract-carried** | **REJECTED as the sole channel** `[F]` | The Contract is the Type expression channel (TY-D3); loading exercise declarations into it would collapse the meaning/exercise distinction (CAP-2-3) and reopen the recorded Type↔Contract honesty boundary without evidence. A capability record's own Contract may of course declare what the capability record means — that is record meaning, not the declaration channel for an Object's capabilities. |
| **Advertisement-carried** | **REJECTED** `[F]` | Advertisement is the Owning Domain's Family-level declaration (AD-1, FM-4 A-1..A-4). Capabilities are Object-level declarations (OP-5). Routing capability advertisement through Family advertisement would misplace the declaring actor and conflate the two declaration acts. |

**Determination:** capability declaration is object-carried (OP-5);
providers declare as Objects; capability records exist as Family-held
Records where a Domain declares them. `[F]`

---

## 6. Candidate API Models `[F]`, commission §9

### AM-A — Transport Contract

```text
API as endpoint and protocol.
```

**Assessment.** REJECTED, and outside the commission's opening
position (§2: not a transport tranche). No transport, endpoint or
protocol concept exists in the ratified architecture. RD-9: "Fabric
routes. Fabric does not decide." Routing is not deciding; a transport
contract would have the fabric decide.

### AM-B — Behaviour Contract

```text
API as operations and actions.
```

**Assessment.** PARTIALLY SUPPORTED, absorbed. Invocation expectations
are behavioural (D-13), but the behaviour is *declared* — expectations,
preconditions, outcomes and failure classes are declarations read from
declared state, not an operations catalogue minted by the Registry.
AM-B alone would imply an operations registry, which no evidence
supports.

### AM-C — Declaration Contract

```text
API as declaration, validation and invocation expectations.
```

**Assessment.** SUPPORTED. This is Shape C, and the full evidence
survey confirms it: every exercise-facing concept in the estate
(capability OP-5, compatibility OP-6, privacy OP-4, policy,
references) is a declaration on an Object, validated at use against
declared state under the governance contract (C-7). The three prior
tranches each resolved to the same shape — Types are declared
attributes; Relationships are declared references; Advertisement is
declaration. RA-API:4 resolves the same way: **the API is the set of
declarations every implementation must understand, validate, honour
and exercise.**

### AM-D — Hybrid Models

**Assessment.** REJECTED beyond the AM-B absorption. No evidenced
connection fact requires a transport or operations layer alongside
declarations.

### AP-M — Recommended Model: the Declaration Contract Model `[F]`

```text
AP-M-1  The Registry API is the declared contract surface:
        the set of declaration kinds every conformant
        implementation must understand, validate, honour
        and exercise.

AP-M-2  The declaration kinds, as established across the
        programme:
          Identity declaration     (RP-1, I-3)
          Contract declaration     (RP-2 — the Type)
          Authority declaration    (RP-3)
          Evidence declaration     (RP-4)
          Lineage declaration      (RP-5)
          Locator declaration      (OP-1)
          Discovery metadata       (OP-2)
          Capability declaration   (OP-5)
          Compatibility policy     (OP-6)
          Privacy gates            (OP-4)
          References               (O-5)

AP-M-3  Every declaration is validated at use against
        declared state under the governance contract
        (C-7: G-1..G-6), transport-neutrally.

AP-M-4  Invocation is the exercised use of resolved,
        validated declared state (D-13) — it follows
        validation and never precedes it.
```

---

## 7. CAP-4 — Capability Responsibilities `[F]`

```text
Concern                 Allocated to              Basis
─────────────────────────────────────────────────────────────
Declaration             Declaring Object          OP-5; object-
  (formation)           (carried state)           carried [RA+F]

Record existence        Capabilities Family       FM-7; where a
                        where Domain-declared     Domain declares
                                                  the Family [RA]

Consumer selection      Discovery expressions     OP-2, AI-23;
                        over declared attributes  candidates only
                                                  [RA]

Validation              Use-time, against         RL-5-2, RL-6,
                        declared state            C-7 G-2/G-5 [RA+F]

Interpretation          Declaring Object's        CAP-1a-5; CP-1
                        Contract context          posture [RA+F]

Compatibility           Declared policy (OP-6),   D-12 CMP-series
                        one framework             [F]

Invocation              Follows validation        D-13 INV-series
                                                  [F]

Meaning of a            Declaring Contract;       CAP-1a-5; RD-2
capability              never centrally authored

Lifecycle of a          Inherited from the        CAP-1a-1; a
capability declaration  declaring Object          declaration has
                                                  none of its own
Lifecycle of a          Its own, as a Record      RP-series [RA]
capability record       (RP-1..RP-6)
```

---

## 8. Authority Hypotheses — Consolidated Outcomes `[F]`, commission §7

| Hypothesis | Outcome | Basis |
|---|---|---|
| AH-1 Capabilities are declarations rather than services | **SUPPORTED** | CAP-1: capability = declared property (OP-5); no capability service, endpoint or protocol exists in the corpus (§2). |
| AH-2 Providers are Registry Objects | **SUPPORTED** | CAP-2-1: Providers is an accepted Family; provider records are participating Objects; authoritative_rank is Implementation-class projection. |
| AH-3 Compatibility is a contract concern rather than a transport concern | **SUPPORTED** | CP-1 placement ratified; D-12 develops the contract-side framework; transport never evaluates compatibility (RD-9). |
| AH-4 Invocation follows validation | **SUPPORTED** | D-13 INV-2: the precondition gate chain; no invocation path precedes validation. |
| AH-5 Discovery and invocation are separate architectural acts | **SUPPORTED** | D-13 INV-4: discovery selects candidates (AI-23); invocation exercises validated state; the boundary is the validated reference. |
| AH-6 Transport is implementation detail | **SUPPORTED** | RD-9 (fabric routes, does not decide); C-4 (implementation independence); AP-M-3 (transport-neutral validation). |

All six hypotheses tested against evidence; none assumed.

---

## 9. Boundaries `[F]`

```text
CAP-B1  No capability service, endpoint, protocol, transport
        or invocation mechanism is defined (RD-9; commission §5).
CAP-B2  No new Family is created; capability records live in
        the accepted Capabilities Family; Providers remains
        as accepted.
CAP-B3  Plugins remain implementation-class; no plugin
        doctrine is created (CAP-2-2).
CAP-B4  No compatibility rule content is authored here beyond
        the declared-policy framework — see D-12 for the
        determination and its boundaries.
CAP-B5  TM-1, FM-7, TY-8, RL-M, RF-2, AD-1 are not reopened.
CAP-B6  Capabilities never classify, never carry authority,
        never widen a Contract (TP-5..TP-9; RD-2).
CAP-B7  Federation, propagation, convergence, advertisement
        protocols remain RA-FED:5.
```

---

## 10. Acceptance Mapping

| Criterion | Satisfied by |
|---|---|
| AC-API-1 capability formally defined | §3 (CAP-1, CAP-1a) |
| AC-API-2 compatibility rule content determined or routed | D-12 (CMP-series; T-8/G-11 resolved under the declared-policy model) |
| AC-API-3 invocation contract determined | D-13 (INV-1..INV-3) |
| AC-API-4 validation model determined | §7; D-13 §5; D-12 CMP-2 |
| AC-API-5 failure semantics determined | D-13 INV-3 (failure taxonomy under C-7) |
| AC-API-6 discovery boundary determined | D-13 INV-4 (G-9 dispositioned) |
| AC-API-7 consistency with Core / Taxonomy / Relationships | §1 settled inputs; §9 boundaries; OP-5/OP-6/CP/RL cited not re-derived |
| AC-API-8 discover-validate-resolve-exercise using only adopted architecture | AP-M-1..AP-M-4 + D-12 + D-13, transport-free |

## 11. Carried and Routed Items `[O]`

| Item | Status | Destination |
|---|---|---|
| Capability-record issuance mechanics (how capability records are minted where a Domain declares the Family) | Open — identity issuance remains out of scope (I-10 posture) | Successor authority |
| Plugin-architecture positions (all OPEN in corpus) | Recorded; implementation posture | Implementation estate |
| Concrete capability-declaration schema (field layout) | Implementation-class (cf. claim envelope) | Implementation estate |
| CRI-1 / CRI-2 | RECORDED, DEFERRED (commission §11) | Closure reconciliation framework |
| Federation-facing capability exposure | Routed | RA-FED:5 |

---

```text
END OF ARTEFACT

────────────────────────────────────────────
Status:                  SUBMITTED
Tranche:                 RA-API:4 — Registry API Architecture
Programme:               REGISTRY-ARCHITECTURE
Next authority event:    RA-API:4 Submission Review
Companion deliverables:  D-12 registry-compatibility-model-v1.md
                         D-13 registry-invocation-model-v1.md
────────────────────────────────────────────
```
