# ADR Analysis Package — Family Governance Model
## CAND-0158 Analysis Package (Deliverable D-FAM-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-FAM-01 — Family Governance Model
**Artefact:** CAND-0158-registry-family-governance-model-analysis-package.md
**Commission Deliverable:** D-FAM-2 (`adr-fam-01-analysis.md`) per ADR-FAM-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-FAM-01-COMMISSION-01
- Consumes: CAND-0158 discovery package (D-FAM-1); ADR-FAM-01-COMMISSION-01; ADR-0151..0157; adr-catalogue-01; ED-29; PRR-01; ECOS-F RA-03/RA-09; RA-TAX-2 / RA-REL-3 / RA-FED-5 / RA-API-4 settled positions
- Disposition Authority: external

This package recommends. It adopts nothing. All determinations herein
are recommendations for the Authority's disposition at submission
review, in recommendation voice throughout.

---

# 1. Purpose

This package fulfils the analysis stage of the commissioned sequence:

```text
Discover   →  CAND-0158 discovery package (D-FAM-1)
Analyse    →  this package (D-FAM-2)
Draft      →  CAND-0158 candidate ADR (D-FAM-3)
```

It contains the analysis outputs required by commission §7:

```text
Family Analysis
Membership Analysis
Boundary Analysis
Governance Analysis
Failure Analysis
```

organised as mandatory-question analyses FQ-1..FQ-11, plus the failure
analysis, the equivalent-understanding analysis, the acceptance-criteria
coverage map and the routing table.

Binding constraints (commission §9) are honoured throughout: no
doctrine reopened; no implementation authorised.

---

# 2. FQ-1 — Family Definition (Family Analysis)

## 2.1 The reconciliation problem

The discovery package recorded two senses of "Family" (D-FAM-1 §3.4,
OD-1):

```text
Sense 1 (Taxonomy)    Family = structural holder of
                      record-classes (FM-7, TP-1, TA-2)

Sense 2 (Ecosystem)   "registry families" = governance
                      groupings of registries /
                      authority domains (ECOS-F
                      RA-03/RA-09; ED-29 FFM-01/02)
```

Commission §4 fixes the object: *how are related authority domains
governed as a family?* — Sense 2. The analysis must reconcile Sense 2
with Sense 1 without reopening FM-7, TM-1, TP-1 or FM-5.

## 2.2 Options

### O-FAM-A — Sense 2 collapses into Sense 1

The governance family IS the taxonomy Family; ecosystem groupings of
registries are just Families; family governance is the owning Domain's
governance (TM-1) and nothing new is defined.

**Assessment.** REJECTED as insufficient. It fails the commission's
framing: related authority domains governed as a family is a
cross-Domain governance relationship, and TM-1 O-1 makes governance
authority singular per concern within one Domain's estate. A
cross-Domain grouping cannot be an intra-estate taxonomy Family without
either widening a Domain's authority (violating scope non-widening,
ADR-0153) or leaving the commission's question unanswered. It also
cannot answer ED-29 FFM-01/02 at ecosystem scale.

### O-FAM-B — Governance Family as a new holding layer above Families

A new structural layer: governance Families hold taxonomy Families;
grouping restored above the holding layer.

**Assessment.** REJECTED. Directly violates FM-5 (no grouping above
Family) and TA-2 Invariant 2 (nothing holds above a Family). Would
reopen taxonomy doctrine, which commission §9 forbids. Also recreates
the exact family-ownership drift PRR-01 A-3 superseded.

### O-FAM-C — Governance Family as a declared governance grouping at governance scope (RECOMMENDED)

The Family (Governance) is a declared governance construct: a named
grouping of related authority domains governed under a common declared
holding boundary. It holds declared governance structure — membership,
the holding boundary itself, declared relationships — and nothing else.
It does not hold records (that remains the taxonomy Family's exclusive
role, FM-7); it does not own (authority remains with member Domains,
TM-1); it does not confer trust, authority, visibility, resolution or
compatibility.

The reconciliation with Sense 1 follows the vocabulary-layering
precedent of ADR-0153 §8 (ADR-0104 lifecycle stage vs ADR-0099
resolution process — neither reopened; the stage applies the process):

```text
Family (Taxonomy)     holds record-classes (FM-7,
                      unchanged)
Family (Governance)   holds declared governance
                      structure over related
                      authority domains (this ADR)

The Family (Governance) governs through declared
structure; the Family (Taxonomy) holds declared
records. Neither owns. Both are holding constructs
under TP-1 discipline: only the named construct
holds, and what each holds is disjoint.

FM-5 is not violated: the Family (Governance)
holds no records and no taxonomy Families — it
holds membership and boundary declarations at
governance scope. Nothing new holds above a
Taxonomy Family.
```

This satisfies the catalogue success criterion verbatim: it "neither
grants families ownership nor leaves holding boundaries undefined"
(K-7) — the holding boundary is the declared governance holding
boundary, and ownership stays with Domains.

**Recommendation.** Adopt O-FAM-C.

## 2.3 What a family is not

```text
A Family is not an Authority Domain
A Family is not a Federation mechanism
A Family is not a Topology
A Family is not a Resolution construct
A Family is not a Trust verdict
A Family is not a Visibility policy
A Family is not a record holder (FM-7 scope preserved)
A Family is not an owner of anything
```

Each negation mirrors a ratified clarification precedent (ADR-0154 §8;
ADR-0155 §7, §11; ADR-0156 §9, §17; ADR-0157 §6).

## 2.4 FFM-01 / FFM-02 disposition inputs

FFM-01 (definition, creation, ownership, retirement): definition and
creation resolve under O-FAM-C (declared grouping; created by
declaration); ownership resolves under the supersession (Domains own —
the family owns nothing); retirement becomes a lifecycle question
(§3 below).

FFM-02 (allowed top-level families; governed schema; who defines types;
arbitrary families allowed?): under TM-1 O-3 the Domain declares its
Family set, open under FC-1..FC-7 — extended to governance scope, the
analysis recommends **no central governed schema of family types**:
families are declared into existence by their governing authority
subject to declaration admission governance (ADR-0154); arbitrary
families are permitted provided they are declared and governed; any
type/taxonomy of families is implementation-class. This mirrors the
estate's standing refusal to adopt central grammars and schemas at
architecture scope (ADR-0156 §20 grammar routing; ADR-0157 §19 format
boundary).

---

# 3. FQ-2 — Family Membership (Membership Analysis)

## 3.1 Declared, inferred, or governed?

Commission §10 requires the ADR to determine what membership means and
does not mean. The doctrine pattern is unambiguous: everything
structural in this estate is declared (TY-8 Type Is Declared; FM-7 open
by declaration; AD-1 advertisement is declaration; TM-1 O-3 Family-set
declaration; ADR-0156 declaration/evaluation planes; ADR-0155
participation as declared visibility). No doctrine permits structural
facts to be inferred from references, topology, transport or runtime
shape (D-FAM-1 MI-6).

**Options.**

### O-MEM-A — Membership inferred from relationships/references

**Assessment.** REJECTED. No mechanism evidenced (cf. RL-3 rejection of
Family→Family edges); inference would violate the declaration doctrine
pattern and CON-2 (two implementations would infer differently —
equivalent understanding fails at the root).

### O-MEM-B — Membership declared only

**Assessment.** Adopted with amendment: declared *and governed*. Pure
declaration without governance would leave establishment/removal
unowned, failing the catalogue's lifecycle criterion (K-7: lifecycle
transitions typed and fail-closed).

### O-MEM-C — Membership declared and governed (RECOMMENDED)

Membership is a declared governance fact:

```text
Established  by declaration by the governing
             authority of the family, entering the
             estate through Declaration Admission
             Governance (ADR-0154)

Maintained   under the family's declared governance
             rules

Removed      by governed declaration — typed lifecycle
             transition, fail-closed, with member-
             domain disposition recorded

Never        inferred from references, topology,
             trust, participation or visibility
```

## 3.2 Lifecycle (catalogue scope, merged from Family Lifecycle ADR)

The catalogue merges family lifecycle into this ADR (K-6): creation,
evolution, retirement, member-domain disposition. Recommended model —
all transitions typed, fail-closed, declared:

```text
Creation    declaration of the family and its holding
            boundary by its governing authority
Evolution   governed amendment of membership and
            declared structure; monotonic with respect
            to authority (no transition widens any
            member's authority scope)
Retirement  typed transition; the family ceases to
            hold governance structure; member-domain
            disposition recorded (members' authority,
            trust, visibility and federation posture
            are unaffected — they were never family-
            derived)
```

Retirement of a family is a governance fact about the grouping, never a
lifecycle event in any member's authority estate. This preserves
Authority Locality (commission §4).

## 3.3 What membership does not mean

Following commission §10 and the ratified negation pattern:

```text
Membership does not imply Trust
Membership does not imply Authority
Membership does not imply Visibility
Membership does not imply Federation
Membership does not imply Acceptance
Membership does not imply Compatibility
```

Each is analysed at §8 (FQ-7) and §9 (FQ-8) below.

---

# 4. FQ-3 — Family Boundaries (Boundary Analysis)

## 4.1 The three boundaries

Commission §11 observes that Family Boundary, Authority Boundary and
Federation Boundary may not be equivalent concepts, and directs the ADR
to determine how they relate and whether any relationship is Required,
Optional or Prohibited.

```text
Authority Boundary    represented by Authority
                      Designation (ADR-0152); preserved
                      through designation-not-grant,
                      scope non-widening, authority
                      trust, fail-closed classification
                      (ADR-0155 §8)

Federation Boundary   crossed whenever an interaction
                      crosses an authority boundary
                      (FED-4 test, per interaction —
                      ADR-0155 §6–7, §17)

Family Boundary       the declared holding boundary of
                      a governance family (this ADR)
```

## 4.2 Options

### O-BND-A — Boundaries coincide (required)

Family boundary must align with authority boundaries.

**Assessment.** REJECTED as required. It would make family membership
an authority-scoping mechanism — exactly the authority modification
commission FQ-6 asks the ADR to refuse. It would also collapse family
governance into federation governance, preempting ADR-FAM-02.

### O-BND-B — Family boundary is authority-independent (prohibited to conflate)

Family boundary never maps onto authority boundaries.

**Assessment.** REJECTED as absolute prohibition. Cross-Domain families
(a family whose members span authority domains — the corpus's central
case) necessarily relate to multiple authority boundaries; a blanket
prohibition would forbid the construct the commission asks about.

### O-BND-C — Family boundary is a declared governance boundary; relations Optional (RECOMMENDED)

```text
The relationship between a Family Boundary and any
Authority Boundary is OPTIONAL — a family may sit
within one authority domain, span several, or align
with none.

The relationship between a Family Boundary and the
Federation Boundary is OPTIONAL per interaction —
the FED-4 test alone decides whether any given
interaction federates.

One relation is REQUIRED in the conservative
direction: crossing a Family Boundary is NEVER, by
itself, an authority boundary crossing. Family
boundary traversal confers nothing. Where an
interaction crosses both a family boundary and an
authority boundary, federation doctrine applies in
full; the family boundary adds no evaluation, no
gate and no widening.

PROHIBITED: using a Family Boundary as a substitute
for an Authority Boundary or the Federation
Boundary; treating family membership as authority
scope; treating family traversal as federation
engagement.
```

This mirrors ADR-0155 §7 (federation determined by authority boundary
crossing, not topology/transport/runtime/storage) and ADR-0156 §17
(surface = execution scope, not storage/deployment/topology/ownership
scope): the family boundary is a governance-scope construct, invisible
to the boundary tests of other concerns.

---

# 5. FQ-4 — Family Relationships (Relationship-Model Analysis)

Commission FQ-4 evaluates parent/child/peer/steward/affiliate and asks
whether these are architectural or implementation concerns. Critical
scope note: this is the **governance plane** (relationships between
member authority domains), not the record plane, where RL-3 already
rejected Family→Family edges (D-FAM-1 K-10). The record-plane
disposition stands untouched; the governance plane is a different
object.

## 5.1 Disposition table (recommended)

```text
Steward    ARCHITECTURAL — as a restatement, not an
           innovation. The steward role is the
           governing authority of the family: the
           Domain that declares and governs the
           grouping (TM-1 O-1/O-3 applied at family
           scope). Doctrine already contains this
           role; the ADR names it, it does not invent
           it.

Peer       ARCHITECTURAL — as a restatement. The
           multi-authority peer relationship is the
           sole architectural topology (FED-1; ADR-0155
           §16). Members of a family relate as peers
           at authority scope; family membership
           changes nothing about that peerage.

Parent     NOT ADOPTED as an architectural concept.
           A parent relation between members would
           introduce hierarchy above the peer
           topology and a grouping-layer analogue at
           governance scope — the same invention
           RL-3 rejected at record plane (FM-5
           discipline). Any hierarchical arrangement
           among members is implementation-class
           structure with no architectural semantics.

Child      NOT ADOPTED (inverse of parent; same
           grounds).

Affiliate  NOT ADOPTED as an architectural concept.
           No evidenced mechanism; a loose-association
           relation would either mean membership
           (then it IS membership) or something less
           than membership (then it is undeclared
           and un-evidenced). Implementation-class
           label only.
```

## 5.2 The minimal architectural relationship set

```text
governs     Domain → Family (TM-1; the steward role)
holds       Family → declared governance structure
            (this ADR; TP-1 discipline)
participates member Domain → Family (declared
            membership; TP-3 analogue at governance
            scope)
peers-with  member Domain ↔ member Domain (FED-1;
            unchanged by membership)
```

No further governance-plane relationship classes are established. Any
richer vocabulary (parent/child/affiliate and anything else) is
implementation-class and, where used, SHALL NOT be interpreted as
conferring authority, trust, visibility, resolution or federation
posture.

---

# 6. FQ-5 / FQ-6 — Family Governance And Family Authority (Governance Analysis)

## 6.1 Governance authority at family scope

```text
What governance exists at family scope:
  declaration of the family and its holding boundary
  declaration and amendment of membership
  declaration of family governance rules
  lifecycle transitions (creation, evolution,
    retirement) with member-domain disposition
  arbitrating admission of competing family
    declarations — within Declaration Admission
    Governance (ADR-0154), which precedes discovery

What governance remains local (to member Domains):
  governance authority over each Domain's estate
    (TM-1 O-1 — singular per concern)
  meaning-authority (TM-1 O-2)
  Family-set declaration within each estate (TM-1 O-3)
  authority trust (Layer A) and use trust (Layer B)
  resolution, compatibility, visibility evaluation

What governance may never transfer:
  ownership (the family owns nothing)
  authority (no family act widens or narrows any
    member's authority scope)
  trust (no family act creates, transfers or
    harmonises trust)
```

The last bullet is the direct analogue of ADR-0155 §6 ("Federation
never transfers Authority, Ownership, Trust") — the same triad, at
family scope. This is the re-attribution the catalogue demands (K-5,
K-6, K-7): the corpus's "families own their own resolution / families
hold who/what and authority" resolves to *families hold structure;
domains own and resolve; trust stays local*.

## 6.2 Family authority claims (FQ-6)

The only authority-shaped fact a family may claim is the delegated
holding/definition authority already granted by TM-1 O-2 — held
locally, granted by a Domain, never self-originated. No new family
authority claim is created.

Can family membership modify authority, trust, resolution or visibility?

```text
Authority     NO — scope non-widening (ADR-0153) and
              TM-1 singularity hold regardless of
              membership
Trust         NO — trust is a local evaluation posture
              (ADR-0157 §6); membership is not an
              input to Layer A or Layer B
Resolution    NO — RG-1..RG-5 are complete (ADR-0153;
              RG-6 rejected at federation scope by
              ADR-0155 §12 — the same rejection
              extends: membership creates no RG-6-
              style regime either)
Visibility    NO — visibility is declared-state and
              declaration-plane policy (ADR-0156 §19);
              membership may be *declared state
              consumed by* visibility policy, never a
              modifier of the visibility doctrine
```

Why not: each of these concerns was established with an explicit
independence clarification (participation ≠ trust, ADR-0155 §11;
admission governance ≠ discovery/selection/resolution/compatibility,
ADR-0154 §8; surface = execution scope, ADR-0156 §17; evaluation
surface = evaluation concern, ADR-0157 §18). Family governance joins
that pattern: a grouping construct cannot reach into independent
concerns without reopening their doctrine, which commission §9 forbids.

Also binding: "no new ownership created by registration" (ED-29
register constraint) — no family act creates ownership of anything.

---

# 7. FQ-9 — Failure Analysis

## 7.1 Classification

All family-governance failures classify through FR-CAN-1: typed,
fail-closed, conditions-not-records. No new failure classes are
established (A-1 confirmed as consistent with the whole Wave 1/Wave 2
pattern — every prior ADR in this programme reached the same result:
ADR-0153 §14–15, ADR-0154 §11/§13, ADR-0155 §14–15, ADR-0156 §14,
ADR-0157 §15).

Relevant existing classes:

```text
FF-8   Governance Failure — malformed family
       constructs (undeclared family, malformed
       holding boundary, membership without
       governing declaration). Per the ADR-0155 §15
       Boundary-Constructs Clarification, a malformed
       family boundary invalidates every downstream
       evaluation that depends on it, and FF-8 takes
       precedence where an interaction is constructed
       outside family governance doctrine.
FF-3   Authority Failure — family claims exercising
       authority they were never granted
       (authority scope widened by a family act)
FF-9   Provenance Failure — family declaration
       provenance failing the carriage floor where
       family structure crosses authority boundaries
FF-10  Trust Failure — any attempt to consume
       membership as a trust verdict
```

## 7.2 Failure ownership precedence

ADR-0153 §15 precedence (Discovery → Resolution → Trust →
Compatibility, earliest applicable layer, exactly one class per
failure) is unchanged. Family-governance failures are pre-resolution
governance failures: they classify at the earliest applicable layer,
which for malformed family constructs is FF-8 before any downstream
discovery, resolution, trust or compatibility evaluation.

A failure SHALL NOT be classified once as a family failure and again
as a downstream failure — single ownership per ADR-0153 §15.

---

# 8. FQ-7 — Membership And Trust

```text
Does membership imply Authority Trust (Layer A)?
  NO. Layer A asks "may this authority be accepted?"
  (ADR-0157 §7) — evaluated locally, on provenance.
  Membership is a declared governance fact, not
  provenance of authority and not an acceptance
  decision. Mirrors ADR-0157 §12: carried provenance
  ≠ trusted provenance; here: declared membership ≠
  accepted authority.

Does membership imply Use Trust (Layer B)?
  NO. Layer B remains local, sovereign, independent
  (ADR-0157 §8; TR-LAYER-1). Federation neither
  transports nor harmonises Use Trust; neither does
  family governance.

Does trust imply membership?
  NO. Trust acceptance of an authority says nothing
  about its family participation. The two concerns
  are independent in both directions.
```

The participation clarification precedent (ADR-0155 §11: participation
establishes the possibility of interaction; trust/resolution/
compatibility/conformance remain independent) extends verbatim:
membership establishes the possibility of governed co-participation in
a family's declared structure; nothing else.

---

# 9. FQ-8 — Membership And Federation

```text
Can authorities federate without family membership?
  YES. Federation engagement is the FED-4 test per
  interaction (ADR-0155 §6–7); family membership is
  neither an input to nor a substitute for it.

Can family members refuse federation?
  YES. Participation is declared (ADR-0155 §10);
  refusal is the exercise of local sovereignty over
  declared visibility and evaluation. Family
  membership neither grants nor removes the right
  of refusal.

Does membership imply federation participation?
  NO. Membership ≠ Participation, and Participation
  ≠ Acceptance ≠ Trust (ADR-0155 §11) — membership
  sits strictly upstream of that chain and confers
  none of it.

Does the family boundary gate federation?
  NO. Only the authority boundary does (FED-4).
```

Family governance "bounds who may federate" only in the weak catalogue
sense (K-6): a family's declared governance rules may constrain what
its members declare — but the federation doctrine itself remains
independent, and no family rule can create or veto a federation
interaction that FED-4 engages.

---

# 10. FQ-10 — Equivalent Understanding (CON-2 At Family Scope)

Following the ratified CON-2 expressions at federation (ADR-0155 §13),
discovery (ADR-0156 §15) and trust scope (ADR-0157 §16), the family-
scope expression:

```text
Equivalent Declared Family Structure
+
Equivalent Membership Declarations
+
Equivalent Family Governance Rules
↓
Equivalent Family Governance Outcomes
Equivalent Member Dispositions
Equivalent Failure Classification
```

Not required:

```text
Identical family membership
Identical governance rule text
Equivalent trust outcomes (already NOT REQUIRED at
  trust scope — ADR-0157 §16)
Equivalent use decisions (already NOT REQUIRED)
```

Family structure is declared state; CON-2 applies to it exactly as to
any other declared state: equivalent declared structure + equivalent
governance evaluation capability → equivalent governance outcomes and
failure classification.

---

# 11. FQ-11 — Family Surface Model

Following the surface-model precedents (ADR-0156 §16–17 discovery
surfaces; ADR-0157 §17–18 trust surfaces):

```text
ARCHITECTURAL SURFACES
  Membership    declared, governed participation of
                authority domains in a family
  Governance    the family-scope governance authority
                (§6.1) — declaration, lifecycle,
                arbitration within ADR-0154
  Boundary      the declared family holding boundary
                (§4)

RESTATED, NOT NEW
  Delegation    the TM-1 O-2 delegated definition-
                authority fact, restated at family
                scope; delegation *mechanics* remain
                implementation-class

NOT ADOPTED AS ARCHITECTURE
  Relationship  the five-term vocabulary of FQ-4:
                steward and peer are restatements of
                existing doctrine (§5); parent, child
                and affiliate are implementation-class
                labels

IMPLEMENTATION-CLASS (regardless of participation)
  Family type/taxonomy schemas (FFM-02 answer)
  Family registries, catalogues, group directories
  Hierarchy rendering among members
  Delegation mechanics, election, quorum
```

A surface clarification, mirroring the ratified pattern: the Family
Surface is a **governance concern**, not a security product, protocol,
persistence mechanism or deployment construct (ADR-0157 §18 wording).

---

# 12. Acceptance Criteria Coverage Map

```text
AC-FAM-1   Family definition determined
           → §2 (O-FAM-C; what a family is not; FFM-01)

AC-FAM-2   Family-membership model defined
           → §3 (O-MEM-C; lifecycle; what membership
             does not mean)

AC-FAM-3   Family-boundary model defined
           → §4 (O-BND-C; required/optional/prohibited)

AC-FAM-4   Family-relationship model defined
           → §5 (disposition table; minimal set)

AC-FAM-5   Family-governance model defined
           → §6.1 (scope/local/never-transfer)

AC-FAM-6   Family-authority model defined
           → §6.2 (delegated-only; no modification of
             authority/trust/resolution/visibility)

AC-FAM-7   Membership/trust relationship defined
           → §8 (four negations, both directions)

AC-FAM-8   Membership/federation relationship defined
           → §9 (FED-4 independence; refusal preserved)

AC-FAM-9   Family-failure semantics defined
           → §7 (FF-3/FF-8/FF-9/FF-10 mapping; no new
             classes; precedence preserved)

AC-FAM-10  Equivalent-understanding model defined
           → §10 (family-scope CON-2 expression)

AC-FAM-11  Family-surface model defined
           → §11 (architectural/restated/implementation)

AC-FAM-12  No doctrine reopened
           → throughout; every reconciliation is
             layered (ADR-0153 §8 precedent), no source
             record amended; explicit closure in the
             candidate ADR
```

---

# 13. Routing Table

```text
FFM-06 sub-lattice            → ADR-FAM-02 (Family
                                Federation) — already
                                routed (catalogue §5;
                                ADR-0155 §21)
FFM-07 flattening             → ADR-FAM-02
FFM-08 replication/delegation
        mechanics             → ADR-FAM-02
NEST W-2 cross-level record
        references            → ADR-FAM-02 (record-plane
                                mechanics adjacent to
                                sub-lattice; PRR-01 §15
                                open row)
Family grammar/schema         → none adopted; no routing
                                required (no grammar
                                exists to route)
RegistryHub family-ownership
        re-attribution        → conformance observation
                                only; implementation
                                alignment remains a
                                recorded Stream E friction
                                point subject to future
                                authority approval
CRI-LT-1                      → unchanged; not gated by
                                this ADR
```

---

# 14. Recommendation Summary

The candidate ADR (D-FAM-3) is recommended to adopt:

```text
O-FAM-C   Family (Governance) as a declared governance
          grouping holding declared structure — layered
          reconciliation with Family (Taxonomy)
O-MEM-C   Membership declared and governed; typed
          fail-closed lifecycle
O-BND-C   Family boundary = declared governance
          boundary; relations to authority/federation
          boundaries optional; traversal confers
          nothing; substitution prohibited
§5        Minimal governance-plane relationship set;
          parent/child/affiliate not adopted
§6        Family governance = holding-boundary
          governance; ownership/authority/trust never
          transfer (federation triad analogue)
§7        No new failure classes; FF-8 precedence for
          malformed constructs
§8/§9     Membership ≠ Trust ≠ Participation — all
          independent, both directions
§10       Family-scope CON-2 expression
§11       Membership/Governance/Boundary architectural;
          delegation restated; relationship vocabulary
          mostly implementation-class
```

---

```text
END OF CAND-0158 ANALYSIS PACKAGE
```
