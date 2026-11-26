# ADR Context Package — Family Governance Model
## CAND-0158 Discovery Package (Deliverable D-FAM-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-FAM-01 — Family Governance Model
**Artefact:** CAND-0158-registry-family-governance-model-discovery-package.md
**Commission Deliverable:** D-FAM-1 (`adr-fam-01-discovery.md`) per ADR-FAM-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0158 (reserved at discovery time; highest existing number across the adopted doctrine corpus — ADR-0157 — and the candidate corpus — CAND-0157 packages, with CAND-0151–CAND-0157's candidates consumed by promotion and only their packages retained — is 0157, so next free is 0158, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-FAM-01-COMMISSION-01
- Source Refs: ADR-FAM-01-COMMISSION-01; AD-ADR-FED-01-SUBMISSION-01 (§21 routing of ADR-FAM-02 Family Federation); AD-ADR-DISC-01-SUBMISSION-01 (§23 routing confirmation); AD-ADR-TRUST-01-SUBMISSION-01 (§22 routing confirmation); ADR-0151..0157; adr-catalogue-01 (§5 merge table, §6 ADR-FAM-01 inventory, dependency table); ED-29 concern document and future-concern-register entry; PRR-01 findings (§2, §5 A-2/A-3, §9, §15); ECOS-F platform-decision analyses (RA-03, RA-09); RA-TAX-2 registry-taxonomy-v1 (TM-1/FM-7 definitions); RA-REL-3 registry-relationship-model-v1 and registry-advertisement-model-v1 (FM-7/TP-1/AD-1 settled positions); RA-FED-5 registry-federation-model-v1 (settled inputs)
- Disposition Authority: external

**Evidence classes used in this package:**

```text
E-1   Implementation observation (Chorais code) —
      conformance evidence only, never architecture evidence
E-2   Ratified ADR doctrine (docs/adr/)
E-3   Reconciliation / ECOS-F / PRR record (historical; consumed
      by reference, not authority)
E-4   Adopted REGISTRY-ARCHITECTURE programme doctrine
E-5   Authority instrument (commission, determination, ruling)
```

---

# 1. Purpose

This package fulfils the discovery stage of the sequence commissioned by
ADR-FAM-01-COMMISSION-01 §14:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Family Governance Model,
containing the discovery outputs required by commission §7:

```text
Family Doctrine Summary
Family Evidence Matrix
Governance Review
Membership Inventory
```

The governing question — *how are related authority domains governed as
a family, preserving Authority Locality, Trust Locality, Equivalent
Understanding, Fail-Closed Behaviour and Federation Independence* — is
an analysis and Authority question. This package is read-only with
respect to architecture. Commission §9 binding constraints:

```text
The ADR SHALL NOT redefine Identity
The ADR SHALL NOT redefine Addressability
The ADR SHALL NOT redefine Resolution
The ADR SHALL NOT redefine Federation
The ADR SHALL NOT redefine Discovery
The ADR SHALL NOT redefine Trust
The ADR SHALL NOT authorise implementation
```

Commission §10 additionally directs the ADR to determine What Membership
Means and What Membership Does Not Mean — including whether membership
implies Trust, Authority, Visibility or Federation. Commission §11
directs the ADR to determine how Family Boundary, Authority Boundary and
Federation Boundary relate, and whether any relationship is Required,
Optional or Prohibited.

Classification follows the discovery discipline: Known claims carry
path + locator citations; Unknown is preferred over invention; Assumed
claims are labelled with provenance.

---

# 2. Settled Inputs

Not reopened. All are binding inputs per commission §5.

## Fixed Doctrine (E-2 / E-4)

```text
ADR-0151  Identity = { namespace, name, version }; canonical form
          namespace/name@version; identity preserved across
          federation boundaries
ADR-0152  Four-layer addressability (Identity / Reference /
          Locator / Discovery Expression); authority designation
          is the canonical locator anchor; designation-not-grant;
          addressing across authority boundaries is Federation
          Boundary Crossing under FED-4 and never transfers
          authority, trust or ownership
ADR-0153  Resolution = Authority Consultation under canonical
          regimes RG-1..RG-5; authority scope SHALL NOT widen
          during resolution; Failure Ownership precedence
          Discovery → Resolution → Trust → Compatibility,
          earliest applicable layer, exactly one FF class per
          failure
ADR-0154  Declaration Admission Governance — pre-resolution
          infrastructure; governance concern operating upon
          declarations; constructs/ingests/validates/arbitrates/
          coerces declarations before exercise; Construct →
          Ingest → Validate → Arbitrate → Coerce precedes
          Discovery; no eighth gate; all exits conditions, typed,
          fail closed
ADR-0155  Federation = interaction between independent Authority
          Domains across an authority boundary (FED-4 test);
          visibility federates while authority and trust remain
          local; participation = declared visibility + provenance
          carriage + cross-domain conformance obligations;
          Participation ≠ Acceptance ≠ Trust ≠ Convergence;
          sole architectural topology = Multi-Authority Peer;
          RG-5 complete; RG-6 REJECTED; federation never
          transfers Authority, Ownership or Trust
ADR-0156  Discovery = Candidate Knowledge Construction — the
          governed transformation of visible declared state into
          candidate sets of references; Discoverable ⊆ Visible ∩
          Operation Scope; Visibility precedes Discoverability;
          per-relationship visibility DETERMINED (declaration
          plane owns relationship variation; evaluation plane
          remains requester-relative); Governance Filter →
          Collection Filter → Discovery Execution → Candidate Set
ADR-0157  Trust = local evaluation posture; Layer A (Authority
          Trust: may this authority be accepted?) and Layer B
          (Use Trust: may this capability be used?) remain local,
          sovereign, independent; trust is evaluated, never
          propagated; Provenance Federates, Trust Remains Local;
          six-element provenance chain PR-1..PR-6; carriage floor
          establishes evaluability, never acceptance
```

## Adopted Programme Doctrine Items (E-4)

```text
TM-1    Domains Own — ownership axis orthogonal to
        classification (adr-catalogue-01 §2; PRR-01 §2)
FM-7    Families Hold — Family = structural holder; flat;
        open by declaration (RA-REL-3 settled positions)
TY-8    Type Is Declared
TP-1    Only Families hold
TP-3    Objects participate
FM-5    No grouping above Family
FED-1   Peer federation posture
FED-4   Authority boundary test
AD-1    Advertisement Is Declaration
CON-2   Equivalent Understanding
TR-LAYER-1  Layer A / Layer B trust stratification
FR-CAN-1  Canonical failure taxonomy (typed, fail closed)
```

---

# 3. Family Doctrine Summary

## 3.1 What the doctrine already fixes

The adopted corpus holds a precise division of labour that any family
model must respect rather than amend.

### TM-1 — Domains Own

The taxonomy record states the Domain's ownership scope
(`.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/registry-taxonomy-v1.md`,
DO-1, L297–313):

```text
O-1  governance authority — singular per concern
O-2  meaning-authority over the Families it declares
     (the Families hold that meaning locally, as
     delegated definition-authority)
O-3  the declaration of its Family set — which
     Families exist within its estate (open
     membership under FC-1..FC-7)
```

This is the authoritative statement of the Domains-own side of the
split: governance authority is singular per concern and belongs to the
Domain; Families exercise only delegated definition-authority held
locally; the Domain declares which Families exist.

### FM-7 — Families Hold

The relationship and advertisement records state the Families-hold side
(`.fugue/history/REGISTRY-ARCHITECTURE/RA-REL-3/registry-relationship-model-v1.md`,
§1, L50–66; `registry-advertisement-model-v1.md`, §1, L53–69):

```text
FM-7   Family = structural holder; flat; open by
       declaration under FC-1..FC-7
TP-1   Only Families hold
TP-3   Objects participate
FM-5   No grouping above Family
```

The taxonomy record ratifies the two invariants that protect this split
(`registry-taxonomy-v1.md`, TA-2, L132–148):

```text
INVARIANT 1 — AXES DO NOT MIX
  Ownership never appears as a classification
  level; classification never confers ownership.

INVARIANT 2 — ONLY FAMILIES HOLD
  The Family is the only structural holder in the
  taxonomy. Nothing holds above a Family (FM-5);
  nothing holds below one (TY-2).
```

### The supersession the catalogue records

The programme has already determined that the historical corpus phrase
"families own" is superseded. PRR-01 §5 A-3
(`.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md`,
L378–394):

```text
FAM  (registry-families)
    Family-ownership phrasing
    SUPERSEDED by TM-1 / FM-7 split
    (Domains own, Families hold).
```

The ADR catalogue scopes this ADR to finish that re-attribution
(`.fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md`,
§6, L705–768):

```text
family governance boundaries under
    TM-1 (Domains Own) and FM-7 (Families Hold)

family lifecycle: creation, evolution,
    retirement; member-domain disposition on
    lifecycle events

family-ownership re-attribution: the corpus
    phrase "families own" is superseded by the
    Domains-own/Families-hold split — the ADR
    decides what family authority actually is
    (ED-29 FFM-01/02 residuals)
```

And fixes the success criteria (same locator, L748–755):

```text
Governance model recorded that neither grants
    families ownership nor leaves holding
    boundaries undefined; lifecycle transitions
    typed and fail-closed
```

## 3.2 What the corpus asked of families (ED-29)

The retired concern ED-29 carries the historical family questions into
this ADR (`.fugue/future/ED-29-registry-family-federation-model.md`;
register entry `.fugue/future/future-concern-register.md` ED-29,
L780–813):

```text
FFM-01  family definition — what qualifies as a
        family, creation, ownership, retirement
FFM-02  allowed top-level families — governed
        schema? who defines types? arbitrary
        families allowed?
FFM-03  advertisement            EXPLAINED by AD-1
FFM-05  locality                 EXPLAINED by FED-4, DIS-5
FFM-06  sub-lattice              → ADR-FAM-02 territory
FFM-07  flattening               → ADR-FAM-02 territory
FFM-08  replication/delegation   → ADR-FAM-02 territory
```

The register entry records the retirement and the residue:

```text
ED-29 RETIRED — SUBSTANTIALLY EXPLAINED
(AD-PRR-01-01 §4, 2026-11-25)
open residue (family governance/lifecycle,
sub-lattice specifics, flattening, FFM-08
mechanics) carries into Families ADR scope
```

and the standing constraint:

```text
no new ownership created by registration
```

The merge table confirms the routing
(`adr-catalogue-01.md` §5, L172–177): Family Governance → ADR-FAM-01
(FFM-01/02 residuals; governance boundaries under TM-1/FM-7); Family
Lifecycle MERGED → ADR-FAM-01; Family Federation → ADR-FAM-02
(FFM-06/07/08 residuals).

## 3.3 What the ecosystem records observed (E-3, superseded phrasing)

Two ECOS-F platform-decision analyses describe registry families at
ecosystem scale using the pre-supersession vocabulary
(`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/platform-decisions/registry-families-pre-concern-analysis-2026-11.md`):

RA-03 topology comparison (L383–399): families are distributed — each
family "owns" its own resolution (corpus phrasing); governance stays
with owning systems; federation conveys location, not authority; the
family model is mesh-aligned with ADR-0143 D-4 (locator registry holds
WHERE, never who/what or authority).

RA-09 mesh compatibility (L730–746): "the Federated Registry is a
locator surface holding where; the families hold who/what and
authority."

Both analyses predate the TM-1/FM-7 supersession recorded by PRR-01.
Their observations (families remain sovereign; federation is their
choice; governance stays with owning systems) are consistent with
doctrine, but their ownership phrasing is not. The authority phrase in
the families-hold-who/what-and-authority form must be re-attributed:
authority belongs to Domains (TM-1, FED-1); families hold structure.
This re-attribution is a central object of this ADR.

## 3.4 Two senses of "Family" observed

The estate uses "Family" in two documented senses:

```text
Sense 1 (Taxonomy)   Family = structural holder of
                     record-classes within a Domain's
                     estate (FM-7, TP-1, TA-2; Families
                     are addressed as registries —
                     RA-REL-3 RL-3, L311–329)

Sense 2 (Ecosystem)  "registry families" = groupings of
                     registries / authority domains at
                     ecosystem scale (ECOS-F RA-03/RA-09;
                     ED-29 FFM-01/02)
```

Sense 2 is the object of this ADR per commission §4 ("How are related
authority domains governed as a family?"). The relationship between the
two senses is a reconciliation question for the analysis package: the
taxonomy Family holds record-classes (FM-7); the governance Family —
whatever it is determined to be — must neither duplicate nor violate
that holding discipline (FM-5: nothing holds above a Family).

## 3.5 Relationship-plane evidence

The relationship model has already dispositioned family-to-family edges
at the record plane (`registry-relationship-model-v1.md` RL-3, L311–329):

```text
Family → Family   REJECTED — no mechanism evidenced.
                  Families hold; they do not declare
                  references (RL-2-2: only Objects
                  declare). Where two Families'
                  contents relate, the relation is
                  expressed Object → Object across
                  Families. A Family-to-Family edge
                  would be an un-evidenced grouping-layer
                  analogue (cf. FM-5: no grouping above
                  Family).
```

This rejection is at the record-relationship plane. Commission FQ-4
asks about relationships between family members at the governance plane
(parent/child/peer/steward/affiliate between related authority domains)
— a different concern that must not silently import or contradict the
record-plane disposition.

---

# 4. Family Evidence Matrix

Classification: **K** = Known (verified locator), **U** = Unknown
(open), **A** = Assumed (labelled provenance).

| # | Claim | Class | Evidence |
|---|---|---|---|
| K-1 | TM-1: Domains own — governance authority singular per concern; meaning-authority over declared Families; Family-set declaration | K | RA-TAX-2 `registry-taxonomy-v1.md` DO-1 L297–313; adr-catalogue-01 §2 L46; PRR-01 §2 L83 |
| K-2 | FM-7: Families Hold — Family = structural holder, flat, open by declaration under FC-1..FC-7 | K | RA-REL-3 `registry-relationship-model-v1.md` §1 L50–66; `registry-advertisement-model-v1.md` §1 L53–69; RA-FED-5 `registry-federation-model-v1.md` §2 L67–83 |
| K-3 | TP-1 only Families hold; TP-3 Objects participate; FM-5 no grouping above Family | K | RA-REL-3 relationship model §1 L50–66; RL-3 L311–329 |
| K-4 | TA-2 invariants: axes do not mix; only Families hold; nothing above or below a Family | K | RA-TAX-2 `registry-taxonomy-v1.md` TA-2 L132–148 |
| K-5 | Corpus phrase "families own" SUPERSEDED by TM-1/FM-7 split (PRR-01 A-3) | K | PRR-01 findings §5 A-3 L378–394; §15 L937–941 |
| K-6 | ADR-FAM-01 scope = family governance boundaries under TM-1/FM-7; family lifecycle (merged from Family Lifecycle ADR); family-ownership re-attribution (ED-29 FFM-01/02 residuals) | K | adr-catalogue-01 §6 L705–727; §5 L172–177 |
| K-7 | Success criteria: governance model that neither grants families ownership nor leaves holding boundaries undefined; lifecycle transitions typed and fail-closed | K | adr-catalogue-01 §6 L748–755 |
| K-8 | ED-29 retired — substantially explained; FFM-01/02 residue → Families ADR; FFM-03/FFM-05 explained; FFM-06/07/08 → ADR-FAM-02 | K | future-concern-register.md ED-29 L780–813; ED-29 concern document; adr-catalogue-01 §5 L172–177 |
| K-9 | Stream E friction: family-ownership → domain-ownership re-attribution recorded as RegistryHub migration friction point | K | PRR-01 §9 L662–674 (item 2); adr-catalogue-01 §6 L757–768 |
| K-10 | Family→Family record-plane relationship edges REJECTED (grouping-layer analogue, FM-5) | K | RA-REL-3 relationship model RL-3 L311–329 |
| K-11 | Providers and Capabilities are accepted Families (WS-2 accepted set); Plugins REJECTED as a Family | K | RA-API-4 `registry-capability-model-v1.md` §2.1 L101–110 |
| K-12 | Federation = interaction across an authority boundary (FED-4); participation ≠ acceptance ≠ trust ≠ convergence; sole architectural topology = Multi-Authority Peer; federation never transfers authority/ownership/trust | K | ADR-0155 (docs/adr/); AD-ADR-FED-01-SUBMISSION-01 §6–§7, §10–§11, §16 |
| K-13 | Per-relationship visibility DETERMINED (declaration plane / evaluation plane) by ADR-0156 | K | AD-ADR-DISC-01-SUBMISSION-01 §19 |
| K-14 | Trust = local evaluation posture; trust evaluated never propagated; Provenance Federates, Trust Remains Local | K | ADR-0157; AD-ADR-TRUST-01-SUBMISSION-01 §6, §14 |
| K-15 | ADR-FAM-02 (Family Federation) routed as a future Wave 3 concern by ADR-0155 §21 and confirmed by ADR-0156 §23 / ADR-0157 §22 | K | AD-ADR-FED-01-SUBMISSION-01 §21; AD-ADR-DISC-01-SUBMISSION-01 §23; AD-ADR-TRUST-01-SUBMISSION-01 §22 |
| K-16 | Wave label divergence: catalogue records ADR-FAM-01 at Wave 3; commission sequences it as Wave 2 | K | adr-catalogue-01 §6 L707; ADR-FAM-01-COMMISSION-01 header — commission authoritative |
| U-1 | What the governance Family (Sense 2) is, architecturally, and how it reconciles with the taxonomy Family (Sense 1) | U | No adopted determination; reconciliation question for analysis |
| U-2 | Family membership model — declared/inferred/governed; establishment and removal mechanics; lifecycle transitions | U | Catalogue records the lifecycle decision space as genuinely open (§6 L737–746: "the family governance model itself was never designed") |
| U-3 | Family boundary model — relation to authority and federation boundaries (commission §11) | U | No adopted determination; commission directs determination |
| U-4 | Governance-plane relationship vocabulary standing (parent/child/peer/steward/affiliate) | U | Commission FQ-4 directs evaluation; record-plane disposition (K-10) does not answer it |
| U-5 | Whether membership interacts with Authority Trust / Use Trust (Layer A/B) | U | Expected answer is "no" by doctrine analogy (ADR-0157 §11 participation ≠ trust), but no family-scoped determination exists |
| U-6 | CON-2 expression at family scope | U | No family-scoped equivalent-understanding model recorded |
| A-1 | That family governance failures classify through FR-CAN-1 with no new failure classes | A | Assumed from standing doctrine pattern (ADR-0153 §14–15; ADR-0155 §14–15; ADR-0156 §14; ADR-0157 §15) — to be confirmed in analysis |
| A-2 | That FFM-02's "governed schema of family types" question resolves under TM-1 O-3 (Domain declares its Family set) rather than a central schema | A | Assumed from TM-1/FM-7 text — analysis to confirm |

---

# 5. Governance Review

## 5.1 What governance already exists at family scope

The corpus holds exactly one family-scoped governance grant, and it is
delegated, not owned. TM-1 DO-1 O-2: the Families hold meaning
locally "as delegated definition-authority" (K-1). Everything else at
family scope is a boundary condition:

```text
TM-1 O-1   governance authority singular per concern —
           held by the Domain, never the Family
TM-1 O-2   delegated definition-authority — held by the
           Family locally, granted by the Domain
TM-1 O-3   Family-set declaration — a Domain act
FM-5       no grouping above Family — no governance
           layer above the Family holding layer
TA-2       axes do not mix — governance authority
           never confers classification and
           classification never confers ownership
```

## 5.2 What the Wave 1/Wave 2 doctrine adds

The Wave 1/Wave 2 ADRs fix the environment family governance must
operate in without participating in it:

```text
ADR-0153   authority scope SHALL NOT widen during
           resolution — a family construct cannot
           become a scope-widening mechanism
ADR-0154   declaration admission governance — pre-
           resolution governance of declarations;
           family declarations would enter the estate
           through this governance, not around it
ADR-0155   federation is authority-boundary-crossing
           interaction; participation ≠ trust; family
           governance "bounds who may federate"
           only in the catalogue's loose sense — the
           FED-4 test, not family membership, decides
           engagement per interaction
ADR-0156   per-relationship visibility is declaration-
           plane; family relationships, if declared,
           would be declared-state consumed by
           visibility/discovery, never a new gate
ADR-0157   trust is evaluated locally at Layer A/B;
           provenance federates; a family membership
           fact is at most provenance-adjacent
           declared state, never a trust verdict
```

## 5.3 Governance gap

The catalogue is explicit about what is missing (K-6, K-7):

```text
The family governance model itself was never
    designed — only its boundaries were held by
    doctrine. Large genuinely-open decision space:
    family authority scope, lifecycle authority,
    member disposition rules
```

The open decision space this ADR must fill, per commission §6:

```text
FQ-1   family definition
FQ-2   membership model (establish, remove, declared/
       inferred/governed)
FQ-3   family boundary vs authority vs federation
       boundaries
FQ-4   governance-plane relationship vocabulary
FQ-5   family-scope governance authority; what remains
       local; what may never transfer
FQ-6   family authority claims; whether membership can
       modify authority/trust/resolution/visibility
FQ-7   membership vs Authority Trust / Use Trust
FQ-8   membership vs federation participation
FQ-9   failure semantics through FR-CAN-1
FQ-10  CON-2 at family scope
FQ-11  family surface model (membership, governance,
       boundary, relationship, delegation)
```

plus the catalogue scope items not restated as commission questions but
bound by the merge decision: family lifecycle (creation, evolution,
retirement, member-domain disposition) and the ED-29 FFM-01/02 residue
(definition + top-level family schema).

---

# 6. Membership Inventory

Observed membership-shaped facts across the estate:

```text
MI-1  Taxonomy Family membership (Sense 1)
      Objects participate in Families (TP-3);
      Families hold record-classes (TP-1); the
      Domain declares its Family set (TM-1 O-3),
      open under FC-1..FC-7.
      [K — RA-TAX-2 DO-1; RA-REL-3 §1]

MI-2  Accepted Family set (WS-2)
      Providers and Capabilities are accepted
      Families; Plugins REJECTED as a Family.
      [K — RA-API-4 capability model §2.1 L101–110]

MI-3  Ecosystem family membership (Sense 2)
      ED-29 FFM-01: what qualifies as a family,
      creation, ownership, retirement — UNDETERMINED
      at corpus time; carried here as residue.
      [K — ED-29; register entry]

MI-4  Top-level family schema
      ED-29 FFM-02: governed schema? who defines
      types? arbitrary families allowed? —
      UNDETERMINED at corpus time.
      [K — ED-29; register entry]

MI-5  Federation participation (contrast case)
      Participation = declared visibility + provenance
      carriage + cross-domain conformance obligations;
      participation implies none of trust/authority/
      compatibility. The membership/participation
      distinction the commission §10 anticipates has
      a ratified analogue here.
      [K — AD-ADR-FED-01-SUBMISSION-01 §10–11]

MI-6  No inference path
      No doctrine anywhere permits membership to be
      inferred from references, topology, transport
      or runtime shape (cf. ADR-0155 §7: federation
      determined by authority boundary crossing, not
      topology/transport/runtime/storage; ADR-0156 §16:
      discovery surface = execution scope, not storage/
      deployment/topology/ownership scope). A declared-
      only membership model would be consistent with
      the whole doctrine pattern.
      [K — doctrine pattern; A-2-adjacent]
```

---

# 7. Observations And Divergences

```text
OD-1  Naming divergence (two senses of "Family")
      Sense 1 (taxonomy holder) and Sense 2 (ecosystem
      governance grouping) coexist in the record. The
      candidate ADR must reconcile them explicitly or
      the estate carries an ambiguity into adoption.
      Recorded here as the central reconciliation
      question.

OD-2  Ownership phrasing divergence
      ECOS-F RA-03/RA-09 use "families own ... authority"
      phrasing, superseded by PRR-01 A-3 (TM-1/FM-7).
      Historical finding unchanged; the re-attribution
      is this ADR's object (K-5, K-9).

OD-3  Wave label divergence
      Catalogue: Wave 3. Commission: Wave 2. The
      commission is the authoritative instrument; the
      catalogue entry is a historical planning record
      and is not amended.

OD-4  RegistryHub re-attribution
      Family-ownership → domain-ownership re-attribution
      is a recorded Stream E friction point (PRR-01 §9
      item 2). This ADR authorises no implementation
      change; the friction remains recorded.
```

---

# 8. Unknowns Carried To Analysis

```text
U-1  Governance Family vs Taxonomy Family reconciliation
U-2  Membership model and lifecycle transitions
U-3  Boundary model (family/authority/federation)
U-4  Governance-plane relationship vocabulary standing
U-5  Membership/trust interaction
U-6  Membership/federation interaction
U-7  Family failure semantics through FR-CAN-1
U-8  CON-2 expression at family scope
U-9  Family surface model (architectural vs
     implementation-class)
U-10 FFM-01/02 disposition (definition; top-level
     family schema)
```

All ten are addressed in the analysis package (D-FAM-2) and dispositioned
in the candidate ADR (D-FAM-3).

---

```text
END OF CAND-0158 DISCOVERY PACKAGE
```
