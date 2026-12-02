# ECOS-F-12-3-d1 — Addressability Model

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline applies to all contradiction dispositions herein).
**Consumes:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, AS-1..AS-4, AD-12-2-R1..R3/R9; ADR-0151, ADR-0152 (D-A..D-K), IA-02, IA-03 (candidate grade); RIA-03/04/05/07/08/10 baselines; W-1.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** every determination states where authority does not live and where authority does live.

---

## 1. Addressability Layer Model (AM-1)

```text
AM-1  The four-layer addressability model (ADR-0152 D-A) is the
      addressability architecture of Lattice 1.0:

      L1  IDENTITY (architectural)
          namespace/name@version — ratified and fixed by ADR-0151.
          The sole semantic conformance target.

      L2  REFERENCE (architectural)
          The deterministic, persistable expression of identity in
          context. Resolves to zero or one artefact. Admits
          context-dependent renderings, including the classified
          reference rendering (ADR-0152 D-B). Rendering diversity is
          permitted; semantic equivalence is mandatory.

      L3  LOCATOR (architectural)
          The operational construct that says where/how an identity is
          currently reachable: reference-class routing + authority
          designation + identity path + optional operational context.
          Operational and mutable by nature; never persisted where
          deterministic references are required.

      L4  DISCOVERY EXPRESSION (discovery-layer construct)
          Query/filter/expansion forms evaluated to 0..n candidates.
          Owned by the discovery layer; never persisted as references;
          never embedded in locators as identity.
```

Basis: ADR-0152 D-A (ratified, adopted verbatim at architecture grade); ADR-0151 D-1..D-8 (ratified); IA-02 §1.2 ("Identity ≠ Locator ≠ Discovery Expression"; "References identify. Locators locate. Discovery Expressions discover."); IA-03 §1.1 (Record → Reference → Address → Discovery Expression; "not interchangeable"). The candidate-grade IA contracts and the ratified ADR-0152 present the same layer discipline; the ratified instrument governs where wording differs.

**Authority statement (TR-10):** no layer carries authority. Identity confers no authority (ADR-0151 D-2). Locators reference authority by designation, never confer it (ADR-0152 D-D standing boundary). Authority lives solely in authority domains via recorded governance acts.

## 2. What an Address Is (AM-2 — answers AQ-1, RG-12-3-A)

```text
AM-2  An ADDRESS is a locator-plane (L3) construct: an operational,
      human-readable expression by which an identity is currently
      reachable.

      - An address is NOT authoritative (IA-03 §1.4).
      - An address requires resolution before becoming a deterministic
        Reference (IA-03 §1.4; ADR-0152 D-C: request/shorthand forms
        are resolution inputs rendered at L2, loud-failing).
      - An address is never persisted where deterministic references
        are required (IA-03 §3.4/§9.4; ADR-0152 D-A).
      - An address carries no semantic standing: never ownership,
        authority, trust, visibility, jurisdiction or meaning
        (DT-7: ADR-0142 D-4 Location is mechanism-plane and has none;
        ADR-0152 L3 carries only the authority DESIGNATION).
      - An address may change without affecting the validity of a
        Reference that identifies the same artefact (IA-02 §2.4).
```

The canonical persisted form in the architecture is the L2 Reference. "Address" and "Locator" are the same architectural plane seen from the lookup and the operational sides respectively; IA-03's Address (human-readable lookup) and ADR-0152's Locator (operational reachability construct) are unified at L3 under AM-2, with IA-03's "Address → Reference → Record" resolution chain retained as the operational sequence.

**Authority statement:** an address never implies authority except as designation-by-reference (see AM-4). Authority does not live in addresses.

## 3. Determinism-of-Intent Boundary (AM-3 — answers RG-12-3-B/C part)

```text
AM-3  The determinism-of-intent test (ADR-0152 D-I) governs
      classification of scheme-shaped forms:

      A form is a LOCATOR (or reference rendering) only when it is
      DETERMINISTIC IN INTENT — addresses zero-or-one identity under a
      designation.

      A wildcard-bearing scheme-shaped form is a DISCOVERY EXPRESSION
      regardless of its surface.

      Scheme-shaped syntax does not make a form a locator;
      determinism of intent does.

      The boundary is drawn BEFORE any discovery grammar is ratified,
      preventing grammar churn from becoming addressability churn.
```

Consequences: IA-03's wildcard notation (`*`, `**`) and IA-04's FROM patterns (`perspective://customer/*`, `assertion://**`, `chorais://personas/core/*`) are L4 discovery expressions, not addresses; IA-03's deterministic address forms (`perspective://finance`, `engram://security-review`) are L3 lookup constructs. RIA-07 (trichotomy with wildcard=discovery rule) is **confirmed** as the :12:3 confirmation baseline.

**Authority statement:** no authority follows from form classification. Discovery expressions widen candidate sources, never authority scope.

## 4. Authority Designation (AM-4 — answers AQ-11 partially, RG-12-3-B)

```text
AM-4  The authority designation is the locator's ONLY authority-bearing
      component, and it bears authority only as a REFERENCE:

      - The URI authority component designates the Authority Domain —
        "a reference to authority, never a grant" (ADR-0152 D-D).
      - Absent designation → local resolution context only.
      - A locally designated locator addressing a non-local resource is
        an authority-boundary violation — fail closed (ADR-0152 D-D).
      - Identity-first resolution procedure stands (D-D): parse scheme
        → extract designation → extract identity → consult authority →
        classify per D-H.
      - "A locator may not cross an authority boundary without explicit
        authority designation; absent designation = local resolution
        only." (ADR-0152 D-D)
```

RIA-10 is **confirmed**: delegation is an authority act (a governance instrument recorded in lineage/provenance), never implied by namespace syntax; a hierarchical namespace string delegates nothing to its apparent parents (ADR-0152 D-G). RIA-08 (layered resolution responsibility) is **confirmed** as the resolution-layer baseline.

**Authority statement:** where authority does not live: in locator grammar, scheme vocabulary, address depth or naming conventions. Where authority does live: in authority domains via recorded acts; at the address plane, only through explicit designation (reference) and explicit authority acts (delegation).

## 5. Locator Depth, Naming and Runtime-Boundary Discipline (AM-5 — dispositions W-1, RIA-04)

```text
AM-5  Locator depth and naming discipline:

      - Locator nesting/depth carries NO authority-class structure.
        Where depth appears, it is presentation-class and
        organisational only (N-5 nesting discipline; nested authority
        structure is expressed as "a topology node in a recorded
        nesting relation" in the authority-boundary sense, never as
        locator syntax). W-1 is DISPOSITIONED accordingly.
      - Runtime boundaries must never appear in identifiers as if
        structural (RIA-04 confirmed; IA-03 §4.2's node/sub-node
        resolution-space vocabulary is consumed as candidate-grade
        operational vocabulary, not as authority-boundary structure).
      - Namespace hierarchy is a KEY CONVENTION inside the namespace
        string; the registry need not understand namespace semantics;
        hierarchy traversal belongs to discovery, never to registry
        storage (ADR-0152 D-G; IA-03 §5.2/§5.4).
```

**Authority statement:** depth and naming encode nothing authoritative. Authority does not live in namespace strings (D-G).

## 6. Scheme Posture (AM-6)

```text
AM-6  No global locator grammar or scheme vocabulary is adopted by
      :12:3.

      - ADR-0152's ratification adopted "no specific global locator
        grammar"; scheme vocabularies and transport grammar are NOT
        fixed (D-D); scheme enumeration is adoption/alignment work.
      - Scheme families observed in the candidate-grade estate are
        consumed as implementation renderings only:
          - artefact-type schemes (perspective://, engram://,
            lens://, assertion:// — IA-03 §3.1, IA-04 §3.3);
          - registry/system schemes (chorais://, plugins:// — IA-04
            §3.2).
      - No scheme maps to an authority domain by syntax alone;
        authority enters the address only by designation (AM-4).
      - Version-selection remains deferred to ADR-RES-01 (ADR-0152
        deferral, untouched).
```

This determination deliberately leaves registry-side scheme/routing architecture to :12:4 (C-9 registry posture, RegistryHub boundary, family routing). IA-03's RegistryHub-as-Addressability-Boundary position and its resolution-strategy openness (`LocalOnly / LocalPreferred / MeshPreferred / MeshRequired`) are recorded as candidate-grade inputs to :12:4, not determined here.

**Authority statement:** scheme grammar confers nothing; registry architecture ownership is :12:4's.

## 7. C-6 Disposition — Identity Posture (AM-7 — answers AC-12-3-3)

```text
AM-7  C-6 (identity posture: opaque location-independent vs
      ownership-in-address) — disposition: RESOLVED.

      - Identity remains OPAQUE and LOCATION-INDEPENDENT: the declared
        tuple {namespace, name, version} never encodes location,
        ownership or authority (PSU-002/PSU-007.10 ratified;
        ADR-0151 D-2: "Ownership never enters identity"; D-3
        Declared-Tuple Stability Principle).
      - Ownership participates in addressing only as the L3 authority
        DESIGNATION — a reference to the authority domain, never an
        encoding of ownership into identity or address semantics
        (AM-4; ADR-0152 D-D standing boundary: "Addressing never
        transfers authority or trust; designations reference
        authority, never confer it").
      - RIA-05's ownership-in-address reading is NOT adopted as
        doctrine. The :12:0 classification (T-3 primary / T-6
        secondary) is confirmed: the ratified side was a strong
        constraint, not an equal doctrine to adjudicate; the
        design-space tension (T-6) dissolves through the
        designation-reference mechanism.
```

Register note: the entry closes only via the accepting review act (AD-12-0-R2); this record recommends closure.

**Authority statement:** identity and address syntax never carry authority; authority lives in authority domains.

## 8. Identity–Reference–Locator–Discovery-Expression Relationship (AM-8 — answers AQ-2, RG-12-3-C part)

```text
AM-8  Relationship of the four concepts (all ratified or candidate-
      grade consistent):

      Identity (L1)    — what the thing is: {namespace, name, version};
                         immutable under the Declared-Tuple Stability
                         Principle; never crosses federation
                         boundaries; confers no authority (ADR-0151).
      Reference (L2)   — deterministic, persistable expression of
                         identity in context; resolves 0..1; may always
                         be converted into an address; the canonical
                         persisted form (IA-02/IA-03; ADR-0152 D-A).
      Locator (L3)     — where/how currently reachable; operational,
                         mutable; anchored on the authority designation;
                         no semantic standing; never persisted where
                         deterministic references are required.
      Discovery        — evaluated expansion form; 0..n candidates;
      Expression (L4)    never persisted as a reference; never embedded
                         in a locator; owned by the discovery layer.

      Conversion rules (IA-03 §3.4): Reference → Address always
      possible; Address → unique Reference may fail (loud, typed);
      resolution ambiguity fails closed (IA-03 §7.7).
      Failure classes: FR-CAN-1 only (ADR-0152 D-H) — no new classes.
```

The identity-issuance posture (who/what issues) is determined at d5 (AA-3/AA-4) — it is not an addressability-layer question beyond the opacity and tuple-fixity constraints applied here.

**Authority statement:** identity never confers authority; references and locators carry at most a designation that references authority; discovery expressions carry none.

---

## 9. Inputs Consumed and Grade Notes

- **Ratified:** ADR-0151 (Registry Identity Model, AD-ADR-ID-01-SUBMISSION-01); ADR-0152 (Registry Addressability Model, AD-ADR-ADDR-01-SUBMISSION-01, incl. D-A..D-K, standing boundaries, Fabric Scope Clarification).
- **Candidate-grade (consumed, not doctrine):** IA-02, IA-03 (implementation-architecture candidates; IA-03 O1/O2/O3 route to discovery-language work; O4/O5 route to IA-09 per ACA-07 D-6 — untouched); registry-identity-addressability pre-concern analysis (RIA baselines RIA-03/04/05/07/08/10).
- **Governing instruments:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, AS-1..AS-4, AD-12-2-R1..R3/R9, W-1, TR-10.

## 10. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the ratified ADRs and governing determination instruments; candidate-grade estate items were reviewed at full-record grade where cited. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
# ECOS-F-12-3-d2 — Discovery Model Determination

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 discipline applies to all dispositions herein).
**Consumes:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, TR-4, TR-10, TR-13, C-6 (via d1 AM-7); ADR-0129, ADR-0130, ADR-0133 (ratified), ADR-0152 (D-A..D-K), IA-03/IA-04 (candidate grade); discovery-model.md (F:9 estate), collection-model.md (F:8 estate; F8-D7/D9), knowledge-foundations.md Addendum C §C-R1, knowledge-exchange-model.md (F:11 estate); ADR-DISC-01 deferral posture.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** every determination states where authority does not live and where authority does live.
**Question register:** the AQ-x labels below are the **commission §4 governing questions** (AUTHORITY-ECOS-F-12-3-COMMISSION-01). They are a different register from the SR-12-2 addendum's AQ-1..5 (see :12:2 addendum); no cross-register citation is made.

---

## 1. The Discovery Chain (DM-1)

```text
DM-1  The discovery chain of Lattice 1.0 is FIXED and NON-REORDERABLE:

      Step 1  GOVERNANCE FILTER
              Visibility evaluation (ADR-0133). ADR-0133 Det.7:
              the governance filter precedes discovery and the
              ordering is non-reorderable.

      Step 2  COLLECTION FILTER
              Collections operate as an optional pre-discovery
              filter on the candidate source estate (F8-D7,
              ACCEPTED). Optional: see DM-8.

      Step 3  DISCOVERY EXECUTION
              Discovery expressions (L4) are evaluated WITHIN
              DISCOVERY SCOPES (F:9.2 — first-class; values
              include "Everything") against the fabric (F:9 §18:
              discovery must operate directly against the fabric).

      Step 4  RANKED CANDIDATE SET
              The output is ONE LOGICAL ARTEFACT — the ranked
              candidate set — with MONOTONIC NARROWING: every
              stage may remove candidates, none may re-admit a
              removed candidate (ADR-0129 ratified posture).

      Step 5  CANDIDATE → RESOLUTION HANDOFF
              Candidate provenance is converted into LOCATOR
              AUTHORITY DESIGNATION at resolution entry
              (ADR-0152 D-J: visibility is not addressability;
              the handoff converts provenance into designation).

      Step 6  REFERENCE RESOLUTION
              Resolution consults authority per ADR-0152 D-D
              (identity-first procedure; classification per D-H;
              failure classes FR-CAN-1 only).

      Discovery widens candidate SOURCES. Resolution consults
      authority. Visibility is enforced at every contributing
      node, fail-closed, never delegated (ADR-0129; ADR-0133).
```

The chain is layer-consistent with ADR-0152 D-A: Steps 1–4 operate at the L4/discovery layer plus the governance plane; Steps 5–6 hand off into the L3/L2 planes. No step creates a new construct class.

**Authority statement (TR-10):** where authority does not live: in the discovery chain, candidate sets, ranking or scope values. Where authority does live: in authority domains via recorded acts; the chain *consults* authority (Steps 5–6) but is never itself an authority holder.

## 2. TR-4 Disposition — Visibility-First Sequencing (DM-2 — answers AC-12-3-6)

```text
DM-2  TR-4 (visibility-first vs addressing-derived discovery) —
      disposition: RESOLVED (review-ready).

      The visibility-first sequencing is ADOPTED:

      - ADR-0133 Det.7 is ratified: the governance filter
        precedes discovery; the ordering is non-reorderable.
      - ADR-0152 D-J is ratified: visibility is not
        addressability; discovery widens candidate sources and
        the resolution handoff converts provenance into
        designation downstream.
      - Therefore locators are CONSTRUCTED AT RESOLUTION, not
        derived at discovery time; discovery never requires an
        address in order to admit a candidate.

      Charter working assumption "discovery derives from
      addressing" is AMENDED to: discovery derives from
      VISIBILITY-GOVERNED SCOPE; locators are constructed at
      resolution, downstream of the candidate→resolution
      handoff (ADR-0152 D-J).
```

This disposition is review-ready; the tension register entry updates only via the accepting review act (AD-12-0-R2). The resolution order also confirms the dependency ordering adopted for the tranche: topology (authority-boundary sense) → addressing → discovery-exchange, with discovery execution visible-governed rather than locator-governed.

**Authority statement (TR-10):** visibility evaluation never grants authority and never substitutes for an authority act; authority does not live in filter ordering. Where authority does live: unchanged — authority domains via recorded acts.

## 3. Discovery Requires Visibility (DM-3 — answers AQ-6: NO)

```text
DM-3  Discovery CANNOT occur without visibility evaluation.

      - Visibility is enforced at EVERY CONTRIBUTING NODE,
        fail-closed, and is NEVER DELEGATED (ADR-0129 ratified;
        ADR-0133 ratified).
      - ADR-0152 D-5: "Discovery can widen candidate SOURCES;
        resolution cannot widen authority SCOPE — visibility
        federates, resolution consults authority." Widening
        sources therefore still evaluates visibility per source.
      - Scope values (F:9.2), including "Everything", are
        evaluated under the governance filter; no scope value
        bypasses visibility (DM-6).
      - Failure is fail-closed on the ACA-10 fail-closed plane
        (authority / visibility / discovery-scope) — a visibility
        failure yields no candidate, never a degraded answer.
```

**Authority statement:** no authority lives in visibility enforcement; enforcement is the mechanism plane executing authority decided elsewhere.

## 4. Visibility Exists Without Discovery (DM-4 — answers AQ-7: YES)

```text
DM-4  Visibility exists WITHOUT discovery.

      - Visibility is not a pipeline stage (ADR-0133 negations:
        "Not A Pipeline Stage"). It is a governance evaluation
        that stands whether or not discovery ever executes.
      - Reference resolution (L2/L3 planes) evaluates visibility
        and authority independently of discovery; the resolution
        path never requires a prior discovery event.
      - Consequently the reverse dependency (discovery ⇒
        visibility) holds, but (visibility ⇒ discovery) does not.
```

DM-3 and DM-4 jointly fix the dependency direction: visibility governs discovery; discovery never governs visibility.

**Authority statement:** unchanged — authority lives in authority domains; visibility is the governed evaluation surface, not an authority holder.

## 5. Discovery-Expression Boundary (DM-5 — completes RG-12-3-C with d1 AM-3)

```text
DM-5  A DISCOVERY EXPRESSION (L4):

      - is evaluated to 0..n candidates;
      - is never persisted as a reference;
      - is never embedded in a locator as identity;
      - carries no authority and no designation semantics
        (designation enters at the resolution handoff, ADR-0152
        D-J);
      - admits NO ADOPTED GRAMMAR at :12:3 — the discovery-
        language venue remains ADR-DISC-01 (deferral stands);
        IA-04's "Discovery is Query" YAML form (conjunctive-only,
        four field classes, seven output scopes, `as: references`
        → Reference collection) is consumed as candidate-grade
        implementation rendering, not doctrine.

      Classification of any scheme-shaped form remains governed
      by the determinism-of-intent test (d1 AM-3): a wildcard-
      bearing form is an L4 discovery expression regardless of
      surface.
```

**Authority statement:** discovery expressions confer no authority; no grammar decision at :12:3 creates or implies authority.

## 6. Discovery Scopes and Failure Posture (DM-6 — answers AQ-8)

```text
DM-6  The DISCOVERY SCOPE is a first-class construct (F:9.2,
      governing baseline of the F:9 estate).

      - Scopes bound the source estate a discovery expression
        may evaluate; they are evaluated UNDER the governance
        filter, never instead of it (DM-3).
      - No scope value (including "Everything") bypasses
        visibility evaluation.
      - Failure posture follows the ACA-10 plane split
        (ADR-0133 D-5/D-6, ratified):
          FAIL-CLOSED plane:    authority, visibility,
                                discovery-scope, governance,
                                access, authorisation failures —
                                no candidates, no degraded answer.
          GRACEFUL-DEGRADATION plane: resolution, retrieval,
                                location, materialisation,
                                availability failures — degrade
                                per contract.
        Degradation NEVER implies visibility admission
        (ADR-0133 D-6).
```

Fabric Scope (ADR-0152 clarification) participates here strictly as locator-layer context (d1 AM-1/AM-5 posture); it is not a discovery scope and grants no visibility.

**Authority statement:** scopes bound evaluation, not authority. Authority does not live in scope values; authority lives in authority domains via recorded acts.

## 7. Candidate-Set Rules and Exchange Provenance (DM-7)

```text
DM-7  Candidate-set discipline:

      - The ranked candidate set is ONE logical artefact with
        monotonic narrowing (ADR-0129); ranking occurs AFTER
        construction of the candidate set, never as a visibility
        or authority mechanism.
      - Cross-fabric candidate provenance carries SOURCE
        AUTHORITY provenance: the source lattice identity and
        the exchange relationship reference (ADR-0130 D-5,
        ratified).
      - The candidate set is an L4-layer outcome; it is never a
        persisted reference and never a tenth surface — no new
        architectural surface class is created by :12:3.
```

**Authority statement:** provenance references authority (source lattice identity); it does not confer it. Exchange relationships never grant visibility (ADR-0130 D-1) and never grant authority.

## 8. Collections and Discovery (DM-8 — answers AQ-9)

```text
DM-8  Collection-derived visibility interacts with discovery as
      an OPTIONAL ACCELERATOR, never a MANDATORY BOUNDARY:

      - F:9.6 (governing F:9 baseline): collections are optional
        accelerators for discovery, never mandatory boundaries.
      - ADR-0125 D-9 (ratified): VISIBILITY, not collection
        existence, defines reachability.
      - F8-D7 (ACCEPTED): collections operate as a pre-
        understanding/discovery filter — retained as DM-1
        Step 2, optional by the above.
      - F:9 §18: discovery must operate DIRECTLY against the
        fabric; the fabric is always a valid discovery source
        with or without collections.
      - Collection discovery (discovering collections themselves)
        is a REGISTRY CONCERN (F8-D9, ACCEPTED) — routed to
        :12:4 Registry Architecture Review as a mandatory
        handoff item.
      - The collection-model §9 strong reading ("only access
        artefacts visible through Collections") is NOT ADOPTED:
        it is a candidate-grade draft superseded by the ratified
        ADR-0125/ADR-0126 posture and the knowledge-foundations
        Addendum C §C-R1 supersession chain (consumed at
        :12:2 SL-5). The governing rule is ADR-0125 D-9.
```

**Authority statement:** collections carry no authority; visibility flows from governance evaluation, not from collection existence. Authority does not live in collections (consistent with :12:2 SL-3).

## 9. Discovery-Time Access Control — IA Alignment Observation (DM-9)

```text
DM-9  Observation (not a :12:3 gap): the candidate-grade IA
      estate records NO discovery-time access-control mechanism
      (IA-04), while the ratified visibility model (ADR-0133)
      already governs discovery-time admission through the
      governance filter.

      The ratified posture governs; the IA contracts are
      candidate grade and remain subordinate. The observation is
      recorded as an ALIGNMENT item for F:13 conformance work —
      the implementation contracts must be brought into
      conformance with the ratified governance-first chain.

      This is NOT an authority gap: the governance filter is
      ratified and governing (DM-1 Step 1).
```

**Authority statement:** where authority does not live: in the IA contracts' current silence. Where authority does live: in authority domains via recorded acts, expressed at the discovery plane through the ratified governance filter.

## 10. Cross-Fabric Discovery (DM-10)

```text
DM-10 Cross-fabric discovery occurs ONLY via Exchange (ADR-0130,
      ratified):

      - Participation is determined at the LATTICE level, never
        the node level; nodes never join an exchange
        relationship (ADR-0130 XB rules).
      - Distribution is WITHIN-lattice; federation is CROSS-
        lattice (ADR-0130 D-8) — the two are distinct subjects.
      - Exchange carries provenance (DM-7); connectivity never
        implies an exchange relationship, and an exchange
        relationship never automatically grants visibility
        (ADR-0130 D-1).
      - No federation semantics are determined by :12:3.
        Federation routes to :12:6; mesh routes to :12:7 —
        consistent with DT-6 (single-authority-domain reduction
        doctrine) and DT-8 (:12:1).
```

**Authority statement (TR-10):** where authority does not live: in exchange connectivity, discovery reach or provenance chains. Where authority does live: in authority domains via recorded acts; participation and visibility grants remain recorded governance decisions, never network effects.

---

## 11. Inputs Consumed and Grade Notes

- **Ratified (governing):** ADR-0129 (single logical fabric; visibility fail-closed per node), ADR-0130 (exchange model; XB-1..XB-6; D-1/D-5/D-8), ADR-0133 (visibility model; Det.7; ACA-10 D-5/D-6), ADR-0152 (D-A..D-K incl. D-J handoff; Fabric Scope Clarification).
- **Governing prior-estate baselines:** discovery-model.md F:9 (pipeline; Discovery Scope F:9.2; F:9.6 optional accelerators; §18 direct-against-fabric), collection-model.md F:8 (F8-D7, F8-D9 ACCEPTED), knowledge-foundations.md Addendum C §C-R1 (supersession chain), ADR-0125 D-9.
- **Candidate-grade (consumed, not doctrine):** IA-03, IA-04 (discovery-language candidates; O1/O2/O3 route to discovery-language work — untouched), knowledge-exchange-model.md F:11 (§5 independent addressability; §9 no-runtime-remote-dependencies; F11-FC12 RegistryHub federation deferred pending F:12 — recorded as a :12:4/:12:6 input, untouched here).
- **Governing instruments:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, TR-4/TR-10/TR-13, C-6 (via d1 AM-7), AD-12-2-R9.

## 12. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the ratified ADRs and the governing prior-estate baselines cited above; candidate-grade items were reviewed at full-record grade where cited. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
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
# ECOS-F-12-3-d4 — Visibility and Governance Analysis

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline applies to the C-8 disposition herein).
**Consumes:** VD-1..VD-3 (consumed per SD-12-2-R3), AD-12-2-R4..R6, DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, C-8 (contradiction register, :12:0-d1 §C-8), TR-10, TR-13; ADR-0133 (ratified; Det.7, ACA-10 D-5/D-6), ADR-0129 (ratified), ADR-0152 (D-A..D-K), IA-02/IA-03 (candidate grade), PSU-007.2, Registry-Owns-Meaning doctrine, :12:0 classification T-5/T-6 for C-8.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** every determination states where authority does not live and where authority does live.

---

## 1. Three Separate Concerns (VG-1 — answers AQ-5)

```text
VG-1  VISIBILITY, ADDRESSABILITY and GOVERNANCE remain SEPARATE
      CONCERNS. No merged architectural construct is created
      (VD-3; AD-12-2-R4 — reaffirmed at the addressing layer).

      - VISIBILITY: the governance evaluation determining what
        may be seen (ADR-0133). Governed by the ratified
        visibility model; not a permission mechanism, not a
        pipeline stage (ADR-0133 negations).
      - ADDRESSABILITY: the ability to name and reach an
        artefact (L1..L3 layers; d1 AM-1..AM-8). Governed by
        ADR-0152. Visibility ≠ addressability (ADR-0152 D-J):
        an artefact may be addressable in principle while not
        visible to a given evaluator, and visible without ever
        being addressed.
      - GOVERNANCE: the recorded-act estate by which authority
        is exercised in authority domains. Visibility and
        addressability EXECUTE governance; neither HOLDS it.

      Where they interact, the interaction is governed by the
      ratified instruments (DM-1 chain; ADR-0152 D-J handoff) —
      not by a merged object.
```

**Authority statement (TR-10):** where authority does not live: in visibility evaluation, addressability layers or their interactions. Where authority does live: in authority domains via recorded acts; visibility and addressability are the mechanism planes through which recorded authority is executed.

## 2. Ordering and Failure Posture (VG-2)

```text
VG-2  The governing ORDER of evaluation is:

      GOVERNANCE (recorded acts)
        → VISIBILITY (ADR-0133 evaluation; fail-closed)
          → DISCOVERY (within Discovery Scopes; d2 DM-1)
            → ADDRESSING / RESOLUTION (L3 → L2; ADR-0152 D-D
              identity-first procedure)
              → RETRIEVAL / MATERIALISATION

      Failure posture follows the ACA-10 plane split
      (ADR-0133 D-5/D-6, ratified):

      FAIL-CLOSED plane     — authority, visibility,
                              discovery-scope, governance,
                              access, authorisation failures.
                              No candidate, no degraded answer.
      GRACEFUL-DEGRADATION  — resolution, retrieval, location,
      plane                   materialisation, availability
                              failures; degrade per contract.
      Degradation NEVER implies visibility admission
      (ADR-0133 D-6).

      A reference that resolves to an artefact the evaluator
      cannot see fails CLOSED at the visibility/authority
      evaluation — IA-02's AccessDenied-at-resolution behaviour
      is the candidate-grade expression of this ratified posture.
```

**Authority statement:** the ordering executes authority decided in authority domains; no stage in the ordering is an authority holder.

## 3. C-8 Disposition — Weak References and Canonical Meaning (VG-3 — answers AC-12-3-5)

```text
VG-3  C-8 (weak references vs one-canonical-entry-per-meaning) —
      disposition: RESOLVED-BY-LAYER-SEPARATION.

      - A WEAK REFERENCE is a VERIFICATION-STATE ATTRIBUTE of an
        L2 REFERENCE, not a second class of reference and not a
        second meaning. IA-02/IA-03 already define the reference
        resolution outcomes (Unresolved / Ambiguous): a weak
        reference is a reference whose verification state records
        that resolution has not (yet) succeeded confidently. Its
        IDENTITY is unchanged (ADR-0151 D-3 Declared-Tuple
        Stability); only its verification posture differs.

      - MEANING MULTIPlicity never arises: the REGISTRY remains
        the ARBITER OF CANONICAL MEANING with ONE CANONICAL ENTRY
        PER MEANING (Registry-Owns-Meaning doctrine; PSU-007.2).
        A weak reference resolves THROUGH the registry; it never
        bypasses it and never introduces a competing meaning.

      - CANDIDATE SETS (L4, d2 DM-7) are evaluation outcomes,
        never persisted references and never meanings. A weak
        reference pointing into a candidate set is a locator-layer
        operational state, dissolving on resolution.

      - FAILURE POSTURE: a weak reference that fails resolution
        fails LOUD, per the ratified typed failure classes
        (FR-CAN-1 family; ADR-0152 D-H). FF/OC-class loud-failing
        behaviour applies; silent degradation of meaning is
        prohibited.

      :12:0 classification check: the T-5 component (perspective
      difference — different estates describing the same reference
      lifecycle from verification-state vs registry-curation
      perspectives) DISSOLVES under this separation. The T-6
      residual (design tension: how verification-state semantics
      coexist with canonical-meaning arbitration) is ANSWERED by
      the explicit resolution-semantics statement above: weak
      references carry verification state; the registry carries
      meaning; the two never compete.
```

Register note: the entry closes only via the accepting review act (AD-12-0-R2); this record recommends closure as RESOLVED-BY-LAYER-SEPARATION.

**Authority statement (TR-10):** where authority does not live: in verification states, weak-reference postures or candidate sets. Where authority does live: in authority domains via recorded acts; canonical meaning is arbitrated by the registry under recorded governance — the registry executes curation authority decided in authority domains, it does not originate it.

## 4. VD Convergence and Elevation (VG-4)

```text
VG-4  VD-1..VD-3 (the :12:2 addendum's visibility-domain findings)
      are CONSUMED and CONFIRMED at the addressing layer:

      - VD-1: bounded knowledge spaces can support VISIBILITY
        without becoming topology nodes (authority-boundary
        sense) — realised by collection-derived visibility
        filters within a space (AKS-1 (e); ADR-0125 D-9).
      - VD-2: bounded knowledge spaces can support
        ADDRESSABILITY without becoming topology nodes —
        realised by designation + namespace-path composition
        (AKS-1 (a)+(c); ADR-0152 D-F).
      - VD-3: bounded knowledge spaces can support GOVERNANCE
        SCOPE without becoming topology nodes — realised by the
        containing Authority Domain's recorded acts applying
        within the space's naming context (VG-1); the space
        exercises no authority of its own.

      CONVERGENCE: the three concerns converge on EXISTING
      objects — the Authority Domain (governance), the locator
      composition (addressability) and the ratified visibility
      mechanisms (visibility). No new construct is required at
      the :12:3 layer.

      ELEVATION of a "Governed Knowledge Space" to a first-class
      construct remains FUTURE WORK routed to :12:5
      (AD-12-2-R5; AD-12-2-R10; AKS-5) — :12:3 records no
      addressing need requiring elevation.
```

**Authority statement:** convergence on existing objects preserves the authority posture unchanged; authority lives in authority domains, and the space inherits rather than holds it.

## 5. TR-13 Carried Obligation (VG-5)

```text
VG-5  TR-13 (digest-depth obligation, FL-C-1) is CARRIED and
      DISCHARGED for this record:

      Evidence was reviewed at full-record grade for all ratified
      instruments and governing determinations cited; candidate-
      grade items were reviewed at full-record grade where cited.
      Digest enumerations anywhere in the programme record are
      lossy summaries, never authoritative evidence. No
      determination in this record relies on digest content.

      The obligation remains a standing discipline for :12:4
      onward; it is not closed by :12:3.
```

**Authority statement:** none required (procedural obligation; no authority implication).

---

## 6. Inputs Consumed and Grade Notes

- **Governing determinations:** VD-1..VD-3, AD-12-2-R4..R6, DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R.
- **Contradiction register:** C-8 (:12:0-d1 §C-8) — dispositioned at VG-3 (review-ready; closure only via accepting act per AD-12-0-R2).
- **Ratified:** ADR-0129, ADR-0133 (Det.7; ACA-10 D-5/D-6; negations), ADR-0152 (D-A..D-K; D-J; D-H).
- **Candidate-grade (consumed, not doctrine):** IA-02 (AccessDenied at resolution), IA-03 (resolution outcomes; verification posture), PSU-007.2 (Registry-Owns-Meaning context).
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — TR-10 statements delivered in VG-1..VG-4.

## 7. TR-13 Digest-Depth Statement

See VG-5 — the full statement is recorded there and applies to this entire record.
# ECOS-F-12-3-d5 — Authority and Addressability Analysis

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline applies to the C-7 disposition herein).
**Consumes:** C-7 (contradiction register, :12:0-d1 §C-7), TR-10 (Priority Review Item, AD-12-0-R7), TR-13, C-6 (via d1 AM-7), DT-1..DT-7, TD-1..TD-7R; ADR-0151 (ratified; D-2, D-5, D-7, IP-5/IP-6), ADR-0152 (ratified; D-D, D-G, D-J), ADR-0142 D-4 (reservation), ADR-0130 (D-1, D-5), PSU-004, PSU-007.10, F10-OQ1 / F10-FC8, IA-02/IA-03 (candidate grade), RIA-10.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** this deliverable is the tranche's dedicated authority-axis analysis for the addressing and discovery layers; every section carries explicit where-authority-lives / where-authority-does-not-live statements.

---

## 1. Authority Implications of Addressing (AA-1 — answers AQ-11)

```text
AA-1  ADDRESSING IMPLIES NO AUTHORITY beyond designation-by-
      reference.

      - An identity confers no authority (ADR-0151 D-2: ownership
        never enters identity; ownership confers no authority).
      - A locator's ONLY authority-bearing component is the
        authority DESIGNATION, which references authority and
        never grants it (ADR-0152 D-D standing boundary; d1
        AM-4). "Addressing never transfers authority or trust;
        designations reference authority, never confer it."
      - Namespace delegation is an AUTHORITY ACT — a governance
        instrument recorded in lineage/provenance — never
        implied by namespace syntax (RIA-10 confirmed; ADR-0152
        D-G). A hierarchical namespace string delegates nothing
        to its apparent parents.
      - Absent designation, a locator resolves locally only; a
        locally designated locator addressing a non-local
        resource is an authority-boundary violation, fail-closed
        (ADR-0152 D-D).

      Standing boundaries (ADR-0152) are therefore REAFFIRMED as
      the :12:3 authority posture for the address plane. :12:3
      CREATES NO NEW AUTHORITY.
```

**Authority statement (TR-10):** where authority does not live: in identities, references, locators, addresses, scheme vocabularies, namespace paths or space names. Where authority does live: in authority domains via recorded acts; at the address plane, only through explicit designation (reference to authority) and explicit authority acts (delegation).

## 2. Authority Implications of Discovery (AA-2 — answers AQ-12)

```text
AA-2  DISCOVERY IMPLIES NO AUTHORITY.

      - Discovery cannot self-authorise: widening candidate
        SOURCES never widens authority SCOPE (ADR-0152 D-5;
        d2 DM-1 Step 5/DM-3).
      - An exchange relationship never automatically grants
        visibility, and connectivity never implies a relationship
        (ADR-0130 D-1); visibility grants remain recorded
        governance decisions (d2 DM-10).
      - Discovery expressions carry no designation semantics;
        designation enters only at the resolution handoff
        (ADR-0152 D-J; d2 DM-5).
      - Discovery scopes bind evaluation, not authority (d2
        DM-6).

      :12:3 CREATES NO NEW AUTHORITY through discovery
      determinations.
```

**Authority statement (TR-10):** where authority does not live: in discovery expressions, candidate sets, scopes, ranking, exchange connectivity or provenance chains. Where authority does live: in authority domains via recorded acts; discovery is a governed evaluation surface that consults authority downstream.

## 3. Identity-Issuance Posture (AA-3 — answers AQ-13)

```text
AA-3  The estate DOES provide sufficient information to answer
      the ISSUANCE POSTURE — but only its apophatic half; the
      positive mechanics are DEFERRED by standing authority
      instruments.

      DETERMINED (negative/attribution posture):

      - IDENTITY EXISTS BY DECLARATION; NO ISSUER IS
        ARCHITECTURALLY REQUIRED (ADR-0151 D-5, ratified):
        "Identity exists by declaration; no issuer is
        architecturally required ... issuance/reservation/
        allocation out of scope ... must preserve IP-5 (locally
        generatable) and IP-6 (centrally unallocated), enter only
        by separate authority act."
      - Identity never crosses federation boundaries; "Visibility
        may federate while authority remains local" (ADR-0151
        D-7).

      DEFERRED (positive mechanics):

      - WHO issues identities, and by what mechanism, remains
        deferred by the standing instruments: ADR-0151 D-5 (out
        of scope), F10-OQ1 / F10-FC8 (F:10 open question and
        finding), and the TR-10 cataphatic gap. The positive
        question routes forward: recorded deferrals to :12:8
        (Lattice 1.0 Completeness) for alignment, with the
        positive-attribution doctrine owned by GOV — no :12:3
        determination is made and none is permitted by the
        commission restrictions.
```

**Authority statement (TR-10):** where authority does not live: in identity tuples and in the act of declaration itself (declaration creates no authority). Where authority does live: in authority domains via recorded acts; any future issuance/reservation/allocation mechanism can enter only by separate authority act (ADR-0151 D-5 posture).

## 4. C-7 Disposition — Issuance Reserved vs Required (AA-4 — answers AC-12-3-4)

```text
AA-4  C-7 (issuance reserved vs issuance required) — disposition:
      RESOLVED-BY-RECONCILIATION.

      - The :12:0 classification for C-7 was T-4 (lifecycle
        difference), provisional, with a T-1 residual (true
        contradiction) to be confirmed or dissolved by locating
        a later ratified reconciliation record.

      - THE RECONCILIATION RECORD IS LOCATED: ADR-0151 D-5
        (ratified) is the later ratified instrument that
        reconciles the two positions:

          ADR-0142 D-4 RESERVATION ("issuance out of scope")
          and PSU-004's EXISTENCE REQUIREMENT (an identity
          system must exist) are both honoured: identity
          EXISTS — by declaration, with no issuer
          architecturally required, preserving IP-5/IP-6 —
          while issuance/reservation/allocation MECHANICS are
          reserved out of architectural scope, enterable only
          by separate authority act.

      - The reservation is thereby NARROWED, not overturned:
        ADR-0142 D-4's reservation is confirmed for mechanics;
        the existence posture is determined by ADR-0151 D-5.

      - RESIDUAL: the positive question (who issues, by what
        mechanism) is RECORDED, NOT DISSOLVED — it routes to
        GOV / F10-OQ1 and stands as the TR-10 cataphatic gap.
        TR-10 is NOT closed by this disposition.

      :12:0 classification confirmed: T-4 primary; the T-1
      residual dissolves to a recorded deferral (a scoped open
      question, not a contradiction between ratified
      instruments).
```

Register note: the entry closes only via the accepting review act (AD-12-0-R2); this record recommends closure as RESOLVED-BY-RECONCILIATION.

**Authority statement (TR-10):** where authority does not live: in identity existence-by-declaration and identity tuples. Where authority does live: in authority domains via recorded acts; any issuance mechanic requires a future recorded authority act (ADR-0151 D-5 entry condition).

## 5. TR-10 Addressability-Layer Disposition (AA-5 — answers AC-12-3-7)

```text
AA-5  TR-10 (Positive Authority Attribution Gap — Priority Review
      Item, AD-12-0-R7) receives its :12:3 ADDRESSABILITY-LAYER
      disposition. The gap is narrowed at this layer; it is NOT
      closed (the positive-attribution doctrine remains GOV/GOV-
      owned work).

      WHERE AUTHORITY DOES NOT LIVE (addressability and
      discovery layers — determined):

      - identity tuples {namespace, name, version}
      - references and their renderings
      - locators and addresses (including depth and naming)
      - addressable-space composition elements (designation-
        anchored paths, Fabric Scope context, namespace syntax)
      - discovery expressions, scopes, candidate sets, ranking
      - analytics observations (ADR-0131-class derivatives)
      - verification states (weak references)

      WHERE AUTHORITY DOES LIVE (addressability and discovery
      layers — determined):

      - in AUTHORITY DOMAINS, via RECORDED ACTS (DT-1/DT-2
        posture); :12:3 adds no new authority locus;
      - at the address plane, ONLY VIA EXPLICIT DESIGNATION —
        a reference to authority, never a grant (ADR-0152 D-D) —
        and via EXPLICIT AUTHORITY ACTS (namespace delegation,
        RIA-10 / ADR-0152 D-G);
      - at the discovery plane, ONLY VIA RECORDED GOVERNANCE
        DECISIONS — visibility grants, exchange relationships
        and participation (ADR-0130 D-1/D-5) — never via
        connectivity, reach or provenance.

      POSITIVE ATTRIBUTION STATUS AT THIS LAYER:

      - designation semantics: RATIFIED (ADR-0152);
      - issuance mechanics: UNDEFINED — DEFERRED (AA-3/AA-4;
        GOV / F10-OQ1; recorded, not dissolved);
      - every :12:3 determination states both halves of this
        posture (executed throughout d1..d5).

      TR-10 remains OPEN as a tranche-level tension, owned by
      :12:5 and :12:7 for their layers, with the positive-
      attribution doctrine owned by GOV.
```

**Authority statement:** this section IS the TR-10 statement for the addressing and discovery layers; it is binding on the interpretation of d1..d4.

## 6. Cross-Reference: C-6 (AA-6)

```text
AA-6  C-6 (identity posture: opaque vs ownership-in-address) is
      dispositioned at d1 AM-7 (RESOLVED — identity remains
      opaque and location-independent; ownership participates in
      addressing only as the L3 authority designation). This
      record adopts AM-7 without modification; the AA-1
      designation boundary and AM-7 are the same standing
      boundary seen from the authority and identity sides
      respectively.
```

**Authority statement:** as d1 AM-7 — identity and address syntax never carry authority; authority lives in authority domains.

---

## 7. Inputs Consumed and Grade Notes

- **Governing determinations:** C-6 (via d1 AM-7), C-7, C-8 (via d4 VG-3), TR-10, TR-13, DT-1..DT-7, TD-1..TD-7R, RIA-10.
- **Ratified:** ADR-0151 (D-2, D-5, D-7; IP-5/IP-6), ADR-0152 (D-D, D-G, D-J), ADR-0130 (D-1, D-5), ADR-0142 D-4 (reservation, narrowed), PSU-004 (ratified platform decision), PSU-007.10.
- **Prior-estate instruments:** F10-OQ1 / F10-FC8 (F:10 open question and finding — recorded deferrals), :12:0-d1 §C-7 classification (T-4 primary / T-1 residual).
- **Candidate-grade (consumed, not doctrine):** IA-02, IA-03 (reference and resolution semantics).
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — AA-5 is the layer's consolidated TR-10 disposition; AA-1..AA-4 and AA-6 each carry statements.

## 8. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the ratified ADRs, the governing determination instruments and the prior-estate deferral instruments cited above; candidate-grade items were reviewed at full-record grade where cited. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
# ECOS-F-12-3-d6 — Determination Package
## Addressing and Discovery Determination Work Unit · ECOS-F:12:3

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-6 of 7

Record class: **Consolidated review package for AUTHORITY-ECOS-F-12-3-REVIEW-01.** Contains no new determination content; it consolidates D-1..D-5 for review, maps commission acceptance criteria, answers the review gates, records handoffs, and lists items requiring Authority action. Ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts it (charter §5.3).

---

## 1. Determinations Summary

| ID | Determination | Deliverable | Grade |
|---|---|---|---|
| AM-1 | Four-layer addressability model (L1 identity / L2 reference / L3 locator / L4 discovery expression) is the addressability architecture of Lattice 1.0 (ADR-0152 D-A adopted; IA-02/IA-03 layer-consistent) | d1 §1 | Determination |
| AM-2 | An address is a locator-plane (L3) construct — operational, human-readable, non-authoritative, resolution-required, never persisted where deterministic references are required, no semantic standing (AQ-1; RG-12-3-A) | d1 §2 | Determination |
| AM-3 | Determinism-of-intent test governs classification of scheme-shaped forms: wildcard-bearing forms are L4 discovery expressions regardless of surface; RIA-07 confirmed (RG-12-3-B/C) | d1 §3 | Determination |
| AM-4 | Authority designation is the locator's only authority-bearing component — a reference to authority, never a grant; absent designation = local resolution only; RIA-10 and RIA-08 confirmed (AQ-11 partial) | d1 §4 | Determination |
| AM-5 | Locator depth/naming discipline: depth is presentation-class, never authority-class (W-1 dispositioned); runtime boundaries never structural in identifiers (RIA-04); namespace hierarchy = key convention, traversal → discovery | d1 §5 | Determination |
| AM-6 | Scheme posture: no global locator grammar or scheme vocabulary adopted; scheme families consumed as implementation renderings; version-selection deferred (ADR-RES-01); registry-side scheme/routing ownership → :12:4 | d1 §6 | Determination |
| AM-7 | **C-6 RESOLVED** — identity remains opaque and location-independent; ownership participates in addressing only as the L3 authority designation; RIA-05 ownership-in-address reading not adopted; T-3/T-6 classification confirmed | d1 §7 | Determination (closure via accepting act) |
| AM-8 | Identity–reference–locator–discovery-expression relationship and conversion rules fixed; failure classes FR-CAN-1 only (AQ-2) | d1 §8 | Determination |
| DM-1 | Discovery chain fixed and non-reorderable: governance filter → collection filter → discovery in Discovery Scopes → ranked candidate set (monotonic narrowing) → candidate→resolution handoff → reference resolution | d2 §1 | Determination |
| DM-2 | **TR-4 RESOLVED** — visibility-first sequencing adopted; charter assumption "discovery derives from addressing" amended to: discovery derives from visibility-governed scope; locators constructed at resolution | d2 §2 | Determination (tension update via accepting act) |
| DM-3 | Discovery cannot occur without visibility evaluation — fail-closed at every contributing node, never delegated (AQ-6: NO) | d2 §3 | Determination |
| DM-4 | Visibility exists without discovery — visibility is not a pipeline stage (AQ-7: YES) | d2 §4 | Determination |
| DM-5 | Discovery-expression boundary: L4, 0..n, never persisted as reference, never embedded in locator; no grammar adopted (ADR-DISC-01 venue stands) | d2 §5 | Determination |
| DM-6 | Discovery Scope first-class; no scope value bypasses visibility; failure posture per ACA-10 fail-closed/degradation plane split (AQ-8) | d2 §6 | Determination |
| DM-7 | Candidate-set rules: one logical artefact, monotonic narrowing, ranking post-construction; exchange provenance carries source-authority; no tenth surface | d2 §7 | Determination |
| DM-8 | Collections are optional accelerators, never mandatory boundaries (ADR-0125 D-9); discovery operates directly against fabric; collection discovery = registry concern (F8-D9 → :12:4); collection-model §9 strong reading NOT adopted | d2 §8 | Determination |
| DM-9 | Discovery-time access-control gap in IA estate recorded as F:13 alignment observation — ratified governance filter governs; not a :12:3 gap | d2 §9 | Observation |
| DM-10 | Cross-fabric discovery only via Exchange; participation lattice-level never node-level; distribution within-lattice vs federation cross-lattice (ADR-0130 D-8); federation/mesh stay :12:6/:12:7 | d2 §10 | Determination |
| AKS-1 | Addressable Knowledge Space = composition of ratified constructs: authority designation + locator-layer scope context + namespace-path organisation + discovery scope bounds + collection-derived visibility filters (AQ-3) | d3 §1 | Determination |
| AKS-2 | Addressable Knowledge Space is NOT a first-class architectural construct — composition of ratified constructs presenting as a derived named view at locator/organisation/visibility planes; no authority, no node, no record class (AQ-4; RG-12-3-D/E) | d3 §2 | Determination |
| AKS-3 | Commission §6 alternatives: first-class REJECTED; composition ADOPTED; derived view ADOPTED (presentation); governance surface NO; addressing surface YES (primary architectural identity) | d3 §3 | Determination |
| AKS-4 | Representation without violating DT-1/DT-2/DT-6: locator-layer scoping composition (ADR-0152 D-F); review examples decomposed onto ratified layers (AQ-10) | d3 §4 | Determination |
| AKS-5 | Elevation question remains routed to :12:5 (AD-12-2-R10); :12:3 records no addressing need requires elevation | d3 §5 | Determination/Posture |
| AKS-6 | TD-7R applied: "Addressable Knowledge Space" canonical; "sub-lattice" retired in new records | d3 §6 | Determination |
| VG-1 | Visibility, addressability and governance remain separate concerns; no merged construct (AQ-5; VD-3/AD-12-2-R4 reaffirmed) | d4 §1 | Determination |
| VG-2 | Evaluation ordering governance → visibility → discovery → addressing/resolution → retrieval; ACA-10 fail-closed vs degradation plane split governs failures | d4 §2 | Determination |
| VG-3 | **C-8 RESOLVED-BY-LAYER-SEPARATION** — weak reference = verification-state attribute of an L2 reference (Unresolved/Ambiguous outcomes), never meaning multiplicity; registry stays arbiter of canonical meaning; candidate sets are L4, never persisted; loud-failing failures; T-5 dissolved, T-6 answered | d4 §3 | Determination (closure via accepting act) |
| VG-4 | VD-1..VD-3 consumed and confirmed at the addressing layer; convergence on existing objects; elevation → :12:5 | d4 §4 | Determination |
| VG-5 | TR-13 digest-depth obligation discharged for this work unit; standing discipline continues for :12:4 onward | d4 §5 | Procedural |
| AA-1 | Addressing implies no authority beyond designation-by-reference; namespace delegation = authority act (RIA-10); standing ADR-0152 boundaries reaffirmed (AQ-11) | d5 §1 | Determination |
| AA-2 | Discovery implies no authority — cannot self-authorise; exchange never grants visibility (AQ-12) | d5 §2 | Determination |
| AA-3 | Issuance posture determined (apophatic): identity exists by declaration, no issuer architecturally required (ADR-0151 D-5; IP-5/IP-6); positive mechanics DEFERRED (F10-OQ1/F10-FC8; GOV) (AQ-13) | d5 §3 | Determination + Deferral |
| AA-4 | **C-7 RESOLVED-BY-RECONCILIATION** — ADR-0151 D-5 is the located later ratified reconciliation record; ADR-0142 D-4 reservation narrowed not overturned; residual positive question recorded, not dissolved; T-4 confirmed, T-1 residual dissolved | d5 §4 | Determination (closure via accepting act) |
| AA-5 | **TR-10 addressability-layer disposition** — consolidated where-authority-does/does-not-live register for the addressing and discovery layers; designation semantics ratified, issuance mechanics undefined (deferred); TR-10 remains OPEN for :12:5/:12:7 | d5 §5 | Determination (tension narrowed, not closed) |
| AA-6 | C-6 cross-reference to d1 AM-7 adopted without modification | d5 §6 | Cross-reference |

**Governing-question coverage (commission §4):** AQ-1 → AM-2; AQ-2 → AM-8; AQ-3 → AKS-1; AQ-4 → AKS-2; AQ-5 → VG-1; AQ-6 → DM-3; AQ-7 → DM-4; AQ-8 → DM-6; AQ-9 → DM-8; AQ-10 → AKS-4; AQ-11 → AM-4/AA-1; AQ-12 → AA-2; AQ-13 → AA-3. **All thirteen governing questions answered.**

---

## 2. Acceptance Criteria Compliance (AC-12-3-1 .. AC-12-3-10)

| Criterion | Disposition | Where |
|---|---|---|
| AC-12-3-1 — all addressing concepts dispositioned | **SATISFIED** | AM-1..AM-8 (layers, address, classification, designation, depth/naming, schemes, C-6, relationships) |
| AC-12-3-2 — all discovery concepts dispositioned | **SATISFIED** | DM-1..DM-8, DM-10 (chain, sequencing, visibility dependency, expressions, scopes, candidate sets, collections, cross-fabric) |
| AC-12-3-3 — C-6 dispositioned | **SATISFIED** | AM-7 (RESOLVED; closure via accepting act) |
| AC-12-3-4 — C-7 dispositioned | **SATISFIED** | AA-4 (RESOLVED-BY-RECONCILIATION; closure via accepting act) |
| AC-12-3-5 — C-8 dispositioned | **SATISFIED** | VG-3 (RESOLVED-BY-LAYER-SEPARATION; closure via accepting act) |
| AC-12-3-6 — TR-4 receives a determination | **SATISFIED** | DM-2 (RESOLVED — visibility-first adopted; register update via accepting act) |
| AC-12-3-7 — TR-10 receives an addressability-layer disposition | **SATISFIED** | AA-5 (consolidated disposition; TR-10 remains open for :12:5/:12:7) |
| AC-12-3-8 — Addressable Knowledge Space receives a determination | **SATISFIED** | AKS-1..AKS-6 (exists as composition; not first-class; elevation → :12:5) |
| AC-12-3-9 — authority-axis completeness test | **SATISFIED** | TR-10 statements in every determination section of d1..d5; AA-5 consolidated register |
| AC-12-3-10 — no violation of DT-1, DT-2, DT-6 | **SATISFIED** | Explicit re-tests at AKS-2/AKS-4; topology model untouched; no new authority locus |

**All ten acceptance criteria satisfied.**

## 3. Review-Gate Answers (RG-12-3-A .. RG-12-3-G)

| Gate | Answer |
|---|---|
| RG-12-3-A — What is an address? | AM-2: a locator-plane (L3) operational, human-readable expression of current reachability; non-authoritative; requires resolution; never persisted where deterministic references are required |
| RG-12-3-B — What is a locator? | AM-1/AM-4: the L3 construct — reference-class routing + authority designation + identity path + optional operational context; designation anchored; no semantic standing (DT-7) |
| RG-12-3-C — What is a discovery expression? | AM-3/DM-5: an L4 evaluated expansion form, 0..n candidates, never persisted as reference, never embedded in a locator; classification by determinism-of-intent; no grammar adopted |
| RG-12-3-D — Does an Addressable Knowledge Space exist? | YES — in the restricted composition sense (AKS-1): a bounded, governed, addressable naming context within one Authority Domain |
| RG-12-3-E — Does it become a first-class construct? | NO (AKS-2/AKS-3); elevation question routed to :12:5 (AKS-5) |
| RG-12-3-F — What authority implications exist? | AA-1/AA-2/AA-5: addressing implies only designation-by-reference; discovery implies none; :12:3 creates no new authority; consolidated register at AA-5 |
| RG-12-3-G — What remains deferred? | See §5 below |

## 4. Handoffs to Subsequent Work Units

| Target | Handoff items |
|---|---|
| **:12:4 Registry Architecture Review** | Scheme enumeration/routing adoption work (AM-6); collection discovery as registry concern (F8-D9, DM-8); IA-03 O4/O5 → IA-09 per ACA-07 D-6 — untouched; fenced RegistryHub posture and resolution-strategy openness (`LocalOnly/LocalPreferred/MeshPreferred/MeshRequired`) recorded as candidate-grade inputs only (AM-6); F11-FC12 RegistryHub federation deferral (pending F:12) recorded as an input; registry curation authority executes recorded governance (VG-3) — :12:4 to determine the registry architecture consistent with it |
| **:12:5 Collaboration Boundary Determination** | Elevation question for Addressable Knowledge Space / Governed Knowledge Space (AD-12-2-R10; AKS-5; VG-4); VD-1..VD-3 convergence findings; TR-10 ownership for the collaboration layer; positive-attribution gap remains live |
| **:12:6 Federation Determination** | Cross-fabric discovery only via Exchange (DM-10); distribution within-lattice vs federation cross-lattice (ADR-0130 D-8); exchange provenance rules (DM-7); :12:3 determines no federation semantics |
| **:12:7 Mesh Determination** | TR-1 remaining component (node concerns lifted across trust boundaries) — unproven, open; TR-10 ownership for the mesh layer; AC-1 assumption remains live (no downstream unit may assume it true) |
| **:12:8 Lattice 1.0 Completeness** | Deferred issuance mechanics (AA-3/AA-4; GOV / F10-OQ1); DM-9 IA alignment observation for F:13 conformance; discovery-expression grammar venue (ADR-DISC-01); scheme vocabulary adoption status (AM-6); version-selection deferral (ADR-RES-01) |
| **F:13 (entry estate)** | DM-9 alignment item; IA contracts candidate-grade subordination to ratified instruments (DM-9, d1 §9) |

## 5. Deferred Items (RG-12-3-G)

- **Identity issuance mechanics** (who issues, by what mechanism) — deferred by ADR-0151 D-5, F10-OQ1/F10-FC8; routes to GOV positive-attribution work; recorded at AA-3/AA-4; NOT dissolved.
- **Discovery-expression grammar** — venue remains ADR-DISC-01 (DM-5); no grammar adopted.
- **Scheme enumeration/vocabularies** — adoption/alignment work; routes to :12:4 (AM-6).
- **Version-selection semantics** — deferred to ADR-RES-01 (AM-6).
- **Addressable Knowledge Space elevation** — routed to :12:5 (AKS-5).
- **Cross-fabric discovery/exchange semantics** — :12:6/:12:7 (DM-10).
- **TR-10 positive authority attribution** — narrowed at this layer (AA-5), open for :12:5/:12:7 and GOV.

## 6. Items Requiring Authority Action

1. **Accept or amend the determination set** AM-1..AM-8, DM-1..DM-10, AKS-1..AKS-6, VG-1..VG-5, AA-1..AA-6.
2. **Close C-6, C-7 and C-8 by act** (recommended dispositions: RESOLVED; RESOLVED-BY-RECONCILIATION; RESOLVED-BY-LAYER-SEPARATION) per AD-12-0-R2 — no closure occurs without the accepting act.
3. **Record TR-4 as resolved** (visibility-first sequencing adopted; charter assumption amended) and **TR-13 as carried** (standing digest-depth discipline).
4. **Record the issuance deferral** (AA-3/AA-4) as the governing :12:3 posture on identity issuance — apophatic determined, cataphatic deferred to GOV / F10-OQ1.
5. **Note the DM-9 IA alignment observation** for the F:13 entry estate.
6. **Confirm the routing table** (§4) as the mandatory consumption obligations for :12:4..:12:8 commissions.

## 7. Restriction Compliance (commission §10)

No determination was made of registry architecture (:12:4 — AM-6 explicitly fences it), collaboration boundaries (:12:5 — AKS-5 routes elevation), federation (:12:6 — DM-10 fences), mesh (:12:7 — TR-1 untouched), F:13 posture (:12:8 handoffs only), protected-concept topology (untouched), or implementation of addressing/discovery (documentation-only; zero code). DT-1/DT-2/DT-6 are unviolated (AC-12-3-10). Annex D v2 terminology discipline observed throughout (bare-word "topology" qualified per AD-12-1-R5; TD-7R applied at AKS-6).
