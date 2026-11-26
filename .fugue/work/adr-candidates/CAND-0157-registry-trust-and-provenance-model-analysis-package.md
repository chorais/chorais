# Architecture Analysis Package — Trust And Provenance Model
## CAND-0157 Analysis Package (Deliverable D-TRUST-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-TRUST-01 — Trust And Provenance Model
**Artefact:** CAND-0157-registry-trust-and-provenance-model-analysis-package.md
**Commission Deliverable:** D-TRUST-2 (`adr-trust-01-analysis.md`) per ADR-TRUST-01-COMMISSION-01 §8
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-TRUST-01-COMMISSION-01
- Inputs: CAND-0157 Discovery Package (D-TRUST-1); ADR-TRUST-01-COMMISSION-01 §6 mandatory questions TQ-1..TQ-10; §7 provenance-carriage boundary; §8 explicit review items
- Disposition Authority: external

---

# 1. Problem (Bounded)

The commission governing question (ADR-TRUST-01-COMMISSION-01 §4):

```text
How is trust established, evaluated and preserved
across authority boundaries?
```

while preserving:

```text
Authority Locality
Equivalent Understanding
Fail-Closed Behaviour
Trust Independence
```

The discovery package (D-TRUST-1 §8) established that the trust question
is substantively answered by ratified doctrine — TR-1..TR-5, PR-1..PR-6,
TR-LAYER-1, CL-9..CL-11, FF-3/FF-9/FF-10 — with ECOS-F prior art
consumed as fixed inputs. The bounded problem is therefore determination
and reconciliation:

```text
1.  Determine what trust IS and IS NOT at registry scope
    (TQ-1).
2.  Determine the Authority Trust model — the Layer A gate
    (TQ-2).
3.  Determine the Use Trust model — the Layer B gate (TQ-3).
4.  Determine the provenance model, reconciling the trust
    record's five-element TR-2 chain with the six-element
    TR-LAYER-1 / ADR-0155 chain (TQ-4; discovery T-2).
5.  Determine the provenance-carriage model — what MUST
    travel, what MAY travel — without selecting
    serialization, envelope or transport (TQ-5; commission
    §7; discovery T-1).
6.  Determine trust-evaluation mechanics, including the
    posture-record posture and the ADR-0134 taxonomy
    interaction (TQ-6; discovery T-3).
7.  Determine cross-domain trust behaviour — what federates,
    what remains local (TQ-7; discovery T-5).
8.  Map trust and provenance failures onto FR-CAN-1 without
    new classes, under the ADR-0153 ownership precedence and
    the ADR-0155 FF-8 clarification (TQ-8; discovery T-4).
9.  Determine the equivalent-trust-evaluation model (TQ-9).
10. Classify trust surfaces: architectural vs
    implementation-class (TQ-10).
```

Constraints honoured throughout (commission §10): no redefinition of
Identity, Addressability, Resolution, Federation or Discovery; no
implementation authorised; no serialization, envelope or transport
selected.

---

# 2. Trust Definition Analysis (TQ-1)

## 2.1 The Ratified Core

The RA-FED:5 trust record determines the candidate trust models
(D-TRUST-1 §3.1, K-2 lineage):

```text
TM-A  Visibility Implies Trust       REJECTED — violates FG-4
                                     (Participation Does Not
                                     Imply Trust)
TM-B  Resolution Implies Trust       REJECTED — resolution
                                     establishes access, not
                                     legitimacy
TM-C  Authority Provenance Model     SUPPORTED — trust derived
                                     from authority provenance
TM-D  Local Trust Model              PARTIALLY SUPPORTED — trust
                                     determination is local
```

TR-3 supplies the composition: trust may be INFORMED by federation
(the carried provenance) but the determination itself remains a LOCAL
act — a participant may receive full Authority Provenance and still
determine Trust Refused.

## 2.2 What Trust Is Not

The negations are already ratified and require no new doctrine:

```text
Trust is not visibility        TM-A rejected; FG-4; ADR-0155
                               participation implies none of
                               trust/authority/compatibility
Trust is not resolution        TM-B rejected; ADR-0153 —
                               resolution consults authority,
                               producing committed results or
                               typed failures, never trust
Trust is not participation     ADR-0155 determination §11
Trust is not authority         ADR-0134 D-5; ADR-0152
                               designation-not-grant
Trust is not provenance        ADR-0134 D-11 — provenance never
                               becomes trust
Trust is not topology          ADR-0134 boundary preservation
                               (F:11.23); ADR-0155 topology
                               clarification — authority
                               topology ≠ deployment shape
```

## 2.3 Determination (Recommended)

```text
D-1   Trust (at registry scope) is the LOCAL, use-context
      evaluation posture by which a domain determines:

        Layer A  whether an authority claim may be accepted
        Layer B  whether a capability may be exercised

      Trust is: evaluated, never propagated; informed by
      provenance, never derived mechanically from it; a
      determination producing Accepted/Refused (or
      Permitted/Refused) conditions, not records.

      Trust is NOT: visibility, resolution, participation,
      authority, provenance or topology. None of these
      imply trust; each is a ratified negation consumed
      unchanged.
```

---

# 3. Authority Trust Analysis (TQ-2)

## 3.1 The Layer A Gate

TR-LAYER-1 (E-5, §8) defines Authority Trust precisely:

```text
Purpose:    "May This Authority Be Accepted?"
Inputs:     Authority Origin, Authority Domain, Lineage,
            Evidence, Delegation, Integrity Context
Established through: TR-1, TR-2, TR-3, TR-4
Output:     Authority Accepted or Authority Rejected
```

The gate is located where authority claims CROSS a boundary: RG-5
federated resolution places Authority Trust between Verify Provenance
and Regime Evaluation (K-13); ADR-0155 ratified TR-LAYER-1 at
federation scope (determination §18).

## 3.2 Boundedness

Authority Trust is bounded by existing doctrine, requiring no new
mechanism:

```text
Designation-not-grant    ADR-0152 — a locator designates
                         authority, never grants it
Scope non-widening       ADR-0153 §16 — authority scope SHALL
                         NOT widen during resolution
Fail-closed              FF-10 on refusal; FF-9 on unevaluable
                         provenance; FF-3 on unestablishable
                         origin
Earliest-layer ownership ADR-0153 failure precedence
```

## 3.3 Determination (Recommended)

```text
D-2   Authority Trust is the Layer A gate defined by
      TR-LAYER-1: the receiving domain's determination of
      whether an authority claim arriving across an authority
      boundary may be accepted.

      Evaluated from the canonical provenance chain (D-4)
      through TR-1..TR-4; output Authority Accepted or
      Authority Rejected; bounded by designation-not-grant,
      scope non-widening and fail-closed classification.

      No new authority-trust mechanism is created. TR-4 and
      INV-2 remain compatible per the reconciliation act
      (RF-2 RESOLVED); TR-4 extends federation architecture
      upstream of INV-2 and does not replace it.
```

---

# 4. Use Trust Analysis (TQ-3)

## 4.1 The Layer B Gate

TR-LAYER-1 §8 defines Use Trust:

```text
Purpose:    "May This Capability Be Used?"
Inputs:     Current Context, Policy, Access, Compatibility,
            Authority Trust
Established through: INV-2
Output:     Exercise Permitted or Exercise Refused
```

Reconciliation §11: equivalent understanding does NOT require
equivalent use decisions; local policy remains sovereign. ADR-0155
determination §18: Layer B remains Local, Sovereign, Independent of
federation arrangements.

## 4.2 Determination (Recommended)

```text
D-3   Use Trust is the Layer B gate: the local determination
      of whether a capability may be exercised in the present
      context.

      Established through INV-2 (Trust At Use); consumes
      Authority Trust as ONE input among context, policy,
      access and compatibility; output Exercise Permitted or
      Exercise Refused, as conditions not records.

      Use Trust is local, sovereign and independent of
      federation arrangements. Federation never evaluates,
      carries or harmonises Use Trust. No equivalent-use
      obligation exists; only equivalent authority trust
      EVALUATION capability (D-9).
```

---

# 5. Provenance Model Analysis (TQ-4)

## 5.1 The Chain Reconciliation (discovery T-2)

The discovery surfaced one genuine divergence (K-19):

```text
Trust record TR-2 (L499–535): FIVE elements —
  Authority Origin, Authority Domain, Lineage, Evidence,
  Delegation.
TR-LAYER-1 Layer A inputs (reconciliation §8, L379–390):
  SIX elements — the five above PLUS Integrity Context.
ADR-0155 D-4: restates the six-element chain.
PR-6 (L465–477): Integrity Context is a ratified provenance
  REQUIREMENT ("Can federation participants determine whether
  the declaration has changed?"), with the record explicitly
  specifying the Integrity Requirement and NOT the Integrity
  Mechanism (L481–491).
```

Reconciliation: there is no conflict. The five-element TR-2
enumeration describes the explanatory chain of the authority CLAIM;
Integrity Context is the requirement that the chain's carriage be
change-detectable — it participates in Layer A evaluation (an
unevaluable integrity context makes the claim unverifiable, hence
FF-9 territory) without being part of the claim's explanation. The
six-element chain is the canonical form; the five-element
enumeration is the claim-explanation projection within it.

## 5.2 Determination (Recommended)

```text
D-4   The canonical registry provenance chain comprises SIX
      elements:

        PR-1  Authority Origin      "Who asserts this?"
        PR-2  Authority Domain     "Which Domain stands
                                     behind the claim?"
        PR-3  Lineage              "How did the declaration
                                     reach its present state?"
        PR-4  Evidence             "What supports the claim?"
        PR-5  Delegation           "Is authority direct or
                                     delegated?"
        PR-6  Integrity Context    "Can participants
                                     determine whether the
                                     declaration has changed?"

      The trust record's five-element TR-2 enumeration is the
      claim-explanation projection of the chain; Integrity
      Context participates as the change-detectability
      REQUIREMENT (never the mechanism) at Layer A evaluation.

      Provenance is federated; trust is local (TR-3).
      Provenance is evaluated read-only and never becomes
      trust (ADR-0134 D-11, consumed). Provenance is
      preserved and extended, never replaced (ADR-0130 D-5;
      ADR-0156 D-4, consumed).
```

---

# 6. Provenance Carriage Analysis (TQ-5)

## 6.1 The Requirement

TR-5 (K-6) sets the criterion: equivalent understanding requires that
participants can EVALUATE the provenance of authority claims. CL-9
requires equivalent provenance context. Therefore the carriage floor
is exactly what equivalent trust evaluation requires — nothing more
is architectural; anything less breaks TR-5.

## 6.2 The Carriage Classes

```text
MUST TRAVEL (the carriage floor)
  Every element of the six-element chain (D-4) in
  requirement form: at the receiving domain, each element's
  question must be answerable — who asserts, which domain,
  how it reached present state, what supports it, whether
  authority is direct or delegated, and whether
  change-detectability is evaluable. Where any element's
  question cannot be answered, the condition is FF-9
  (required provenance unavailable or cannot be evaluated)
  and fails closed.

MAY TRAVEL (advisory enrichment)
  Additional provenance detail beyond the floor (deeper
  lineage, supplementary evidence, governance metadata
  context). Enrichment is advisory: it may inform but never
  replace floor elements, never substitutes for trust
  evaluation, and is consumed read-only. Preservation
  discipline: provenance is preserved and extended, never
  replaced (ADR-0130 D-5; ADR-0156 D-4).

MUST NOT TRAVEL AS PROVENANCE
  Trust verdicts, authority grants, interpretations,
  acceptance decisions (already ratified for discovery
  exchange — ADR-0156 D-4; ADR-0130 D-3; extended here to
  provenance carriage generally).
```

## 6.3 The F11-OQ2 Posture

ADR-0134 D-11 left F11-OQ2 (the provenance-exchange boundary rules —
mandatory, optional, restricted, private provenance) jointly Open,
binding to exchange-agreement artefact classes (K-16). This
determination authors the registry-scope floor only; F11-OQ2's
four-question boundary discipline remains Open lineage and is NOT
silently discharged here. A future exchange-agreement authority act
may refine the floor into boundary classes; this ADR creates no
conflict by leaving that open.

## 6.4 Determination (Recommended)

```text
D-5   Provenance carriage across an authority boundary is
      determined in REQUIREMENT form:

        MUST travel:  the six-element chain (D-4) such that
                      every element's question is answerable
                      at the receiving domain (the TR-5/CL-9
                      floor for equivalent trust evaluation).
        MAY travel:   advisory provenance enrichment beyond
                      the floor; preserved and extended, never
                      replacing floor elements; consumed
                      read-only.
        MUST NOT      trust verdicts, authority grants,
        travel as     interpretations or acceptance decisions
        provenance:   masquerading as provenance.

      Where the floor cannot be met, the condition is FF-9 —
      Typed Failure, Fail Closed.

      This determination authors the registry-scope floor.
      ADR-0134's F11-OQ2 four-question boundary remains Open
      exchange-agreement lineage, not discharged here. No
      serialization format, envelope format or transport is
      selected (D-11).
```

---

# 7. Trust Evaluation Analysis (TQ-6)

## 7.1 Evaluation Mechanics

Ratified evaluation doctrine composes without amendment:

```text
TR-1      evaluation requires provenance (origin explained
          before acceptance)
TR-2/D-4  evaluation consumes the six-element chain
TR-3      evaluation is local; the participant may refuse
          despite complete provenance
TR-4      evaluation is located in the chain after Verify
          Provenance (Layer A), upstream of INV-2 (Layer B)
ADR-0134  evaluation consumes provenance READ-ONLY, never
  D-11    obeyed; no quantity of favourable provenance
          writes a trust outcome
```

## 7.2 The Posture-Record Posture (discovery T-3, U-3)

ADR-0134 owns Trust Posture Records as recorded state for the
ECOS-F fabric estate. Registry-scope doctrine (TR-LAYER-1; RG-5)
models trust as an EVALUATION producing conditions — nothing in
registry doctrine requires recorded posture state. Adopting
evaluation-from-carried-provenance as the architectural model keeps
registry scope consistent with TR-3 (evaluated, not propagated) and
CON-5 (conditions, not records); whether registry governance
additionally persists evaluation posture is implementation- and
governance-class, not architectural requirement.

## 7.3 The Taxonomy Posture (discovery U-4)

The ADR-0134 five-level trust taxonomy (None/Limited/Moderate/
Strong/Equivalent) is ECOS-F prior art, consumed by reference. No
registry doctrine consumes a trust-level scale, and the commission
(TQ-1, TQ-2, TQ-6) does not request one. Introducing posture
gradation at registry scope would be new doctrine without a
consuming requirement. Recorded as not-adopted — available to a
future authority act if posture gradation is ever commissioned.

## 7.4 Determination (Recommended)

```text
D-6   Trust evaluation at registry scope is the Layer A
      evaluation performed by the receiving domain, consuming
      carried provenance (D-4, D-5) read-only:

        - provenance is evidence, never obedience;
          favourable provenance never writes a trust outcome
        - evaluation output is Authority Accepted or
          Authority Rejected — conditions, not records
        - evaluation is local (TR-3); refusal is lawful
          despite complete provenance

      No registry-scope Trust Posture Record is required by
      this doctrine; evaluation-from-carried-provenance is
      the architectural model, and posture persistence is
      implementation/governance-class if ever adopted.

      The ADR-0134 trust-level taxonomy is consumed by
      reference as ECOS-F prior art and is NOT adopted at
      registry scope. A future authority act may commission
      posture gradation; nothing here precludes it.
```

---

# 8. Cross-Domain Trust Analysis (TQ-7)

## 8.1 What Federates And What Remains Local

Composing TR-3, the reconciliation act §11, ADR-0155 and ADR-0153:

```text
FEDERATES (crosses authority boundaries)
  Provenance (TR-3; D-5 carriage model)
  Visibility (ADR-0155 determination §9)
  Candidate references with governed provenance
    (ADR-0156 D-4)
  Authoritative declared state on consultation
    (ADR-0155 determination §9)

REMAINS LOCAL
  Trust determination and refusal (TR-3)
  Authority Trust evaluation — performed BY the receiving
    domain at the boundary; the evaluation act does not
    cross, only its inputs do
  Use Trust (Layer B; local, sovereign, independent)
  Policy sovereignty (reconciliation §11)
  Trust verdicts — never carried as provenance (D-5)
```

## 8.2 The Authority Locality Invariant

RG-5 (K-13) already fixes the federated resolution sequence:
Verify Provenance → Authority Trust → Regime Evaluation → Committed
Result, with authority scope never widening, and federation changes
WHICH authority is consulted, not HOW MUCH authority is possessed
(AD-ADR-RES-01-SUBMISSION-01 §16). Trust doctrine adds no exception:
accepting a remote authority's claim never imports that authority's
governance, never widens local scope, never transfers trust.

## 8.3 Determination (Recommended)

```text
D-7   Cross-domain trust behaviour:

        - Provenance federates; trust remains local (TR-3).
        - Trust never crosses as authority (ADR-0130 D-6;
          ADR-0134 D-12, consumed).
        - Authority Trust is evaluated by the receiving
          domain at the boundary; the evaluation act is
          local even when its inputs cross.
        - Use Trust never federates; local policy remains
          sovereign.
        - Accepting a federated authority claim never
          transfers authority, trust or ownership
          (ADR-0152; ADR-0155 determination §6; ADR-0153
          §16 scope non-widening).

      RG-5 remains the complete federated-resolution
      sequence; no additional cross-domain trust semantics
      are created beyond the carriage floor (D-5).
```

---

# 9. Failure Semantics Analysis (TQ-8)

## 9.1 The Existing Classes

The failure classes already exist and are typed and fail-closed
(K-7):

```text
FF-3   Authority Failure — authority origin cannot be
       established, or authority claims contradict
FF-9   Provenance Failure — required provenance unavailable
       or cannot be evaluated (includes an unanswerable
       carriage-floor element per D-5)
FF-10  Trust Failure — trust evaluation returns refusal
```

All classify through FR-CAN-1; all remain Typed, Fail Closed,
Conditions-Not-Records. No new class is needed: every trust/provenance
failure mode identified in this analysis (unevaluable element,
missing floor element, contradicting claims, refusal, malformed
carriage construct) maps onto FF-3, FF-8, FF-9 or FF-10.

## 9.2 Ownership Placement (discovery T-4)

Two precedences compose, both already ratified:

```text
ADR-0153 §15 (failure ownership precedence)
  Discovery → Resolution → Trust → Compatibility;
  classified at the earliest applicable layer; the same
  condition classified exactly once.

ADR-0155 §15 (Boundary-Constructs Clarification)
  Boundary-construct failure precedes boundary evaluation:
  FF-8 Governance Failure takes precedence where the
  interaction itself is constructed outside doctrine; a
  malformed boundary invalidates every downstream
  evaluation.
```

Applied to trust carriage: a malformed provenance-carriage construct
is FF-8 before it is FF-9; a missing floor element (validly
constructed) is FF-9; an origin that cannot be established from
carried provenance is FF-3; a lawful evaluation returning refusal is
FF-10. CL-11 requires equivalent provenance failures to classify
consistently as Authority Failure or Provenance Failure.

## 9.3 Determination (Recommended)

```text
D-8   Trust and provenance failures classify through the
      canonical registry, FR-CAN-1, with no new classes:

        FF-8    malformed boundary/carriage construct —
                precedence per ADR-0155 §15
        FF-9    required provenance unavailable or cannot
                be evaluated (incl. unanswerable floor
                element)
        FF-3    authority origin cannot be established, or
                authority claims contradict
        FF-10   trust evaluation returns refusal

      All remain Typed, Fail Closed, Conditions-Not-Records.
      Ownership follows ADR-0153 precedence (earliest
      applicable layer, exactly once) with the ADR-0155
      boundary-constructs clarification. CL-11 equivalent
      failure classification applies across implementations.
```

---

# 10. Equivalent Understanding Analysis (TQ-9)

## 10.1 The CON-2 Expression At Trust Scope

TR-5 already states the relationship; the reconciliation act §11
sharpens it; CL-9..CL-11 carry it:

```text
Equivalent provenance context (CL-9)
  + equivalent trust evaluation capability
  → equivalent authority-evaluation outcomes

Equivalent trust DECISIONS are not required (reconciliation §11;
TR-5: Domain A may trust, Domain B reject, provided both examined
equivalent provenance).

Equivalent FAILURE classification is required (CL-11).
```

## 10.2 Determination (Recommended)

```text
D-9   Equivalent understanding at trust scope is EQUIVALENT
      TRUST EVALUATION (TR-5):

        Equivalent declared state
        + equivalent provenance context (CL-9)
        + equivalent evaluation capability
        → equivalent authority-evaluation outcomes
        + equivalent failure classification (CL-11)

      Equivalent trust outcomes are NOT required; equivalent
      use decisions are NOT required (reconciliation §11).
      Local policy remains sovereign. CON-2 is satisfied at
      trust scope by evaluation-capability equivalence, not
      by decision equivalence.
```

---

# 11. Trust Surface Model Analysis (TQ-10)

## 11.1 Surface Classification

Evaluating the four commissioned surfaces:

```text
Authority Evaluation
  The Layer A gate (D-2). Architectural — ratified at
  federation scope by ADR-0155 §18; located in the TR-4
  chain after Verify Provenance.

Provenance Evaluation
  The evaluation of the six-element chain that feeds Layer
  A (D-4, D-6). Architectural as the EVALUATION; its
  mechanics are implementation-class.

Use Evaluation
  The Layer B gate (D-3), owned by INV-2. Architectural;
  local, sovereign, independent.

Cross-Domain Evaluation
  Not a fourth surface class. The Layer A gate EXERCISED AT
  AN AUTHORITY BOUNDARY is the same evaluation, boundary-
  located — ADR-0155's topology clarification (authority
  topology ≠ deployment shape) and the FED-4 per-interaction
  test apply identically: there is no separate cross-domain
  trust mechanism, only the Layer A gate at boundary
  crossings (D-7).
```

Implementation-class throughout: evaluation mechanics, posture
persistence, and all security mechanisms (TLS, certificates, JWT,
OAuth, cryptographic algorithms, identity providers — trust record
L60–76, routed as implementation examples).

## 11.2 Determination (Recommended)

```text
D-10  The trust surface model comprises three architectural
      surfaces:

        Authority Evaluation    Layer A gate (architectural)
        Provenance Evaluation   chain evaluation feeding
                                Layer A (architectural as
                                evaluation; mechanics
                                implementation-class)
        Use Evaluation          Layer B gate, INV-2-owned
                                (architectural; local,
                                sovereign, independent)

      Cross-Domain Evaluation is NOT a fourth surface class:
      it is the Layer A gate exercised at an authority
      boundary, subject to the FED-4 per-interaction test.

      Evaluation mechanics, posture persistence and all
      security mechanisms (TLS, certificates, JWT, OAuth,
      cryptographic algorithms, identity providers) remain
      implementation-class, per the trust record's routing.
```

---

# 12. Format Boundary Determination

Commission §7 fixes the boundary; AC-TRUST-10 requires the deferral
to be explicit.

## 12.1 Determination (Recommended)

```text
D-11  No serialization format, envelope format or transport
      is selected, adopted or recommended. The commission's
      named exclusions — NATOS envelopes, JSON encodings,
      protocol bindings, message containers — are confirmed
      excluded, as are all wire formats and transport
      bindings.

      The carriage determination (D-5) is requirement-form
      only: what must be answerable at the receiving domain,
      not how it is encoded or carried. Every downstream
      implementation, exchange envelope or protocol act
      remains subject to separate authority approval.

      This deferral is explicit and permanent for this ADR;
      no silent migration or de facto format adoption is
      authorised by ADR-TRUST-01.
```

---

# 13. Options

```text
O-TRUST-1  Ratification And Reconciliation ADR
           Ratify TR-1..TR-5, TR-LAYER-1, PR-1..PR-6 and
           CL-9..CL-11 at registry scope as a single trust
           and provenance model; reconcile the five-vs-six
           chain (D-4); determine the carriage floor in
           requirement form (D-5); classify the surfaces
           (D-10); map failures without new classes (D-8);
           defer formats explicitly (D-11).
           RECOMMENDED.

O-TRUST-2  Carriage-Floor-Only ADR
           Determine only MUST/MAY provenance carriage;
           leave the trust definition, the Layer A/B gates,
           the surface model and evaluation mechanics
           unstated.
           REJECTED — leaves AC-TRUST-1, 2, 3, 6, 9
           unsatisfiable and splits a single doctrine into
           fragments requiring a second commission.

O-TRUST-3  ECOS-F Posture Adoption
           Import the ADR-0134 trust taxonomy and Trust
           Posture Records as registry-scope requirements.
           REJECTED — registry doctrine requires evaluation
           CAPABILITY (TR-5), not recorded posture;
           adopting the taxonomy would create new doctrine
           no registry requirement consumes, and would
           exceed the commission's mandate.

O-TRUST-4  Envelope Specification
           Determine the carriage floor AND specify the
           exchange envelope/serialization.
           REJECTED — violates commission §7 and
           AC-TRUST-10; format selection is explicitly
           deferred.
```

---

# 14. Acceptance Criteria Coverage

```text
AC-TRUST-1   Trust definition determined            → D-1
AC-TRUST-2   Authority-trust model defined          → D-2
AC-TRUST-3   Use-trust model defined                → D-3
AC-TRUST-4   Provenance model defined               → D-4
AC-TRUST-5   Provenance-carriage model defined      → D-5
AC-TRUST-6   Cross-domain trust model defined       → D-7
AC-TRUST-7   Trust failure semantics defined        → D-8
AC-TRUST-8   Equivalent-trust-evaluation model      → D-9
             defined
AC-TRUST-9   Trust-surface model defined            → D-10
AC-TRUST-10  Envelope/transport selection           → D-11
             explicitly deferred
AC-TRUST-11  No doctrine reopened                   → §15
```

---

# 15. Constraints

```text
Consumes (fixed):
  ADR-0151, ADR-0152, ADR-0153, ADR-0154, ADR-0155,
    ADR-0156
  TR-1..TR-5, TR-LAYER-1, PR-1..PR-6, CL-9..CL-11,
    FF-3/FF-9/FF-10 (RA-FED:5 trust record + reconciliation
    act, standing programme doctrine)
  FED-1, FED-4, DIS-5, DIS-8, CON-2, CON-5, INV-2, INV-4
  FR-CAN-1, OC-01B
  ADR-0134, ADR-0135, ADR-0130, ADR-0126 (ECOS-F corpus,
    consumed by reference)
  AD-PRR-01-01 (CRI-1 posture)
  ADR-TRUST-01-COMMISSION-01;
    AD-ADR-FED-01-SUBMISSION-01; AD-ADR-DISC-01-SUBMISSION-01;
    AD-ADR-RES-01-SUBMISSION-01; AD-ADR-ADDR-01-SUBMISSION-01

Consumed by (projected):
  ADR-FAM-01/ADR-FAM-02 (family governance and federation,
    Wave 3)
  ADR-MESH-01 (mesh participation, Wave 3)
  Future exchange-agreement authority act (F11-OQ2
    boundary classes, if commissioned)
  Future authority act (posture gradation, if ever
    commissioned)
  CRI-LT-1 (empirical validation)
  Implementation alignment (future authority approval)

Constraints honoured:
  - No redefinition of Identity, Addressability, Resolution,
    Declaration Admission Governance, Federation or
    Discovery.
  - No implementation authorised; code is E-1 conformance-
    posture evidence only.
  - No serialization, envelope or transport selection
    (commission §7; AC-TRUST-10).
  - No new failure classes (FR-CAN-1 closed under TQ-8).
  - No doctrine reopened, including TR-LAYER-1's layer
    definitions, TR-3's locality, and ADR-0134's F11-OQ2
    Open posture (AC-TRUST-11).
  - Authority disposes; every determination in the candidate
    ADR is a recommendation.
```

---

# 16. Recommendation Statement

The analysis recommends **O-TRUST-1**: a ratification and
reconciliation ADR that adopts the trust definition at registry scope
with its six ratified negations (D-1), fixes the Layer A
Authority Trust gate (D-2) and the Layer B Use Trust gate (D-3)
without new mechanisms, ratifies the six-element canonical provenance
chain reconciling TR-2's claim-explanation projection with
TR-LAYER-1's Layer A inputs (D-4), determines the provenance-carriage
floor in requirement form — MUST travel / MAY travel / MUST NOT
travel — while leaving ADR-0134's F11-OQ2 boundary Open (D-5), fixes
trust evaluation as local read-only consumption with no required
posture record and no adopted taxonomy (D-6), fixes cross-domain
behaviour as provenance-federates/trust-remains-local (D-7), maps all
trust and provenance failures onto FF-3/FF-8/FF-9/FF-10 under the
ADR-0153 precedence and ADR-0155 boundary-constructs clarification
with no new classes (D-8), ratifies equivalent trust evaluation as
the CON-2 expression at trust scope (D-9), classifies the three
architectural trust surfaces with cross-domain evaluation as the
Layer A gate at boundaries rather than a fourth class (D-10), and
explicitly and permanently defers serialization, envelope and
transport selection (D-11).

```text
No position is adopted. The Authority disposes.
```
