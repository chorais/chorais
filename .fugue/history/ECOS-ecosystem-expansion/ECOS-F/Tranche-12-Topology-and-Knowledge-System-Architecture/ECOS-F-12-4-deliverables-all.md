# ECOS-F-12-4-d1 — Registry Definition
## Registry Architecture Review Work Unit · ECOS-F:12:4

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-1 of 7

Record class: **Commission analysis record.** Answers RQ-1, RQ-2, RQ-3 (commission §6). Consumes AM-6, DM-8, DM-10, AKS-1..AKS-5, AA-5, F12-RFC-REG-01, F8-D9, ADR-0158, ADR-0159, the registry pre-concern analyses, IA-09, IA-03, IA-04, and the shared-understanding corpus. Analysis-grade until AUTHORITY-ECOS-F-12-4-REVIEW-01 accepts (charter §5.3). Terminology per Annex D v2 (AD-12-1-R5: bare-word "topology" qualified; TD-7R: "Sub-Lattice" only in scoped locator/organisation/visibility-plane usage).

**Governing review question (commission §4):** if topology (authority-boundary sense) determines where authority lives, and addressing determines how things are found, what determines how meaning is organised, discovered, aligned and governed?

---

## 1. REG-1 — What a Registry Is (RQ-1; RG-12-4-A)

```text
REG-1  A Registry is the GOVERNED MEANING-PLANE SURFACE OF AN
       AUTHORITY DOMAIN.

       It is the construct through which an Authority Domain
       organises, admits, arbitrates, addresses and exposes the
       canonical meaning of the record classes within its
       DECLARED SCOPE.

       Constitutive properties (all ratified or ratified-
       corpus-consistent):

         a. MEANING ARBITER — the registry is the arbiter of
            canonical meaning for its declared scope; one
            canonical entry per meaning (ADR-0140 D-6 Registry
            Owns Meaning, absolute; VG-3 confirms the registry
            remains the arbiter of canonical meaning).

         b. ADMISSION-GOVERNED — entries enter through
            Declaration Admission Governance (ADR-0154), which
            precedes discovery; admission is fail-closed,
            conditions-not-records.

         c. LOCATOR-HOLDING — the registry holds WHERE
            (locators, reachability, resolution state) and
            never WHO/WHAT/authority (ADR-0143 D-4 locator
            discipline; RA-06 boundary honesty).

         d. DOMAIN-OWNED — a registry belongs to exactly one
            Authority Domain; its authority is the owning
            domain's authority exercised through recorded
            governance, never self-originated (REG-10, d3).

       The Registry realises the ARCHITECTURAL ENTRYPOINT ROLE:
       "a definitive local registry entrypoint for a [domain
       instance]" — a role consumers depend on (RegistryHub
       analysis, Required Analysis 2). The role is
       architectural; any component realising it
       (RegistryHub, runtime facades, category compositions,
       precedence pipelines) is IMPLEMENTATION-CLASS.
```

**What a Registry is NOT (ratified negations, consolidated):**

```text
  Not an Authority Domain          — nodes are authority domains
                                     (N-1, DT-2); a registry is a
                                     surface within one
  Not a topology node              — fails the Node Test N-2
                                     (would not survive any
                                     reasonable implementation
                                     change; RegistryHub analysis
                                     verdict)
  Not an authority holder          — RM-5: registry posture never
                                     grants authority (F:11 lineage)
  Not a trust subject or verdict   — ADR-0159 D-9; trust evaluates
                                     authority claims, not surfaces
  Not a federation participant     — only Authority Domains
                                     participate (ADR-0159 D-7; FED-4)
  Not a discovery surface class    — ADR-0159 D-8: no registry
                                     discovery surface class exists;
                                     surfaces remain
                                     Local/Distributed/Federated
                                     execution scopes
  Not a visibility policy author   — ADR-0156/ADR-0133 own
                                     visibility; the registry is a
                                     declared-state participant
  Not an identity issuer           — issuance mechanics deferred
                                     (AA-3/AA-4; GOV / F10-OQ1)
  Not a flattening layer           — ADR-0159 D-3: no flattening
                                     mechanism exists to allow
```

**Authority statement (axis test):** the registry exercises the owning Authority Domain's authority; it holds no authority of its own; it never grants, widens or invents authority. Where authority does not live: in the registry, its categories, its families or its entrypoints. Where authority does live: in the owning Authority Domain, exercised through the registry under recorded governance.

---

## 2. REG-2 — Registry Responsibilities (RQ-2)

```text
REG-2  What belongs to a Registry (architectural
       responsibilities):

       1. CANONICAL ARBITRATION — holding exactly one canonical
          entry per meaning within declared scope; adjudicating
          which entry is canonical (VG-3 posture).

       2. ADMISSION GOVERNANCE EXECUTION — running Declaration
          Admission Governance for its scope; admission
          precedes discovery (ADR-0154; ADR-0158 D-5).

       3. LOCATOR HOLDING — holding where-facts for admitted
          entries: locators, reachability, resolution state,
          verification state of weak references (VG-3; IA-02
          consistency).

       4. CONFORMANCE AND REVISION AWARENESS — registry-gated
          admission, conformance checking and revision
          awareness as established by the F:11 Registry Mode
          posture (F12-RFC-REG-01 Observation; RM-2/RM-5/RM-6/
          RM-12 doctrine).

       5. COLLECTION-DISCOVERY SUPPORT — collection discovery
          is primarily a registry concern (F8-D9 ACCEPTED;
          DM-8 handoff): the registry supports discovery
          operating over collection-derived visibility filters
          as declared input, without becoming a discovery
          surface class.

       6. REGISTRY-TRUST EXERCISE — the registry participates
          in the ADR-0157 registry-trust vocabulary: local
          evaluation of authority claims exercised through
          registry operations (the exercise of authority
          claims, not their possession).

       7. SCHEME/ROUTING DECLARATION — declaring the locator
          scheme families the registry routes, as declared
          scope (REG-17, d4; AM-6 consumption).

       8. TAXONOMY HOLDING — holding taxonomy classes as
          declared scope within the owning domain's estate
          (REG-14, d4; RIA-02 single-ownership posture).
```

---

## 3. REG-3 — Registry Non-Responsibilities (RQ-3)

```text
REG-3  What does NOT belong to a Registry:

       1. AUTHORITY CREATION OR GRANTING — no registry act
          creates, widens, narrows or transfers authority
          (RM-5; ADR-0158 D-6 never-transfer triad at registry
          scope; AA-5 posture).

       2. TRUST VERDICTS — trust is a local evaluation of
          authority claims and capability use (ADR-0157
          TR-LAYER-1); the registry is never a trust subject
          and registry posture is never consumed as a trust
          verdict (FF-10 classification).

       3. FEDERATION ENGAGEMENT — only FED-4 determines whether
          an interaction federates; registry posture, family
          membership and hub behaviour are never inputs to
          FED-4 (ADR-0158 D-8; ADR-0159 D-7).

       4. VISIBILITY DOCTRINE — visibility is declaration-plane
          policy (ADR-0156 §19; ADR-0133); registry state is
          declared-state input consumed by visibility policy,
          never a modifier of it.

       5. MESH SEMANTICS — mesh authority, mesh participation
          and mesh re-evaluation are :12:7 subjects (IA-09 §1.4
          remains the C-3 subject); the registry holds no mesh
          doctrine.

       6. ONTOLOGY DOCTRINE AUTHORSHIP — the registry organises
          and admits meaning; it does not author knowledge-
          ontology doctrine (F:1 corpus is ratified above the
          registry plane; REG-5, d4).

       7. IDENTITY ISSUANCE — deferred (AA-3/AA-4; GOV /
          F10-OQ1 / F10-FC8). Registry identity-addressability
          posture consumes ADR-0151 D-5 (identity exists by
          declaration) without exercising issuance mechanics.

       8. TOPOLOGY DETERMINATION — the registry presents
          authority-boundary structure; it never invents it
          (PRR-01 NEST C-2 pattern, EXPLAINED by FED-4; DT-1/
          DT-2/DT-6 untouched).
```

---

## 4. REG-4 — Relationships: Collections, Registries, Authority Domains, Addressable Knowledge Spaces (RQ-4)

```text
REG-4  Relationship map (all four constructs, determined):

       AUTHORITY DOMAIN → REGISTRY
         Owns-and-exercises. Each Authority Domain owns its
         registry estate; the registry exercises the domain's
         authority under recorded governance. Exactly one
         owning registry per meaning (ADR-0140 D-6; nested-
         lattice Condition 2a). The registry is not the domain
         and not a node (REG-1 negations).

       REGISTRY ↔ COLLECTIONS
         Supports-without-containing. Collections are governed
         reference structures (SL-6; :12:2 addendum) — optional
         accelerators, never mandatory boundaries (DM-8;
         ADR-0125 D-9). Collection discovery is primarily a
         registry concern (F8-D9 ACCEPTED): the registry
         provides the support surface through which collection
         membership is resolvable and collection-derived
         visibility filters are evaluable. The registry does
         not own collections' governance access (RBAC/audit
         remain GOV-owned, AD-12-2-R6).

       REGISTRY ↔ ADDRESSABLE KNOWLEDGE SPACES
         Serves-without-constituting. An AKS is a composition
         of ratified constructs (AKS-1..AKS-4): authority
         designation + locator-layer scope context +
         namespace-path organisation + discovery scope bounds +
         collection-derived visibility filters. The registry
         serves the composition — it is where locator and
         namespace organisation are held and where collection
         filters are supported — but the AKS is not a registry
         construct, and registry structure does not make an
         AKS a topology node (AD-12-3-R2..R4 stand).

       REGISTRY ↔ FAMILIES (see d2 for the full determination)
         Declares-without-owning. Family (Taxonomy) constructs
         hold record classes; Family (Governance) constructs
         hold declared governance structure over related
         domains' estates (ADR-0158 D-1 reconciliation).
         Registries declare the taxonomy families they hold as
         declared scope; families own nothing (ADR-0158 D-5).
```

**Handed-forward items consumed here:** AM-6 (scheme posture — consumed at REG-2.7 and d4 (REG-17)), DM-8 (collection discovery registry concern — consumed at REG-2.5), DM-10 (cross-fabric discovery only via Exchange — fenced to :12:6, respected), AKS-1..AKS-5 (composition posture — consumed at REG-4), AA-5 (consolidated where-authority-does/does-not-live register — extended at REG-10..REG-12, d3).

---

## 5. RegistryHub / Entrypoint Posture (C-9 substrate; AM-6 fenced items)

```text
REG-5  The ENTRYPOINT ROLE is architectural and belongs to the
       registry definition (REG-1). The HUB COMPONENT is
       implementation-class (RegistryHub analysis verdict,
       consumed):

         - RegistryHub is a composite responsibility surface:
           category-registry composition, resolution-
           enforcement pipeline host, enforcement choke point,
           termination/unwrap surface, convergence target
           (ECOS-C RC-5) — explicitly NOT classified as
           registry-of-registries, discovery surface, or
           authority.

         - The intra-instance precedence layering (runtime_hub
           > workspace_overlay > scena_overlay >
           plugin_override > loader_discovery > stdlib_default)
           is resolution MECHANICS (invariant/mechanics split).

         - IA-03's RegistryHub-as-Addressability-Boundary
           position and its resolution-strategy openness
           (LocalOnly / LocalPreferred / MeshPreferred /
           MeshRequired) are consumed as candidate-grade
           inputs. Disposition:
             - LocalOnly / LocalPreferred are intra-domain
               resolution postures — consistent with REG-1
               (resolution terminates at the owning registry;
               RIA-08) and require no new doctrine.
             - MeshPreferred / MeshRequired are cross-boundary
               postures — FENCED to :12:6/:12:7. :12:4 creates
               no mesh resolution doctrine.

       No component named "RegistryHub" appears in any
       federation or authority-boundary topology; the entrypoint
       role appears, unnamed or as a role.
```

---

## 6. Restriction Compliance

No federation determination (:12:6 fenced — REG-3.3, REG-5), no mesh determination (:12:7 fenced — REG-3.5), no implementation (documentation-only; zero code), no collaboration-boundary determination (:12:5 fenced — C-4 residual routed, not determined), no F:13 authority exercised, no pause lifted, no Register mutation, DT-1/DT-2/DT-6 unviolated (the registry is a surface within the accepted authority-boundary model; no new node, no new authority locus).
# ECOS-F-12-4-d2 — Registry Family Analysis
## Registry Architecture Review Work Unit · ECOS-F:12:4

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-2 of 7

Record class: **Commission analysis record.** Answers RQ-5, RQ-6 (commission §6) and commission §8 (Registry Family Review). Consumes ADR-0158, ADR-0159, the registry-families pre-concern analysis (RA-01..RA-09), the nested-lattice registry hierarchy analysis (W-1..W-6, Conditions C-1..C-3), the registry identity/addressability analysis (RIA-02, RIA-06), TR-5 (family-ownership evidence weakness), and C-4/C-5 substrate. Analysis-grade until accepted by review act. Terminology per Annex D v2 / TD-7R.

---

## 1. TR-5 Evidence Recovery (commission §8 — "shall not assume prior analyses are correct")

TR-5 (:12:0 tension register) records that the family-ownership inventory has the weakest evidence trail in the estate — an unrecorded act statement — and directs :12:4 to attempt evidence recovery before determination. Recovery performed:

```text
RECOVERED (materially discharges the weakness at the
family level):

  ADR-0158 — Registry Family Governance Model, RATIFIED
  2026-11-26 (AD-ADR-FAM-01-SUBMISSION-01), postdates the
  registry-families pre-concern analysis and supplies the
  ratified family doctrine the pre-concern analysis lacked:

    - D-1   Family (Governance) = declared governance
            grouping of related authority domains; ratified
            negations (not an Authority Domain, not a
            federation mechanism, not a resolution construct,
            not a trust verdict, not a visibility policy,
            not an owner)
    - D-5   families own nothing; governance remaining
            local; never-transfer triad (ownership, authority,
            trust)
    - D-6   the only family-scoped authority claim is the
            TM-1 delegated definition authority, held locally,
            granted by a Domain, never self-originated
    - D-5   the corpus's "families own their own resolution"
            re-attribution: families hold structure; domains
            own and resolve; trust stays local — the RA-09
            ownership-phrasing supersession completed
            doctrinally

STILL UNRECORDED (carried, not recovered):

  The original family-ownership inventory act statement
  itself remains unrecorded. The ratified doctrine now
  governs regardless; the historical act's absence is a
  GOV records-hygiene item, not an architectural gap.
  Flagged for Authority attention (d6 §6).
```

Consequence: the :12:4 family determination rests on **ratified doctrine**, not on the pre-concern analyses. The pre-concern analyses are consumed as candidate inputs (consistent with the C-4/C-5 record-class discipline).

---

## 2. REG-6 — Do Registry Families Exist? (RQ-5; RG-12-4-B)

```text
REG-6  REGISTRY FAMILIES EXIST — as GOVERNANCE CONSTRUCTS.

       The commission's candidate categories are dispositioned:

         Governing construct      NO  — a family governs the
                                       grouping, never authority
                                       evaluation (ADR-0158 D-4
                                       Steward Clarification)
         Organisational construct YES — primary identity:
                                       declared governance
                                       grouping of related
                                       authority domains
                                       (ADR-0158 D-1)
         Discovery construct      NO  — family structure is not
                                       a discovery filter class
                                       (ADR-0159 D-8)
         Taxonomy construct       NO  — taxonomy holdings
                                       belong to the separate,
                                       disjoint Family (Taxonomy)
                                       construct (ADR-0158 D-1
                                       reconciliation)
         Derived construct        NO  — families are declared
                                       into existence by their
                                       governing authority
                                       (Declaration Admission
                                       Governance, ADR-0154);
                                       not derived from
                                       topology, transport,
                                       runtime shape or
                                       references (ADR-0158 D-2
                                       membership never inferred)

       DETERMINATION. "Registry Family" is not a separate
       first-class registry-architecture construct. The estate's
       ratified Family doctrine (ADR-0158/ADR-0159) IS the
       registry-family architecture: a Registry Family is a
       Family (Governance) construct whose declared structure
       groups related Authority Domains and their registry
       estates. Its registry-side content is:

         a. DECLARED SCOPE of the member domains' registries
            (which categories each holds — ADR-0140 D-6
            single-ownership preserved)
         b. DECLARED GOVERNANCE STRUCTURE for the grouping
            (membership, boundary, lifecycle)
         c. DECLARED FAMILY BOUNDARY — governance scope;
            crossing it changes nothing (ADR-0158 D-3)

       Two-sense reconciliation (registry-families pre-concern
       analysis §Terminology Disambiguation, consumed and
       CONFIRMED against ADR-0158):

         Sense 1 (ECOS-C, intra-instance): the runtime category
         registries composed by a hub facade — these are
         REGISTRIES (REG-1 surfaces), not "families" in any
         architectural sense. The word survives only as
         implementation vocabulary.

         Sense 2 (cross-system, RA-02): Chorais/Lattice/
         Synaptic groupings — these are Family (Governance)
         constructs over registry estates. Ratified doctrine
         governs their authority content (REG-7 below).
```

**Authority statement:** registry families hold declared structure; they hold no authority, no trust, no ownership and no records above a domain (FM-5 preserved).

---

## 3. REG-7 — Registry Family Authority (RQ-6)

```text
REG-7  What authority a Registry Family possesses:

         NONE of its own. The only family-scoped authority
         claim in the estate is the TM-1 delegated definition
         authority — held locally, granted by a Domain, never
         self-originated (ADR-0158 D-6). No new family
         authority regime is created by declaring a registry
         family.

       What authority a Registry Family NEVER possesses
       (never-transfer triad, ADR-0158 D-5, extended to the
       registry plane):

         AUTHORITY  — no family act widens or narrows any
                      member domain's authority scope; family
                      membership cannot modify authority,
                      trust, resolution or visibility
                      (ADR-0158 D-6)
         OWNERSHIP  — families own nothing; no family act
                      creates ownership of any registry entry
                      (ED-29 binding constraint honoured)
         TRUST      — membership is not an input to Layer A
                      (authority trust) or Layer B (use
                      trust); family structure is not a trust
                      subject (ADR-0159 D-9)
         RESOLUTION — resolution authority remains
                      RG-1..RG-5-complete at the owning
                      domain; membership creates no additional
                      regime (RG-6 rejection extends)
         FEDERATION — only Authority Domains participate in
                      federation (ADR-0159 D-7); only FED-4
                      engages it (ADR-0158 D-8); families
                      federate nothing
```

---

## 4. Registry Estate Ownership — the C-4/C-5 substrate (cross-reference d5)

```text
REG-8  Registry ownership model determined at the registry
       plane (full contradiction dispositions at d5):

       DEFAULT POSTURE: registry estates are owned by their
       Authority Domain. The Contract Registry is owned by the
       platform domain of its estate (PSU-001 posture, inside
       its single-instance boundary); capability services do
       not own their own record models.

       NESTING DISCIPLINE: Core-owned registries do not nest by
       default (nested-lattice W-6): a consuming or nested
       context does not own its own contract registry merely by
       existing. Any scoped or additional registry estate is an
       EXPLICIT GOVERNANCE DECLARATION by the owning authority
       (nested-lattice Condition 2b), never a default of
       nesting, family membership or topology.

       SPLIT OWNERSHIP PROHIBITED: two registries both owning
       the same meaning is refused at every level (ADR-0140 D-6
       absolute; nested-lattice Condition 2a). Mirrored or
       cached entries across levels are replication or caching
       (ADR-0144 acquisition trio) — operational choices, never
       dual ownership.

       FAMILY-OWNED REGISTRIES: the RA-02 "family-owned
       registry" reading is NOT adopted. Under ratified
       doctrine a family owns nothing (REG-7); what RA-02
       described as family ownership resolves to: each member
       DOMAIN owning its own registries, with the family
       holding declared scope of those estates. Ownership
       follows authority domains; family grouping presents it.

       REGISTRYHUB ENTRYPOINT: the entrypoint role is
       architectural (REG-1); RegistryHub is implementation
       (REG-5). Ownership attaches to the domain, never to the
       hub component.
```

**Authority statement:** registry ownership follows Authority Domains; deviations require explicit governance declarations by recorded authority; topology (authority-boundary sense) presents ownership structure and never invents it.

---

## 5. ADR-0159 Consumption — Family Federation Doctrine Placement

```text
REG-9  ADR-0159 (RATIFIED 2026-11-26) is family-FEDERATION
       doctrine: the consumption of declared family structure
       as governed declared state within federated
       interactions. Commission restriction: :12:4 does not
       determine federation. Consumption posture:

         ADOPTED AS RATIFIED INPUT — ADR-0159's determinations
         stand as ratified architecture and are not re-litigated
         here (its D-14: no doctrine reopened).

         CONSISTENCY VERIFIED — ADR-0159 D-2 records that a
         Family forms NEITHER a lattice NOR a sub-lattice in
         the authority sense, and that the estate's only
         adopted sub-lattice model is the ADDR-01 Fabric Scope
         Clarification (family addresses participate in locator
         construction as locator context, never as authority).
         This is LAYER-CONSISTENT with the accepted F:12
         determinations:
           - Sub-Lattice is not a topology primitive (SL-1,
             :12:2) — ADR-0159 D-2 concurs at the authority
             plane
           - Sub-Lattice survives only as locator/organisation/
             visibility-plane usage (TD-7R) — ADR-0159 D-2's
             locator-context reading is the same plane
           - AKS is a composition, not a construct (AKS-2) —
             consistent with family structure being consumed as
             declared state, not constituting spaces

         FENCED — ADR-0159's federation-CONTENT determinations
         (D-1, D-3..D-13) are consumed as the standing
         federation estate for :12:6, not as :12:4
         determinations. :12:6 shall consume them jointly with
         ADR-0155 FED doctrine and the C-10 trust-vocabulary
         mapping (TR-6).
```

---

## 6. Evidence Estate Quality Note (TR-5 residual)

The family-ownership inventory's unrecorded act statement remains unrecorded despite recovery. Per AD-12-C-7 discipline the gap is flagged, not silently absorbed: it is recorded at d5 §5 and d6 §6 as a GOV records-hygiene item. The architectural determination (REG-6..REG-8) does not depend on the missing record, because ratified doctrine (ADR-0158 D-5/D-6) now governs the subject the act would have addressed.
# ECOS-F-12-4-d3 — Registry Authority Analysis
## Registry Architecture Review Work Unit · ECOS-F:12:4

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-3 of 7

Record class: **Commission analysis record.** Answers RQ-10, RQ-11 (commission §6) and review gate RG-12-4-C (does registry architecture hold authority?). Consumes RM-5 (F:11 registry posture), AA-5 (:12:3 consolidated authority register), ADR-0157 (registry-trust), ADR-0158 D-5/D-6, TR-10 (Positive Authority Attribution Gap — Priority Review Item, AD-12-0-R7). Analysis-grade until accepted by review act. Authority-axis completeness test (commission §9) applied to every determination.

---

## 1. REG-10 — No New Authority Surface (RQ-10; RG-12-4-C)

```text
REG-10  Registry architecture introduces NO NEW AUTHORITY
        SURFACE.

        DETERMINATION. The registry is an EXERCISE POINT of
        existing authority, never an authority locus:

          - The authority exercised at a registry is the
            owning Authority Domain's authority, executed
            through recorded governance (admission governance,
            canonical arbitration, conformance gating).

          - REG-1.d: a registry belongs to exactly one
            Authority Domain. No registry act is
            self-originated authority.

          - RM-5 preserved: registry posture never grants
            authority (F:11 Registry Mode constraining
            posture, unchanged).

          - ADR-0158 D-6 never-transfer triad holds at the
            registry plane: no registry act widens or narrows
            any authority scope, creates ownership, or
            creates/transfers/harmonises trust.

          - Registry-gated admission (F:11 Registry Mode)
            gates RECORD operations under recorded governance;
            it does not establish registry-governance
            authority (F12-RFC-REG-01 Observation: "does not
            establish new registry-governance authority").

        Where authority does NOT live (registry layer):

          in registries, registry categories, registry
          families, entrypoints, hubs, precedence layers,
          conformance gates, or canonical-entry selection
          considered as a surface.

        Where authority DOES live (registry layer):

          in the owning Authority Domain, exercised through
          the registry under recorded governance.

        What authority is exercised (registry layer):

          the owning domain's authority — admission
          (Declaration Admission Governance, ADR-0154),
          canonical arbitration (ADR-0140 D-6), conformance
          and revision gating (F:11 Registry Mode posture),
          scheme/routing declaration (REG-17, d4), taxonomy
          holding (REG-14, d4).

        What authority is prohibited (registry layer):

          authority creation, widening, narrowing, transfer;
          trust verdicts; federation engagement; visibility
          doctrine modification; mesh doctrine; ontology
          doctrine authorship; identity issuance (REG-3
          non-responsibilities).
```

---

## 2. REG-11 — Registry Authority vs Registry Trust (separation)

```text
REG-11  Two distinct authority-adjacent postures at the
        registry layer are kept separate (guarding the C-10
        vocabulary-collision pattern at registry scope):

        REGISTRY AUTHORITY
          The owning domain's authority exercised THROUGH the
          registry (admission, arbitration, gating). Object:
          the domain's own estate. Doctrine: RM-5, ADR-0154,
          ADR-0140 D-6.

        REGISTRY TRUST (ADR-0157)
          LOCAL EVALUATION of authority claims and capability
          use exercised AT registry operations. Object: OTHER
          parties' authority claims consumed through registry
          interactions. Doctrine: ADR-0157 TR-LAYER-1 —
          Layer A (authority trust) evaluates a claim's
          provenance; Layer B (use trust) evaluates a
          capability's use. Neither is transportable,
          harmonisable or family/federation-modifiable
          (ADR-0159 D-9).

        The two postures share the word "registry" and nothing
        else. Registry architecture is a CONSUMER of the
        trust vocabularies, never their author, holder or
        arbiter. The joint :12:6/:12:7 trust-vocabulary
        mapping obligation (C-10, TR-6) is untouched by this
        work unit.
```

---

## 3. REG-12 — TR-10 Interaction (RQ-11; Priority Review Item posture)

```text
REG-12  TR-10 (Positive Authority Attribution Gap) is
        MATERIALLY NARROWED at the registry layer.

        Narrowing achieved:

          1. EXERCISE-POINT VISIBILITY. The registry layer
             makes authority exercise explicit and
             attributable: every registry act is attributable
             to exactly one owning Authority Domain (REG-1.d).
             The apophatic chain ("authority does not live in
             registries/families/hubs/categories") is now
             joined by a positive structural fact: authority
             exercise at the meaning plane is
             domain-attributable by construction.

          2. ADMISSION IS RECORDED GOVERNANCE. Admission
             governance is Declaration Admission Governance
             (ADR-0154) — a ratified governance form operating
             under recorded authority, not a registry-invented
             power. The registry executes; the domain's
             recorded governance authorises.

          3. CANONICAL ARBITRATION IS MEANING AUTHORITY, NOT
             ESTATE AUTHORITY. Arbitrating which entry is
             canonical (ADR-0140 D-6) is the registry's
             meaning-plane responsibility; it exercises no
             authority over estates, boundaries, visibility,
             trust or participation.

        TR-10 residual (remains OPEN):

          The positive-attribution question one level up is
          untouched by :12:4: WHAT establishes that a given
          registry operates for a given domain — i.e. the
          MANDATE DECLARATION that constitutes a registry's
          governance. The estate records that admission
          governance is the form; it does not positively
          record who declares a registry into governance and
          by what mechanism. This is the same
          mandate/issuance lineage as identity issuance
          (AA-3/AA-4, deferred to GOV / F10-OQ1) and the
          TEN-03 governance-transfer question (TR-10 second
          instance).

        DISPOSITION. TR-10 remains OPEN (AD-12-0-R7
        Priority Review Item posture preserved). Narrowed at
        this layer; routed onward to :12:5 (collaboration
        boundaries), :12:7 (mesh layer) and GOV (mandate/
        issuance mechanics). No downstream work unit may
        treat the gap as closed (SD-12-1-R3 discipline).

        Authority statement (axis test satisfied): recorded
        above at REG-10 — where authority does not live, where
        it does live, what is exercised, what is prohibited.
```

---

## 4. IA-09 Consumption Note (C-3 boundary respected)

```text
REG-13  IA-09 (Registry Federation & Mesh Resolution,
        implementation-architecture contract, candidate-grade
        relative to the ratified corpus per the DM-9 posture)
        is consumed as follows:

          ALIGNED — IA-09 §3.2 (registry ownership remains
          explicit; federation does not alter ownership) and
          §3.3 (registry federation does not alter meaning;
          ownership remains authoritative for entry semantics)
          are consistent with REG-1, REG-8 and REG-10. Its
          §1.1..§1.3 single-fabric/logical-unity/topology-
          neutrality principles are mechanism-plane
          disciplines (DT-3 posture, :12:1) and consume
          cleanly.

          FENCED — IA-09 §1.4 (Mesh Authority Principle:
          "Authority belongs to the Fabric… The Mesh remains
          authoritative") remains the recorded position of
          contradiction C-3, routed to :12:7 (Mesh
          Determination) under AD-12-C-5. :12:4 neither
          adopts nor amends it. No mesh determination is
          made here.

          OWNERSHIP NOTE — ACA-07 D-6 assigned IA-03-O4
          (registry family federation) and IA-03-O5 (locator
          schemas) to IA-09. That is an IA-plane assignment;
          architectural determination of the same subjects
          remains with F:12 work units (:12:6 federation;
          scheme enumeration posture REG-16). The IA estate
          remains subordinate to ratified instruments (DM-9
          posture; F:13 entry-estate note).
```

---

## 5. Restriction Compliance

No federation determination (IA-09 §1.4 and ADR-0159 federation content fenced — REG-13, d2 REG-9), no mesh determination (:12:7), no implementation, no collaboration-boundary determination (:12:5), no pause lifted, no Register mutation, DT-1/DT-2/DT-6 unviolated (the registry is a surface within the accepted authority-boundary model).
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
# ECOS-F-12-4-d5 — Contradiction and Tension Disposition

**Work Unit:** ECOS-F:12:4 — Registry Architecture Review
**Record class:** Disposition record (review-ready; ineffective until AUTHORITY-ECOS-F-12-4-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline: no contradiction is closed by this record alone, only by a subsequent Authority act).
**Consumes:** C-4, C-5, C-9 (contradiction register, :12:0-d1 §C-4/§C-5/§C-9; mandatory inherited obligations per commission §7), TR-3 (tension register, :12:0-d5 §TR-3), TR-5 (tension register, :12:0-d5 §TR-5 — evidence-recovery obligation), AC-4 (open-assumption register, AUTHORITY-ECOS-F-12-1-REVIEW-01 §9), F12-RFC-REG-01 (deferred concern DC-1, ECOS-F-12-A-d1), ADR-0158 (ratified; D-1, D-5, D-6), ADR-0159 (ratified; D-2, D-3), nested-lattice analysis W-6 and Conditions 2a/2b, RA-01/RA-02/RA-03 (pre-concern analyses), PSU-001, PSU-006, REG-1..REG-18 (d1..d4).
**Closure discipline (AD-12-0-R2):** dispositions recorded here are RECOMMENDATIONS. The contradiction register entries remain active until an Authority act closes, reclassifies, defers or accepts them as tensions. Nothing is silently removed.

---

## 1. Disposition Method

Each inherited contradiction and tension receives a formal disposition from the commission's closed set — RESOLVED, RESOLVED-BY-*, RECLASSIFIED, DEFERRED, or ACCEPTED-AS-TENSION — with the resolution instrument named and the residual (if any) routed. The classification set from :12:0 (T-1..T-8) is used to state what kind of non-contradiction an entry turns out to be, where applicable.

Additionally, two non-mandatory subjects are dispositioned here because they sit squarely in this work unit's ownership perimeter:

- **F12-RFC-REG-01** (RG-12-4-F) — the anchor deferred concern of the F:12 review domain.
- **AC-4** (assumption register, AUTHORITY-ECOS-F-12-1-REVIEW-01 §9) — "Registry architecture aligns cleanly with authority topology", routed UNPROVEN to :12:4.

---

## 2. C-4 — Registry Taxonomy Ownership (AC-12-4-6)

```text
DISPOSITION (recommended):  RECLASSIFIED
Instrument:                 Record-class dissolution at the registry
                            plane + ADR-0158 D-5/D-6 supersession + REG-8
                            / REG-16 ownership model.
Classification confirmation: Primary T-3; secondary T-7; T-1 residual —
                            the residual is GENUINE and survives as a
                            distinct review subject.
Residual routing:           Cross-estate taxonomy-class assignment
                            (Lattice ↔ Chorais class ownership) →
                            :12:5 Collaboration Boundary Determination.
```

**Basis.**

a. The flat contradiction dissolves on record-class grounds, as anticipated by :12:0-d1: PSU-006 is a ratified platform decision; RA-02 is a pre-concern analysis. A candidate record does not counter a ratified decision.

b. At the registry plane, the question is now answered by ratified doctrine: ADR-0158 D-5 — families own nothing; D-6 — TM-1 delegated definition authority only, never-transfer triad. Combined with REG-8 (domain-owned default; one owning registry per category — nested-lattice Condition 2a) and REG-16 (taxonomy ownership follows authority; single-ownership default), the intra-Lattice ownership model is determined and internally consistent.

c. What survives is the T-1 residual identified by :12:0-d1: **who owns taxonomy classes across the Lattice ↔ Chorais boundary**. PSU-006's authority is self-declared inside its single-instance boundary and does not speak with full force at a fenced cross-estate edge. This is a genuine, undetermined, cross-boundary AUTHORITY question — per AD-12-C-4 it cannot be settled by vocabulary, and per commission §13 restrictions it is not determinable inside :12:4 (collaboration boundaries are owned by :12:5).

**Effect.** The contradiction register entry ceases to be an intra-registry-plane conflict and becomes a routed cross-estate review subject. The registry-plane component is discharged by REG-8/REG-16 and the ratified ADR-0158 doctrine; the cross-estate component is RECLASSIFIED out of the contradiction register and into :12:5's review estate (carried alongside VD-1..VD-3 and AD-12-2-R10 already routed there).

**Authority statement (axis test):** where authority does not live — in families, registries, taxonomy classes or classification structures as such. Where authority does live — in the owning Authority Domain, exercising definition authority delegated under TM-1 through recorded governance (REG-7, REG-10, REG-16). What is exercised — taxonomy-class admission and canonical-meaning arbitration at the owning registry. What is prohibited — family ownership; family authority creation; cross-boundary ownership by implication; any intra-Lattice answer to the cross-estate residual.

---

## 3. C-5 — Contract Registry Ownership: Core-Owned vs Family-Owned (AC-12-4-7)

```text
DISPOSITION (recommended):  RESOLVED-BY-LAYERED-OWNERSHIP-MODEL
Instrument:                 REG-8 (domain-owned default; deviations only
                            by explicit governance declaration —
                            nested-lattice Condition 2b) + ADR-0158 D-6
                            (family membership never changes ownership).
Classification confirmation: T-3 — two layers of one ownership question
                            previously undetermined across the boundary;
                            now determined at the intra-Lattice layer.
Residual:                   None at the registry plane. Any future
                            cross-estate contract-registry posture is a
                            :12:5 subject by the same routing as C-4.
```

**Basis.**

a. PSU-001's Core-ownership claim and nested-lattice W-6's family-owned position were never contradictory inside their own scopes — PSU-001 speaks inside the single-instance boundary the PSU estate itself fences (F10-OQ1/FC8, F11-FC12 lineage); W-6 is candidate analysis of the multi-family posture F:12 exists to determine.

b. The determination REG-8 supplies the layered model the residual asked for: **registries are domain-owned by default** (the "Core-owned" reading is thereby correct for the single-Core single-instance case — the Core domain owns its registries); **deviation from domain-ownership requires explicit governance declaration** (Condition 2b), never structural implication; **family membership never changes ownership** (ADR-0158 D-6 — a registry held within a family's declared scope remains owned by its domain).

c. The RA-02 "family-owned" reading is therefore NOT ADOPTED (as recorded at REG-8). It remains a superseded candidate position, consistent with the PRR-01 A-3 lineage discipline for pre-concern analyses.

**Effect.** No architectural choice remains open at the registry plane. The layered-ownership model answers both the Core-owned framing (true inside the Core's single-instance boundary) and the family-owned framing (adopted nowhere; family ownership is structurally impossible under ADR-0158 D-5/D-6).

**Authority statement (axis test):** where authority does not live — in the Core as a structure, in families, in the Contract Registry as a registry. Where authority does live — in the owning Authority Domain (in the current single-instance posture, the Core domain), exercising admission and conformance authority through recorded governance. What is exercised — declaration admission, canonical contract arbitration, revision gating. What is prohibited — ownership transfer to families; Core-wide authority claims outside the Core's domain boundary; implicit ownership delegation.

---

## 4. C-9 — Flattened-Mirror Assumption vs Fenced RegistryHub Posture (AC-12-4-8)

```text
DISPOSITION (recommended):  RESOLVED-BY-RETIREMENT
Instrument:                 Formal retirement of the flattened-mirror
                            planning assumption; confirmation by
                            ADR-0159 D-3 and the RegistryHub analysis
                            verdict; REG-5 posture.
Classification confirmation: FALSE contradiction (T-7 primary, T-2
                            secondary) — confirmed.
Residual:                   None.
```

**Basis.**

a. :12:0-d1 classified this as a false contradiction — an abandoned provisional planning assumption against current doctrine — with formal retirement as the correct disposition, since AD-12-C-7 prohibits silent removal.

b. The retirement is now REINFORCED by ratified doctrine recorded since the analysis estate was prepared: **ADR-0159 D-3** — no flattening mechanism exists (a family is neither a lattice nor a sub-lattice in the authority sense; there is nothing to flatten into), and **D-2** — layer-consistency with :12:2's TD-7R posture. The RegistryHub pre-concern analysis verdict (entrypoint role architectural; hub component implementation — REG-5) independently confirms that the hub fails the node test and carries no topology standing.

c. The stale assumption is hereby FORMALLY RETIRED by this record, subject to Authority acceptance. Upon acceptance, any future record invoking a flattened registry mirror contradicts the ratified corpus and requires explicit Authority re-opening of the question.

**Effect.** Bookkeeping completed. The contradiction register entry is discharged with no architectural residue.

**Authority statement (axis test):** no authority content in this disposition. Where authority does not live — in the RegistryHub entrypoint, in any mirror or aggregation view, in the retired assumption's posture. Where authority does live — unchanged, in Authority Domains (REG-10). What is exercised — nothing beyond record retirement discipline. What is prohibited — re-introduction of flattening semantics without an Authority act.

---

## 5. TR-3 — Registry Architecture: Alignment, Not Derivation (AC-12-4-9)

```text
DISPOSITION (recommended):  ADOPTED — converted from OPEN standing
                            discipline to BINDING CONSTRAINT.
Instrument:                 REG-8 (domain-ownership alignment), REG-10
                            (no new authority surface; authority follows
                            the owning domain), REG-16 (taxonomy
                            ownership follows authority), REG-18
                            (federation-independence) — the :12:4
                            estate demonstrates alignment concretely
                            rather than merely asserting it.
Classification:             Architectural tension → governing
                            constraint. Not a contradiction; no
                            register closure semantics apply.
Residual:                   None. The tension is discharged by
                            conversion.
```

**Basis.**

a. TR-3 as registered (:12:0-d5): "registry architecture is downstream of topology" is retained only as ALIGNMENT (registry posture must align with the topology determination), not DERIVATION (registry design does not follow from topology alone). Evidence: RM-5; RA-06 — the registry carries meaning and authority locally, which topology does not determine.

b. The :12:4 estate now supplies the concrete demonstration :12:0 could not: REG-8 and REG-16 show registry ownership and taxonomy ownership FOLLOWING authority-boundary structure (alignment), while REG-14/REG-15 show the meaning plane's content (ontology, taxonomy, canonical meaning) is topology-independent (non-derivation). REG-18 shows registry architecture exists and is complete as a determination without federation — the meaning plane does not wait on topology's periphery.

c. The tension is accordingly ADOPTED as a standing binding constraint on all remaining F:12 work and all F:13 conformance work: **registry posture aligns with (never derives from) the authority-boundary topology DT-1/DT-2/DT-6; meaning-plane content is topology-independent.**

**Authority statement (axis test):** satisfied by REG-10's consolidated statement (d3 §1). No change to where authority lives or does not live.

---

## 6. F12-RFC-REG-01 Disposition (RG-12-4-F; AC-12-4 supplementary)

```text
DISPOSITION (recommended):  PARTIALLY DISCHARGED — RECLASSIFIED.
                            Concern remains IDENTIFIED · DEFERRED ·
                            NON-BLOCKING; NOT closed by this work unit.
                            Closure remains an Authority act (AD-CLOSE-1
                            / SD-CLOSE-2 lineage).
Instrument:                 Ratified ADR-0158/ADR-0159 doctrine +
                            :12:1..:12:4 determination estate.
Residual routing:           Live capability areas → :12:5, :12:6,
                            :12:7, :12:8, F:13 (itemised below).
```

**Capability-area accounting.** F12-RFC-REG-01 records seven missing capability areas. Their postures after :12:1..:12:4:

| # | Capability area | Posture after :12:4 |
|---|---|---|
| 1 | Registry Federation | **Determination estate prepared** — registry architecture determined as federation-independent (REG-18); clean input estate enumerated for :12:6; ADR-0159 D-7/D-8/D-9 ratified constraints available. Federation itself remains undetermined — :12:6. |
| 2 | Registry Families | **Determined** — families EXIST as governance constructs (REG-6); authority model determined (REG-7); ADR-0158 ratified. |
| 3 | Taxonomy Architecture | **Determined at the intra-Lattice plane** — layering (REG-14), canonical admission (REG-15), ownership model (REG-16). Cross-estate class assignment → :12:5. Scheme enumeration deferred to F:13 (REG-17). |
| 4 | Cross-Registry Discovery | **Framed, undetermined** — DM-10 posture (cross-fabric discovery only via Knowledge Exchange) and REG-4 provide the architectural frame; discovery protocols remain :12:6. |
| 5 | Cross-Estate Registry Relationships | **Routed** — :12:5 (collaboration boundary layer) with federation-layer aspects to :12:6. Undetermined. |
| 6 | Registry Authority Delegation | **Narrowed, residual open** — REG-10/REG-11 establish the exercise-point model and authority/trust separation; mandate-declaration mechanics remain TR-10 residual → :12:5/:12:7/GOV. |
| 7 | Lattice ↔ Chorais Registry Interoperability | **Undetermined** — routed to :12:5 (boundary layer) and F:13 (interoperability realisation); outside intra-Lattice registry architecture. |

**Recommended posture.** The concern is no longer an undifferentiated "federation" bundle: areas 2 and 3 are determined, area 1 is prepared with a ratified constraint estate, and areas 4–7 carry explicit named routes. The Authority is invited to RECLASSIFY F12-RFC-REG-01 from "deferred concern routed to the F:12 review domain" to "partially discharged; residual routed" in a subsequent act — or to hold the concern open until :12:5/:12:6/:12:7 conclude and close it once at :12:8. Both postures are consistent with this record; the latter avoids interim register churn and is the commission's preferred recommendation.

**Restriction compliance:** no closure of the concern occurs here; no pause is lifted; the deferred-concern record is not mutated.

---

## 7. AC-4 Disposition — Registry Architecture Aligns Cleanly with Authority Topology

```text
DISPOSITION (recommended):  DISCHARGED.
Instrument:                 REG-8, REG-10, REG-16 + TR-3 adoption
                            (§5 above).
```

**Basis.** AC-4 (AUTHORITY-ECOS-F-12-1-REVIEW-01 §9) recorded "Registry architecture aligns cleanly with authority topology" as UNPROVEN, routed to :12:4. The :12:4 estate discharges it: ownership alignment is proven structurally (REG-8 domain-ownership default; REG-16 taxonomy ownership follows authority); authority alignment is proven by the axis test (REG-10 — the registry is an exercise point, never an authority surface); alignment-not-derivation is adopted as the governing constraint (§5). No downstream work unit may treat AC-4 as unproven; none may treat it as licence for registry-plane authority creation (REG-10 prohibitions stand).

**Note:** AC-1 (TR-1 remainder) and AC-5 (positive authority attribution without reintroducing C-3) remain OPEN and route onward (:12:7; :12:5/:12:7) — unchanged by :12:4 except for REG-12's material narrowing of TR-10 at the registry layer.

---

## 8. TR-5 Evidence Recovery Note (obligation from :12:0-d5)

```text
TR-5 posture after :12:4:  Evidence recovery PERFORMED; doctrine
                           discharged; records-hygiene flag REMAINS.
```

TR-5 recorded that the family-ownership inventory had the weakest evidence trail in the estate (unrecorded act statement; "flag, don't adopt silently"). :12:4's response:

a. **Doctrine discharge (complete).** ADR-0158 (ratified 2026-11-26) now carries the family doctrine on a ratified footing: D-1 two-sense reconciliation, D-5 families own nothing, D-6 TM-1 delegated definition authority only. The ownership determinations of this work unit (REG-8) rest on the ratified ADR, not on the unrecorded statement.

b. **Unrecorded act statement (flag remains).** The historical contract-register ownership assertion referenced by AUTH-01 still lacks a recorded authority basis. This is a GOV records-hygiene matter, not an architectural one. **Flag recorded for Authority attention: the pre-F:12 family-ownership act statement should be either located-and-registered or formally superseded by ADR-0158's doctrine in a GOV records action.** No F:12 record adopts the unrecorded statement.

c. TR-5 itself remains an open tension register entry until an Authority act dispositions it; this record provides the evidence basis for that act.

---

## 9. Consolidated Disposition Table (AC-12-4-6..9)

| Item | Recommended disposition | Classification confirmation | Residual route | Closure instrument |
|---|---|---|---|---|
| C-4 | RECLASSIFIED | T-3 primary confirmed; T-1 residual genuine | Cross-estate taxonomy assignment → :12:5 | Authority act accepting this record |
| C-5 | RESOLVED-BY-LAYERED-OWNERSHIP-MODEL | T-3 | None (registry plane) | Authority act accepting this record |
| C-9 | RESOLVED-BY-RETIREMENT | FALSE contradiction (T-7/T-2) confirmed | None | Authority act accepting this record |
| TR-3 | ADOPTED as binding constraint | Tension → constraint | None | Authority act recording adoption |
| F12-RFC-REG-01 | PARTIALLY DISCHARGED / RECLASSIFIED | Deferred concern | :12:5, :12:6, :12:7, :12:8, F:13 | Authority act (held or interim) |
| AC-4 | DISCHARGED | Assumption | None | Recorded in Authority review |
| TR-5 | Doctrine discharged; flag remains | Tension (evidence) | GOV records action | Authority act |

---

## 10. Restriction Compliance

No federation determination (federation input estate enumerated at REG-18 for :12:6; ADR-0159 content consumed as ratified input only), no mesh determination (:12:7), no implementation, no collaboration-boundary determination (C-4 residual and F12-RFC-REG-01 areas 5/7 routed, not determined), no pause lifted, no Register mutation, no contradiction silently removed (all dispositions are recommendations pending Authority acts per AD-12-0-R2), DT-1/DT-2/DT-6 unviolated.
# ECOS-F-12-4-d6 — Determination Package
## Registry Architecture Review Work Unit · ECOS-F:12:4

**Record class:** Determination package (review-ready; ineffective until AUTHORITY-ECOS-F-12-4-REVIEW-01 accepts). Consolidates REG-1..REG-18 (d1..d4) and the dispositions of d5 into the review surface required by commission §10–§12.

---

## 1. Determinations Summary

| ID | Determination | Deliverable | Grade |
|---|---|---|---|
| REG-1 | A registry is the governed meaning-plane surface of an Authority Domain; the entrypoint role is architectural, the hub implementation is not | d1 | Determination (recommendation-grade pending review) |
| REG-2 | Registry responsibilities: canonical-meaning holding, declaration admission, conformance/revision gating, collection-discovery support (F8-D9), scheme/routing declaration, taxonomy holding | d1 | Determination |
| REG-3 | Registry non-responsibilities: no authority creation, no trust verdicts, no federation engagement, no visibility doctrine, no mesh doctrine, no identity issuance, no ontology authorship | d1 | Determination |
| REG-4 | Relationship map: collections ↔ registries (discovery support, F8-D9) ↔ Authority Domains (ownership) ↔ Addressable Knowledge Spaces (composition, AKS posture) | d1 | Determination |
| REG-5 | RegistryHub/entrypoint posture: entrypoint role architectural; hub component implementation; LocalOnly/LocalPreferred intra-domain; MeshPreferred/MeshRequired fenced to :12:6/:12:7 | d1 | Determination with fences |
| REG-6 | Registry Families EXIST as governance constructs; Family(Governance)/Family(Taxonomy) two-sense reconciliation (ADR-0158 D-1) | d2 | Determination |
| REG-7 | Family authority = TM-1 delegated definition authority only; never-transfer triad (ADR-0158 D-6); families own nothing (D-5) | d2 | Determination |
| REG-8 | Ownership model: domain-owned default; no nesting by default; split ownership prohibited; deviations only by explicit governance declaration (nested-lattice Condition 2b); RA-02 "family-owned" reading NOT adopted | d2 | Determination |
| REG-9 | ADR-0159 consumed as ratified federation input, fenced to :12:6; D-2 layer-consistent with :12:2/TD-7R | d2 | Consumption record |
| REG-10 | Registry architecture introduces NO new authority surface; the registry is an exercise point of the owning domain's authority | d3 | Determination (authority-axis test satisfied) |
| REG-11 | Registry authority vs registry trust are distinct postures; trust is not authority and confers none | d3 | Determination |
| REG-12 | TR-10 narrowed at the registry layer: authority is domain-attributable through the registry; mandate-declaration residual remains OPEN → :12:5/:12:7/GOV | d3 | Determination with open residual |
| REG-13 | IA-09 consumption: §3.2/§3.3 aligned; §1.4 Mesh Authority Principle fenced to :12:7 as C-3 subject | d3 | Consumption record |
| REG-14 | Ontology ⊃ taxonomy ⊃ meaning ⊃ registry layering — layered, not competing | d4 | Determination |
| REG-15 | Meaning becomes canonical through governed admission at the owning registry | d4 | Determination |
| REG-16 | Taxonomy ownership follows authority; single-ownership default; multi-family holding only by explicit authority; cross-estate class assignment routed to :12:5 | d4 | Determination with route |
| REG-17 | Scheme/routing declaration posture (AM-6 consumption); no global scheme grammar; enumeration deferred to F:13; version selection remains ADR-RES-01 | d4 | Determination |
| REG-18 | Registry architecture is INDEPENDENT of federation; clean input estate for :12:6 enumerated | d4 | Determination |

**Contradiction and tension dispositions (d5):** C-4 RECLASSIFIED (cross-estate residual → :12:5); C-5 RESOLVED-BY-LAYERED-OWNERSHIP-MODEL; C-9 RESOLVED-BY-RETIREMENT; TR-3 ADOPTED as binding constraint; TR-5 doctrine discharged, GOV records-hygiene flag remains; AC-4 DISCHARGED; F12-RFC-REG-01 PARTIALLY DISCHARGED with itemised residual routing.

---

## 2. Acceptance Criteria Compliance (AC-12-4-1 .. AC-12-4-10)

| Criterion | Status | Evidence |
|---|---|---|
| AC-12-4-1 Registry definition determined | SATISFIED | REG-1 (d1) |
| AC-12-4-2 Registry-family posture determined | SATISFIED | REG-6, REG-7, REG-8 (d2) |
| AC-12-4-3 Registry authority posture determined | SATISFIED | REG-10, REG-11 (d3) |
| AC-12-4-4 Relationship to collections determined | SATISFIED | REG-2.5, REG-4 (d1; F8-D9) |
| AC-12-4-5 Relationship to taxonomies determined | SATISFIED | REG-14, REG-15, REG-16 (d4) |
| AC-12-4-6 C-4 dispositioned | SATISFIED | d5 §2 |
| AC-12-4-7 C-5 dispositioned | SATISFIED | d5 §3 |
| AC-12-4-8 C-9 dispositioned | SATISFIED | d5 §4 |
| AC-12-4-9 TR-3 dispositioned | SATISFIED | d5 §5 |
| AC-12-4-10 Authority-axis completeness satisfied | SATISFIED | REG-1.d, REG-7, REG-8, REG-10 (consolidated statement, d3 §1), REG-16; every determination carries the axis statement |

---

## 3. Review-Gate Answers (RG-12-4-A .. RG-12-4-G)

- **RG-12-4-A — What is a Registry?** The governed meaning-plane surface of an Authority Domain (REG-1), with the responsibilities (REG-2) and prohibitions (REG-3) stated and the entrypoint/hub separation recorded (REG-5).
- **RG-12-4-B — Do Registry Families exist?** Yes — as governance constructs holding declared structure over related domains' estates, never as owners, authority surfaces or trust subjects (REG-6, REG-7; ADR-0158).
- **RG-12-4-C — Do registries hold authority?** No. The registry is an exercise point of the owning domain's authority (REG-10); registry authority and registry trust are distinct postures (REG-11).
- **RG-12-4-D — How does meaning become canonical?** Governed admission at the owning registry (REG-15), within the ontology ⊃ taxonomy ⊃ meaning ⊃ registry layering (REG-14).
- **RG-12-4-E — How does taxonomy relate to authority?** Taxonomy ownership follows authority: single-ownership default at the owning domain; multi-family holding only by explicit authority act (REG-16).
- **RG-12-4-F — How is F12-RFC-REG-01 dispositioned?** Partially discharged; two of seven capability areas determined, one prepared with a ratified constraint estate, four routed with named destinations; recommended to hold the concern open for single closure at :12:8 (d5 §6).
- **RG-12-4-G — What remains for Federation?** The clean input estate enumerated at REG-18 (d4): determined registry definition, ownership model, family constructs, scheme/routing declaration posture, ADR-0159 ratified constraints (D-7 only Authority Domains federate; D-8 no family discovery filter class; D-9 families not trust subjects), DM-10 exchange posture — federation determination itself remains wholly owned by :12:6.

---

## 4. Handoffs to Subsequent Work Units

**:12:5 — Collaboration Boundary Determination (consumes):**
- AKS-5, VD-1..VD-3, AD-12-2-R10, AD-12-3-R5, AD-12-3-R12 (existing routes).
- C-4 residual: cross-estate taxonomy-class assignment (Lattice ↔ Chorais class ownership) — genuine authority question, T-1 residual (d5 §2).
- Cross-estate registry relationships and Lattice ↔ Chorais registry interoperability — boundary-layer review subjects (d5 §6, areas 5/7).
- TR-10 mandate-declaration residual — collaboration-boundary layer (REG-12; AD-12-3-R12).

**:12:6 — Federation Determination (consumes):**
- REG-18 clean input estate (d4 §REG-18 enumeration).
- DM-10, ADR-0155/0157/0159 federation estate; C-10 joint trust mapping (TR-6); F11-FC12 lineage.
- REG-5 fences: MeshPreferred/MeshRequired entrypoint postures become determinable only under :12:6/:12:7.
- REG-9 fence: ADR-0159 content is ratified constraint input, not a substitute for determination.

**:12:7 — Mesh Determination (consumes):**
- TR-1 remainder (AC-1 — UNPROVEN, node concerns lifted across trust boundaries).
- C-3 (IA-09 §1.4 Mesh Authority Principle — REG-13 fence).
- TR-10 mesh-layer residual (REG-12, AD-12-3-R12).
- REG-5 fence: MeshRequired entrypoint posture.

**:12:8 — Lattice 1.0 Completeness and Terminal-State Determination (consumes):**
- REG-17 deferred scheme enumeration (venue candidate).
- F12-RFC-REG-01 recommended single-closure posture (d5 §6) — the Authority may close the concern here once residual routes conclude.
- Deferred identity-issuance mechanics posture (AA-3/AA-4 lineage; C-7 closure record) remains deferred-not-forgotten.

**F:13 (conformance tranche, inherits):**
- REG-17 enumeration obligation (scheme families enumeration as conformance work).
- TR-3 adopted constraint: registry posture aligns with (never derives from) authority-boundary topology; meaning-plane content is topology-independent.
- GOV records-hygiene flag (TR-5 b): family-ownership act statement location/registration.

**GOV (routed, non-F:12):**
- TR-5 records-hygiene flag (d5 §8b): locate-and-register or formally supersede the pre-F:12 family-ownership act statement.
- TR-10 mandate-declaration mechanics (GOV layer, alongside :12:5/:12:7 routes).

---

## 5. Deferred Items

| Item | Posture | Destination |
|---|---|---|
| Cross-estate taxonomy-class assignment | Genuine T-1 residual, undetermined | :12:5 |
| Cross-estate registry relationships; Lattice ↔ Chorais registry interoperability | Undetermined | :12:5 (boundary), F:13 (realisation) |
| Registry federation; cross-registry discovery protocols; registry synchronisation | Undetermined; input estate clean and complete | :12:6 |
| Mesh entrypoint postures (MeshPreferred/MeshRequired) | Fenced | :12:7 |
| Mesh Authority Principle (IA-09 §1.4 / C-3) | Fenced | :12:7 |
| TR-10 mandate-declaration residual | OPEN, Priority Review Item posture preserved | :12:5, :12:7, GOV |
| Scheme-family enumeration | Deferred determination venue | :12:8 candidate / F:13 |
| AC-1 (TR-1 remainder), AC-5 (positive authority attribution) | UNPROVEN / UNPROVEN | :12:7; :12:5+:12:7 |
| F12-RFC-REG-01 closure act | Awaiting Authority choice (hold-to-:12:8 recommended) | :12:8 |
| Identity issuance mechanics | Deferred (C-7 closure posture) | GOV / F10-OQ1 lineage |

---

## 6. Items Requiring Authority Action

1. **Accept REG-1..REG-18** as the registry-architecture determination estate (subject to review).
2. **Close C-4** (as RECLASSIFIED, with the cross-estate residual routed to :12:5), **close C-5** (RESOLVED-BY-LAYERED-OWNERSHIP-MODEL), **close C-9** (RESOLVED-BY-RETIREMENT) by Authority act — per AD-12-0-R2 these closures cannot occur in this record.
3. **Record TR-3 adoption** as a standing binding constraint on F:12 and F:13 work.
4. **Note the GOV records-hygiene flag** (TR-5): the unrecorded family-ownership act statement requires location-and-registration or formal supersession.
5. **Note the TR-10 narrowing** (REG-12): Priority Review Item posture preserved; residual routes recorded.
6. **Disposition F12-RFC-REG-01**: either reclassify now to partially-discharged/routed, or (recommended) hold for single closure at :12:8.
7. **Note AC-4 discharged** in the open-assumption register.

---

## 7. Restriction Compliance (commission §13)

No federation determination (REG-18/REG-9 fences; ADR-0159 consumed as ratified input only), no mesh determination (:12:7), no implementation of RegistryHub, Registry Families, Registry Federation or discovery protocols, no addressing implementation or determination beyond AM-6/DM-8/DM-10 consumption (REG-17, REG-2.5, REG-4), no collaboration-boundary determination (routed residuals only), no F:13 authority exercised, no pause lifted (thirteen standing pauses remain UNLIFTED), no Register mutation (Register Revision 14 unchanged), determination-vs-conformance boundary preserved (F:12 determines; F:13 conforms — AD-12-C-9), authority-axis completeness satisfied in every determination.
