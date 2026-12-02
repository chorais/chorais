# ECOS-F-12-4-d4 — Taxonomy and Meaning Analysis
## Registry Architecture Review Work Unit · ECOS-F:12:4

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-4 of 7

Record class: **Commission analysis record.** Answers RQ-7, RQ-8, RQ-9 (commission §6) and review gates RG-12-4-D (how does meaning become canonical?), RG-12-4-E (how does taxonomy relate to authority?) and the scheme/routing handoff from AM-6. Consumes ADR-0140 D-6, ADR-0158 D-1 (Family Taxonomy/Governance reconciliation), RIA-02/RIA-03, PSU-006 (taxonomy classes), the F:1 Knowledge Ontology, collection-model (F8-D9), discovery-model (F:9 pipeline baseline), and knowledge-foundations supersession-chain posture. Analysis-grade until accepted by review act.

---

## 1. REG-14 — Registry, Taxonomy, Meaning, Ontology (RQ-7)

```text
REG-14  The four concepts are LAYERED, not competing:

        ONTOLOGY (F:1 Knowledge Ontology; ratified corpus)
          The conceptual corpus: Content, Information,
          Perspective, Understanding, Engrams, Assertions,
          Facts, Relationships, Synaptic Correlation, Knowledge
          Fabric. Ratified doctrine ABOVE the registry plane.
          The registry does not author it.

        TAXONOMY (record-class holdings)
          The classification of record classes into held
          categories — the Family (Taxonomy) construct holds
          record classes (FM-7, TP-1, TA-2 — unchanged by
          ADR-0158 D-1; holdings disjoint from Family
          (Governance) holdings). Taxonomy classes are
          REGISTRY MEANING: meaning has exactly one owning
          entry (RIA-02 posture, CONFIRMED).

        MEANING (canonical entries)
          What the registry arbitrates: one canonical entry
          per meaning (ADR-0140 D-6, absolute), admitted under
          Declaration Admission Governance (ADR-0154).

        REGISTRY (the arbiter surface)
          The governed meaning-plane surface (REG-1) that
          holds taxonomy classes as declared scope, admits
          canonical entries, and holds locators.

        DETERMINATION. Taxonomy is registry meaning held as
        declared scope; meaning is canonicalised at the
        registry; ontology is ratified doctrine the registry
        organises but never authors (REG-3.6). The layering is
        strict: ontology ⊃ taxonomy ⊃ meaning ⊃ registry
        holdings — each layer consumed by the next, none
        conflated.
```

---

## 2. REG-15 — How Meaning Becomes Canonical (RG-12-4-D)

```text
REG-15  Meaning becomes canonical through GOVERNED ADMISSION
        AT THE OWNING REGISTRY:

          1. A record class within the domain's DECLARED SCOPE
             is proposed for admission.
          2. DECLARATION ADMISSION GOVERNANCE (ADR-0154)
             evaluates the declaration — fail-closed,
             conditions-not-records; admission precedes
             discovery (ADR-0158 D-5).
          3. On admission, the entry becomes THE CANONICAL
             ENTRY for that meaning: exactly one canonical
             entry per meaning, owned by exactly one registry
             (ADR-0140 D-6 absolute; nested-lattice Condition
             2a; split ownership prohibited at every level).
          4. The registry thereafter ARBITRATES canonical
             meaning for that entry: references resolve
             through it; weak references carry verification
             state and resolve THROUGH the registry to the
             canonical entry (VG-3); competing candidate
             entries do not dilute canonicity — they classify
             through the canonical failure classes (FR-CAN-1).

        WHAT CANONICALITY IS NOT:

          - not a trust verdict (FF-10 classifies any
            consumption of registry posture as trust)
          - not a visibility grant (visibility is
            declaration-plane policy, ADR-0156 §19)
          - not an authority designation (designations
            reference authority, AM-4/AA-5)
          - not mesh- or federation-relative: canonicality is
            a property of the owning registry's estate;
            cross-boundary consumption is exchange of
            declared state, never re-canonicalisation
            (DM-10; ADR-0159 D-4 replication constraints —
            authoritative declarations may never replicate
            as authoritative state elsewhere).
```

---

## 3. REG-16 — Taxonomy and Authority (RG-12-4-E)

```text
REG-16  Taxonomy ownership FOLLOWS AUTHORITY:

          a. SINGLE-OWNERSHIP DEFAULT. A taxonomy class is
             registry meaning; meaning has one owning entry;
             therefore each taxonomy class has exactly one
             owning registry, within one Authority Domain
             (RIA-02 CONFIRMED as the default posture).

          b. MULTI-FAMILY TAXONOMIES BY EXPLICIT AUTHORITY
             ONLY. If the ecosystem ever needs a taxonomy
             implemented across families or estates, that is
             an explicit authority act creating an owned
             shared registry surface (RIA-02; consistent with
             ADR-0158 D-1: arbitrary families permitted
             provided declared and governed) — never a
             federation default, never an identity-semantics
             convenience.

          c. TAXONOMY AUTHORITY RESIDENCE. The authority over
             a taxonomy class lives in the owning Authority
             Domain — exercised through its registry under
             recorded governance (REG-10). Taxonomy families
             (Family (Taxonomy) constructs) HOLD the classes;
             they own nothing (FM-7/TM-1 discipline; ADR-0158
             D-5).

          d. CROSS-ESTATE RESIDUAL ROUTED. Which estate owns
             which taxonomy classes ACROSS the Lattice↔Chorais
             boundary (the C-4 residual — e.g. RA-02's
             "Perspectives/Lenses owned by Chorais" claim
             versus PSU-006's placement of taxonomy classes in
             Lattice) is a cross-estate collaboration-boundary
             question: ROUTED to :12:5. :12:4 determines the
             ownership MODEL (a..c); it does not assign
             specific classes across estates.

          e. TAXONOMY-GOVERNANCE OBLIGATIONS FROM
             F12-RFC-REG-01. The concern's question "how are
             taxonomies governed?" is answered at the model
             level by (a)-(c): taxonomy governance is registry
             governance — admission, single ownership,
             explicit multi-estate acts. Its Lattice↔Chorais
             interoperability component routes to :12:5/:12:6.
```

**Authority statement:** taxonomy authority lives in owning Authority Domains; taxonomy families and registries hold and organise, never own; cross-estate assignment is undetermined and routed (:12:5), not assumed.

---

## 4. REG-17 — Scheme and Routing Declaration Posture (AM-6 consumption)

```text
REG-17  Consumption of AM-6 (:12:3 scheme posture) at the
        registry plane:

          DETERMINED (registry architecture):

            1. Scheme-to-registry ROUTING is a declared
               governance act of the owning Authority Domain:
               each registry DECLARES the locator scheme
               families it routes (family segment, domain
               segment, taxonomy segment, local segment —
               RIA-03 candidate vocabulary consumed as
               candidate-grade, no segment grammar adopted).

            2. NO GLOBAL LOCATOR GRAMMAR OR SCHEME VOCABULARY
               is adopted by :12:4 (AM-6 posture extended;
               ADR-0152 D-D stands). No global scheme registry
               is created (FFM-02 pattern: no centrally
               governed schema adopted; declaration admission
               governs).

            3. No scheme maps to an authority domain by syntax
               alone; authority enters addressing only by
               designation (AM-4). A scheme's family/estate
               segment is OWNERSHIP HONESTY (RIA-03: the
               address states which estate owns the referent)
               — it is a declaration of routing, never a grant
               or encoding of authority into identity
               (consistent with AM-7: RIA-05's
               ownership-in-address reading remains NOT
               adopted; the scheme segment is locator-plane
               routing context, not identity semantics).

            4. Registry routing honours the discovery chain
               (DM-1): discovery derives from visibility-
               governed scope; locators are constructed at
               resolution; scheme routing is a resolution-time
               registry concern, never a discovery filter
               class.

          DEFERRED (adoption/alignment work):

            - Enumeration of the specific scheme vocabulary
              (which schemes exist, their canonical spellings)
              is IMPLEMENTATION-CLASS adoption work: routes to
              F:13 conformance. Venue candidate recorded for
              :12:8's completeness determination.
            - Version-selection semantics remain deferred to
              ADR-RES-01 (untouched).
```

---

## 5. Federation Prerequisites and Independence (RQ-8, RQ-9; RG-12-4-G)

```text
REG-18  RQ-9 — CAN REGISTRY ARCHITECTURE EXIST INDEPENDENTLY
        OF FEDERATION? YES — DETERMINED.

          The single-Authority-Domain case is COMPLETE without
          federation (single-authority-domain reduction
          doctrine DT-6; refined hypothesis AD-12-1-R2: mesh
          and federation semantics shall first be explainable
          within a single authority domain before projection
          across authority boundaries). Every determination in
          this work unit (REG-1..REG-17) is stated and
          evaluable entirely within one Authority Domain.
          Federation consumes registry architecture as
          declared state (ADR-0159 D-1) without altering
          ownership or meaning (IA-09 §3.2/§3.3 alignment,
          REG-13).

        RQ-8 — WHAT REGISTRY ARCHITECTURE IS REQUIRED BEFORE
        FEDERATION MAY BE CONSIDERED (the clean input estate
        for :12:6):

          REQUIRED (now determined):
            - registry definition and authority posture
              (REG-1, REG-10)
            - domain ownership and nesting discipline
              (REG-8)
            - canonical admission and arbitration (REG-15)
            - taxonomy ownership model (REG-16)
            - scheme/routing declaration posture (REG-17)
            - family governance doctrine (ADR-0158 ratified)
            - registry-trust vocabulary (ADR-0157 ratified)

          ALREADY RATIFIED (standing federation estate for
          :12:6 to consume jointly):
            - ADR-0155 FED doctrine (federation engagement,
              FED-1..FED-4)
            - ADR-0157 trust carriage model
            - ADR-0159 family-federation consumption model
            - DM-10: cross-fabric discovery only via
              Exchange; participation lattice-level

          REMAINING FOR :12:6/:12:7 (fenced, not determined
          here):
            - cross-registry discovery protocols and exchange
              semantics (DM-10 plane)
            - registry synchronisation, registry exchange,
              cross-lattice registry governance (F11-FC12
              lineage)
            - MeshPreferred/MeshRequired resolution postures
              (REG-5 fencing)
            - the C-10 trust-vocabulary joint mapping (TR-6)
            - mesh resolution semantics and C-3 (IA-09 §1.4)

        RG-12-4-G ANSWER: what remains for Federation is the
        cross-boundary consumption of this now-complete
        single-domain estate — not the completion of the
        estate itself.
```

---

## 6. Restriction Compliance

No federation determination made (REG-18 fences; ADR-0159 content consumed as ratified input only), no mesh determination, no implementation, no collaboration-boundary determination (REG-16.d routes the cross-estate residual; nothing cross-estate is assigned here), no pause lifted, no Register mutation, DT-1/DT-2/DT-6 unviolated.
