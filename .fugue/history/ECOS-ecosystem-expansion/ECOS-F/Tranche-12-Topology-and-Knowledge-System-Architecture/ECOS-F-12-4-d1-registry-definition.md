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
