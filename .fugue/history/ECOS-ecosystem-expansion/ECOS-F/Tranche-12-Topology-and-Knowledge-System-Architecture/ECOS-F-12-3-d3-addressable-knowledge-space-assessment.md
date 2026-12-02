# ECOS-F-12-3-d3 — Addressable Knowledge Space Assessment

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3).
**Consumes:** AD-12-2-R1..R3, AD-12-2-R9 (routing), TD-7R, AS-1..AS-4 (the :12:2 addendum findings, consumed per SD-12-2-R2), DT-1..DT-6, N-1/N-2/N-5, ADR-0152 (D-A..D-K; D-F locator-layer scoping; Fabric Scope Clarification), ADR-0151 (D-2/D-3), IA-02/IA-03 (candidate grade), W-1, RIA-04.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** every determination states where authority does not live and where authority does live.
**Note on terminology (TD-7R):** "Addressable Knowledge Space" is the canonical name for the concept routed here by AD-12-2-R9. The legacy term "sub-lattice" is retired in new records and appears below only where quoting prior instruments.

---

## 1. What an Addressable Knowledge Space Is (AKS-1 — answers AQ-3)

```text
AKS-1  An ADDRESSABLE KNOWLEDGE SPACE is a COMPOSITION of existing
       ratified constructs, presenting as a named, bounded, governed
       view over knowledge within a single Authority Domain. It is
       composed of:

       (a) AUTHORITY DESIGNATION — an explicit locator authority
           designation referencing the containing Authority Domain
           (ADR-0152 D-D). The space exists INSIDE one authority
           domain; it never spans one.

       (b) LOCATOR-LAYER SCOPE CONTEXT — Fabric Scope where the
           space is addressed cross-fabric; implicit local context
           otherwise (ADR-0152 Fabric Scope Clarification; d1 AM-1/
           AM-5). Scope context is locator context, never authority.

       (c) NAMESPACE-PATH ORGANISATION — the namespace hierarchy as
           a KEY CONVENTION inside the namespace string (ADR-0151
           D-3; ADR-0152 D-G). The path segments that name a space
           are organisational; traversal of the hierarchy belongs
           to discovery, never to registry storage.

       (d) DISCOVERY SCOPE BOUNDS — the space's artefacts are
           discoverable within Discovery Scopes (F:9.2), evaluated
           under the governance filter (d2 DM-1/DM-6).

       (e) COLLECTION-DERIVED VISIBILITY FILTERS — where collections
           exist over the space's artefacts, they operate as
           optional accelerators, never boundaries (d2 DM-8;
           ADR-0125 D-9).

       The space is BOUNDED (its artefacts share designation and
       namespace path), GOVERNED (visibility and authority flows
       apply per the ratified instruments) and ADDRESSABLE (its
       artefacts are individually addressable; the space itself is
       named by convention, not by a record).
```

Basis: AS-1..AS-4 (the :12:2 addendum established that the logical, addressable, governed knowledge space is expressible entirely by existing ratified constructs); AD-12-2-R1/R3; ADR-0152 D-F/D-G; IA-03 §5 namespace behaviour.

**Authority statement (TR-10):** where authority does not live: in the space, its name, its path or its bounds — the space is not an authority domain, topology node (authority-boundary sense) or federation participant. Where authority does live: in the containing Authority Domain, via recorded acts; the space inherits governance flows from that domain and creates none.

## 2. Not First-Class (AKS-2 — answers AQ-4, RG-12-3-D, RG-12-3-E)

```text
AKS-2  The Addressable Knowledge Space is NOT A FIRST-CLASS
       ARCHITECTURAL CONSTRUCT.

       Determination grounds:

       (1) N-2 NODE TEST — "Would the construct survive any
           reasonable implementation change?" A space's bounds
           are naming/organisation conventions (namespace path,
           collection membership, discovery scope values); these
           vary with reasonable implementation and organisation
           choices. A construct whose extent is convention-
           dependent fails the admission discipline. (First-class
           status was also pre-signalled by AD-12-2-R2: an
           Addressable Knowledge Space ≠ Topology Node — and
           under DT-1/DT-2, nodes are authority domains; the
           space exercises no authority and so cannot be a node.)

       (2) DT-6 SINGLE-AUTHORITY-DOMAIN REDUCTION — every
           observation attributable to an Addressable Knowledge
           Space reduces to a construct already definable within
           a single authority domain (AKS-1 (a)–(e)); nothing
           requires a new ontological primitive.

       (3) DT-1/DT-2 — topology (authority-boundary sense) is
           exhausted by authority domains; the space introduces
           no authority boundary.

       Consequently:

       - the space is a COMPOSITION of ratified constructs (AKS-1);
       - it presents as a DERIVED NAMED VIEW at the locator plane
         (organisational naming), organisation plane (namespace
         path) and visibility plane (collection-derived filters) —
         the three TD-7R lawful senses;
       - it creates NO NEW RECORD CLASS and NO NEW AUTHORITY.
```

This answers RG-12-3-D (YES — in the restricted composition sense of AKS-1) and RG-12-3-E (NO — not first-class) explicitly and separately.

**Authority statement:** first-class status would imply architectural standing the space does not earn; authority remains solely in authority domains.

## 3. Commission §6 Alternative Evaluation (AKS-3)

| Alternative | Disposition | Rationale |
|---|---|---|
| First-class construct | **REJECTED** | Fails N-2 admission discipline (AKS-2 ground 1); fails DT-6 reduction; AD-12-2-R2 excludes node standing and the space exercises no authority (DT-2) |
| Composition of existing constructs | **ADOPTED** | AKS-1 (a)–(e) are each ratified or governing; AS-4 (the space is expressible entirely by existing ratified constructs) |
| Derived view | **ADOPTED** — presentation sense | The space presents as a named view over the composition; the view has no independent ontological standing (N-5/W-1: naming is presentation-class) |
| Governance surface | **NO** | Governance lives in authority domains via recorded acts; visibility flows are ratified mechanisms (ADR-0133), not surfaces of a new object; RBAC/permission/audit remain GOV-owned (AD-12-2-R6) |
| Addressing surface | **YES** — primary architectural identity | The concept's architectural value is at the locator/organisation planes: it names a bounded addressing context (d1 AM-2/AM-5). This is the sense in which the concept survives |
| Something else | No further category identified | — |

**Authority statement:** the dispositions create no authority; the space remains authority-transparent.

## 4. Representation Without Violating the Topology Model (AKS-4 — answers AQ-10)

```text
AKS-4  An Addressable Knowledge Space is represented WITHOUT
       violating DT-1, DT-2 or DT-6 by LOCATOR-LAYER SCOPING
       COMPOSITION (ADR-0152 D-F), never as an authority domain or
       topology node (authority-boundary sense).

       Decomposition of the review examples (SR-12-2-A):

       lattice://finance/supplier-invoicing
         scheme       lattice        — system scheme family
                                     (rendering; AM-6: no scheme
                                     maps to authority by syntax)
         authority    finance        — AUTHORITY DESIGNATION
                                     (ADR-0152 D-D): references
                                     the Authority Domain, never
                                     a grant
         path         supplier-invoicing
                                     — NAMESPACE PATH (key
                                     convention; organisational;
                                     traversal → discovery)

       assertion://finance/supplier-invoicing/a67be563
         scheme       assertion      — artefact-type scheme
                                     family (IA-03 §3.1; AM-6)
         authority    finance        — authority designation
         path         supplier-invoicing/a67be563
                                     — namespace path + identity
                                     name; a version-omitted
                                     shorthand is a request form
                                     (ADR-0152 D-C: resolution
                                     input, loud-failing); full
                                     identity is
                                     namespace/name@version
                                     (ADR-0151 D-1)

       In both forms the "space" is the naming context formed by
       designation + namespace path. The space name is
       ORGANISATIONAL PRESENTATION (N-5; W-1 disposition: locator
       depth is presentation-class, never authority-class). No
       element of either form is an authority domain, topology
       node (authority-boundary sense) or federation participant.
```

The decomposition demonstrates AQ-10 compliance: each surface element maps onto a ratified layer (L1 identity / L2 reference / L3 locator with designation / L4 discovery), and the space emerges from the composition rather than being a new element.

**Authority statement:** representation elements reference authority by designation only; authority does not live in paths, schemes or space names.

## 5. Elevation Question (AKS-5)

```text
AKS-5  Whether an Addressable Knowledge Space should be ELEVATED
       into a first-class architectural construct remains ROUTED
       TO :12:5 Collaboration Boundary Determination
       (AD-12-2-R10 — unchanged by :12:3).

       :12:3 records the addressing-layer finding: NO ADDRESSING
       NEED REQUIRES ELEVATION. All addressing behaviour
       attributable to such spaces is delivered by the AKS-1
       composition (determinism-of-intent classification, d1
       AM-3; designation, d1 AM-4; namespace convention, d1 AM-5;
       discovery scoping, d2 DM-6; collection filters, d2 DM-8).

       :12:5 may weigh collaboration-boundary grounds (visibility
       scoping, governed surfaces, VD-1..VD-3 convergence) for
       elevation independently of this finding.
```

**Authority statement:** no elevation determination is made here; authority implications of any future elevation remain :12:5's subject under the authority-axis completeness test.

## 6. Terminology Disposition (AKS-6)

```text
AKS-6  TD-7R applied:

       - "ADDRESSABLE KNOWLEDGE SPACE" is the canonical name of
         the concept in all F:12 records from this deliverable
         forward.
       - "SUB-LATTICE" is RETIRED in new records. Where it must
         appear (quoting prior instruments), it is lawful only in
         the TD-7R restricted sense — an explicitly-identified
         locator-plane, organisation-plane or visibility-plane
         usage — and never implies Authority Domain, topology
         node (authority-boundary sense) or federation
         participant.
       - No re-definition of the concept is adopted beyond AKS-1;
         terminology drift is prevented by citing this record.
```

**Authority statement:** terminology confers no authority; the naming discipline exists to prevent authority-implying readings of the retired term.

---

## 7. Inputs Consumed and Grade Notes

- **Governing determinations:** AD-12-2-R1..R3, AD-12-2-R9, TD-7R, DT-1..DT-6, N-1/N-2/N-5.
- **Addendum findings (consumed per SD-12-2-R2):** AS-1..AS-4 (`ECOS-F-12-2-review-addendum-addressable-spaces.md`).
- **Ratified:** ADR-0151 (D-1..D-3 cited), ADR-0152 (D-A..D-K; D-F, D-G, D-D; Fabric Scope Clarification).
- **Candidate-grade (consumed, not doctrine):** IA-02, IA-03 (namespace behaviour, §3–§5; RIA-04 runtime-boundary discipline; W-1 presentation-class depth).
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — every section carries a TR-10 statement.

## 8. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the ratified ADRs, the governing :12:2 determinations and the addendum findings cited above; candidate-grade items were reviewed at full-record grade where cited. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
