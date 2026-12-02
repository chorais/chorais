# ADR-0147: Registry Architecture and Canonical Meaning — CONV-03 Architecture Convergence Doctrine

CONV-03
Registry Architecture and Canonical Meaning

**Status:** Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-6, 2026-12-02); published under AUTHORITY-ADR-CONVERGENCE-01 (convergence publication)
**Ratification:** AUTHORITY-ADR-CONVERGENCE-REVIEW-01 — RATIFIED (2026-12-02)
**Date:** 2026-12-02
**Category:** Architecture Convergence Doctrine — Registry Architecture
**Depends On:** ADR-0145 Authority-Boundary Topology of Lattice 1.0 (convergence predecessor) · ADR-0140 Canonical Lattice Object Schema · ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0153 Registry Resolution Model · ADR-0154 Resolution Overlay Reconciliation (Declaration Admission Governance) · ADR-0155 Federation Architecture Model · ADR-0156 Registry Discovery Model · ADR-0157 Registry Trust And Provenance Model · ADR-0158 Registry Family Governance Model · ADR-0159 Registry Family Federation Model
**Blocks:** None
**Commission:** AUTHORITY-ADR-CONVERGENCE-01
**Numbering:** ADR-0147 reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2)

**Provenance:**
- Origin: authority-act (ECOS — ECOS-ecosystem-expansion)
- Source Refs:
  - AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (ECOS Programme Authority, 2026-12-02) — reserves ADR-0145..ADR-0150 (AD-NR-2)
  - AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02) — commissions this ADR with acceptance criteria AC-CONV-03-1..7
  - AUTHORITY-ECOS-F-12-4-REVIEW-01 — accepting review act — `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-4-REVIEW-01.md`
  - `ECOS-F-12-4-d1-registry-definition.md` — REG-1..REG-5 (consumed; same directory as the review act)
  - `ECOS-F-12-4-d2-registry-family-analysis.md` — REG-6..REG-9 (consumed; same directory as the review act)
  - `ECOS-F-12-4-d3-registry-authority-analysis.md` — REG-10..REG-13 (consumed; same directory as the review act)
  - `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` — REG-14..REG-18 (consumed; same directory as the review act)
  - `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` — C-4/C-5/C-9 dispositions and F12-RFC-REG-01 accounting (consumed; same directory as the review act)
  - Tranche DECOR — ECOS-F:12 (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/DECOR.md`) — records F12-RFC-REG-01 CLOSED (AD-12-8-R6) at :12:8

**Record class:** Convergence publication. This ADR introduces NO new doctrine. Every determination below is verbatim text from the ECOS-F:12:4 deliverables (authorised for promotion by the ECOS-F:12 tranche acceptance and the programme convergence commission) or a verbatim quote from the accepting authority review act. Where a determination ID could not be carried verbatim, it is given as a pointer to its source deliverable section — never paraphrased into new claims.

---

## 1. Purpose

This ADR converges the accepted ECOS-F:12:4 Registry Architecture estate into the promoted ADR corpus as CONV-03. It publishes, verbatim, the registry-architecture determinations made by work unit ECOS-F:12:4 and accepted by AUTHORITY-ECOS-F-12-4-REVIEW-01 (2026-11, ECOS-F:12 tranche):

- the registry definition and its responsibilities and non-responsibilities (REG-1..REG-3);
- the registry-family doctrine and the registry ownership model (REG-4..REG-9);
- the registry authority posture — the Exercise Point, not Authority Source, determination (REG-10..REG-13; AD-12-4-R3);
- the meaning and taxonomy layering and canonical-admission doctrine (REG-14..REG-18);
- the contradiction dispositions C-4, C-5 and C-9 (AD-12-4-R4..R6); and
- the architectural mappings of deferred concern F12-RFC-REG-01 (whose closure estate is owned by ADR-0150).

It maps, and does not overwrite, the legacy registry-core doctrine (ADR-0140, ADR-0151..ADR-0159) that the F:12 estate consumed. The registry is an Exercise Point of the owning domain's authority, never an authority source (REG-10; AD-12-4-R3).

## 2. Authority Basis

This ADR is authored under commission AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02), which commissions the Architecture Convergence ADR Programme and assigns CONV-03 (Registry Architecture and Canonical Meaning) to ADR-0147, reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2).

Every promoted determination originates in work unit ECOS-F:12:4 (Registry Architecture Review, tranche ECOS-F:12) and was accepted by the authority review act AUTHORITY-ECOS-F-12-4-REVIEW-01, whose final determination reads (verbatim):

> ECOS-F:12:4
>
> COMPLETE
>
> ACCEPTED.
>
> Registry Architecture
>
> DETERMINED.

(AUTHORITY-ECOS-F-12-4-REVIEW-01, Final Determination)

The review act individually accepts REG-1 (RF-12-4-3), REG-2 (RF-12-4-4), REG-3 (RF-12-4-5), REG-6 (RF-12-4-6), REG-7 (RF-12-4-7), REG-8 (RF-12-4-8), REG-10 (RF-12-4-9), REG-11 (RF-12-4-10), REG-12 (RF-12-4-11), REG-14 (RF-12-4-12), REG-15 (RF-12-4-13) and REG-16 (RF-12-4-14), and determines the Exercise Point posture (AD-12-4-R3) and the C-4/C-5/C-9 dispositions (AD-12-4-R4..R6). The remaining determinations (REG-4, REG-5, REG-9, REG-13, REG-17, REG-18) are accepted as part of the reviewed estate by the whole-estate acceptances AD-12-4-R13 ("The Registry Architecture estate is accepted.") and AD-12-4-R14 ("The Taxonomy and Meaning estate is accepted."). ECOS-F:12 was closed with all work units (:12:1..:12:8) COMPLETE and ACCEPTED.

This ADR was ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-6, 2026-12-02). The architectural authority of the determinations promoted herein remains with the original F:12 review acts.

## 3. Accepted Inputs

Promoted verbatim from the ECOS-F:12:4 deliverable estate (all under `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/`):

| Input | Content consumed |
|---|---|
| `ECOS-F-12-4-d1-registry-definition.md` | REG-1..REG-5 (§§1–5) |
| `ECOS-F-12-4-d2-registry-family-analysis.md` | REG-6..REG-9 (§§2–5) |
| `ECOS-F-12-4-d3-registry-authority-analysis.md` | REG-10..REG-13 (§§1–4) |
| `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` | REG-14..REG-18 (§§1–5) |
| `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` | C-4/C-5/C-9 dispositions (§§2–4); F12-RFC-REG-01 accounting (§6) |
| `AUTHORITY-ECOS-F-12-4-REVIEW-01.md` | Acceptance acts RF-12-4-1..16; determinations AD-12-4-R1..R18; SD-12-4-R1..R3 |

Consumed as ratified doctrine (cited by the promoted determinations, unchanged, see §5): ADR-0140, ADR-0151, ADR-0152, ADR-0153, ADR-0154, ADR-0155, ADR-0156, ADR-0157, ADR-0158, ADR-0159. Also consumed by reference: F12-RFC-REG-01 (deferred concern; closure estate owned by ADR-0150).

## 4. Promoted Determinations

### 4.1 Registry Definition (REG-1..REG-3)

#### REG-1 — What a Registry Is

Verbatim from `ECOS-F-12-4-d1-registry-definition.md` §1 (RQ-1; RG-12-4-A). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-3.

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

What a Registry is NOT (ratified negations, consolidated) — verbatim from the same section:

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

Authority statement (axis test), verbatim from the same section:

> the registry exercises the owning Authority Domain's authority; it holds no authority of its own; it never grants, widens or invents authority. Where authority does not live: in the registry, its categories, its families or its entrypoints. Where authority does live: in the owning Authority Domain, exercised through the registry under recorded governance.

#### REG-2 — Registry Responsibilities

Verbatim from `ECOS-F-12-4-d1-registry-definition.md` §2 (RQ-2). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-4 ("The registry responsibilities identified by the work unit are accepted.").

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

#### REG-3 — Registry Non-Responsibilities

Promoted verbatim at §7 (Non-Responsibilities) of this ADR. Source: `ECOS-F-12-4-d1-registry-definition.md` §3 (RQ-3). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-5 ("The identified registry non-responsibilities are adopted as governing constraints.").

### 4.2 Registry Families and the Ownership Model (REG-4..REG-9)

#### REG-4 — Relationships: Collections, Registries, Authority Domains, Addressable Knowledge Spaces

Verbatim from `ECOS-F-12-4-d1-registry-definition.md` §4 (RQ-4). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 AD-12-4-R13 (Registry Architecture estate accepted).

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

#### REG-5 — RegistryHub / Entrypoint Posture

Verbatim from `ECOS-F-12-4-d1-registry-definition.md` §5 (C-9 substrate; AM-6 fenced items). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 AD-12-4-R13 (Registry Architecture estate accepted).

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

#### REG-6 — Do Registry Families Exist?

Verbatim from `ECOS-F-12-4-d2-registry-family-analysis.md` §2 (RQ-5; RG-12-4-B). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-6 ("Registry Families exist as governance constructs.").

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

Authority statement, verbatim from the same section:

> registry families hold declared structure; they hold no authority, no trust, no ownership and no records above a domain (FM-5 preserved).

#### REG-7 — Registry Family Authority

Verbatim from `ECOS-F-12-4-d2-registry-family-analysis.md` §3 (RQ-6). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-7 ("Registry Families: Own nothing / Grant nothing / Transfer nothing.").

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

#### REG-8 — Registry Estate Ownership

Verbatim from `ECOS-F-12-4-d2-registry-family-analysis.md` §4 (cross-reference d5). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-8 ("The ownership model becomes: Domain-Owned by Default / Explicit Governance Declaration for exceptions / Split Ownership Prohibited.").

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

Authority statement, verbatim from the same section:

> registry ownership follows Authority Domains; deviations require explicit governance declarations by recorded authority; topology (authority-boundary sense) presents ownership structure and never invents it.

#### REG-9 — ADR-0159 Consumption — Family Federation Doctrine Placement

Verbatim from `ECOS-F-12-4-d2-registry-family-analysis.md` §5. Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 AD-12-4-R13 (Registry Architecture estate accepted).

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

### 4.3 Registry Authority Posture (REG-10..REG-13; AD-12-4-R3)

#### REG-10 — No New Authority Surface

Verbatim from `ECOS-F-12-4-d3-registry-authority-analysis.md` §1 (RQ-10; RG-12-4-C). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-9 ("Registry Architecture introduces: NO NEW AUTHORITY SURFACE.").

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

#### REG-11 — Registry Authority vs Registry Trust (separation)

Verbatim from `ECOS-F-12-4-d3-registry-authority-analysis.md` §2. Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-10 ("Registry Trust and Registry Authority remain distinct concepts.").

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

#### REG-12 — TR-10 Interaction

Verbatim from `ECOS-F-12-4-d3-registry-authority-analysis.md` §3 (RQ-11; Priority Review Item posture). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-11 ("TR-10 is materially narrowed at the registry plane.").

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

#### REG-13 — IA-09 Consumption Note

Verbatim from `ECOS-F-12-4-d3-registry-authority-analysis.md` §4 (C-3 boundary respected). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 AD-12-4-R13 (Registry Architecture estate accepted).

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

#### AD-12-4-R3 — Registry Authority = Exercise Point, not Authority Source

Verbatim from `AUTHORITY-ECOS-F-12-4-REVIEW-01.md` §5:

> AD-12-4-R3
>
> The Authority determines:
>
> Registry Authority
>
> =
>
> Exercise Point
>
> not
>
> Authority Source.
>
> The registry exercises the authority of the owning domain and creates none of its own.

### 4.4 Meaning and Taxonomy (REG-14..REG-18)

#### REG-14 — Registry, Taxonomy, Meaning, Ontology

Verbatim from `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` §1 (RQ-7). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-12 ("The following layering is adopted: Ontology ⊃ Taxonomy ⊃ Meaning ⊃ Registry Holdings.").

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

#### REG-15 — How Meaning Becomes Canonical

Verbatim from `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` §2 (RG-12-4-D). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-13 ("Meaning becomes canonical through governed admission at the owning registry.").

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

#### REG-16 — Taxonomy and Authority

Verbatim from `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` §3 (RG-12-4-E). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-14 ("Taxonomy ownership follows authority.").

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

Authority statement, verbatim from the same section:

> taxonomy authority lives in owning Authority Domains; taxonomy families and registries hold and organise, never own; cross-estate assignment is undetermined and routed (:12:5), not assumed.

#### REG-17 — Scheme and Routing Declaration Posture

Verbatim from `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` §4 (AM-6 consumption). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 AD-12-4-R14 (Taxonomy and Meaning estate accepted).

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

#### REG-18 — Federation Prerequisites and Independence

Verbatim from `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` §5 (RQ-8, RQ-9; RG-12-4-G). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 AD-12-4-R14 (Taxonomy and Meaning estate accepted).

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

### 4.5 Contradiction Dispositions (C-4, C-5, C-9)

The disposition recommendations below are verbatim from `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` §§2–4; the closure acts are the verbatim review-act determinations quoted after each. Per AD-12-0-R2 (recorded in d5's record-class header), dispositions recorded in the deliverable were recommendations; the authority review act effected them.

#### C-4 — Registry Taxonomy Ownership

Verbatim from `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` §2 (AC-12-4-6):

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

Effect, verbatim from the same section:

> The contradiction register entry ceases to be an intra-registry-plane conflict and becomes a routed cross-estate review subject. The registry-plane component is discharged by REG-8/REG-16 and the ratified ADR-0158 doctrine; the cross-estate component is RECLASSIFIED out of the contradiction register and into :12:5's review estate (carried alongside VD-1..VD-3 and AD-12-2-R10 already routed there).

Closure act, verbatim from `AUTHORITY-ECOS-F-12-4-REVIEW-01.md` §7:

> AD-12-4-R4
>
> The Authority determines:
>
> C-4
>
> RECLASSIFIED.
>
> The contradiction is no longer an intra-registry conflict.
>
> The remaining unresolved question becomes:
>
> Cross-Estate Taxonomy Assignment.
>
> Route:
>
> :12:5
> Collaboration Boundary Determination.

#### C-5 — Contract Registry Ownership: Core-Owned vs Family-Owned

Verbatim from `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` §3 (AC-12-4-7):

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

Effect, verbatim from the same section:

> No architectural choice remains open at the registry plane. The layered-ownership model answers both the Core-owned framing (true inside the Core's single-instance boundary) and the family-owned framing (adopted nowhere; family ownership is structurally impossible under ADR-0158 D-5/D-6).

Closure acts, verbatim from `AUTHORITY-ECOS-F-12-4-REVIEW-01.md` §§7 and 12:

> AD-12-4-R5
>
> The Authority determines:
>
> C-5
>
> RESOLVED-BY-LAYERED-OWNERSHIP-MODEL.
>
> The contradiction is closed.

> AD-12-4-R17
>
> The Authority records:
>
> C-5
> CLOSED
>
> C-9
> CLOSED.

#### C-9 — Flattened-Mirror Assumption vs Fenced RegistryHub Posture

Verbatim from `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` §4 (AC-12-4-8):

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

Effect, verbatim from the same section:

> Bookkeeping completed. The contradiction register entry is discharged with no architectural residue.

Closure act, verbatim from `AUTHORITY-ECOS-F-12-4-REVIEW-01.md` §7:

> AD-12-4-R6
>
> The Authority determines:
>
> C-9
>
> RESOLVED-BY-RETIREMENT.
>
> The contradiction is closed.

#### F12-RFC-REG-01 Accounting (architectural mappings)

The capability-area accounting below is verbatim from `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` §6 (RG-12-4-F; AC-12-4 supplementary). F12-RFC-REG-01 was PARTIALLY DISCHARGED at :12:4 (AD-12-4-R11: "2 capability areas determined / 1 capability area prepared / 4 capability areas routed."), progressively discharged through :12:5..:12:7, and CLOSED at :12:8 (AD-12-8-R6, recorded in the Tranche DECOR — ECOS-F:12: "F12-RFC-REG-01 CLOSED (AD-12-8-R6) — ARCHITECTURALLY FULLY DETERMINED"). The concern's closure estate is owned by ADR-0150 (per the ADR-0145..ADR-0150 convergence reservation, AD-NR-2); this ADR records only the architectural determination-level mappings below.

```text
| # | Capability area | Posture after :12:4 |
|---|---|---|
| 1 | Registry Federation | **Determination estate prepared** — registry architecture determined as federation-independent (REG-18); clean input estate enumerated for :12:6; ADR-0159 D-7/D-8/D-9 ratified constraints available. Federation itself remains undetermined — :12:6. |
| 2 | Registry Families | **Determined** — families EXIST as governance constructs (REG-6); authority model determined (REG-7); ADR-0158 ratified. |
| 3 | Taxonomy Architecture | **Determined at the intra-Lattice plane** — layering (REG-14), canonical admission (REG-15), ownership model (REG-16). Cross-estate class assignment → :12:5. Scheme enumeration deferred to F:13 (REG-17). |
| 4 | Cross-Registry Discovery | **Framed, undetermined** — DM-10 posture (cross-fabric discovery only via Knowledge Exchange) and REG-4 provide the architectural frame; discovery protocols remain :12:6. |
| 5 | Cross-Estate Registry Relationships | **Routed** — :12:5 (collaboration boundary layer) with federation-layer aspects to :12:6. Undetermined. |
| 6 | Registry Authority Delegation | **Narrowed, residual open** — REG-10/REG-11 establish the exercise-point model and authority/trust separation; mandate-declaration mechanics remain TR-10 residual → :12:5/:12:7/GOV. |
| 7 | Lattice ↔ Chorais Registry Interoperability | **Undetermined** — routed to :12:5 (boundary layer) and F:13 (interoperability realisation); outside intra-Lattice registry architecture. |
```

## 5. Superseded Sources

This ADR supersedes no record and re-opens no doctrine. It converges and publishes the F:12 registry-architecture estate; the legacy sources below are consumed unchanged and remain in force (mapped, not overwritten; no legacy file is edited by this ADR).

| Legacy source | Relationship | Pointer |
|---|---|---|
| ADR-0140 Canonical Lattice Object Schema | Consumed unchanged — D-6 "Registry Owns Meaning" absolute; single ownership of meaning | Cited at REG-1.a, REG-2.1, REG-8 (Split Ownership Prohibited), REG-10, REG-12.3, REG-14, REG-15 |
| ADR-0151 Registry Identity Model | Consumed unchanged — D-5 identity exists by declaration; issuance mechanics not exercised | Cited at REG-3.7 (Non-Responsibilities §7) |
| ADR-0152 Registry Addressability Model | Consumed unchanged — D-D stands (no global locator grammar) | Cited at REG-17.2 |
| ADR-0153 Registry Resolution Model | Consumed unchanged — RG-1..RG-5 resolution completeness at the owning domain; RG-6 rejection extends to families | Cited at REG-7 (RESOLUTION), REG-2.6, REG-5 (RIA-08) |
| ADR-0154 Resolution Overlay Reconciliation (Declaration Admission Governance) | Consumed unchanged — Declaration Admission Governance established; fail-closed; admission precedes discovery | Cited at REG-1.b, REG-2.2, REG-6 (Derived construct), REG-10, REG-12.2, REG-14, REG-15.2 |
| ADR-0155 Federation Architecture Model | Consumed unchanged — FED-4 federation-engagement test; FED doctrine standing estate for :12:6 | Cited at REG-1 (not a federation participant), REG-3.3, REG-7 (FEDERATION), REG-18 |
| ADR-0156 Registry Discovery Model | Consumed unchanged — declaration-plane visibility policy; registry state is declared-state input | Cited at REG-1 (not a visibility policy author), REG-3.4, REG-15 (canonicity is not a visibility grant) |
| ADR-0157 Registry Trust And Provenance Model | Consumed unchanged — TR-LAYER-1 trust evaluated locally, never propagated; registry-trust vocabulary | Cited at REG-2.6, REG-3.2, REG-11 (Registry Trust), REG-18 |
| ADR-0158 Registry Family Governance Model | Consumed unchanged — ratified family doctrine: D-1 (Family (Governance) definition), D-5 (families own nothing; never-transfer triad), D-6 (TM-1 delegated definition authority only) | Cited at REG-2.2, REG-3.3, REG-6, REG-7, REG-8, REG-9, REG-14, REG-15.2, REG-16.b/c, C-4/C-5 dispositions |
| ADR-0159 Registry Family Federation Model | Consumed unchanged as ratified input — D-2 (family neither lattice nor sub-lattice), D-3 (no flattening mechanism), D-7/D-8/D-9 (participation, discovery, trust constraints); federation content fenced to :12:6 | Cited at REG-1 (negations), REG-5, REG-9 (full consumption posture), REG-11, REG-15, REG-18, C-9 disposition |
| `ECOS-F-12-4-d1-registry-definition.md` (F:12 deliverable) | Promoted verbatim into §4.1, §4.2 (REG-4, REG-5), §7 | §4.1 REG-1..REG-3; §4.2 REG-4, REG-5; §7 REG-3 |
| `ECOS-F-12-4-d2-registry-family-analysis.md` (F:12 deliverable) | Promoted verbatim into §4.2 | REG-6..REG-9 |
| `ECOS-F-12-4-d3-registry-authority-analysis.md` (F:12 deliverable) | Promoted verbatim into §4.3 | REG-10..REG-13 |
| `ECOS-F-12-4-d4-taxonomy-and-meaning-analysis.md` (F:12 deliverable) | Promoted verbatim into §4.4 | REG-14..REG-18 |
| `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` (F:12 deliverable) | Promoted verbatim into §4.5 | C-4/C-5/C-9 dispositions; F12-RFC-REG-01 capability-area accounting |
| AUTHORITY-ECOS-F-12-4-REVIEW-01 (authority review act) | Accepting and closing act — quotes promoted into §2, §4.3 (AD-12-4-R3), §4.5 (AD-12-4-R4/R5/R6/R17) | Cited under every promoted determination |
| F12-RFC-REG-01 (deferred concern) | Architectural determination mappings recorded at §4.5; concern CLOSED at :12:8 (AD-12-8-R6, Tranche DECOR — ECOS-F:12); closure estate owned by ADR-0150 | §4.5 (capability-area accounting table) |

## 6. Authority Axis

The four answers below are verbatim from REG-10 (`ECOS-F-12-4-d3-registry-authority-analysis.md` §1; accepted AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-9), supplemented by the Exercise Point determination AD-12-4-R3 (verbatim from AUTHORITY-ECOS-F-12-4-REVIEW-01 §5) and the consolidated REG-1 authority statement.

**Where authority does not live (registry layer):**

> in registries, registry categories, registry families, entrypoints, hubs, precedence layers, conformance gates, or canonical-entry selection considered as a surface.

**Where authority does live (registry layer):**

> in the owning Authority Domain, exercised through the registry under recorded governance.

**What authority is exercised (registry layer):**

> the owning domain's authority — admission (Declaration Admission Governance, ADR-0154), canonical arbitration (ADR-0140 D-6), conformance and revision gating (F:11 Registry Mode posture), scheme/routing declaration (REG-17, d4), taxonomy holding (REG-14, d4).

**What authority is prohibited (registry layer):**

> authority creation, widening, narrowing, transfer; trust verdicts; federation engagement; visibility doctrine modification; mesh doctrine; ontology doctrine authorship; identity issuance (REG-3 non-responsibilities).

**The governing determination** (AD-12-4-R3, verbatim): "Registry Authority = Exercise Point not Authority Source. The registry exercises the authority of the owning domain and creates none of its own."

The consolidated REG-1 authority statement (verbatim): "the registry exercises the owning Authority Domain's authority; it holds no authority of its own; it never grants, widens or invents authority."

## 7. Non-Responsibilities

REG-3, verbatim from `ECOS-F-12-4-d1-registry-definition.md` §3 (RQ-3). Accepted: AUTHORITY-ECOS-F-12-4-REVIEW-01 RF-12-4-5 ("The identified registry non-responsibilities are adopted as governing constraints.").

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

## 8. Successor Direction

The successor direction recorded by the accepting review act is quoted verbatim from `AUTHORITY-ECOS-F-12-4-REVIEW-01.md` §13:

> SD-12-4-R1
>
> The next eligible Authority activity shall be:
>
> AUTHORITY-ECOS-F-12-5-COMMISSION-01.
>
> SD-12-4-R2
>
> That commission shall consume:
>
> AKS-5
> VD-1 .. VD-3
> AD-12-3-R5
> AD-12-3-R12
> C-4 Residual
> TR-10 Residual
> F12-RFC-REG-01 Residual Areas.
>
> SD-12-4-R3
>
> Collaboration Boundary Determination becomes the primary owner of the remaining:
>
> Cross-Estate Authority
> Cross-Estate Ownership
> Governed Knowledge Space
> Boundary.
>
> questions.

Within the F:12 tranche (since closed, all work units COMPLETE and ACCEPTED), those successors executed: the collaboration-boundary, federation and mesh work units (:12:5, :12:6, :12:7) consumed the residuals routed by this estate, and :12:8 closed F12-RFC-REG-01 (AD-12-8-R6, Tranche DECOR — ECOS-F:12). Within the Architecture Convergence programme, this ADR depends on ADR-0145 (Authority-Boundary Topology of Lattice 1.0) as its convergence predecessor; the F12-RFC-REG-01 closure estate and programme-completion posture are owned by ADR-0150 (AD-NR-2 reservation). This ADR blocks nothing.

## 9. Acceptance Criteria Self-Check

Acceptance criteria per AUTHORITY-ADR-CONVERGENCE-01 (AC-CONV-03-1..7):

**AC-CONV-03-1 Registry definition promoted — Satisfied.** REG-1 (definition and consolidated negations) and REG-2 (responsibilities) promoted verbatim at §4.1 from `ECOS-F-12-4-d1-registry-definition.md` §§1–2; REG-3 promoted verbatim at §7 from the same deliverable §3. Each carries its source citation and the accepting review-act finding (RF-12-4-3..5).

**AC-CONV-03-2 Meaning hierarchy promoted — Satisfied.** REG-14 (Ontology ⊃ Taxonomy ⊃ Meaning ⊃ Registry Holdings layering) promoted verbatim at §4.4 with the review-act adoption quote (RF-12-4-12); REG-15 (governed admission at the owning registry) and REG-16 (taxonomy ownership follows authority) promoted verbatim in the same section (RF-12-4-13, RF-12-4-14).

**AC-CONV-03-3 Registry authority posture promoted — Satisfied.** REG-10 (No New Authority Surface), REG-11 (Registry Trust vs Registry Authority distinct), REG-12 (TR-10 narrowed) and REG-13 promoted verbatim at §4.3; the Exercise Point determination AD-12-4-R3 quoted verbatim in §4.3 and §6; the four-axis authority answers recorded verbatim at §6 (RF-12-4-9..11).

**AC-CONV-03-4 Registry family doctrine promoted — Satisfied.** REG-6 (families exist as governance constructs), REG-7 (own nothing / grant nothing / transfer nothing), REG-8 (Domain-Owned by Default; Explicit Governance Declaration for exceptions; Split Ownership Prohibited) and REG-9 promoted verbatim at §4.2, plus the relationship map REG-4 and entrypoint posture REG-5 (RF-12-4-6..8; estate acceptance AD-12-4-R13).

**AC-CONV-03-5 F12-RFC-REG-01 mappings included — Satisfied.** The seven capability-area accounting table promoted verbatim at §4.5 from `ECOS-F-12-4-d5-contradiction-and-tension-disposition.md` §6, with the :12:4 disposition (AD-12-4-R11/R12), the progressive discharge through :12:5..:12:7, and the closure at :12:8 (AD-12-8-R6, Tranche DECOR — ECOS-F:12) referenced at the architectural determination level; closure ownership attributed to ADR-0150's estate (§4.5, §5, §8).

**AC-CONV-03-6 Legacy registry-core records mapped — Satisfied.** §5 maps every consumed legacy record — ADR-0140 and ADR-0151..ADR-0159 — with relationship and determination-level pointers, mapping rather than overwriting; no legacy file is modified by this ADR. The F:12 deliverables and the review act are likewise mapped to their promotion locations.

**AC-CONV-03-7 No new doctrine introduced — Satisfied.** Every determination in §4, §6 and §7 is verbatim text from `ECOS-F-12-4-d1..d5` or a verbatim quote from `AUTHORITY-ECOS-F-12-4-REVIEW-01`; connective text is confined to record-class description, citation, and section navigation. No new terminology, authority surface, construct or architectural claim appears in this ADR. Where a source used a pointer (e.g. REG-3 into §7), the verbatim text is carried once with an explicit cross-reference, not paraphrased.

---

*Convergence publication under AUTHORITY-ADR-CONVERGENCE-01. This record promotes, verbatim, the accepted ECOS-F:12:4 registry-architecture estate. Ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-6, 2026-12-02); it asserts no architectural authority of its own.*
