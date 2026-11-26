# Architecture Analysis Package — Registry Addressability Model
## CAND-0152 Analysis Package (Deliverable D-ADDR-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-ADDR-01 — Registry Addressability Model
**Artefact:** CAND-0152-registry-addressability-model-analysis-package.md
**Commission Deliverable:** D-ADDR-2 (`adr-addr-01-analysis.md`) per ADR-ADDR-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0152 (reserved; see discovery package header)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-ADDR-01-COMMISSION-01
- Input: CAND-0152-registry-addressability-model-discovery-package.md (D-ADDR-1)
- Source Refs: ADR-ADDR-01-COMMISSION-01 (incl. Addenda A–H); AD-ADR-ID-01-SUBMISSION-01; ADR-0151; AD-PRR-01-01; AD-RA-FED-5-CLOSURE-01; D-ADR-1 (adr-catalogue-01.md)
- Disposition Authority: external

**Evidence-class discipline:** this package uses the analysis taxonomy
(E-1 Observed / E-2 Measured / E-3 Referenced / E-4 Experienced /
E-5 Assumed / E-6 Speculative). The discovery package's house classes
map onto it as follows, and per-claim citations carry the discovery
package's locators:

```text
Discovery E-1 (code observation)      → Analysis E-1 Observed
Discovery E-2 (ratified ADR doctrine) → Analysis E-3 Referenced
Discovery E-3 (reconciliation record) → Analysis E-3 Referenced
Discovery E-4 (programme doctrine)    → Analysis E-3 Referenced
Discovery E-5 (authority instrument)  → Analysis E-3 Referenced
                                        (constraint, not justification)
Discovery E-6 (informative example)   → Analysis E-5 Assumed or
                                        E-6 Speculative (labelled)
Analysis E-4 items are marked inline with their justification.
No E-2 (measured) evidence exists for this decision; none is
required at architecture grade.
```

Citation shorthand below (K-n, U-n, A-n, R-n, O-n) refers to the
Locator Evidence Matrix, Unknown/Assumed items, Rendering Surfaces
table, and raw observations of the discovery package (D-ADDR-1 §5,
§7).

---

# 1. Problem Statement (Bounded)

The problem, bounded per the commission's governing question and §8
constraints:

```text
Adopted doctrine fixes WHAT a registry declaration is — identity =
{namespace, name, version}, canonical namespace/name@version
(ADR-0151) — but no ratified doctrine exists for HOW identity is
made addressable: no locator concept boundary, no locator grammar,
no URI resolution semantics, no locator failure model, no namespace
addressability model, no local/mesh/sub-lattice addressability
models, and no determination of which reference renderings are
architectural versus contextual (ID-OBS-01).

The analysis must produce a coherent addressability model that:
  (a) leaves identity untouched (ADR-0151 §8);
  (b) survives Python, Go, different storage models and federated
      topologies (AQ-6, CON-2, ADR-0151 D-8);
  (c) never allows locators to confer or imply authority transfer
      (FED-4, DIS-5, TR-LAYER-1);
  (d) classifies every locator failure into the canonical failure
      registry FF-1..FF-10 with fail-closed posture (FR-CAN-1,
      OC-01B);
  (e) inherits none of the undelivered IA-09 locator-schema debt
      uncritically (D-ADR-1 catalogue entry).
```

The problem is bounded: every axis has ratified constraints on at
least one side, and every mandatory question has discoverable
evidence. No unbounded sub-problem was found.

**Out of scope (commission §8 + routing):** identity redefinition;
identity issuance mechanics (F10-OQ1/F10-FC8); version-selection
semantics and resolution regimes (ADR-RES-01); resolution
responsibility and contextual resolution (RIA-08/09 → ADR-RES-01);
cross-family reference semantics (RIA-07 → ADR-FAM scope); discovery
evaluation mechanics and query grammar (ADR-DISC-01); transport
protocols; implementation authorisation.

---

# 2. Constraints

```text
C-1   Identity = {namespace, name, version}; canonical
      namespace/name@version — fixed input (ADR-0151 §6; commission
      §8). Any model that alters this is invalid.
C-2   Ownership participates in identity by reference only (ADR-0151
      D-2). No model may encode ownership INTO identity or namespace
      semantics.
C-3   Locations have no semantic standing: locators never define
      ownership, authority, trust, visibility, governance
      jurisdiction or knowledge meaning (ADR-0142 D-4; K-2/K-3).
C-4   Authority Boundary = Federation Boundary (FED-4). Locators that
      cross boundaries address authority domains; crossing a locator
      authority boundary is crossing a federation boundary.
C-5   Federation may expose visibility without transferring authority
      or authoritative state (DIS-5).
C-6   Conformance is semantic, never syntactic (ADR-0151 D-8; CON-2).
      No determination may bind conformance to a syntactic form.
C-7   Every locator failure classifies into FR-CAN-1 FF-1..FF-10;
      ambiguity and boundary violation fail closed (OC-01B; IA-03
      §7.7).
C-8   Discovery is candidate construction; discovery results are
      reference-based candidate sets (ADR-0126 D-1/D-3; INV-4;
      ADR-0099 definition 1). Discovery behaviour is never embedded
      into persisted references (IA-03 §2.5, §9.4).
C-9   Stored references are deterministic and resolve to zero or one
      artefact (IA-03 §1.3); discovery expressions expect 0..n
      (IA-03 §9.2-9.3).
C-10  Trust is layered: authority trust (Layer A) and use trust
      (Layer B) are distinct (TR-LAYER-1). Locators may carry
      provenance context but never trust outcomes.
C-11  Nodes, membership, participation and authority are distinct
      (ADR-0143 D-1); membership confers nothing locational or
      authoritative.
C-12  No syntax is pre-selected for namespaces by the commission
      (Addendum E); informative examples are E-5/E-6, never evidence.
```

---

# 3. Options Considered

Four credible whole-model options were generated. Per-axis option
deltas are analysed in §4-§6; this section evaluates the models as
wholes, including the status quo.

---

## Option O-1 — Status Quo: No Locator Layer Ratified

```text
Model:  Identity is ratified; addressing remains unratified. The
        reference model (RL-M) and implementation surfaces (composed
        addresses, resolver prefixes, abyss grammar, scheme-style
        metadata URIs) remain implementation-defined behaviour with
        no architectural locator concept. ID-OBS-01 remains
        formally unresolved; locator failure handling remains
        ad hoc per surface.
```

Evaluation against constraints:

```text
C-1..C-3   vacuously satisfied (nothing ratified)
C-4        NOT satisfied in substance — cross-boundary addressing
           exists in practice (federation metadata URIs K-21) with
           no doctrine governing what crossing means
C-7        NOT satisfied — failure modes are per-surface ad hoc;
           no classification into FF-1..FF-10
C-6        satisfied trivially
C-9        partially — IA-03 discipline is corpus doctrine, not
           ratified for this programme
```

Trade-off: gains nothing; surrenders the entire commission purpose.
The ADR Readiness Matrix marks Addressability READY with locator
grammar as the ratification target (K-11, D-ADR-1 entry); leaving it
open would block ADR-RES-01, ADR-DISC-01, RegistryHub alignment and
Lattice Stage 2 (dependency D-6 of the discovery package).

```text
Verdict: REJECTED. Fails the commission's governing question
entirely; leaves the owned gap (locator schemas) open indefinitely;
blocks the Wave 1 dependency chain.
```

---

## Option O-2 — IA-03 Revival: Reference/Address Model, No Locator Layer

```text
Model:  Ratify IA-03's four-concept model (Record / Reference /
        Address / Discovery Expression) as Registry Architecture
        doctrine: references are fully-qualified deterministic
        identity expressions (dotted/path forms per IA-03 §3.3);
        addresses are human-readable lookup forms; discovery
        expressions remain discovery-owned; RegistryHub is the
        addressability boundary. No scheme-style locator layer;
        "locator" is retired as a term (addresses cover the role).
```

Evaluation:

```text
C-1  satisfied (IA-03 reference carries identity)
C-2  satisfied (IA-03 addresses are not authoritative)
C-3  PARTIAL — IA-03 addresses are human-readable lookup constructs;
     the model has no answer for operational placement/location
     context, which ADR-0142 D-4 calls "operational locator"
     (K-2). Retiring the term collides with ratified ADR-0142
     vocabulary.
C-4  PARTIAL — IA-03's distributed-resolution space (node, sub-node,
     registry boundary) predates FED-1; its node vocabulary was
     SUPERSEDED by FED-1 (K-12). Reviving it verbatim would import
     superseded vocabulary.
C-5  satisfied (not addressed either way)
C-6  RISK — IA-03 §3.3's dotted/path reference forms are syntax;
     ratifying them as canonical forms pressures syntactic
     conformance against D-8/CON-2 unless framed as renderings.
C-7  STRONG — IA-03 §7.2's output classes map cleanly onto
     FF-1..FF-10 (NotFound/Unavailable/Ambiguous → Resolution
     Failure family; AccessDenied → Policy Failure).
C-8/C-9  STRONG — IA-03's discovery/reference separation is exactly
     the attested layered reading (K-7, K-27).
```

Trade-offs: gains a complete, internally consistent prior model with
strong failure and persistence discipline; surrenders compatibility
with ADR-0142's ratified "operational locator" vocabulary (K-2), the
FED-1 authority-domain framing (K-12), and the scheme-routing
evidence (K-19/K-20/K-21: the implementation already operates three
scheme-family mechanisms — abyss grammar, prefix dispatch, metadata
URIs — that IA-03's model has no home for; they would all be
"addresses", conflating reference-class routing with identity
rendering).

```text
Verdict: REJECTED as a whole model — its four-concept skeleton is
largely ABSORBED into the recommended option (see O-4), but its
term retirement and pre-FED-1 topology vocabulary make verbatim
revival inconsistent with ratified doctrine.
```

---

## Option O-3 — Node-Anchored Mesh Locators

```text
Model:  A locator grammar in which node identifiers appear in
        canonical locator forms (the Addendum D informative pattern:
        persona://node_id/core/Researcher@1.0). Node identity is the
        first locator component; authority is derived from node
        membership; mesh addressing = node addressing.
```

Evaluation:

```text
C-1   satisfied (identity untouched)
C-2   satisfied
C-3   VIOLATED in effect — node-anchored locators make placement
      (where a node resides) the primary addressing dimension,
      giving location semantic standing in the canonical form.
      ADR-0142 D-4: locations never define ownership, authority,
      trust, visibility... (K-2/K-3). A canonical locator that
      requires a node id to be well-formed binds addressability to
      placement.
C-4   VIOLATED in effect — node membership is not authority
      (ADR-0143 D-1: Membership ≠ Authority, Membership ≠ Placement;
      K-5). Deriving authority from node membership would encode
      authority into location, breaking both FED-4's boundary model
      and TR-LAYER-1 (trust/authority cannot flow from topology).
      IA-09's node vocabulary is already SUPERSEDED by FED-1 (K-12):
      federation participants are Authority Domains, not nodes.
C-5   satisfied
C-6   RISK — node ids are issued identifiers with deferred issuance
      mechanics (F10-OQ1/F10-FC8; U-12); binding canonical grammar
      to unratified issuance creates churn risk (RIA-10 residue).
C-7   PARTIAL — node-absent failure modes (Unknown Node) become
      primary failures rather than operational unavailability.
C-11  VIOLATED in effect — see C-4.
```

Trade-offs: gains simple concrete addressing for physical topologies
and debugging surfaces; surrenders placement independence (IA-09
§15/ADR-0142 R-1: addressable by identity regardless of placement),
imports deferred issuance risk into the canonical grammar, and
contradicts the adopted federation participant model.

```text
Verdict: REJECTED. Node identity is locational context, not the
locator's architectural anchor. Node references may exist as
OPERATIONAL locator refinement (deployment/placement tooling),
never as the canonical form. (This analysis uses E-4 experienced
judgement only for the operational-refinement carve-out; the core
rejection is E-3-grounded via K-2/K-3/K-5/K-12.)
```

---

## Option O-4 — Authority-Anchored Layered Addressability (RECOMMENDED)

```text
Model:  A four-layer addressability model in which each layer has a
        determined role:

        L1 IDENTITY (architectural)
           namespace/name@version — ratified, fixed (ADR-0151).
           Never rendered differently without remaining semantically
           equivalent (D-8).

        L2 REFERENCE (architectural)
           The deterministic, persistable expression of identity in
           context. References resolve to zero or one artefact
           (C-9). The reference layer admits RENDERINGS — context-
           dependent surface forms over one identity — including a
           CLASSIFIED REFERENCE rendering that prefixes the
           classification dimension (category) to the identity
           form. Rendering diversity is permitted; semantic
           equivalence is mandatory (C-6).

        L3 LOCATOR (architectural)
           The operational construct that says where/how an
           identity is currently reachable. Structure:
             reference-class routing (scheme or equivalent)
             + authority designation (WHICH authority domain)
             + identity path (namespace/name@version)
             + optional operational context (node, placement,
               topology) as non-semantic refinement.
           Authority designation is the architectural anchor: the
           locator names the Authority Domain whose declared state
           is being addressed (FED-1/FED-4). Locations/nodes carry
           NO semantic standing (C-3). Locators are never persisted
           where deterministic references are required (IA-03
           §2.5 discipline).

        L4 DISCOVERY EXPRESSION (discovery-layer construct)
           Query/filter/expansion forms evaluated to 0..n
           candidates (C-8/C-9). Owned by the discovery layer;
           addressability doctrine fixes only the boundary: never
           persisted as references, never embedded in locators as
           identity, never mistaken for a locator.

        URI resolution semantics (Addendum A): identity-first —
        resolution extracts the identity from the locator, then
        consults the designated authority. URI authority
        interpretation: the authority component designates the
        Authority Domain (or the local resolution context when
        absent). Scope constraint: a locator may not cross an
        authority boundary without explicit authority designation;
        absent designation = local resolution only (C-4).

        Local addressability (Addendum C): scheme-routed locator
        forms address the local domain's registry surfaces; absent
        authority component = local context.

        Mesh addressability (Addendum D): the locator's authority
        component carries cross-boundary addressing; node ids may
        appear only as operational refinement (per O-3 rejection).

        Namespace model (Addendum E): namespace is an opaque
        identity-scoping component; hierarchical notation is a
        key convention INSIDE the namespace string (IA-03 §5.3);
        hierarchy traversal and any delegation semantics belong to
        discovery/governance, never to registry storage or identity.
        Namespace syntax is NOT fixed by this model (C-12) beyond
        opacity and single-component participation in identity.

        Sub-lattice addressability (Addendum F): fabric/lattice
        identity (Fabric Id, ADR-0142 D-4) participates at the
        locator layer as the scope of the authority designation
        when addressing across fabric instances (bridge context);
        it never enters identity or reference renderings.

        Failure model (Addendum B): every locator failure
        classifies into FR-CAN-1 (see §6.7).
```

Evaluation:

```text
C-1  satisfied — identity layer is ADR-0151 verbatim
C-2  satisfied — ownership never enters identity; authority
     designation in locators references authority, does not confer
     it
C-3  satisfied — locator carries operational context with no
     semantic standing; the anchor is the authority DESIGNATION
     (a reference to authority), not a location
C-4  satisfied — authority designation is the boundary crossing
     mechanism; absent designation = local only
C-5  satisfied — locator addresses; visibility/authority transfer
     remains governed by DIS-5/TR-LAYER-1 at resolution/trust
     layers
C-6  satisfied — renderings are permitted surface diversity;
     conformance tests semantic equivalence (D-8/CON-2)
C-7  satisfied — full failure mapping (§6.7), fail-closed on
     ambiguity and boundary violation
C-8/C-9 satisfied — L2/L4 carry the IA-03 persistence and
     cardinality disciplines
C-10 satisfied — locators carry provenance context at most; trust
     outcomes are Layer A/B decisions
C-11 satisfied — node/membership vocabulary is operational only
C-12 satisfied — namespace syntax not fixed
```

Trade-offs:

```text
Gains:
  + ratifies the evidenced layered reading (K-1) with a formal
    boundary — closing the RR-05/ED-30 gap
  + absorbs IA-03's strong disciplines (deterministic references,
    resolution outputs, registry boundary) without its superseded
    vocabulary (per O-2 rejection)
  + gives the implementation's four coexisting rendering surfaces
    (R-2..R-8) a doctrine home without contradiction
  + resolves ID-OBS-01 inside the layering model (§6.1)
  + unblocks ADR-RES-01, ADR-DISC-01, ADR-FED-01, RegistryHub
    alignment, Lattice Stage 2 (dependency D-6)

Surrenders / costs:
  − a single canonical locator SYNTAX is not fully fixed here
    (scheme names, exact path grammar) — the model fixes layer
    roles and constraints, deferring grammar enumeration to
    adoption/alignment; the commission's AQ-2 is answered
    structurally, syntax only exemplarily
  − rendering diversity means multiple surface forms persist
    (category:name@version; namespace.name@version; abyss forms) —
    ongoing conformance surface area, mitigated by D-8 semantic
    conformance and the mapping table the ADR must carry
  − node-anchored tooling must treat node ids as refinement, not
    anchor — existing mesh-debugging habits would need alignment

Risks:
  R-1 issuance deferral (F10-OQ1/F10-FC8): authority designations
      reference authority domains whose identifier issuance is
      deferred; grammar churn risk if denotation changes (recorded;
      does not block — designations may be symbolic)
  R-2 discovery-expression boundary must hold against future
      discovery-language ADRs (ADR-DISC-01 depends on this
      boundary; drift risk if later ADRs treat expressions as
      locators)
  R-3 namespace opacity vs future delegation demands: if Families
      ADR later requires structural namespace delegation, the
      opaque-namespace position may need revisiting (delegation as
      governance act vs namespace syntax — see §6.4)
```

```text
Verdict: RECOMMENDED. Every constraint satisfied; every credible
alternative's strengths absorbed; trade-offs explicit and bounded;
recommendation chain traceable to K-1, K-2, K-3, K-5, K-7, K-11,
K-12, K-19..K-25, R-1..R-10, O-1..O-8.
```

---

# 4. Required Analysis Output 1 — Reference Form Analysis

(AQ-4; Addendum G; ID-OBS-01. This is the commission's explicit-
determination question.)

## 4.1 The Rendering Population

Ten rendering surfaces were inventoried (D-ADDR-1 §7.1, R-1..R-10).
Grouped by layer hypothesis under O-4:

```text
L1 (identity):              R-1 namespace/name@version
L2 (reference renderings):  R-2 category:name@version (classified)
                            R-3 namespace.name@version (qualified)
                            R-9 local/perspective/finance (IA-03
                               fully-qualified reference form)
L3 (locator forms):         R-4 namespace.plugin.name@version
                               (composed address — a lookup path
                               within a namespace family)
                            R-5 name@version registry keys
                               (object-registry key surface)
                            R-6 abyss://ns/folders/type/name@vN
                            R-7 path:/workspace:/plugin:/stdlib:
                            R-8 chorais://registry/local
                               (metadata naming, not a resolver)
L4 (discovery expressions): R-10 lattice://a/*/perspective/finance
```

## 4.2 The Classification Question (ID-OBS-01)

Question: should canonical registry-reference rendering be
`category:namespace/name@version` while identity remains
`namespace/name@version`?

The evidence (O-1..O-8, D-ADDR-1 §7.2) supports the following
determination structure:

```text
Determination (recommended):
  ID-OBS-01 is resolved WITHIN the layering model: the classified
  form is a REFERENCE-LAYER RENDERING (an L2 classified reference),
  not identity and not a locator.

  - Identity remains namespace/name@version (C-1; ADR-0151 §8).
  - The category dimension is a classification/selection dimension:
    it selects the registry surface (the category registry) within
    which the identity is exercised. It is architecturally distinct
    from namespace (implementation evidence: RegistryEntry carries
    category and namespace as distinct fields, K-23; identity
    contract is per-category with namespace in payload, K-24/O-4).
  - Canonical registry-reference rendering: category:namespace/
    name@version is SUPPORTED as the canonical rendering for
    registry-reference surfaces, because:
      (a) it matches the implementation's canonical entry-identity
          surface (K-17a) — conformance alignment without
          implementation authorisation;
      (b) the submission-review ruling already located the
          divergence in addressability/rendering, not identity
          (AD-ADR-ID-01-SUBMISSION-01 §10-11, E-5);
      (c) PSU-007.1's distinct reference classes (K-27) make
          multiple reference renderings over one identity
          doctrinally expected, not accidental;
      (d) IA-03's model predicts qualification beyond identity in
          reference/address forms (O-5).
  - The unclassified rendering namespace/name@version remains the
    canonical IDENTITY rendering and the semantic conformance
    target: equivalence of understanding is evaluated against
    identity, never against a classified surface form (C-6; D-8;
    CON-2).
```

Alternative renderings (R-3 dotted qualified form, R-4 composed
address, R-9 path form) are permitted contextual renderings at L2/L3
under the same semantic-equivalence rule; no determination here
retires them, and none is elevated to canonical.

## 4.3 What Is Gained / Surrendered

```text
Gained:       one canonical registry-reference form aligned with the
              live conformance surface; category formalised as
              classification (selection), not identity; namespace
              protected as the sole identity-scoping component.
Surrendered:  simplicity of "identity form is the only rendering" —
              the doctrine now carries a rendering-mapping obligation
              (which surface is which layer), discharged by the ADR's
              conformance mapping table.
Risk:         category/namespace confusion at implementation level
              (both are string components); mitigated by the
              distinct-role determination and by D-8 semantic
              conformance testing.
```

---

# 5. Required Analysis Output 2 — Locator Model Analysis

(AQ-1, AQ-2; Addenda A, B, C, E.)

## 5.1 Identifier vs Locator (AQ-1)

The boundary, from the attested layers (K-1, K-2, K-27):

```text
Identifier (identity)  WHAT the thing is. Immutable after
                       admission; survives reorganisation; never
                       crosses federation boundaries (ADR-0151
                       D-3/D-7). Carries no location, no reachability,
                       no authority designation.
Locator                WHERE/HOW the thing is currently reachable.
                       Operational; mutable by nature (reachability
                       changes); carries authority designation and
                       reference-class routing; has NO semantic
                       standing (C-3); never persisted where
                       deterministic references are required
                       (IA-03 §2.5).
```

Test cases from evidence:

```text
T-1  ADR-0142 R-1: artefacts addressable by ratified identity
     regardless of placement — identity must not contain location
     → locator is a separate layer. (K-2)
T-2  ADR-0151 D-3: reorganisation does not create new identity —
     reorganisation DOES change reachability → locator must be
     re-derivable after reorganisation without identity change.
T-3  ADR-0151 D-7: identity never crosses federation boundaries —
     but addressing another domain is routine (DIS-5) → the thing
     that crosses is the locator, carrying authority designation,
     not identity.
T-4  resolve_shorthand (K-18): a shorthand (request form) resolves
     to a concrete identity before use — request forms are neither
     identity nor locator; they are resolution inputs. The layered
     model accommodates them as L2 request renderings consumed at
     resolution, loud-failing when unresolvable.
```

## 5.2 What Constitutes A Locator (AQ-2)

```text
A registry locator consists of:
  (i)   reference-class routing — which resolution surface/
        mechanism the locator addresses (scheme in URI forms;
        prefix in colon forms). Evidence: three working routing
        mechanisms already exist (K-19 abyss grammar, K-20 prefix
        dispatch, K-21 metadata URIs) — routing is an attested
        locator concern, not invention.
  (ii)  authority designation — WHICH authority domain's declared
        state is addressed. Absent designation = the local
        resolution context. This is the architectural anchor
        (FED-1/FED-4).
  (iii) identity path — the identity being addressed, rendered
        namespace/name@version or an L2-permitted rendering that
        is semantically equivalent.
  (iv)  optional operational context — node, placement, topology
        hints. Non-semantic (C-3, C-11); never required for
        well-formedness.

A locator is NOT:
  - identity (no layer mixing)
  - a reference (references are deterministic and persistable;
    locators are operational)
  - a discovery expression (locators address; expressions expand)
  - an authority grant (designation references authority; it does
    not confer it — TR-LAYER-1, C-10)
```

## 5.3 URI Resolution Semantics (Addendum A)

```text
Authority interpretation:
  The URI authority component designates the Authority Domain whose
  declared state is addressed. It is a REFERENCE to authority, never
  a grant. When the authority component is absent, the URI addresses
  the local resolution context (local domain).

Context establishment:
  Resolution context = the resolving domain's local authority
  context, plus any explicit authority designation carried by the
  locator. Context is NOT derived from namespace (namespaces confer
  no authority — ADR-0151 I-3/D-2), NOT from node placement (C-3),
  and NOT from scheme alone (schemes route reference class, they do
  not designate authority).

Resolution procedure (identity-first):
  1. Parse reference class (scheme/prefix).
  2. Extract authority designation (explicit or local).
  3. Extract identity from the path component.
  4. Consult the designated authority for the identity.
  5. Outcomes classify per the failure model (§6.7) or produce a
     deterministic reference (L2) whose resolution continues under
     INV-4 / TR-LAYER-1 (validation, authority trust, use trust).

Scope constraint:
  A locator may not cross an authority boundary without explicit
  authority designation (C-4). A locator with local-only designation
  that addresses a non-local resource is an authority boundary
  violation (fail closed; §6.7). Discovery can widen candidate
  SOURCES; resolution cannot widen authority SCOPE — visibility
  federates, resolution consults authority (AD-PRR-01-01 §2 CRI-1
  adopted position, E-5).
```

The ED-30 non-scope note (URI formats/schemes out) vs Addendum A
commissioning URI semantics: the commission governs (D-ADDR-1 §6.3);
the analysis treats URI semantics as in-scope by authority direction,
while still NOT fixing a scheme registry or transport grammar —
schemes route reference class; enumeration of scheme vocabularies is
adoption/alignment work.

## 5.4 Local Addressability (Addendum C)

```text
Inside a single authority domain:
  - locators address the local domain's registry surfaces through
    reference-class routing (the resolve.py prefix dispatch and the
    abyss grammar are live local instances — K-19/K-20);
  - identity path is namespace/name@version or an equivalent
    rendering;
  - resolution produces a deterministic reference (L2) or a typed
    failure (FR-CAN-1);
  - version lookup semantics (e.g. the implementation's semver-
    compatible variant matching, K-22) are RESOLUTION concerns
    (version-selection regime → ADR-RES-01 per RC-04 routing), not
    addressability concerns. This ADR fixes only that Version Not
    Found is a typed FF-4-classified failure, never a silent
    success at a different identity.
```

## 5.5 Namespace Model (Addendum E)

```text
Namespace meaning:      identity scoping component (ADR-0151 §6);
                        closed or open vocabulary is per-domain
                        configuration (implementation uses a closed
                        vocabulary with alias normalisation, K-23 —
                        conformance posture, not doctrine mandate).
Namespace ownership:    participates by reference only (C-2). The
                        namespace string NEVER encodes ownership
                        (C-3: locations and strings confer nothing).
Namespace delegation:   delegation is an AUTHORITY ACT (governance
                        instrument), recorded in lineage/provenance —
                        never implied by namespace syntax. A
                        hierarchical namespace string (org.finance,
                        myorg/finance) does NOT delegate anything to
                        org or myorg.
Namespace hierarchy:    hierarchical notation is a KEY CONVENTION
                        inside the namespace string (IA-03 §5.3:
                        namespace separators are part of the key;
                        the registry need not understand namespace
                        semantics). Hierarchy traversal belongs to
                        discovery (IA-03 §5.4). Single-level,
                        hierarchical and delegated-looking forms are
                        all valid key conventions; none alters
                        identity semantics (the whole string is the
                        namespace component — ADR-0151 tuple).
```

Why not structural delegation: structural namespace delegation would
require the registry to understand namespace internals (contra IA-03
§5.3), would encode governance into strings (contra C-2/C-3), and
would create identity-stability hazards under reorganisation (RIA-10
residue: hierarchy reorganisation must not change identity —
ADR-0151 D-3 holds only if hierarchy is opaque to identity).
[E-4 justification: this follows operationally from the three cited
constraints; no additional experience basis required.]

---

# 6. Required Analysis Output 3 — Federated Addressability Analysis

(AQ-5; Addenda D, F; plus failure model Addendum B.)

## 6.1 How Locators Behave Across Visibility (AQ-5, part 1)

```text
Visibility federates (DIS-5, FED-2: visibility ≠ propagation).
A domain may become AWARE of a remote declaration without holding
authority over it. Consequence for addressability:
  - advertisement/visibility metadata may carry remote identity
    readings (equivalent identity reading per ADR-0151 D-7);
  - a locator for a remote declaration is constructed only when
    resolution is intended, and must carry the remote authority
    designation explicitly;
  - visibility alone never constructs an implicit locator right —
    seeing a declaration does not make it locally addressable
    without designation (visibility ≠ addressability; consistent
    with DIS-6's visibility ≠ discoverability).
```

## 6.2 How Locators Behave Across Discovery (AQ-5, part 2)

```text
Discovery returns candidates (INV-4; ADR-0126 D-3: reference-based
candidate sets). Federated discovery (DIS-8) may return candidates
sourced from remote domains. Consequence:
  - each candidate carries its source authority context (provenance
    per TR-2 — provenance is federated);
  - candidate → resolution handoff converts candidate provenance
    into locator authority designation;
  - discovery expressions may span domains (L4); locators remain
    per-designation (L3). A discovery expression is never itself a
    locator even when its form resembles one (R-10 vs R-6: the
    wildcard makes it an expansion form).
```

## 6.3 How Locators Behave Across Resolution (AQ-5, part 3)

```text
Resolution consults authority (CRI-1 adopted position). Cross-
boundary resolution:
  - the locator's authority designation selects the remote
    authority domain (FED-4: this IS the federation boundary
    crossing);
  - identity extracted from the locator is read under equivalent
    identity reading (ADR-0151 D-7) — never rewritten, never
    reinterpreted by the federation path;
  - authority trust (Layer A) is then evaluated from provenance
    (TR-2/TR-3) — trust remains local (TR-LAYER-1); the locator
    carried a designation, not a trust outcome;
  - use trust (Layer B) is evaluated at invocation per INV-2 —
    untouched by addressability.
```

## 6.4 Node vs Authority vs Domain Addressing (Addendum D)

```text
Is node identity architectural?      NO — locational/operational.
                                     (K-2: locations have no
                                     semantic standing; K-5:
                                     membership ≠ placement ≠
                                     authority.)
Is node identity locational?         YES — node id may appear as
                                     operational locator refinement
                                     (debugging, placement tooling),
                                     never as the canonical anchor.
Is domain identity sufficient?       YES for canonical forms — the
                                     authority designation (domain/
                                     authority) is the architectural
                                     locator anchor (K-12: authority
                                     domains are the federation
                                     participants).
Should nodes appear in canonical     NO — canonical locator forms
locator forms?                       carry authority designation +
                                     identity path; node context is
                                     optional operational refinement
                                     outside the canonical form
                                     (O-3 rejection, §3).
```

## 6.5 Sub-Lattice Addressability (Addendum F)

```text
Relationship Lattice / Domain / Namespace / Authority:
  Fabric (lattice instance) — identified by Fabric Id (ADR-0142
    D-4); the operational coordination context containing authority
    domains. A bridge lattice is an instance of the one fabric
    concept (ADR-0135), never a new fabric class.
  Authority Domain — the federation participant (FED-1); owns
    declared state (TM-1).
  Namespace — identity-scoping component inside identities
    (ADR-0151); opaque; carries no authority.
  Authority — role-based with identity-based attribution (ADR-0143
    D-1); never conferred by lattice, domain membership, namespace
    or location.

Does lattice identity participate in locator construction?
  YES — at the locator layer only, as the SCOPE of the authority
  designation when addressing across fabric instances (bridge
  context). Cross-lattice addressing is cross-federation-boundary
  addressing (FED-4) and requires the explicit designation chain:
  fabric scope → authority designation → identity path. Within one
  fabric instance, fabric scope is implicit (local context).

Does lattice identity form part of authority context?
  As scope, yes; as source, no — authority derives from domain
  governance, never from lattice position (C-11; ADR-0135 bridge
  records carry fabric-identity lineage, not authority grants).

Sub-lattice example forms (E-6 informative) decompose as:
  lens://myorg-lattice/finance-lattice/account
    → class routing (lens) + fabric-scoped authority designation
      (myorg-lattice/finance-lattice) + identity path (account
      within its namespace)
  persona://research-lattice/core/Researcher@1.0
    → class routing (persona) + fabric-scoped designation
      (research-lattice) + identity (core/Researcher@1.0)
  Consistent with FED-4 (designation marks the boundary crossing)
  and DIS-5 (addressing does not transfer authority).
```

## 6.6 Discovery-Expression Boundary (AQ-3, consolidated)

```text
An expression is a DISCOVERY EXPRESSION, not a locator, when:
  - it contains expansion constructs (wildcards, selectors,
    filters) that can bind to 0..n candidates (C-9, K-26: no
    wildcard grammar exists anywhere — the boundary is drawn
    BEFORE any grammar is ratified, preventing grammar churn from
    becoming addressability churn);
  - it is evaluated (not resolved) and its output is a candidate
    set (ADR-0126 D-3);
  - it is never persisted where deterministic references are
    required (IA-03 §9.4).
An expression is a LOCATOR (or reference rendering) only when it is
deterministic in intent — addresses zero-or-one identity under a
designation.

Consequence for `lattice://a/*/perspective/finance` (RIA-03): the
wildcard segment makes it a discovery expression regardless of its
scheme-like surface. Scheme-shaped syntax does not make a form a
locator; determinism of intent does.
```

## 6.7 Locator Failure Model (Addendum B)

Each commission failure mode, classified into FR-CAN-1 (C-7). No new
failure classes are created; where a mode is detectable at more than
one stage, a precedence rule is stated.

```text
Unknown Scheme
  → FF-4 Resolution Failure (resolution cannot complete: reference
    class unroutable). Typed, fail closed. No silent default route
    (the implementation's loud shorthand failure, K-18, is the live
    conformance posture).

Unknown Authority
  → FF-3 Authority Failure (authority origin cannot be established:
    the designation does not resolve to a participating authority
    domain). Fail closed.

Unknown Namespace
  → FF-4 Resolution Failure (no matching key: namespace is an
    identity component; its absence at the designated authority is
    a lookup miss, not an authority defect).

Unknown Node
  → FF-4 Resolution Failure (unreachable/absent operational target;
    node absence is operational unavailability, never authority
    loss — C-11).

Unknown Resource
  → FF-4 Resolution Failure (identity not found at the designated
    authority).

Version Not Found
  → FF-4 Resolution Failure (typed, loud — ADR-0151 D-4 posture:
    no silent substitution of a different version's identity).
    Version-SELECTION semantics (semver matching, @latest) remain
    ADR-RES-01 scope (RC-04 routing); this ADR fixes only the
    failure classification.

Resolution Ambiguity
  → FF-4 Resolution Failure, fail closed (IA-03 §7.7; OC-01B).
    Multiple candidates under a deterministic reference intent is a
    failure, never an implicit selection. (Selection among
    discovery candidates is a separate, policy-driven act —
    ADR-0099 definition 3.)

Authority Boundary Violation
  → precedence rule:
      FF-3 Authority Failure when the violation manifests as
        unverifiable/contradicting authority claims at evaluation;
      FF-7 Policy Failure when a declared policy refuses the
        crossing;
      FF-8 Governance Failure when the crossing attempt itself
        operates outside doctrine (e.g. a locally-designated
        locator addressing a non-local resource — detectable
        before any authority consultation).
    Fail closed in all three classifications.

Visibility Failure
  → FF-1 Advertisement Failure (required visibility cannot be
    established). Precedes resolution: a declaration that cannot
    be made visible in a required context never reaches locator
    construction.
```

Precedence summary: visibility-stage failures classify FF-1;
authority-evaluation-stage failures classify FF-3/FF-7/FF-8 per the
boundary-violation rule; identity/lookup-stage failures classify
FF-4. FF-2 (Discovery Failure) applies when required candidates
cannot be obtained at the discovery stage — upstream of locator
construction. FF-5 (Convergence Failure), FF-6 (Compatibility
Failure), FF-9 (Provenance Failure), FF-10 (Trust Failure) are
downstream of addressability and unchanged.

---

# 7. Implementation Neutrality (AQ-6)

```text
Layer roles are semantic, not syntactic:
  - L1 identity: {namespace, name, version} — language-neutral
    tuple (ADR-0151 §6, IQ-6 finding carried forward).
  - L2 renderings: permitted surface diversity under semantic-
    equivalence conformance (D-8, CON-2) — Python/Go implementations
    may render differently without divergence.
  - L3 locator: four structural concerns (routing, designation,
    identity path, optional context) — implementable in any
    language over any storage model; the structure prescribes no
    encoding, no transport, no storage layout (commission §8).
  - L4 discovery expressions: boundary-only doctrine here;
    grammar/evaluation owned downstream (ADR-DISC-01).

Storage neutrality: object registries remain flat keyed collections
(IA-03 §5.1); namespace opacity (§5.5) keeps hierarchy out of
storage; locators are operational and need not persist.

Federated-topology neutrality: authority designation is the single
cross-boundary mechanism (FED-4); node/topology variance lives in
optional operational context; placement independence preserved
(ADR-0142 R-1).

Conformance evidence base for CRI-LT-1 Stage 1: the live surfaces —
category:name@version identity string, composed addresses, shorthand
resolution, abyss grammar, prefix dispatch — become the validation
targets against the ratified layer roles (E-1; implementations are
validation targets only, never evidence for the architecture).
```

---

# 8. Recommended Option

**O-4 — Authority-Anchored Layered Addressability** (§3, Option O-4).

Reasoning chain (each link cited):

```text
1.  A formal boundary between identity / locator / discovery
    expression is the single most-attested unresolved structure in
    the corpus (K-1 RR-05; K-7 IA-03; K-27 PSU-007.1) and is the
    ADR's owned gap (K-11 locator-schema debt; U-1).
2.  Every ratified constraint on that boundary already exists on
    the identity side (ADR-0151) and the location side (ADR-0142
    D-4) — the model had only to connect them (K-2/K-3/K-5/K-6).
3.  The federation participant model (FED-1 authority domains,
    K-12) makes the authority domain the only defensible locator
    anchor; node-anchoring is doubly excluded (ADR-0142 D-4;
    ADR-0143 D-1; O-3 evaluation).
4.  The implementation already operates routing + identity-path
    locators (abyss, prefixes, metadata URIs — K-19/K-20/K-21) and
    multiple reference renderings over one identity (R-2..R-5) —
    the recommended model ratifies observed structure rather than
    inventing it (E-1 as conformance posture, never as
    justification).
5.  The classified-reference determination (ID-OBS-01, §4.2)
    resolves cleanly inside the layering: rendering vs identity,
    with category as selection dimension — matching the
    submission-review ruling (AD-ADR-ID-01-SUBMISSION-01 §10-11).
6.  The failure model classifies exhaustively into FR-CAN-1 with a
    stated precedence rule (§6.7), satisfying C-7 and OC-01B
    without new failure classes.
7.  All twelve constraints (§2) are satisfied (per-option
    evaluation, §3 O-4); no adopted doctrine is reopened; no
    implementation is authorised.
```

Residual items expressly NOT decided here (for the draft to carry as
routed/deferred): locator scheme vocabulary enumeration (adoption/
alignment); version-selection regime (ADR-RES-01/RC-04); discovery
expression grammar (ADR-DISC-01); namespace delegation instruments
(governance/Families ADR if ever demanded); identity issuance
mechanics (F10-OQ1/F10-FC8).

---

# 9. Alternatives Rejected

```text
O-1 Status Quo (no locator layer) — REJECTED: fails the commission's
    governing question entirely; leaves the owned gap open; blocks
    the Wave 1 dependency chain (ADR-RES-01, ADR-DISC-01,
    ADR-FED-01, RegistryHub alignment, Lattice Stage 2). Cross-
    boundary addressing would continue without doctrine (C-4
    unsatisfied in substance).

O-2 IA-03 Revival (Reference/Address model, locator term retired) —
    REJECTED as a whole: collides with ratified ADR-0142 vocabulary
    ("operational locator"); imports pre-FED-1 node topology
    vocabulary already SUPERSEDED (K-12); has no home for the three
    attested scheme-routing mechanisms. Its four-concept skeleton
    and failure/persistence disciplines are ABSORBED into O-4
    (acknowledged inheritance, not silent adoption).

O-3 Node-Anchored Mesh Locators — REJECTED: gives location semantic
    standing in canonical forms (contra ADR-0142 D-4); derives
    authority from membership (contra ADR-0143 D-1, FED-1, K-12);
    imports deferred issuance risk (F10-OQ1/F10-FC8) into the
    canonical grammar; contradicts placement independence. Node ids
    survive only as optional operational refinement.
```

---

# 10. Benefits / Risks / Consequences

```text
Benefits (of O-4):
  + closes the corpus's oldest open addressability gap with a
    boundary consistent with every ratified ADR
  + gives RegistryHub and Lattice Stage 2 a ratifiable grammar
    structure and conformance targets
  + resolves ID-OBS-01 with a determination the implementation
    already conforms to (alignment cost ≈ 0 at doctrine level)
  + unblocks Wave 1 completion (ADR-RES-01 next)
  + failure classifications give operators/validations a canonical
    vocabulary (FR-CAN-1) for addressability failures

Costs / trade-offs (explicit):
  − canonical locator SYNTAX remains exemplarily, not
    exhaustively, specified — a deliberate restraint (no syntax
    pre-selected for namespaces; scheme vocabularies deferred) that
    trades immediate concreteness for adoption safety
  − rendering-mapping obligation: the doctrine must carry and
    maintain the surface→layer mapping (§4.1) as conformance
    surface area
  − mesh tooling habits (node-anchored debugging) must realign to
    operational-refinement status

Risks:
  R-1 issuance deferral (F10-OQ1/F10-FC8) — authority designations
      may need revision if identifier denotation changes
      (mitigation: designations may be symbolic; revision path is
      ordinary ADR revision, not doctrine reopening)
  R-2 boundary drift by downstream ADRs (discovery grammar, family
      federation) — mitigation: the draft carries explicit
      non-reopenable boundary statements (the ADR-0126 §Status
      pattern)
  R-3 namespace delegation pressure from Families ADR — mitigation:
      delegation is characterised as a governance instrument;
      if structural delegation is ever required, it arrives as an
      explicit authority act amending this model

Negative consequences of the recommended option:
  − two canonical forms now coexist by design (identity rendering
    namespace/name@version; registry-reference rendering
    category:namespace/name@version) — a permanent documentation
    and conformance obligation, accepted because collapsing them
    would either violate C-1 (category into identity) or force
    implementation divergence without a doctrine home
```

---

# 11. Dependencies

```text
Relies upon:
  ADR-0151 (identity — fixed input); ADR-0142 D-4 (location
  semantics); ADR-0143 D-1 (node/membership); ADR-0126 (discovery
  boundary); ADR-0099 (resolution vocabulary); FED-1/FED-4/DIS-5/
  DIS-8/CON-2/TR-LAYER-1/INV-2/INV-4 (programme doctrine); FR-CAN-1/
  OC-01B (failure posture); IA-03 corpus disciplines (absorbed).

Affects (downstream consumers):
  ADR-RES-01 (consumes locator failure model + boundary);
  ADR-DISC-01 (consumes discovery-expression boundary);
  ADR-FED-01 (consumes mesh addressability); ADR-FAM-01/02
  (namespace/ownership interactions); RegistryHub alignment
  (rendering mapping); Lattice Stage 2 (grammar implementation);
  CRI-LT-1 Stage 1 (addressability evidence).
```

---

# 12. Evidence Gaps And Assumptions Register

```text
E-5 assumptions surfaced:
  A-1 informative example forms are not evidence (Addenda C/D/E/F;
      ED-30 RIA-03/05)
  A-2 IA-03/RL-M reference compatibility (labelled inference)
  A-3 category-as-classification is the working hypothesis tested
      by §4.2 — it becomes doctrine only if the Authority adopts it
  A-4 PSU-006/PSU-007 citations taken at face value via RR-05
      (secondary)

Evidence gaps (none blocking):
  G-1 no measured (E-2) evidence exists or is required at
      architecture grade
  G-2 scheme vocabulary enumeration is deferred by design, not by
      evidence gap
  G-3 wildcard grammar absence (K-26) is itself the evidence
      supporting the §6.6 boundary-before-grammar ordering
```

---

# 13. Interim Determinations Summary

```text
Recommended model:      O-4 Authority-Anchored Layered Addressability
                        (four layers: Identity / Reference with
                        renderings incl. Classified Reference /
                        Locator with authority designation /
                        Discovery Expression)
ID-OBS-01 (recommended): Classified Reference is a rendering layer;
                        canonical registry-reference rendering =
                        category:namespace/name@version; identity
                        remains namespace/name@version; conformance
                        semantic (D-8)
Locator anchor:         Authority designation (Authority Domain);
                        nodes = operational refinement only
Namespace:              opaque identity-scoping component; hierarchy
                        = key convention; delegation = governance
                        instrument, never syntax
Sub-lattice:            fabric identity participates as authority-
                        designation scope at the locator layer only
Failure model:          exhaustive FR-CAN-1 classification with
                        stated precedence; fail closed throughout
Not decided here:       scheme vocabularies; version-selection;
                        discovery grammar; namespace delegation
                        instruments; identity issuance

No position is adopted — all determinations above are executor
recommendations awaiting ADR drafting and Authority review.
```

---

END OF ANALYSIS PACKAGE

Status: SUBMITTED
