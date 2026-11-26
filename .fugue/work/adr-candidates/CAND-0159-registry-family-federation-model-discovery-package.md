# DISCOVERY PACKAGE — Family Federation Model
## CAND-0159 (Deliverable D-FAMFED-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 3
**ADR:** ADR-FAM-02 — Family Federation Model
**Artefact:** CAND-0159-registry-family-federation-model-discovery-package.md
**Commission Deliverable:** D-FAMFED-1 (`adr-fam-02-discovery.md`) per ADR-FAM-02-COMMISSION-01 §8
**Status:** SUBMITTED — DISCOVERY, NO-POSITION VOICE
**Date:** 2026-11-26
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-FAM-02-COMMISSION-01
- Source Refs: ADR-FAM-02-COMMISSION-01; AD-ADR-FAM-01-SUBMISSION-01 (§22/§24 routing of FFM-06/07/08 and NEST W-2); AD-ADR-FED-01-SUBMISSION-01; AD-ADR-DISC-01-SUBMISSION-01; AD-ADR-TRUST-01-SUBMISSION-01; ADR-0151..0158; adr-catalogue-01 (§5 merge table L172–177; §6 ADR-FAM-02 inventory L772–815; dependency table L945–948; routing table L1048–1059); ED-29 concern document and future-concern-register entry (L780–813); PRR-01 findings (§5 A-3 NEST residue L385–400; §12 disposition table L935–946; §15); ECOS-F RA-03/RA-09 (platform-decisions pre-concern analysis); ADDR-01 Fabric Scope Clarification (AD-ADR-ADDR-01-SUBMISSION-01 §14); RA-FED-5 registry-federation-model-v1 (FED-1 L404–450; FED-2 L622–664; FED-4 L805–870) and registry-discovery-model-v1 (DIS-5 L645–700); RA-TAX-2 registry-taxonomy-v1 (DO-1 L297–313; TA-2 L132–148); RA-REL-3 registry-relationship-model-v1 (§1 L50–66; RL-3 L311–329); RA-API-4 registry-capability-model-v1 (§2.1)
- Disposition Authority: external

**Voice.** This is a discovery package in no-position voice. It
records what the corpus says, classifies evidence, and poses the
unknowns for analysis. It adopts nothing, recommends nothing and
dispositions nothing.

---

# 1. Commission Consumption

```text
ADR-FAM-02-COMMISSION-01 — APPROVED TO COMMENCE
  Governing question  How do declared family structures
                      participate in federated architectures?
  Mandatory questions FFQ-1 .. FFQ-12
  Routing obligations FFM-06, FFM-07, FFM-08, NEST W-2 —
                      each SHALL be Determined or Further
                      Routed (commission §7)
  Constraints §10     SHALL NOT redefine Identity,
                      Addressability, Resolution,
                      Federation, Discovery, Trust or
                      Family Governance; SHALL NOT authorise
                      implementation; SHALL NOT create new
                      authority ownership
  Principle §11       membership establishes structure only;
                      the ADR determines whether family
                      federation establishes any capability
                      or remains structural only; any
                      authority/trust/ownership conclusion
                      requires explicit justification
  Acceptance criteria AC-FAMFED-1 .. AC-FAMFED-17
```

Wave observation: the commission sequences ADR-FAM-02 at **Wave 3**,
consistent with the catalogue's Wave 3 label (catalogue §6 L775) and
AD-PRR-01-01 Wave 3 naming (catalogue L176). The prior determination
(AD-ADR-FAM-01-SUBMISSION-01) recorded Wave 2 SUBSTANTIALLY COMPLETE
with ADR-FAM-02 as the next authority event; no conflict — the
commission is the authoritative sequencing instrument.

---

# 2. Family Federation Doctrine Summary (what the corpus fixes)

All standing doctrine consumed unchanged:

```text
ADR-0151  Identity
ADR-0152  Addressability — authority designation;
          designation-not-grant; Fabric Scope Clarification
          (sub-lattice = fabric-scoped designation:
          locator context/scope/operational boundary;
          NEVER authority, authority source or authority
          grant; authority derives from Authority Domains
          under FED-1/FED-4, not from fabric placement,
          bridge participation, lattice membership or
          topology)
ADR-0153  Resolution — RG-1..RG-5 complete (RG-6 REJECTED);
          scope non-widening; failure-ownership precedence
ADR-0154  Declaration Admission Governance — pre-resolution
          admission; construct/ingest/validate/arbitrate/
          coerce precedes discovery
ADR-0155  Federation — FED-4 per-interaction test;
          participants are AUTHORITY DOMAINS (§10);
          never-transfer triad Authority/Ownership/Trust
          (§6); replicas/caches/meshes/bridges/proxies are
          NOT federation merely by existing (§7);
          visibility federates, authority remains local,
          resolution consults authority, trust remains
          local (§9); Multi-Authority Peer sole
          architectural topology (§16–17); Boundary-
          Constructs Clarification (§15)
ADR-0156  Discovery — discovery = candidate knowledge
          construction; discoverable ⊆ visible ∩ operation
          scope; governance filter → collection filter →
          discovery execution → candidate set; provenance
          preserved and extended, never replaced;
          per-relationship visibility (declaration plane
          owns relationship variation; evaluation plane
          requester-relative) (§19); two canonical filters
          only (§13)
ADR-0157  Trust — trust = local evaluation posture; Layer A
          (authority claim accepted?) / Layer B (capability
          exercised?); trust evaluated never propagated;
          six-element provenance chain PR-1..PR-6 with
          carriage floor (MUST/MAY/MUST NOT travel);
          Provenance Federates, Trust Remains Local
ADR-0158  Family Governance — Family (Governance) = declared
          governance grouping holding declared membership,
          boundary and governance structure and nothing
          else; membership declared/governed/typed/
          fail-closed, never inferred; MEMBERSHIP
          ESTABLISHES STRUCTURE ONLY (structural, not
          evaluative); family boundary = governance scope,
          traversal confers nothing; relationships
          Governs/Holds/Participates/Peers-With;
          Parent/Child/Affiliate NOT adopted; Steward =
          governance role, not superior authority; only
          family authority claim = TM-1 delegated
          definition authority; membership cannot modify
          authority/trust/resolution/visibility; only
          FED-4 determines whether an interaction
          federates
FED-1     federation unit = Authority Domain (RA-FED-5
          L404–450: meaning carried by Objects, authority
          carried by Domains)
FED-2     visibility and propagation are distinct; state
          does not propagate (RA-FED-5 L622–664)
FED-4     authority boundary = federation boundary,
          per interaction (RA-FED-5 L805–870; ratified at
          federation scope by ADR-0155)
DIS-5     a Domain may expose visibility without exposing
          authority and without transferring authoritative
          state (RA-FED-5 registry-discovery-model-v1
          L645–700; ratified by ADR-0155 §9)
TM-1      Domains Own (O-1 governance authority singular
          per concern; O-2 delegated definition-authority
          held locally; O-3 family-set declaration)
FM-7      Families Hold (taxonomy scope; record classes)
TP-1/TP-3 Only Families Hold / Objects Participate
FM-5      No Grouping Above Family
RL-3      record-plane Family→Family edges REJECTED
          (grouping-layer analogue; RA-REL-3 L311–329)
CON-2     Equivalent Understanding
TR-LAYER-1  Layer A / Layer B
FR-CAN-1  Canonical failure taxonomy (FF-1..FF-10)
```

Corpus posture on the three ED-29 residuals (catalogue §6
L779–800, authoritative planning summary):

```text
FFM-06 sub-lattice       open — sub-lattice specifics;
                         note ADDR-01 §14 already adopted
                         a sub-lattice model at
                         ADDRESSABILITY scope (fabric-
                         scoped designation) — the FAM-02
                         question is what remains for
                         family structure
FFM-07 flattening        "superseded in principle by
                         FED-2/DIS-5 (state does not
                         propagate); the ADR decides what
                         remains (FFM-07)"
FFM-08 replication/      "superseded in principle by
caching mechanics        FED-2/CON-2; the ADR decides
                         permitted local caching of
                         visibility versus authoritative
                         state (FFM-08)"
```

ED-29 original concern language (future-concern-register L780–813;
concern document §FFM-06/07/08): sub-lattice integration ("how do
nested lattices participate" — ownership domains, runtime
boundaries, deployment boundaries, discovery behaviour); flattening
("federation maintains topology while consumers receive flattened
views" — at what layers is flattening allowed); replication and
delegation ("appropriate models for replication, caching,
delegation, mirroring, exchange").

NEST residue (PRR-01 §5 A-3 L385–400): NEST nesting conditions
C-1/C-2/C-3 (one owning registry per entry; topology presents but
does not invent authority) EXPLAINED by FED-4 and DIS-5. OPEN
residue: per-relationship nesting reading choice; **W-2 cross-level
references** — RECOMMENDED ROUTING "relationships follow-up under
ADR scope, not architecture discovery"; PRR-01 §12 table L941:
"NEST per-relationship readings, W-2 cross-level refs — OPEN —
Families/Relationships ADR". Catalogue routing table L1059: W-2
cross-level refs → ADR-FAM-02.

Note on the per-relationship reading residue: ADR-0156 §19
determined Per-Relationship Visibility (declaration plane owns
relationship variation; evaluation plane requester-relative) — this
appears to consume the "per-relationship nesting reading" residue at
visibility scope; confirmation is an analysis question (U-6).

---

# 3. Evidence Matrix

## Known (K) — locators

```text
K-1   FED-1 federation unit = Authority Domain
      (RA-FED-5/registry-federation-model-v1.md L404–450)
K-2   FED-2 visibility/propagation distinct; state does not
      propagate (RA-FED-5/registry-federation-model-v1.md
      L622–664)
K-3   FED-4 authority boundary = federation boundary,
      per interaction (RA-FED-5 L805–870; ADR-0155 §6–7)
K-4   DIS-5 visibility federates; authoritative state
      remains local (RA-FED-5/registry-discovery-model-v1.md
      L645–700; ADR-0155 §9)
K-5   ADR-0155 §6 never-transfer triad — federation never
      transfers Authority, Ownership, Trust
K-6   ADR-0155 §7 not-federation clarification — replicas,
      caches, meshes, bridges, proxies are not federation
      merely by existing; they participate in federation
      only when an interaction crosses an authority boundary
K-7   ADR-0155 §10 federation participants are Authority
      Domains; participation = declared visibility,
      provenance carriage, cross-domain conformance
      obligations; participation implies none of trust,
      authority, compatibility
K-8   ADR-0155 §16–17 Multi-Authority Peer sole
      architectural topology; hub/mesh/bridge/proxy
      implementation-class; authority topology ≠
      deployment shape
K-9   ADR-0155 §15 Boundary-Constructs Clarification —
      boundary-construct failure precedes boundary
      evaluation; malformed construct invalidates
      downstream evaluations (FF-8 precedence)
K-10  ADR-0156 §19 per-relationship visibility —
      declaration plane owns relationship variation;
      evaluation plane requester-relative
K-11  ADR-0156 §13 two canonical discovery filters only
      (governance, collection); visibility = consumed
      substrate; participation = federation boundary gate
K-12  ADR-0157 §11 provenance carriage floor — MUST/MAY/
      MUST NOT travel; FF-9 on floor failure
K-13  ADR-0157 §14 Provenance Federates, Trust Remains
      Local; RG-5 complete and unchanged
K-14  ADR-0158 §6–7 Family (Governance) definition and
      reconciliation; family holds declared structure and
      nothing else; not an owner
K-15  ADR-0158 §9 Membership Independence — membership
      establishes structure only; structural, not
      evaluative
K-16  ADR-0158 §10–11 Family Boundary = governance scope;
      relations to authority/federation boundaries
      OPTIONAL; traversal confers nothing; crossing
      changes nothing until another concern evaluates the
      declared structure
K-17  ADR-0158 §12 architectural relationships Governs/
      Holds/Participates/Peers-With; Parent/Child/Affiliate
      NOT adopted; no further relationship classes
K-18  ADR-0158 §14 Steward Clarification — steward is a
      governance role; may not govern authority evaluation,
      trust, resolution, visibility
K-19  ADR-0158 §15 only family-scoped authority claim =
      TM-1 delegated definition authority; membership
      cannot modify authority/trust/resolution/visibility
K-20  ADR-0158 §17 authorities may federate without
      membership; members may refuse; only FED-4 gates
      federation; family governance rules may constrain
      what members declare but can never create or veto a
      federation interaction FED-4 engages
K-21  ADR-0158 §20 delegation restated-not-new; delegation
      mechanics, election, quorum implementation-class
K-22  ADDR-01 §14 Fabric Scope Clarification — sub-lattice
      model adopted at addressability scope; fabric scope =
      locator context/scope/operational boundary; SHALL
      NOT be interpreted as authority, authority source or
      authority grant; authority derives from Authority
      Domains under FED-1/FED-4, not from fabric placement,
      bridge participation, lattice membership or topology
      (AUTHORITY-AD-ADR-ADDR-01-SUBMISSION-01 §14)
K-23  RL-3 record-plane Family→Family edges REJECTED
      (RA-REL-3/registry-relationship-model-v1.md L311–329;
      grouping-layer analogue; FM-5 discipline)
K-24  TM-1 O-2 delegated definition-authority — held
      locally by Families, granted by a Domain, never
      self-originated (RA-TAX-2/registry-taxonomy-v1.md
      DO-1 L297–313)
K-25  FM-5 no grouping above Family; TA-2 axes do not mix
      (RA-TAX-2 L132–148)
K-26  ED-29 FFM-06/07/08 original concern language
      (.fugue/future/ED-29-registry-family-federation-
      model.md L349–408; future-concern-register L780–813)
K-27  PRR-01 §5 A-3 NEST residue — C-1/C-2/C-3 EXPLAINED by
      FED-4/DIS-5; W-2 cross-level references OPEN
      (PRR-01/prr-01-findings-v1.md L385–400; §12 table
      L941)
K-28  Catalogue §6 ADR-FAM-02 inventory — FFM-07 superseded
      in principle by FED-2/DIS-5; FFM-08 superseded in
      principle by FED-2/CON-2; ADR decides permitted
      local caching of visibility versus authoritative
      state (adr-catalogue-01.md L772–815)
K-29  ADR-0154 Declaration Admission Governance — declared
      state enters the exercise estate through the
      admission pipeline; governance precedes discovery
K-30  ECOS-F RA-03 (L383–399) families distributed /
      RA-09 (L730–746) mesh compatibility — ownership
      phrasing pre-supersession (PRR-01 A-3), consumed as
      historical context only
```

## Unknown (U) — carried to analysis

```text
U-1   Whether family federation "establishes any
      capability" beyond structural participation, or
      remains structural only (commission §11 requires an
      explicit determination)
U-2   Whether a family forms a lattice/sub-lattice in any
      architectural sense, or whether the ADDR-01 fabric-
      scope sub-lattice model fully consumes FFM-06 at
      family scope
U-3   What, if anything, of flattening remains
      architectural once FED-2/DIS-5 are applied — and
      whether "flattened views" are rendering-class
      projections of federated visibility
U-4   The exact local-caching boundary for visibility
      versus authoritative state (FFM-08 residue named by
      the catalogue L788–792) and its failure semantics
U-5   The delegation boundary across families: what may be
      delegated within a family's declared governance
      rules vs what may never be delegated; whether any
      cross-family delegation exists that is not
      peer-domain governance coordination
U-6   Whether ADR-0156 §19 per-relationship visibility
      fully discharges the NEST "per-relationship nesting
      reading" residue, leaving W-2 as the only NEST item
U-7   The cross-level reference model: which references
      may exist between family scope, member scope and
      authority scope; which are prohibited; interaction
      with RL-3's record-plane rejection
U-8   Whether family structures may participate directly
      in federation or only as declared state consumed by
      authority-domain participants (FFQ-7)
U-9   Whether family structures can be trust subjects
      (FFQ-9) — preliminary corpus reading says no
      (families are neither authorities nor capabilities;
      K-14/K-19), to be confirmed against TR-LAYER-1
U-10  Family-federation failure mapping detail — which
      existing classes cover malformed family-federation
      constructs and whether FF-8 precedence (K-9)
      extends unchanged
```

## Assumed (A) — declared assumptions

```text
A-1   The commission's routing obligations (FFM-06/07/08,
      NEST W-2) are exhaustive of the family-federation
      residue; no further family-federation concern
      exists outside them
A-2   ADR-0158's Family Boundary Clarification ("crossing
      a family boundary changes nothing") governs all
      family-federation traversal analysis; no family
      act gates or widens federation
A-3   The Wave 3 label is authoritative for sequencing;
      the catalogue's Wave 3 alignment (K-28 context) is
      consistent and no divergence needs recording
```

---

# 4. Routing Review (state at discovery)

```text
FFM-06 sub-lattice        → this ADR (commission §7;
                            catalogue L1048; ADR-0158 §22)
FFM-07 flattening         → this ADR (commission §7;
                            catalogue L1049; ADR-0158 §22)
FFM-08 replication/
delegation mechanics      → this ADR (commission §7;
                            catalogue L1050; ADR-0158 §22)
NEST W-2 cross-level refs → this ADR (commission §7;
                            catalogue L1059; PRR-01 §12 L941)
NEST per-relationship
readings                  → plausibly consumed by
                            ADR-0156 §19; confirm at
                            analysis (U-6) — if not fully
                            consumed, route or determine
                            here per commission §7
CRI-LT-1                  → unchanged; empirical
                            validation outstanding; catalogue
                            dependency table L948 notes
                            ADR-FAM-02 feeds CRI-LT-1 Stage
                            3/5 scenarios — no gate created
```

---

# 5. Sub-Lattice Inventory (deliverable requirement)

```text
SI-1  ADDR-01 sub-lattice model (adopted): sub-lattice =
      fabric-scoped designation at addressability scope;
      locator context/scope/operational boundary; never
      authority (K-22)
SI-2  NEST nested-lattice-registry-hierarchy (ECOS
      historical): nesting conditions C-1/C-2/C-3 — one
      owning registry per entry; topology presents but
      does not invent authority — EXPLAINED by FED-4/DIS-5
      (K-27)
SI-3  Family (Governance) declared grouping (ADR-0158): a
      governance overlay over related authority domains;
      holds declared structure, nothing else (K-14)
SI-4  FM-7/TP-1 Family (Taxonomy): record-class holder;
      flat; nothing above it (K-25)
SI-5  RL-3 record-plane: Family→Family edges rejected —
      no grouping-layer lattice at record plane (K-23)
SI-6  FED-1: federation unit = authority domain — no
      lattice of authorities above the peer topology
      (K-1; ADR-0155 §16)
SI-7  FFM-06 concern language: "nested lattices participate"
      across ownership domains, runtime boundaries,
      deployment boundaries, discovery behaviour (K-26)
```

Preliminary reading (recorded, not adopted): the corpus contains
NO authority-side lattice above the Multi-Authority Peer topology.
Every "lattice" construct in the estate is either fabric-scope
addressability (SI-1), taxonomy record-classing (SI-4), or rejected
record-plane grouping (SI-5). The analysis must determine whether
family structure adds any lattice layer (U-2) or is a declared
governance overlay consumed at existing planes.

---

# 6. Observations

```text
OD-1  The estate has already twice rejected authority-side
      hierarchy: FM-5 (nothing above a taxonomy Family)
      and RL-3 (record-plane Family→Family rejected).
      Family-federation mechanics must not re-introduce
      what those determinations rejected.
OD-2  The catalogue frames FFM-07/FFM-08 as "superseded in
      principle" by FED-2/DIS-5/FED-2/CON-2 — the ADR's
      job is to decide what remains, not to re-litigate
      the principle (K-28).
OD-3  ADDR-01 §14 already adopted "the sub-lattice model"
      at addressability scope. FFM-06's family-scope
      question must be answered consistently with it or
      explicitly layered — redefinition is prohibited
      (commission §10).
OD-4  ADR-0158 §20 left delegation MECHANICS
      implementation-class while restating the delegated
      definition-authority FACT. FFM-08's "delegation"
      component is therefore mechanics-class unless the
      analysis finds an unadopted architectural principle
      (U-5).
OD-5  The commission's §11 principle (does family
      federation establish any capability?) maps directly
      onto ADR-0158's Membership Independence
      Clarification; the consistent posture would extend
      "structural, not evaluative" to federation
      participation. Confirmation is an analysis question
      (U-1).
```

---

# 7. No-Position Closer

This package records doctrine, evidence and unknowns. It adopts
nothing, recommends nothing and dispositions nothing. All FFM-06/
07/08 and NEST W-2 dispositions, the capability question
(commission §11) and every FFQ-1..FFQ-12 answer are reserved for
the analysis package and the Authority's disposition.

---

```text
END OF DISCOVERY PACKAGE CAND-0159 (D-FAMFED-1)
```
