# ADR-0158: Registry Family Governance Model — Ratified Family Governance Doctrine for Registry Architecture

**Status:** Accepted — AD-ADR-FAM-01-SUBMISSION-01 (2026-11-26; AC-FAM-1..12 all SATISFIED; O-FAM-C Family Governance Reconciliation Model ADOPTED; Family Governance ESTABLISHED; Family Membership DETERMINED; Family Boundary Model DETERMINED; Membership Independence, Family Boundary and Steward Clarifications ADOPTED; FFM-01/FFM-02 DISCHARGED; ADR-FAM-02 routing CONFIRMED; No New Failure Classes CONFIRMED; Wave 2 SUBSTANTIALLY COMPLETE)
**Date:** 2026-11-26
**Category:** Registry Architecture — Family Governance
**Depends On:** ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0153 Registry Resolution Model · ADR-0154 Declaration Admission Governance · ADR-0155 Federation Architecture Model · ADR-0156 Registry Discovery Model · ADR-0157 Registry Trust And Provenance Model · TM-1 Domains Own · FM-7 Families Hold · TP-1/TP-3 Only Families Hold / Objects Participate · FM-5 No Grouping Above Family · TY-8 Type Is Declared · FED-1/FED-4 · AD-1 · CON-2 · TR-LAYER-1 · FR-CAN-1 · RA-REL-3 RL-3 (record-plane, consumed unchanged)
**Blocks:** None directly; precondition for — ADR-FAM-02 (family federation: sub-lattice, flattening, replication, delegation mechanics, cross-level references), ADR-MESH-01 (mesh participation), CRI-LT-1 (empirical validation)
**Supersedes:** None (ratification and reconciliation ADR; no adopted doctrine reopened — ADR-0151..0157, TM-1, FM-7, TP-1, TP-3, FM-5 are consumed unchanged; no source record is amended; the Family (Taxonomy) / Family (Governance) reconciliation is layered by scope)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — Wave 2 — ADR-FAM-01-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-FAM-01-SUBMISSION-01 — Authority Determination "Family Governance Model Submission Review" (Tech Lead, 2026-11-26): disposition ACCEPTED; promoted from candidate CAND-0158. O-FAM-C Family Governance Reconciliation Model adopted as standing architecture (§5); the Family (Governance) definition adopted — a Declared Governance Grouping holding Declared Membership, Declared Family Boundary and Declared Governance Structure and nothing else, with six ratified negations (§6); the Family (Taxonomy) / Family (Governance) reconciliation adopted — holdings disjoint, neither construct owns anything, no source doctrine amended (§7); the membership model adopted — declared, governed, typed, fail-closed; established and removed by governed declaration; never inferred (§8) with the Membership Independence Clarification adopted and incorporated at D-2 — membership establishes structure only and is structural, not evaluative (§9); the family-boundary model adopted — a declared governance holding boundary whose relationships to authority and federation boundaries are OPTIONAL, traversal conferring nothing (§10) with the Family Boundary Clarification adopted and incorporated at D-3 — a family boundary is governance scope, and crossing it changes nothing until another concern explicitly evaluates the declared structure (§11); the family-relationship model adopted — Governs, Holds, Participates and Peers-With architectural; Parent, Child and Affiliate NOT adopted and implementation-class (§12) with the Steward Clarification adopted and incorporated at D-4 — a steward is a governance role, not a superior authority (§14); the family-governance model adopted (§13); the family-authority model adopted — the only family-scoped authority claim is Delegated Definition Authority under TM-1, membership modifying neither authority, trust, resolution nor visibility, and no new authority regime created (§15); the membership/trust separation adopted — membership creates no trust posture (§16); the membership/federation separation adopted — authorities may federate without family membership, family members may refuse federation, and only FED-4 determines whether an interaction federates (§17); family failure semantics adopted through FR-CAN-1 with no new classes and ADR-0153 ownership precedence unchanged (§18); family-scope CON-2 adopted (§19); the family-surface model adopted — Membership, Governance and Boundary architectural, Delegation restated not new (§20). Deliverables D-FAM-1/D-FAM-2/D-FAM-3 RECEIVED; ADR-FAM-01 ACCEPTED (§21). FFM-01 and FFM-02 DISCHARGED; FFM-06/FFM-07/FFM-08 and NEST W-2 remain routed to ADR-FAM-02 (§22). Family Governance ESTABLISHED, Family Membership DETERMINED, Family Boundary Model DETERMINED (§23). ADR-FAM-02 routing CONFIRMED (§24). Wave 2 SUBSTANTIALLY COMPLETE.

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-FAM-01-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Discovery Package: `.fugue/work/adr-candidates/CAND-0158-registry-family-governance-model-discovery-package.md` (D-FAM-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0158-registry-family-governance-model-analysis-package.md` (D-FAM-2)
  - Fixed registry doctrine (Wave 1/2): `docs/adr/ADR-0151-registry-identity-model.md`; `docs/adr/ADR-0152-registry-addressability-model.md` (authority designation; designation-not-grant); `docs/adr/ADR-0153-registry-resolution-model.md` (RG-1..RG-5; failure-ownership precedence; scope non-widening); `docs/adr/ADR-0154-resolution-overlay-reconciliation.md` (Declaration Admission Governance; §8 clarification pattern); `docs/adr/ADR-0155-federation-architecture-model.md` (FED-4 test; participation model and §11 participation clarification; Multi-Authority Peer; the never-transfer triad; §15 Boundary-Constructs Clarification; §21 routing); `docs/adr/ADR-0156-registry-discovery-model.md` (per-relationship visibility; declaration/evaluation planes); `docs/adr/ADR-0157-registry-trust-and-provenance-model.md` (TR-LAYER-1; trust evaluated never propagated; Provenance Federates, Trust Remains Local)
  - Programme doctrine: TM-1 and FM-7 definitions — `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/registry-taxonomy-v1.md` (DO-1 L297–313; TA-2 L132–148); settled family positions — `.fugue/history/REGISTRY-ARCHITECTURE/RA-REL-3/registry-relationship-model-v1.md` (§1 L50–66; RL-3 record-plane Family→Family rejection L311–329) and `.fugue/history/REGISTRY-ARCHITECTURE/RA-REL-3/registry-advertisement-model-v1.md` (§1 L53–69); capability model — `.fugue/history/REGISTRY-ARCHITECTURE/RA-API-4/registry-capability-model-v1.md` (§2.1 WS-2 accepted Families); federation settled inputs — `.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-federation-model-v1.md`
  - Programme records: PRR-01 findings — `.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md` (§5 A-3 family-ownership supersession; §9 Stream E item 2; §15 NEST W-2); catalogue — `.fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md` (§5 merge table; §6 FAM-01 inventory); ED-29 — `.fugue/future/future-concern-register.md` (L780–813; FFM-01/02 discharged by this ADR; FFM-06/07/08 → ADR-FAM-02)
  - ECOS-F prior analysis (superseded ownership phrasing, consumed): `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/registry-families-pre-concern-analysis-2026-11.md` (RA-03 topology comparison L383–399; RA-09 mesh compatibility L730–746)
  - Authority instruments: ADR-FAM-01-COMMISSION-01; AD-ADR-FED-01-SUBMISSION-01; AD-ADR-DISC-01-SUBMISSION-01; AD-ADR-TRUST-01-SUBMISSION-01
  - Disposition: AD-ADR-FAM-01-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-FAM-01-SUBMISSION-01.md`)

**Evidence classes used in this ADR:**

```text
E-1  implementation evidence (conformance posture, never justification)
E-2  measured evidence
E-3  ratified doctrine (docs/adr/ and adopted programme determinations)
E-4  experienced judgement (declared where used)
E-5  authority determinations
E-6  informative/illustrative material (never evidence)
```

---

## Status

Accepted (Ratified) — AD-ADR-FAM-01-SUBMISSION-01, 2026-11-26.

This ADR was produced by the commissioned sequence Discover →
Analyse → Draft (ADR-FAM-01-COMMISSION-01 §14), submitted as
D-FAM-1/D-FAM-2/D-FAM-3, reviewed and ACCEPTED by
AD-ADR-FAM-01-SUBMISSION-01. All twelve acceptance criteria
(AC-FAM-1..AC-FAM-12) were determined SATISFIED. The Authority
adopted O-FAM-C Family Governance Reconciliation Model as standing
architecture and determined Family Governance ESTABLISHED, Family
Membership DETERMINED and Family Boundary Model DETERMINED —
Registry Architecture now possesses ratified doctrine for Identity,
Addressability, Resolution, Declaration Admission Governance,
Federation, Discovery, Trust and Family Governance.

Three clarifications were adopted by the ratifying act and are
incorporated at their determinations: the Membership Independence
Clarification (membership establishes structure only; it is
structural, not evaluative, and does not establish authority, trust,
visibility, federation, compatibility or acceptance — incorporated
at D-2); the Family Boundary Clarification (a family boundary is
governance scope, not authority, trust, resolution or federation
scope; crossing a family boundary changes nothing until another
concern explicitly evaluates the declared family structure —
incorporated at D-3); and the Steward Clarification (a steward is a
governance role, not a superior authority; it may govern membership,
lifecycle and declared structure and may not govern authority
evaluation, trust, resolution or visibility — incorporated at D-4).
FFM-01 and FFM-02 are DISCHARGED by this ADR; FFM-06, FFM-07, FFM-08
and NEST W-2 remain routed to ADR-FAM-02, whose routing is
CONFIRMED. No new failure classes are established. Wave 2 is
SUBSTANTIALLY COMPLETE. No implementation is authorised; no doctrine
was reopened; no source record is amended.

---

# 1. Title

```text
ADR-0158 — Registry Family Governance Model

A Family (Governance) is a declared governance grouping of
related authority domains, holding declared membership,
a declared family boundary and declared governance
structure — and nothing else. Membership is declared,
governed, typed and fail-closed; it is never inferred and
it establishes structure only. The family boundary is
governance scope: crossing it changes nothing. Members
relate as peers under FED-1; families federate nothing,
own nothing and trust nothing. Family governance governs
the grouping; every evaluative concern remains exactly
where ratified doctrine left it.
```

---

# 2. Status

```text
Accepted (Ratified) — AD-ADR-FAM-01-SUBMISSION-01,
2026-11-26.

Produced by the commissioned sequence
Discover → Analyse → Draft (D-FAM-1, D-FAM-2,
D-FAM-3); reviewed and ACCEPTED; O-FAM-C ADOPTED
(Family Governance Reconciliation Model); Family
Governance ESTABLISHED; Family Membership DETERMINED;
Family Boundary Model DETERMINED; Membership
Independence, Family Boundary and Steward
Clarifications ADOPTED; FFM-01/FFM-02 DISCHARGED;
FFM-06/07/08 and NEST W-2 routed to ADR-FAM-02;
ADR-FAM-02 routing CONFIRMED; No New Failure Classes
CONFIRMED.

Wave 2 SUBSTANTIALLY COMPLETE. No implementation
authorised. No doctrine reopened. No source record
amended.
```

---

# 3. Context

Wave 1 established Identity (ADR-0151), Addressability (ADR-0152),
Resolution (ADR-0153) and Declaration Admission Governance
(ADR-0154). Wave 2 established Federation (ADR-0155), Discovery
(ADR-0156) and Trust (ADR-0157). The commission's Authority
Observation (§2) framed the remaining question: the programme had
defined authority domains and authority boundaries, but not family
membership, family governance or family boundaries. ADR-0155
established how independent authorities interact; ADR-0157
established how authority claims are trusted; ADR-FAM-01 determines
how related authorities are governed.

The estate carries a documented divergence in the term "family": the
taxonomy doctrine (FM-7, TP-1) holds record-classes, while the ECOS-F
and PRR-01 corpus describes families governing related authority
domains with superseded ownership phrasing. The ratified work is
therefore reconciliation by scope plus the definition of Family
Governance as a distinct architectural concern — layered, amending no
source record, and discharging the ED-29 FFM-01/FFM-02 residue.

---

# 4. Problem Statement

The governing question (commission §4):

```text
How are related authority domains
governed as a family?
```

while preserving:

```text
Authority Locality
Trust Locality
Equivalent Understanding
Fail-Closed Behaviour
Federation Independence
```

The problem decomposed into the eleven mandatory questions
FQ-1..FQ-11 (commission §6), addressed by determinations D-1..D-12
below.

---

# 5. Decision Drivers

```text
DD-1  TM-1 (Domains Own), FM-7 (Families Hold), TP-1/TP-3
      (Only Families Hold / Objects Participate) and FM-5
      (No Grouping Above Family) are standing programme
      doctrine and cannot be reopened; the ADR layers a
      governance-plane reading over them without amendment.
DD-2  The estate's two senses of "family" must be
      reconciled without editing history — by scope
      (taxonomy vs governance), following the
      vocabulary-layering precedent of ADR-0153 §8.
DD-3  ADR-0155 fixed the federation never-transfer triad
      (authority, ownership, trust never transfer) and the
      FED-4 per-interaction test; family governance must
      not become a bypass, gate or substitute for either.
DD-4  ADR-0157 fixed trust as local evaluation posture
      (TR-LAYER-1); membership must not become an input to
      Layer A or Layer B.
DD-5  ADR-0156 fixed per-relationship visibility on the
      declaration plane; family membership may be declared
      state consumed by visibility policy, never a
      modifier of visibility doctrine.
DD-6  PRR-01 A-3 recorded the family-ownership supersession
      (the corpus's "families own their own resolution"
      resolves to families hold structure; domains own and
      resolve; trust stays local); the ADR completes that
      supersession doctrinally.
DD-7  ADR-0153's failure ownership precedence and ADR-0155's
      Boundary-Constructs Clarification must be preserved
      without new failure classes (FR-CAN-1 closed).
DD-8  ED-29 residue FFM-01/FFM-02 (family lifecycle scope)
      must be discharged by this ADR; FFM-06/07/08 and
      NEST W-2 remain routed to ADR-FAM-02.
DD-9  Cross-language neutrality: family governance
      structure survives language boundaries;
      language-specific family semantics fail neutrality.
```

---

# 6. Options Considered

```text
O-FAM-C    Family Governance Reconciliation Model — ADOPTED.
O-FAM-A    Family-as-owner model (families own and gate
           member evaluation) — rejected (conflicts with
           TM-1 singularity, FM-5, ADR-0155 §6 and
           ADR-0157; reopens ratified doctrine).
O-FAM-B    Family-boundary-as-authority-boundary model —
           rejected (membership would become authority
           scope and a federation gate, contradicting
           FED-4 and scope non-widening).
O-FAM-D    Parent/child hierarchy adoption — rejected
           (re-creates the grouping-layer relationship RL-3
           rejected at record plane; FM-5 discipline).

(Detail: analysis package §13.)
```

---

# 7. Decision

The Authority adopted determinations D-1 through D-12 as standing
architecture (AD-ADR-FAM-01-SUBMISSION-01 §§5–24).

## D-1 — Family Definition (FQ-1; AC-FAM-1) — ADOPTED

```text
FAMILY (GOVERNANCE) DEFINITION (adopted, determination §6):

  Family (Governance) = A Declared Governance Grouping

  of related authority domains, holding:

    Declared Membership
    Declared Family Boundary
    Declared Governance Structure

  and nothing else.

RATIFIED NEGATIONS (determination §6). A Family
(Governance) is not:

    An Authority Domain
    A Federation Mechanism
    A Resolution Construct
    A Trust Verdict
    A Visibility Policy
    An Owner

The Family (Governance) SHALL NOT be used as a substitute
for any architectural concern (ADR-0154 §8 clarification
pattern). FM-5 is preserved: nothing holds above a
Taxonomy Family, and the Family (Governance) holds no
records and no taxonomy Families.
```

### Family Reconciliation (adopted, determination §7)

```text
The estate's two valid uses of "Family" are reconciled
by scope:

  Family (Taxonomy)     holds record classes
                        (FM-7, TP-1, TA-2 — unchanged)

  Family (Governance)   holds governance structure
                        (this ADR)

The holdings are DISJOINT. Neither construct owns
anything. No source doctrine is amended.
```

### FFM-01 / FFM-02 Disposition (determination §22)

```text
FFM-01  DISCHARGED — definition and creation resolve
        under D-1/D-2 (declared grouping, created by
        declaration); ownership resolves under the
        TM-1/FM-7 supersession (the family owns
        nothing); retirement resolves under D-2
        lifecycle.

FFM-02  DISCHARGED — no central governed schema of
        family types is adopted. Families are declared
        into existence by their governing authority,
        entering the estate through Declaration Admission
        Governance (ADR-0154). Arbitrary families are
        permitted provided they are declared and governed.
        Any family type/taxonomy schema is
        implementation-class.
```

## D-2 — Family Membership Model (FQ-2; AC-FAM-2) — ADOPTED

```text
MEMBERSHIP MODEL (adopted, determination §8):

Membership is:

    Declared
    Governed
    Typed
    Fail Closed

Membership is established by GOVERNED DECLARATION and
removed by GOVERNED DECLARATION.

Membership is NEVER INFERRED from:

    References
    Topology
    Transport
    Runtime Shape
    Trust
    Participation
    Visibility

LIFECYCLE (candidate determination, adopted): all
transitions are typed, declared and fail-closed.

    Creation    declaration of the family and its
                holding boundary by its governing
                authority
    Evolution   governed amendment of membership and
                declared structure; monotonic with
                respect to authority — no transition
                widens any member's authority scope
    Retirement  typed transition; the family ceases to
                hold governance structure; member-domain
                disposition recorded. Retirement is a
                governance fact about the grouping and
                never a lifecycle event in any member's
                authority estate.

MEMBERSHIP INDEPENDENCE CLARIFICATION (adopted,
determination §9; incorporated here):

  Membership ESTABLISHES STRUCTURE ONLY.

  Membership establishes governed participation within a
  family's declared structure. Membership does NOT
  establish:

    Authority
    Trust
    Visibility
    Federation
    Compatibility
    Acceptance

  Membership is STRUCTURAL, NOT EVALUATIVE.
```

## D-3 — Family Boundary Model (FQ-3; AC-FAM-3) — ADOPTED

```text
BOUNDARY MODEL (adopted, determination §10):

The Family Boundary is a DECLARED GOVERNANCE HOLDING
BOUNDARY.

  Family ↔ Authority Boundary    OPTIONAL. A family may
                                 sit within one authority
                                 domain, span several, or
                                 align with none.

  Family ↔ Federation Boundary   OPTIONAL, per
                                 interaction.

  Crossing a Family Boundary confers NOTHING.

PROHIBITED: using a Family Boundary as a substitute for
an Authority Boundary or the Federation Boundary;
treating membership as authority scope; treating family
traversal as federation engagement.

Where an interaction crosses both a family boundary and
an authority boundary, federation doctrine applies in
full; the family boundary adds no evaluation, no gate
and no widening.

FAMILY BOUNDARY CLARIFICATION (adopted, determination
§11; incorporated here):

  Family Boundary = GOVERNANCE SCOPE

  and not authority scope, trust scope, resolution scope
  or federation scope.

  CROSSING A FAMILY BOUNDARY CHANGES NOTHING — until
  another concern explicitly evaluates the declared
  family structure.
```

## D-4 — Family Relationship Model (FQ-4; AC-FAM-4) — ADOPTED

```text
RELATIONSHIP DISPOSITIONS (adopted, determination §12):

Architectural governance relationships:

    Governs        Domain → Family (TM-1; the steward
                   role)
    Holds          Family → declared governance
                   structure (TP-1 discipline at
                   governance scope)
    Participates   member Domain → Family (declared
                   membership)
    Peers-With     member Domain ↔ member Domain
                   (FED-1; unchanged by membership)

NOT ADOPTED as architectural concepts:

    Parent         implementation-class
    Child          implementation-class
    Affiliate      implementation-class

Hierarchy above the peer topology is the grouping-layer
analogue RL-3 rejected at record plane; FM-5 discipline
applies. No further governance-plane relationship
classes are established. Any richer vocabulary, where
used, SHALL NOT be interpreted as conferring authority,
trust, visibility, resolution or federation posture.

Scope note: this model is governance-plane only. The
record-plane RL-3 rejection of Family→Family edges
stands unchanged; this ADR does not touch it.

STEWARD CLARIFICATION (adopted, determination §14;
incorporated here):

  Steward = GOVERNANCE ROLE

  and not a superior authority.

  A steward may govern:
    Membership
    Lifecycle
    Declared Structure

  A steward may NOT govern:
    Authority Evaluation
    Trust
    Resolution
    Visibility
```

## D-5 — Family Governance Model (FQ-5; AC-FAM-5) — ADOPTED

```text
FAMILY GOVERNANCE COMPRISSES (adopted, determination
§13):

    Family Declaration
    Boundary Declaration
    Membership Governance
    Lifecycle Governance

Arbitration of competing family declarations occurs
within Declaration Admission Governance (ADR-0154),
which precedes discovery.

FAMILY GOVERNANCE DOES NOT COMPRISE:

    Authority Governance
    Trust Governance
    Resolution Governance
    Visibility Governance

GOVERNANCE REMAINING LOCAL (candidate determination,
adopted): governance authority over each Domain's estate
(TM-1 O-1); meaning-authority (TM-1 O-2); family-set
declaration within each estate (TM-1 O-3); Authority
Trust (Layer A) and Use Trust (Layer B); resolution,
compatibility and visibility evaluation.

GOVERNANCE THAT MAY NEVER TRANSFER (candidate
determination, adopted): ownership — the family owns
nothing; authority — no family act widens or narrows any
member's authority scope; trust — no family act creates,
transfers or harmonises trust.

The never-transfer triad mirrors ADR-0155 §6 at family
scope. This is the re-attribution the catalogue demands:
the corpus's "families own their own resolution" resolves
to families hold structure; domains own and resolve;
trust stays local — consistent with PRR-01 A-3 and the
ECOS-F RA-09 observation once its ownership phrasing is
superseded.
```

## D-6 — Family Authority Model (FQ-6; AC-FAM-6) — ADOPTED

```text
FAMILY AUTHORITY MODEL (adopted, determination §15):

The only family-scoped authority claim is the DELEGATED
DEFINITION AUTHORITY already established through TM-1 —
held locally, granted by a Domain, never
self-originated. No new family authority regime is
created.

Family membership CANNOT modify:

    Authority     NO — TM-1 singularity and scope
                  non-widening (ADR-0153) hold
                  regardless of membership
    Trust         NO — trust is a local evaluation
                  posture (ADR-0157 §6); membership is
                  not an input to Layer A or Layer B
    Resolution    NO — RG-1..RG-5 are complete;
                  membership creates no additional
                  regime (the RG-6 rejection, ADR-0155
                  §12, extends)
    Visibility    NO — visibility is declaration-plane
                  policy (ADR-0156 §19); membership may
                  be declared state consumed by
                  visibility policy, never a modifier of
                  visibility doctrine

Binding constraint honoured: no new ownership is created
by registration (ED-29) — no family act creates ownership
of anything.
```

## D-7 — Membership And Trust (FQ-7; AC-FAM-7) — ADOPTED

```text
MEMBERSHIP/TRUST RELATIONSHIP (adopted, determination
§16):

    Membership ≠ Authority Trust (Layer A)
    Membership ≠ Use Trust (Layer B)
    Trust ≠ Membership

Family governance creates NO trust posture.

Layer A is evaluated locally on provenance (ADR-0157 §7);
declared membership is not accepted authority. Layer B
remains local, sovereign and independent (ADR-0157 §8;
TR-LAYER-1); neither federation nor family governance
transports or harmonises Use Trust. Acceptance of an
authority says nothing about its family participation.

Membership establishes the possibility of governed
co-participation in a family's declared structure — and
nothing else (ADR-0155 §11 participation-clarification
pattern).
```

## D-8 — Membership And Federation (FQ-8; AC-FAM-8) — ADOPTED

```text
MEMBERSHIP/FEDERATION RELATIONSHIP (adopted, determination
§17):

Authorities MAY federate without family membership.
Family members MAY refuse federation.
Membership does NOT imply participation, acceptance or
trust.

Only FED-4 determines whether an interaction federates:
federation engagement is the per-interaction authority
boundary test (ADR-0155 §6–7); membership is neither
input to nor substitute for it. The family boundary does
not gate federation — only the authority boundary does.

Participation refusal is local sovereignty over declared
visibility and evaluation; membership neither grants nor
removes the right of refusal.

Family governance rules may constrain what members
declare; they can never create or veto a federation
interaction that FED-4 engages.
```

## D-9 — Family Failure Semantics (FQ-9; AC-FAM-9) — ADOPTED

```text
NO NEW FAILURE CLASSES ARE ESTABLISHED (adopted,
determination §18).

All family-governance failures classify through the
canonical registry, FR-CAN-1 — typed, fail-closed,
conditions-not-records — against existing classes:

    FF-8    Governance Failure — malformed family
            constructs: undeclared family, malformed
            holding boundary, membership without
            governing declaration. Per the ADR-0155 §15
            Boundary-Constructs Clarification, a
            malformed family boundary invalidates every
            downstream evaluation that depends upon it,
            and FF-8 takes precedence.
    FF-3    Authority Failure — family claims exercising
            authority never granted
    FF-9    Provenance Failure — family declaration
            provenance failing the carriage floor where
            family structure crosses authority boundaries
    FF-10   Trust Failure — any consumption of membership
            as a trust verdict

ADR-0153 failure ownership precedence is unchanged:
family failures classify at the earliest applicable
ownership layer (FF-8 for malformed constructs, before
any downstream discovery, resolution, trust or
compatibility evaluation), and the same condition SHALL
NOT be classified multiple times across ownership layers.
```

## D-10 — Equivalent Understanding At Family Scope (FQ-10; AC-FAM-10) — ADOPTED

```text
CON-2 AT FAMILY SCOPE (adopted, determination §19):

  Equivalent Declared Family Structure
  + Equivalent Membership Declarations
  + Equivalent Family Governance Rules
  →
  Equivalent Family Governance Outcomes
  Equivalent Member Dispositions
  Equivalent Failure Classification

NOT REQUIRED:

    Identical family membership
    Identical governance rule text
    Equivalent trust outcomes
    Equivalent use decisions
```

## D-11 — Family Surface Model (FQ-11; AC-FAM-11) — ADOPTED

```text
ARCHITECTURAL FAMILY SURFACES (adopted, determination
§20):

    Membership    declared, governed participation of
                  authority domains in a family
    Governance    family-scope governance authority
                  (D-5)
    Boundary      the declared family holding boundary
                  (D-3)

RESTATED, NOT NEW:

    Delegation    the TM-1 delegated definition-authority
                  fact

IMPLEMENTATION-CLASS:

    Parent / Child / Affiliate relationship labels
    Family type/taxonomy schemas (FFM-02)
    Family registries, catalogues, group directories
    Hierarchy rendering among members
    Delegation mechanics, election, quorum

Surface clarification (ADR-0157 §18 pattern): the Family
Surface is a governance concern — not a security product,
security protocol, persistence mechanism or deployment
construct.
```

## D-12 — No Doctrine Reopened (AC-FAM-12) — ADOPTED

```text
This ADR reopens nothing (determination §3):

    Identity (ADR-0151)          not reopened
    Addressability (ADR-0152)    not reopened
    Resolution (ADR-0153)        not reopened
    Declaration Admission
      Governance (ADR-0154)      not reopened
    Federation (ADR-0155)        not reopened
    Discovery (ADR-0156)         not reopened
    Trust (ADR-0157)             not reopened
    TM-1 / FM-7 / TP-1 / TP-3 /
      FM-5 / TY-8 / FED-1 / FED-4 /
      AD-1                       not reopened
    ADR-0126 Discovery corpus    not reopened

All reconciliations are layered (ADR-0153 §8 precedent):
the Family (Taxonomy) / Family (Governance) reconciliation
amends no source record; the ECOS-F ownership-phrasing
supersession was already recorded by PRR-01 A-3 and is
completed doctrinally here, not by editing history. No
implementation change, no test change and no doctrine
change accompanied promotion.
```

---

# 8. Consequences

```text
Positive:
  - Registry scope possesses a single, ratified family
    governance doctrine completing the family governance
    concern: what a family is, what membership means, how
    family boundaries relate to authority and federation
    boundaries, what family governance may and may not
    govern. Registry Architecture now possesses ratified
    doctrine for Identity, Addressability, Resolution,
    Declaration Admission Governance, Federation,
    Discovery, Trust and Family Governance.
  - The estate's Family (Taxonomy) / Family (Governance)
    divergence is reconciled by scope (D-1) without
    amending any source record.
  - ED-29 residue FFM-01/FFM-02 is discharged; the
    family-lifecycle scope absorbed from the catalogue is
    completed.
  - PRR-01 A-3's family-ownership supersession is
    completed doctrinally: families hold structure;
    domains own and resolve; trust stays local.
  - Failure semantics remain closed: no new classes, full
    FR-CAN-1 coverage, ownership precedence preserved with
    the boundary-constructs clarification.

Carried:
  - Family governance is structural only: it confers no
    authority, trust, visibility, federation, compatibil-
    ity or acceptance, and cannot be used as a substitute
    for any evaluative concern (deliberate, per
    determination §9).
  - No family type schema or grammar is adopted; any
    taxonomy of family kinds is implementation-class and
    any adoption is a future authority act (deliberate,
    per FFM-02).
  - RegistryHub family-ownership re-attribution remains a
    conformance observation only; implementation alignment
    remains the recorded Stream E friction point, subject
    to future authority approval (no silent migration).
  - Wave label divergence: the catalogue records ADR-FAM-01
    at Wave 3; the commission and determination sequence it
    as Wave 2. The commission is authoritative; the
    catalogue entry is a historical planning record and is
    not amended.
```

---

# 9. Risks

```text
R-1  Membership as trust laundering — downstream consumers
     may treat declared membership as an authority or
     trust signal. Mitigation: D-2's Membership
     Independence Clarification, D-7's ratified negations
     and FF-10 classification of membership-as-verdict
     consumption.
R-2  Boundary conflation — implementations may treat
     family boundary traversal as authority-boundary
     crossing or federation engagement. Mitigation: D-3's
     Family Boundary Clarification ("crossing changes
     nothing") and the FED-4 per-interaction test (D-8).
R-3  Steward drift — a steward may be implemented as a
     superior authority over member evaluation. Mitigation:
     D-4's Steward Clarification bounds stewardship to
     membership, lifecycle and declared structure.
R-4  Hierarchy regrowth — richer relationship vocabularies
     may re-introduce parent/child semantics as de facto
     authority. Mitigation: D-4's not-adopted list and
     FM-5 discipline; richer vocabularies confer nothing.
R-5  Silent ownership re-attribution — implementations may
     persist family-owned evaluation state. Mitigation:
     D-6's no-new-authority-regime determination and the
     recorded conformance observation (Stream E);
     alignment remains subject to future authority
     approval.
```

---

# 10. Alternatives Rejected

```text
O-FAM-A    Family-As-Owner — rejected: families would own
           and gate member evaluation, conflicting with
           TM-1 singularity, FM-5, ADR-0155 §6 and
           ADR-0157; reopens ratified doctrine.
O-FAM-B    Family-Boundary-As-Authority-Boundary —
           rejected: membership would become authority
           scope and a federation gate, contradicting
           FED-4 and scope non-widening; prohibited by
           D-3.
O-FAM-D    Parent/Child Hierarchy Adoption — rejected:
           re-creates the grouping-layer relationship
           RL-3 rejected at record plane; FM-5 discipline
           applies; parent/child/affiliate remain
           implementation-class (D-4).
Membership-implies-trust and membership-implies-federation
postures — rejected by the Membership Independence
Clarification and D-7/D-8.
A central family-type schema — rejected: no unconsumed
doctrine; FFM-02 discharges without one (D-1).

(Detail: analysis package §13.)
```

---

# 11. Follow-On Considerations

```text
- ADR-FAM-02 (family federation) — routing CONFIRMED
  (determination §24). The next architectural concern is
  Family Federation, including sub-lattice, flattening,
  replication, delegation mechanics and cross-level
  references. FFM-06, FFM-07, FFM-08 and NEST W-2 remain
  routed there.
- ADR-MESH-01 (mesh participation) — consumes the family
  and peer model for participation semantics.
- CRI-LT-1 — empirical validation remains outstanding
  (no deployment exists); unchanged and not gated.
- Family type taxonomy — a future authority act may adopt
  a schema; nothing here precludes it (FFM-02).
- RegistryHub family-ownership implementation alignment —
  remains the recorded Stream E friction point; separate
  authority approval required; no silent migration.
```

---

# 12. Acceptance Criteria Assessment

All determined SATISFIED by AD-ADR-FAM-01-SUBMISSION-01 §4.

```text
AC-FAM-1    Family definition determined .............. D-1
AC-FAM-2    Family-membership model defined ........... D-2
AC-FAM-3    Family-boundary model defined ............. D-3
AC-FAM-4    Family-relationship model defined ......... D-4
AC-FAM-5    Family-governance model defined ........... D-5
AC-FAM-6    Family-authority model defined ............ D-6
AC-FAM-7    Membership / trust relationship
            defined ................................... D-7
AC-FAM-8    Membership / federation relationship
            defined ................................... D-8
AC-FAM-9    Family-failure semantics defined .......... D-9
AC-FAM-10   Equivalent-understanding model
            defined for family scope .................. D-10
AC-FAM-11   Family-surface model defined .............. D-11
AC-FAM-12   No doctrine reopened ...................... D-12
```

---

# 13. Governance Independence Note

```text
This ADR was produced under ADR-FAM-01-COMMISSION-01 by
the Discover → Analyse → Draft sequence and ratified by
AD-ADR-FAM-01-SUBMISSION-01. It does not redefine
identity, addressability, resolution, federation,
discovery or trust; it does not authorise implementation;
it does not reopen doctrine; it amends no source record;
it creates no new failure class, resolution regime,
authority regime or family ownership. FFM-06/07/08, NEST
W-2, ADR-FAM-02 and CRI-LT-1 remain exactly where their
sources routed them. No implementation change, no test
change, and no doctrine change accompanied promotion.
```

```text
END OF ADR-0158
```
