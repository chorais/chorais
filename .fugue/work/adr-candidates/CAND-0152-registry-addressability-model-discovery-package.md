# ADR Context Package — Registry Addressability Model
## CAND-0152 Discovery Package (Deliverable D-ADDR-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-ADDR-01 — Registry Addressability Model
**Artefact:** CAND-0152-registry-addressability-model-discovery-package.md
**Commission Deliverable:** D-ADDR-1 (`adr-addr-01-discovery.md`) per ADR-ADDR-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0152 (reserved at discovery time; highest existing number across `docs/adr/` — ADR-0151 — and the candidate corpus — CAND-0150, with CAND-0151's candidate consumed by promotion and only its packages retained — is 0151, so next free is 0152, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-ADDR-01-COMMISSION-01
- Source Refs: ADR-ADDR-01-COMMISSION-01 (incl. Addenda A–H); ADR-ID-01-COMMISSION-01; AD-ADR-ID-01-SUBMISSION-01; AD-PRR-01-01; AD-RA-ADR-1-CLOSURE-01; D-ADR-1 (adr-catalogue-01.md); ARM-01; ADR-0151
- Disposition Authority: external

**Evidence classes used in this package:**

```text
E-1   Implementation observation (Chorais code) —
      conformance evidence only, never architecture evidence
E-2   Ratified ADR doctrine (docs/adr/)
E-3   Reconciliation / ECOS-F record (historical; consumed
      by reference, not authority)
E-4   Adopted REGISTRY-ARCHITECTURE programme doctrine
E-5   Authority instrument (commission, determination, ruling)
E-6   Informative example (not doctrine, not evidence)
```

---

# 1. Purpose

This package fulfils the discovery stage of the sequence commissioned by
ADR-ADDR-01-COMMISSION-01 §10:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Registry Addressability
Model, containing the four discovery outputs required by commission §7:

```text
Locator Evidence Matrix
Addressability Doctrine Summary
ED-30 Residual Review
ID-OBS-01 Assessment
```

and the standard context-package fields (Known / Unknown / Assumed;
Related ADRs; Dependencies; Blocked By; Governance References; Evidence
References; Sources Examined).

This package is read-only with respect to architecture: it adopts no
position on any open question. Identity is settled doctrine (ADR-0151)
and is not reopened. Classification follows the discovery discipline:
Known claims carry path + locator citations; Unknown is preferred over
invention; Assumed claims are labelled with provenance.

---

# 2. Settled Inputs

Not reopened.

## Core Doctrine

```text
TM-1    Domains Own
TY-8    Type Is Declared
RL-M    Relationships From References
AD-1    Advertisement Is Declaration
INV-4   Discover → Bind → Resolve → Validate → Invoke;
        discovery returns Candidates
INV-2   Trust At Use
DIS-6   Visibility ≠ Discoverability
DIS-8   Federated Discovery Model
FED-1   Authority Domain Federation
FED-4   Authority Boundary = Federation Boundary
CON-2   Equivalent Understanding
TR-LAYER-1  Layered Trust
FR-CAN-1  Canonical Failure Registry (FF-1 .. FF-10)
OC-01 / OC-01A / OC-01B
```

## Identity Doctrine (Ratified — Closed)

```text
ADR-0151  Registry Identity Model
          (AD-ADR-ID-01-SUBMISSION-01 §15 — ACCEPTED)

Identity = { namespace, name, version }
Canonical form:  namespace/name@version

D-2  ownership participates in identity by reference only
D-3  declared-tuple stability; reorganisation does not
     create new identity; tuple change does
D-4  loud typed failure on dangling references; mandatory
     lineage bridge; no silent repair
D-7  identity never crosses federation boundaries;
     equivalent identity reading required
D-8  conformance is semantic, never syntactic
```

Commission §8 binding constraint: ADR-ADDR-01 SHALL NOT redefine
identity. All layering and rendering analysis in this package treats
`namespace/name@version` as fixed.

## Adoption Record

```text
ARM-01              ADR Readiness Matrix
                    (Addressability: READY, P1, Wave 1)
D-ADR-1             adr-catalogue-01.md (ADOPTED;
                    ADR-ADDR-01 entry §scope/open questions)
AD-PRR-01-01        Reconciliation Ruling
                    (ED-30 residuals routed here; §5)
```

---

# 3. Governing Question

The commission's governing question is:

```text
How is registry identity
made addressable and
discoverable?
```

Explicitly NOT:

```text
What is a registry identity?
```

(Identity is ratified; ADR-0151 §8 SHALL NOT clause.)

The commission's mandatory questions are:

```text
AQ-1  Identifier vs Locator — what distinguishes
      Identity from Locator?
AQ-2  Locator Model — what constitutes a registry locator?
AQ-3  Discovery Expressions — how are addressability and
      discovery related; how are they distinct?
AQ-4  Reference Rendering — evaluate namespace/name@version,
      category:name@version, category:namespace/name@version,
      and any alternative forms supported by evidence
AQ-5  Federated Addressability — how do locators behave across
      Visibility / Discovery / Resolution boundaries?
AQ-6  Implementation Neutrality — can addressability survive
      Python, Go, different storage models, federated
      topologies?
```

Commission binding addenda extend scope (A–H): URI resolution
semantics; locator failure model (consistent with FR-CAN-1 + OC-01B);
local addressability; mesh addressability (node vs authority vs domain
addressing against FED-1/FED-4); namespace model (no syntax
pre-selected); sub-lattice addressability (against FED-4/DIS-5);
addressability layering (ID-OBS-01 evaluated within); AC-ADDR-9..14.

---

# 4. Addressability Doctrine Summary

This section states what adopted doctrine already says about
addressability, as discovery context. No position is adopted.

## 4.1 The Layered Reading (RR-05, E-3)

RR-05 (ECOS-F Reconciliation Deliverable 5,
`registry-reconciliation-05-identity-locator-discovery.md`) assessed
the act's final question on evidence alone and found the layered model
separating Identity / Locator / Discovery Expression to be the reading
existing doctrine and implementation both already imply (RR-05 §Answer):

```text
Identity             — what a thing is (ratified identity,
                       version-inclusive where doctrine says so)
Locator              — where/how it is currently reachable
                       (operational, no semantic standing)
Discovery Expression — how a class of things may be found
                       (candidate-based, discovery-owned)
```

Each layer is independently attested (RR-05 §Evidence For Each Reading):

```text
Identity:  ADR-0142 R-1 — every ratified artefact addressable
           by its ratified identity regardless of placement,
           replication or storage location
           ADR-0142 D-4 — locations have NO semantic standing;
           "artefacts are addressable by identity, not by
           where they are"
           ADR-0140 IR-2 — schema records identifier presence,
           type, uniqueness; never resolution semantics
           ADR-0140 IR-7 — serialisation never mints identity
           plugin identity contract §6.2–§6.5 — identity is
           name@version; immutable after admission

Locator:   ADR-0142 D-4 — "A location is an operational
           locator… Locations never define ownership, authority,
           trust, visibility, governance jurisdiction or
           knowledge meaning"
           PSU-007.10 — location acts as Locator Information,
           Search Optimisation, Traversal Assistance; never
           part of identity
           PSU-002 L641-651, L689-703 — record identity is
           location independent; Resolution Context is separate
           from identity

Discovery
Expression: PSU-007.1 — identity references, locator references,
           registry references and discovery references are
           distinct reference classes with different resolution
           semantics
           PSU-007.2 — weak references identify a candidate class
           or semantic equivalence group, not a specific artefact
           PSU-007.4 — resolution reuses candidate-selection
           principles (consistent with ADR-0126: discovery
           constructs candidates)
```

RR-05 also records the formal boundary between the three concepts as
the owned gap (RR-05 §Formal status): "no authoritative position
currently exists for the boundary between: Identifier, Locator,
Discovery Expression as concepts" — precisely the space ADR-ADDR-01 is
commissioned to occupy.

## 4.2 The IA-03 Four-Concept Model (E-3)

IA-03 (ECOS-F Implementation Architecture,
`IA-03-addressability-and-resolution-contract.md`) is the prior
addressability contract. Its status is "Implementation Architecture
Candidate" — reconciliation corpus, not ratified doctrine — and PRR-01
consumed it by disposition. Its model is discovery context:

```text
IA-03 §1.1  Four distinct concepts, not interchangeable:
              Record → Reference → Address → Discovery Expression
IA-03 §1.3  Reference: fully-qualified identifier of a specific
            intended artefact; deterministic; may be persisted;
            must resolve to zero or one artefact (IA-02 governs)
IA-03 §1.4  Address: human-readable lookup expression; not
            authoritative; requires resolution before becoming
            a Reference; must not be persisted where
            deterministic references are required
IA-03 §1.5  Discovery Expression: expansion expression; evaluated
            rather than resolved; may return 0..n results
IA-03 §2.4  Canonical resolution chain: Address → Reference → Record
IA-03 §2.5  Stored References must always be deterministic;
            discovery behaviour never embedded into persisted
            References
IA-03 §3.3  Reference forms (examples): local/perspective/finance;
            lattice-a/perspective/customer/finance — fully-
            qualified, deterministic, persistent
IA-03 §5    Object registries are flat keyed collections; namespaces
            are key convention, not tree structure; registry not
            required to understand namespace semantics (§5.3);
            namespace traversal belongs to discovery (§5.4)
IA-03 §4.3  RegistryHub is the Addressability Boundary — transition
            between topology resolution and object resolution
IA-03 §4.4  Hierarchy exists only until a RegistryHub is reached;
            hierarchy does not extend into object registries
IA-03 §7.2  Resolution output set: Resolved | NotFound |
            Unavailable | AccessDenied | Ambiguous; Ambiguous
            must fail closed (§7.7)
IA-03 §8.1  Resolution strategy is registry configuration, not
            embedded in the Address
IA-03 §9    Address expects 0..1 results; Discovery Expression
            expects 0..n; discovery expressions shall not be
            persisted where deterministic References are required
```

IA-03's deferred decisions (§10):

```text
IA-03-O4  Registry Family Federation — routed to IA-09 by
          ACA-07 D-6 annotation (IA-03 §10 O4 note)
IA-03-O5  Locator Schemas — canonical representation of Node,
          Sub-Node, Mesh, Remote Registry — routed to IA-09 by
          ACA-07 D-6 (IA-03 §10 O5 note); never delivered
```

## 4.3 The IA-09 Locator Schema Residue (E-3)

ACA-07 D-6 assigned ownership of **Locator Schemas, Locator Resolution
Boundaries and Mesh Location Semantics** to IA-09 (IA-09 §3.2
ownership-assignment annotation; IA-03 §10 O5 note), preserving the
IA-02/IA-03/IA-04 ownership boundaries. The locator schemas were never
delivered inside IA-09. PRR-01 dispositions:

```text
IA-09 locator schemas                    OPEN → Addressability ADR
IA-09 node / replication-group vocabulary  SUPERSEDED → FED-1
IA-09 Mesh Re-Evaluation subsystem       OPEN — out of scope
(prr-01-findings-v1.md §15 disposition table, L930-939)
```

and the adopted catalogue confirms the ADR "must decide the canonical
locator grammar without inheriting that debt" (adr-catalogue-01.md
ADR-ADDR-01 entry, Open Questions, L307-311).

## 4.4 Fabric Identity And Location Doctrine (E-2)

ADR-0142 D-4 (Distributed Fabric Foundations, ratified) ratifies the
location construct the locator layer must respect:

```text
Location    "A location is an operational locator: where a node
             resides or where an artefact instance is stored.
             Locations have NO semantic standing: they never define
             ownership, authority, trust, visibility, governance
             jurisdiction or knowledge meaning."
Addressability invariant (D-2 R-1): "artefacts are addressable by
             identity, not by where they are."
Fabric Id   stable identity construct denoting one logical Knowledge
             Fabric; issuance mechanism NOT ratified (F10-OQ1 /
             F10-FC8 territory, deferred)
Node Id     stable identity construct denoting one participating
             node; carried in Capability Advertisement Records; used
             in fabric-level addressing
(ADR-0142-distributed-fabric-foundations.md §Decision D-4, L670-738)
```

ADR-0143 D-1 (Node And Mesh Membership Model, ratified) fixes the
membership four-concept model relevant to mesh addressing (Addendum D):

```text
Identity     — the Node Id; stable; participation-independent;
               issuance mechanics deferred
Membership   — recorded standing; stateful; attaches to the fabric
               instance through the Fabric Id
Participation— live exercise of advertised capabilities
Authority    — never conferred by any of the above

Verified negations: Membership ≠ Authority; Membership ≠ Trust;
Membership ≠ Visibility; Membership ≠ Placement; Membership ≠
Capability Advertisement (ADR-0143 §Decision D-1, L368-443)
```

## 4.5 Resolution And Discovery Vocabulary (E-2)

ADR-0099 (Common Resolution Vocabulary, ratified) fixes the term
boundaries addressability must not disturb:

```text
Discovery  — surfaces and mechanisms by which capabilities and
             entries become findable before any identity
             commitment. Not: resolution (discovery does not
             return a committed entry for execution)
Resolution — the process by which an identity-keyed request
             becomes a validated, enforcement-cleared entry or a
             typed failure (identity-then-validate substrate)
Selection  — domain engine choice among candidates under recorded
             deterministic policy
(ADR-0099 §Decision VT-6, definitions 1–3)
```

Discovery doctrine (E-2): ADR-0126 — Discovery = Candidate Knowledge
Construction; canonical pipeline Governance Filter → Collection Filter
→ Discovery Execution → Candidate Set → Understanding Input; results
are reference-based candidate sets, never value copies (ADR-0126
Determinations 1, 3). Programme doctrine (E-4): DIS-6 Visibility ≠
Discoverability; DIS-8 federated discovery; INV-4 discovery returns
Candidates.

## 4.6 Federation Doctrine Applied To Addressability (E-4)

```text
FED-4  Authority Boundary = Federation Boundary — locators that
       cross boundaries address authority domains, and must not
       imply authority transfer
DIS-5  Federation may expose Visibility without transferring
       Authority or Authoritative State
CON-2  Convergence = Equivalent Understanding, not representation
       equality — addressability must be semantically, not
       syntactically, conformant (supports ADR-0151 D-8 posture)
TR-LAYER-1  Authority Trust (Layer A) and Use Trust (Layer B)
       are distinct; locators may carry provenance context but
       never trust outcomes
FR-CAN-1  Canonical failure registry FF-1..FF-10; OC-01B fail-
       closed posture — locator failure modes must classify into
       the canonical registry, not invent new classes
```

---

# 5. Locator Evidence Matrix

Every item classified Known (citation), Unknown, or Assumed. Code
observations are E-1 conformance evidence only.

## 5.1 Known

```text
K-1   A layered model separating Identity / Locator / Discovery
      Expression is the reading attested by ratified ADRs and the
      implementation; the formal concept boundary is unratified.
      RR-05 §Assessment/§Answer
      (.fugue/history/ECOS-ecosystem-expansion/ECOS-F/
      registry-reconciliation-05-identity-locator-discovery.md
      L125-183) — E-3

K-2   Locations are operational locators with NO semantic standing;
      artefacts are addressable by identity, not by where they are.
      ADR-0142 §Decision D-4, L715-723 — E-2

K-3   Location never defines ownership, authority, trust, visibility,
      governance jurisdiction or knowledge meaning.
      ADR-0142 D-4, L717-720 — E-2

K-4   Fabric Id and Node Id are ratified stable identity constructs;
      Node Id is used in fabric-level addressing; identity issuance
      mechanics for both are deferred (F10-OQ1/F10-FC8).
      ADR-0142 D-4, L675-704 — E-2

K-5   Membership is distinct from identity, participation, authority,
      placement and capability advertisement.
      ADR-0143 D-1, L368-443 — E-2

K-6   Identity = {namespace, name, version}; canonical identity form
      namespace/name@version; ownership participates by reference
      only; identity never crosses federation boundaries; conformance
      is semantic, never syntactic.
      ADR-0151 (docs/adr/ADR-0151-registry-identity-model.md;
      AD-ADR-ID-01-SUBMISSION-01 §6-§9, §14) — E-2

K-7   Records, References, Addresses and Discovery Expressions are
      distinct concepts; the canonical resolution chain is
      Address → Reference → Record; stored references are
      deterministic; addresses expect 0..1 results, discovery
      expressions 0..n.
      IA-03 §1.1-§1.5, §2.4-§2.5, §9.2-§9.3 — E-3

K-8   Object registries are flat keyed collections; namespaces are
      key convention; the registry need not understand namespace
      semantics; namespace traversal belongs to discovery; hierarchy
      ends at the RegistryHub boundary.
      IA-03 §4.3-§4.4, §5.1-§5.4 — E-3

K-9   Resolution output classes (ECOS-F record): Resolved | NotFound
      | Unavailable | AccessDenied | Ambiguous; Ambiguous fails
      closed.
      IA-03 §7.2-§7.7 — E-3

K-10  Resolution strategy is registry configuration, never embedded
      in the address.
      IA-03 §8.1-§8.2 — E-3

K-11  Locator Schemas (canonical representation of Node, Sub-Node,
      Mesh, Remote Registry), Locator Resolution Boundaries and Mesh
      Location Semantics were assigned to IA-09 by ACA-07 D-6 and
      never delivered; PRR-01 routes them to ADR-ADDR-01.
      IA-03 §10 O5 note L675-696; IA-09 §3.2 annotation L231-235;
      prr-01-findings-v1.md §15 L930-934 — E-3

K-12  IA-09's node / replication-group vocabulary is SUPERSEDED by
      FED-1 (federation participants are Authority Domains, not
      nodes or replication groups).
      prr-01-findings-v1.md §15 L930-931 — E-3/E-4

K-13  Discovery = Candidate Knowledge Construction; discovery results
      are reference-based candidate sets.
      ADR-0126 Determinations 1 and 3 — E-2

K-14  Discovery ≠ Resolution: discovery precedes identity commitment;
      resolution turns an identity-keyed request into a validated
      entry or typed failure.
      ADR-0099 §Decision VT-6 definitions 1-2 — E-2

K-15  Visibility ≠ Discoverability ≠ Resolution (programme doctrine:
      DIS-6, DIS-8; submission review WF-DIS2 ACCEPTED).
      AD-RA-FED-5-CLOSURE-01 §6 — E-4

K-16  URI Expansion analysis found scheme-routed, ownership-prefixed,
      hierarchical, versioned addressing is composition-ready from
      existing mechanisms (scheme routing, namespace hierarchy, type
      taxonomy, name@version identity, shorthand expansion,
      plugin-injected registry categories), with no URI scheme
      proposed or endorsed.
      RR-04 §Verdict L103-109, §Constraints Honoured L153-163
      — E-3

K-17  The implementation renders at least three distinct reference
      forms (E-1, conformance evidence only):
      a) canonical entry identity string: category:name@version
         — chorais/chorais/core_identity.py def
         canonical_entry_identity L88-91
      b) namespace-qualified plugin identity: name@version with
         namespace prefix — chorais/chorais/execution/
         plugin_identity_contract.py (PluginIdentity.qualified;
         §6.2)
      c) composed registry object address:
         namespace.plugin-name.registration-name@version —
         chorais/chorais/execution/plugin_identity_contract.py def
         composed_registry_object_address L151-169; rendered
         "plugins.qdrant.qdrant-db@2.1.0" in
         chorais/tests/unit/test_ecoscore_plugin_substrate.py
         test_composed_registry_object_address_renders_namespace_
         qualified_form L79-83

K-18  The implementation resolves shorthand references to concrete
      identities before use, failing loudly on unresolvable
      shorthands (no silent default).
      chorais/chorais/execution/plugin_identity_contract.py def
      resolve_shorthand L179-205; chorais/tests/dark/
      test_ecoscore_plugin_substrate_dark.py
      test_dt_0101_01_unresolvable_shorthand_fails_loudly L67-73
      — E-1

K-19  The implementation contains a working hierarchical scheme
      grammar with parser and inverse builder:
      abyss://<namespace>/<folder path...>/<type>/<name>@v<N>
      (namespace closed set exec/user/system/custom; arbitrary
      folder depth; no wildcard support anywhere in the grammar).
      chorais/chorais/natos/abyss.py def parse_abyss_ref L418,
      def build_abyss_ref L473 — E-1

K-20  The implementation routes resolution by reference-class
      prefixes (path: / workspace: / plugin: / stdlib:) — a
      colon-scheme dispatch to different resolution sources.
      chorais/cognition/registry/resolve.py def resolve_reference
      L297 (prefix dispatch per RR-04 L58-65) — E-1

K-21  Federation source URIs exist in the implementation as metadata
      values, not runtime resolvers: source_uri
      "chorais://registry/local" in default registry federation
      metadata.
      chorais/chorais/execution/registry_federation_readiness_
      contract.py build_default_registry_federation_metadata
      L179-187 — E-1

K-22  Registry lookup is identity-keyed (name@version within a
      category registry) with semver-compatible variant matching;
      failures are typed per-family RegistryError classes.
      chorais/chorais/registry/base_registry.py def get L294-298,
      def _get_version_variants L144-148; chorais/chorais/
      registry_errors.py classes L4-32 — E-1

K-23  The RegistryEntry boundary carries id, category, namespace and
      version as distinct fields; namespace is a closed vocabulary
      {stdlib, plugins, workspace, scena} with alias normalisation;
      default namespace "workspace".
      chorais/chorais/registry_entry_boundary_adapter.py Registry
      Entry fields and namespace vocabulary L64-68; _coerce_namespace
      L442-448; chorais/chorais/registry/base_registry.py default
      namespace L212-229 — E-1

K-24  The identity contract payload includes namespace alongside the
      canonical id string; namespace participates in identity via
      the contract (the AD-ADR-ID-01-SUBMISSION-01 §10-11 finding).
      chorais/chorais/core_identity.py def build_identity_contract
      L122-138 — E-1

K-25  No locator or URI-scheme machinery exists in the registry core:
      no "locator" token, no persona://-style schemes, no ":"-scheme
      parsing anywhere in the chorais/chorais package; lookup is
      string-keyed. (Searched: chorais/chorais/**/*.py for
      `locator`, `persona://|capability://|lens://|scena://`, `://`;
      zero matches in registry code.) — E-1 (absence observation)

K-26  No wildcard or discovery-expression grammar exists anywhere in
      the evidence (RR-04 §Metadata Availability "Missing":
      "wildcard / discovery-expression grammar (none anywhere)").
      RR-04 L127 — E-3

K-27  PSU-007.1 distinguishes four reference classes (identity
      references, locator references, registry references, discovery
      references) with different resolution semantics; weak
      references identify candidate classes, not specific artefacts.
      RR-05 §Discovery Expression L96-110 (citing PSU-007.1/.2/.3/.4,
      PSU-007.10) — E-3

K-28  The canonical pipeline is Governance Filter → Collection Filter
      → Discovery Execution → Candidate Set → Understanding Input;
      discovery can never self-authorise; results are reference-based
      candidate sets.
      ADR-0126 §Status L78-85, Determination 1 L356-358, Determination
      3 L487-488 — E-2
```

## 5.2 Unknown

```text
U-1   The canonical locator grammar is not ratified anywhere.
      IA-09's locator schemas were never delivered (K-11); no ADR
      ratifies a locator form. This is the ADR's central gap.

U-2   Whether a scheme-style locator layer should exist at all is
      undetermined. RR-04 explicitly recorded the question as
      ED-30 non-scope territory at the time; ADR-ADDR-01 Addendum A
      now commissions URI resolution semantics, superseding that
      boundary by authority direction (E-5: ADR-ADDR-01-COMMISSION-01
      Addendum A vs E-3: ED-30 §Explicit Non-Scope, RR-04 L160-162).

U-3   How URI authority is interpreted, how URI context is
      established, and how resolution scope is constrained are
      undetermined (Addendum A).

U-4   Whether node identifiers, authority identifiers, or domain
      identifiers participate in canonical locator forms is
      undetermined (Addendum D). FED-4 and ADR-0142 D-4/K-2
      constrain the answer but do not decide it.

U-5   Namespace model is undetermined: whether namespaces support
      single-level, hierarchical, or delegated structures, and what
      namespace ownership/delegation mean — constrained by ADR-0151
      D-2 (ownership by reference only) but undecided (Addendum E).

U-6   Sub-lattice addressability is undetermined: whether lattice
      identity participates in locator construction, and the
      relationship between Lattice, Domain, Namespace, Authority
      (Addendum F, against FED-4/DIS-5).

U-7   The locator failure model is undetermined: which of the
      Addendum B failure modes exist architecturally, and how each
      classifies into FR-CAN-1 FF-1..FF-10.

U-8   Which of the four candidate layers (Identity; Classified
      Reference; Locator; Discovery Expression) are architectural,
      renderings, locators, or discovery constructs is undetermined
      (Addendum G) — including the ID-OBS-01 question.

U-9   Whether the implementation's category field participates in
      identity, addressability, or both — and at which layer — is
      undetermined at doctrine level. The implementation carries
      category and namespace as distinct entry fields (K-23) and
      renders category:name@version as its canonical entry-identity
      string (K-17a), while adopted identity doctrine is
      namespace/name@version (K-6). ADR-0151's determination ruled
      this NOT an identity divergence and routed the rendering
      question here (ID-OBS-01; AD-ADR-ID-01-SUBMISSION-01 §10-§12).

U-10  Cross-family reference addressing semantics (ED-30 RIA-07) are
      open — routed by PRR-01 to Families ADR scope for reference
      semantics; addressability contributes locator forms only.

U-11  Resolution responsibility and contextual resolution (ED-30
      RIA-08/RIA-09) are open — routed to ADR-RES-01 scope;
      addressability supplies the boundary model (K-8, K-9).

U-12  Identity issuance mechanics (Fabric Id, Node Id, registry
      identities) remain deferred (F10-OQ1/F10-FC8) and are outside
      this ADR's scope; locators may depend on issued identifiers
      existing without deciding issuance.

U-13  Wildcard/version-selector grammar semantics remain undelivered
      (IA-03-O1/O2 routed to a discovery query language that was
      never written as such; discovery-expression evaluation rules
      absent from evidence — K-26).
```

## 5.3 Assumed

```text
A-1   ASSUMPTION (informative-only provenance): the examples
      persona://core/Researcher@1.0, capability://workspace/Search@2.1,
      persona://node_id/core/Researcher@1.0, and the namespace forms
      workspace / org.finance / myorg/finance / myorg.finance.payroll
      illustrate problem space, not adopted grammar. Commission
      Addenda C/E explicitly state "informative only" / "no syntax
      is pre-selected". E-6

A-2   ASSUMPTION (inferred relationship): the IA-03 Reference concept
      and the RL-M reference model ({ContractType, RecordId}) are
      compatible readings of "reference" — IA-03 governs registry
      addressability forms while RL-M/PSU-002 govern relationship
      reference payloads. The compatibility is implied by PRR-01's
      disposition of the corpus but never formally reconciled.
      Provenance: inferred from prr-01-findings-v1.md §5-§15 and
      IA-03 §1.3. E-3 (labelled inference)

A-3   ASSUMPTION (inferred): "Category" in the implementation
      (K-17a, K-23) is a classification/taxonomy dimension rather
      than an identity component, consistent with ADR-0151 §10-11's
      ruling that the category:name@version rendering divergence is
      NOT an identity divergence. This package treats the ruling as
      settled and classifies category as an addressability-layer
      question — the classification itself is the working hypothesis
      ID-OBS-01 evaluation will test. E-1/E-5 (labelled inference)

A-4   ASSUMPTION (provenance-traceable): PSU-006/PSU-007 citations
      inside RR-05 (K-27) are taken at face value as accurate
      transcriptions; the underlying PSU records were not re-read
      for this package. Provenance: RR-05 §Evidence For Each Reading.
      E-3 (secondary citation)
```

---

# 6. ED-30 Residual Review

ED-30 (`.fugue/future/ED-30-registry-identity-addressability-resolution-semantics.md`)
was retired as a future concern by AD-PRR-01-01 §5 (PARTIALLY RESOLVED;
residue transferred to Identity / Addressability / Resolution ADR
scope). KQ-05 and RIA-10 were resolved by ADR-0151. This section
dispositions the remaining residue for ADR-ADDR-01: addressed here,
routed elsewhere, or remaining open.

## 6.1 Key Questions

```text
KQ-01  What is an identifier?
       STATUS: addressed by this ADR (AQ-1) on top of the ratified
       identity definition (K-6). The identifier/locator boundary
       is the commission's first mandatory question.

KQ-02  What is a locator?
       STATUS: addressed by this ADR (AQ-2; Addenda B, C, D, F, G).
       The locator schema debt (K-11) lands here by authority routing.

KQ-03  What is a discovery expression?
       STATUS: addressed by this ADR (AQ-3) within the discovery
       doctrine boundary (K-13, K-14, K-28): this ADR fixes what a
       discovery expression IS and how it is distinct from locator;
       evaluation mechanics remain discovery-layer (ADR-DISC-01).

KQ-04  How should those concepts interact?
       STATUS: addressed by this ADR (Addendum G layering model).

KQ-05  Can ownership participate in identity without coupling
       identity to topology?
       STATUS: CLOSED — resolved by ADR-0151 D-2/D-3
       (ownership by reference only; declared-tuple stability).
       Not reopened.
```

## 6.2 Investigation Areas

```text
RIA-01  Registry Artefact Identity (Persona, Perspective, Lens,
        Provider, Collection, Contract classes)
        STATUS: resolved at identity level by ADR-0151. Address-
        ability of those classes under the locator layer is in
        scope here; class-specific registry surfaces are not.

RIA-02  Identifier vs Locator — identity independent of physical,
        runtime or ownership location
        STATUS: addressed by this ADR (AQ-1). Doctrine already
        fixes the identity side (K-2, K-3, K-6); the locator side
        is the open half.

RIA-03  Identifier vs Discovery — whether expressions such as
        persona://planner and lattice://a/*/perspective/finance
        represent identity, discovery, traversal, or search
        STATUS: addressed by this ADR (AQ-3, Addendum G). The
        forms themselves are E-6 informative inputs; no grammar
        exists in evidence (K-26).

RIA-04  Taxonomy Ownership — family-owned vs shared vs delegated
        vs federated taxonomies
        STATUS: NOT an addressability question. Taxonomy doctrine
        is settled (TY-8; FM-7 families). The adjacent question
        this ADR does own is the namespace model (Addendum E) and
        the category/classification layer (ID-OBS-01). Any residual
        taxonomy-ownership question is out of scope; noted so the
        boundary is explicit.

RIA-05  Ownership-Aware Addressing — how ownership influences
        addresses (chorais://persona/planner; lattice://a/
        perspective/finance forms)
        STATUS: addressed by this ADR (Addenda D, E), under the
        ADR-0151 D-2 constraint that ownership participates by
        reference only, and the ADR-0142 D-4 constraint that
        location never defines ownership (K-2, K-3).

RIA-06  Nested Ownership — sub-lattices, nested ownership domains,
        hierarchical registries vs address structure and identity
        stability
        STATUS: identity-stability half resolved (ADR-0151 D-3);
        address-structure half addressed by this ADR (Addendum F);
        nested-ownership governance remains Families ADR scope
        (ED-29 residuals, PRR-01 §4).

RIA-07  Cross-Family References (Persona → Perspective;
        Perspective → Collection; Lens → Persona)
        STATUS: routed — reference semantics to Families ADR scope
        (PRR-01 §4 ED-29 residuals). This ADR contributes only the
        locator forms by which cross-family references are
        expressed; it does not decide cross-family reference
        semantics.

RIA-08  Resolution Responsibility (Registry Family / Federated
        Registry / Discovery Layer / Registry Entrypoint /
        Candidate Selection)
        STATUS: routed — ADR-RES-01 scope (PRR-01 §8 Resolution
        READY row). This ADR supplies the boundary input: the
        RegistryHub as addressability boundary (K-8) and the
        resolution output classes (K-9).

RIA-09  Contextual Resolution (local / mesh-wide / federated /
        contextual resolution without explicit ownership
        information)
        STATUS: routed — ADR-RES-01 scope. This ADR supplies the
        addressability-side constraints (local vs mesh locator
        models, Addenda C/D) and the fail-closed posture.

RIA-10  Identity Stability (family renaming, ownership migration,
        hierarchy reorganisation, registry evolution, sub-lattice
        reorganisation)
        STATUS: CLOSED — resolved by ADR-0151 D-3/D-4 (declared-
        tuple stability; loud typed failure + mandatory lineage
        bridge). Not reopened.
```

## 6.3 Boundary Note

ED-30's own Explicit Non-Scope excluded "URI Formats, URI Schemes,
Address Specifications" (ED-30 L515+; RR-04 L160-162). ADR-ADDR-01
Addendum A now explicitly commissions URI resolution semantics. The
commission governs (E-5); the boundary shift is authority-directed and
recorded here so the analysis package does not appear to reopen ED-30
unilaterally.

---

# 7. ID-OBS-01 Assessment

ID-OBS-01 (Classified Identity Rendering) was routed to ADR-ADDR-01 by
AD-ADR-ID-01-SUBMISSION-01 §12:

```text
Question: Should canonical registry-reference rendering be
          category:namespace/name@version
          while identity remains
          namespace/name@version?
```

This package provides assessment material only. **No disposition is
adopted.**

## 7.1 The Rendering Surfaces In Evidence

| # | Surface | Form | Layer hypothesis | Source |
|---|---|---|---|---|
| R-1 | Ratified identity | `namespace/name@version` | Identity | ADR-0151 §6 (E-2) |
| R-2 | Implementation canonical entry-identity string | `category:name@version` | Classified rendering of identity within a category registry | core_identity.py L88-91 (E-1) |
| R-3 | Namespace-qualified plugin identity | `namespace.name@version` (qualified) / `name@version` | Identity rendering within a namespace family | plugin_identity_contract.py §6.2-§6.3 (E-1) |
| R-4 | Composed registry object address | `namespace.plugin-name.registration-name@version` | Address/locator-form rendering within a namespace family | plugin_identity_contract.py L151-169 (E-1) |
| R-5 | Registry key forms | `name@version` within a category registry | Object-registry key | base_registry.py get L294+ (E-1) |
| R-6 | Scheme locator forms | `abyss://ns/folders/type/name@vN` | Locator (scheme grammar) | natos/abyss.py L418-499 (E-1) |
| R-7 | Resolver prefix forms | `path:` `workspace:` `plugin:` `stdlib:` | Locator (reference-class dispatch) | cognition/registry/resolve.py L297+ (E-1) |
| R-8 | Federation metadata URIs | `chorais://registry/local` | Metadata naming (not a runtime resolver) | registry_federation_readiness_contract.py L179-187 (E-1) |
| R-9 | Fully-qualified reference forms | `local/perspective/finance`; `lattice-a/perspective/customer/finance` | Reference (IA-03 §3.3) | IA-03 L200-218 (E-3) |
| R-10 | Discovery-expression forms | `lattice://a/*/perspective/finance` | Discovery expression (no grammar exists) | ED-30 RIA-03 L288-291 (E-6) |

## 7.2 Raw Observations Bearing On The Question

```text
O-1   The ratified identity tuple is {namespace, name, version}
      (R-1). Category is NOT an identity component under adopted
      doctrine.

O-2   The implementation nevertheless renders category:name@version
      as its canonical entry-identity string (R-2). AD-ADR-ID-01-
      SUBMISSION-01 §10-11 ruled this NOT an identity divergence:
      it concerns "Addressability, Locatability, Reference
      Rendering and not Identity Semantics", because namespace
      participates in identity via the contract payload (K-24).
      The ruling is settled; only the rendering question remains.

O-3   The implementation carries category and namespace as distinct
      RegistryEntry fields (K-23). Category selects the registry
      family surface (BaseCategoryRegistry per category); namespace
      scopes identity within it. They are architecturally distinct
      dimensions in the implementation.

O-4   The identity contract payload includes namespace (K-24) but
      the contract is per-category (build_identity_contract takes
      category as input). Category functions as the selection
      context of the identity contract, not a payload component.

O-5   IA-03's four-concept model already predicts this shape: an
      Address/Reference form may carry qualification beyond identity
      (K-7, R-9) without the qualification becoming identity.

O-6   PSU-007.1's four reference classes (K-27) imply multiple
      renderings of one identity can coexist with different
      resolution semantics — supporting the possibility that
      category:namespace/name@version and namespace/name@version
      are different reference classes over one identity.

O-7   The evaluation is commissioned to occur within the Addendum G
      layering analysis: the candidate layers are Identity
      (namespace/name@version), Classified Reference
      (category:namespace/name@version), Locator
      (scheme://authority/path), Discovery Expression (query/filter
      form). ID-OBS-01's question — whether the canonical
      registry-reference rendering is the classified form while
      identity remains namespace/name@version — is exactly the
      "which layers are renderings" determination (U-8).

O-8   Constraint: whichever way the layering resolves, identity
      remains namespace/name@version (ADR-0151 §8 SHALL NOT) and
      conformance is semantic, never syntactic (ADR-0151 D-8; CON-2).
      Any rendering determination therefore cannot bind conformance
      to a syntactic form.
```

---

# 8. Related ADRs

```text
ADR-0151  Registry Identity Model — DEPENDS-ON (ratified identity;
          SHALL NOT be reopened; D-2/D-3/D-4/D-7/D-8 constrain every
          addressability determination)
ADR-0142  Distributed Fabric Foundations — SUPPORTS (D-4 location =
          operational locator; Fabric Id / Node Id identity
          constructs; issuance deferred)
ADR-0143  Node And Mesh Membership Model — SUPPORTS (node identity
          vs membership vs participation vs authority; mesh
          addressing input for Addendum D)
ADR-0144  Placement Policy Framework — SUPPORTS (placement consumes
          the addressability invariant; execution location is
          operational)
ADR-0126  Discovery Model — SUPPORTS (discovery = candidate
          construction; discovery expressions live downstream;
          results are reference-based candidate sets)
ADR-0099  Common Resolution Vocabulary — SUPPORTS (discovery vs
          resolution term boundaries)
ADR-0096  Deterministic Selection & Identity Freeze — SUPPORTS
          (freeze binds execution to identity layer)
ADR-0097  RegistryHub Architectural Role — SUPPORTS (RegistryHub as
          addressability boundary context)
ADR-0100  Architectural Identity Model — SUPPORTS (identity grammar
          predecessor; ADR-0151 dependency)
ADR-0119  Relationship Vocabulary — SUPPORTS (RL-M reference model
          context)
ADR-0140  Canonical Lattice Object Schema — SUPPORTS (IR-2/IR-7:
          identifier presence without resolution semantics;
          serialisation never mints identity)
ADR-0135  Bridge Lattice Pattern — SUPPORTS (bridge estates as
          instances of the one fabric concept; sub-lattice context
          for Addendum F)
ADR-0133  Visibility Model — SUPPORTS (visibility ≠ discoverability
          context)
```

Conflicts: none identified. Supersessions: none — this ADR does not
supersede any ratified ADR; it occupies the locator-schema space left
undelivered by IA-09 (K-11) and the concept boundary left open by
RR-05 (K-1).

---

# 9. Dependencies

```text
D-1  ADR-0151 identity definition — hard dependency; identity is
     fixed input
D-2  FR-CAN-1 canonical failure registry — locator failure model
     must classify into FF-1..FF-10 (Addendum B)
D-3  OC-01B fail-closed posture — ambiguity and boundary violations
     fail closed
D-4  FED-4 / DIS-5 — cross-boundary locators may not imply authority
     transfer
D-5  CON-2 / D-8 — semantic conformance; no syntactic binding
D-6  Downstream consumers: ADR-RES-01 (Resolution — consumes locator
     failure model and boundary), ADR-DISC-01 (Discovery — consumes
     discovery-expression boundary), ADR-FED-01 (Federation —
     consumes mesh addressability), RegistryHub alignment and Lattice
     Stage 2 (CRI-LT-1 Stage 1 addressability evidence)
```

---

# 10. Blocked By

```text
B-1  Nothing blocks discovery or analysis. Ratification-blockers for
     the draft: none identified — all mandatory inputs are ratified
     or routed with authority direction.

Note (not a blocker): identity issuance mechanics (F10-OQ1/F10-FC8)
remain deferred. Locators may reference issued identifiers (Fabric Id,
Node Id) without deciding issuance; if issuance later changes the
denotation of those identifiers, locator grammar may require revision
— recorded as a risk for the analysis package.
```

---

# 11. Governance References

Consumed by reference only; cited, never restated as new authority.

```text
G-1   ADR-ADDR-01-COMMISSION-01 (E-5) — mandate, AQ-1..6, Addenda
      A–H, constraints §8, AC-ADDR-1..14
      .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
      AUTHORITY-ADR-ADDR-01-COMMISSION-01.md
G-2   AD-ADR-ID-01-SUBMISSION-01 (E-5) — §6-§9 identity adoption;
      §10-§12 conformance divergence ruling + ID-OBS-01 routing
      programme-history/AUTHORITY-AD-ADR-ID-01-SUBMISSION-01.md
G-3   AD-PRR-01-01 (E-5) — ED-30 residue routing (§5); CRI-1
      adopted position (§2: authority local, visibility federates,
      resolution consults authority, trust local)
G-4   AD-RA-FED-5-CLOSURE-01 (E-5) — adopted federation doctrine
      (WF-FED1..3, WF-DIS1..3, WF-CON1..3, WF-TR1..3, RF-1/RF-2,
      integrated federation flow §10)
G-5   AD-RA-ADR-1-SUBMISSION-01 / AD-RA-ADR-1-CLOSURE-01 (E-5) —
      catalogue adoption; wave structure
G-6   ACA-07 D-6 (E-3, historical) — locator ownership assignment
      to IA-09; preserved boundaries of IA-02/IA-03/IA-04
G-7   PRR-01 Findings (E-3) — §5 A-1 (IA-09 assessment; locator
      schemas OPEN → Addressability ADR); §8 Stream D (Addressability
      READY; scope notes); §15 disposition table
G-8   RA-FED:5 Session Records / D-14..D-17 (E-4, via closure
      determination) — discovery chain, convergence, trust doctrine
```

---

# 12. Evidence References

Ready for classification by ADR-Analyse.

```text
E-1  chorais/chorais/core_identity.py L88-91 (canonical entry
     identity string), L94-100 (split_name_and_version), L122-138
     (identity contract payload)
E-1  chorais/chorais/registry_entry_boundary_adapter.py L64-68
     (RegistryEntry fields, namespace vocabulary), L442-448
     (namespace alias normalisation)
E-1  chorais/chorais/registry/base_registry.py L144-148 (version
     variants), L212-229 (default namespace), L294-298 (identity-
     keyed get)
E-1  chorais/chorais/registry_errors.py L4-32 (typed per-family
     registry errors)
E-1  chorais/chorais/execution/plugin_identity_contract.py L151-169
     (composed_registry_object_address), L179-205 (resolve_shorthand),
     §6.2-§6.5 (identity contract), §8 (freeze/replay)
E-1  chorais/chorais/natos/abyss.py L418 (parse_abyss_ref), L473
     (build_abyss_ref)
E-1  chorais/cognition/registry/resolve.py L297+ (resolve_reference
     prefix dispatch)
E-1  chorais/chorais/execution/registry_federation_readiness_contract.py
     L179-187 (source_uri metadata)
E-1  chorais/tests/unit/test_ecoscore_plugin_substrate.py L79-83,
     L153-159, L192-197 (composed-address, shorthand, namespace-
     family tests)
E-1  chorais/tests/dark/test_ecoscore_plugin_substrate_dark.py
     L67-73 (unresolvable shorthand fails loudly)
E-2  docs/adr/ADR-0151-registry-identity-model.md (identity doctrine)
E-2  docs/adr/ADR-0142-distributed-fabric-foundations.md §Decision
     D-4 (L670-738)
E-2  docs/adr/ADR-0143-node-and-mesh-membership-model.md §Decision
     D-1 (L368-443)
E-2  docs/adr/ADR-0126-discovery-model.md (Determination 1, 3;
     pipeline)
E-2  docs/adr/ADR-0099-common-resolution-vocabulary.md (VT-6
     definitions 1-3, 11)
E-2  docs/adr/ADR-0144-placement-policy-framework.md D-1
     (addressability invariant consumed by placement)
E-3  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
     registry-reconciliation-04-uri-expansion-analysis.md (RR-04)
E-3  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
     registry-reconciliation-05-identity-locator-discovery.md (RR-05)
E-3  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
     implementation-architecture/IA-03-addressability-and-resolution-
     contract.md
E-3  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
     implementation-architecture/IA-09-registry-federation-and-mesh-
     resolution-contract.md §1 (principles), §3.2 (locator ownership
     annotation), Findings IA-09.1-16
E-3  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
     implementation-architecture/IA-02-reference-contract.md
     (reference structure — secondary; via RR-05 citations)
E-3  .fugue/future/ED-30-registry-identity-addressability-resolution-
     semantics.md (RIA-01..10 L250-456; KQ-01..05 L460-491;
     boundaries L493-511)
E-3  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md
     (§5 A-1; §8 Stream D; §15 table)
E-3  .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md
     (ADR-ADDR-01 entry L260-340)
E-5  .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
     AUTHORITY-ADR-ADDR-01-COMMISSION-01.md
E-5  .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
     AUTHORITY-AD-ADR-ID-01-SUBMISSION-01.md
E-5  .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
     AUTHORITY-AD-PRR-01-01 (reconciliation ruling record)
E-5  .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
     AUTHORITY-AD-RA-FED-5-CLOSURE-01.md
E-6  Commission Addenda C/D/E/F example forms (persona://core/
     Researcher@1.0; capability://workspace/Search@2.1;
     persona://node_id/core/Researcher@1.0; namespace forms;
     lens://myorg-lattice/finance-lattice/account)
E-6  ED-30 RIA-03/RIA-05 example forms (persona://planner;
     lattice://a/*/perspective/finance; chorais://persona/planner)
```

---

# 13. Sources Examined

```text
Read in full or in targeted sections:
  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
    registry-reconciliation-04-uri-expansion-analysis.md
  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
    registry-reconciliation-05-identity-locator-discovery.md
  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
    implementation-architecture/
    IA-03-addressability-and-resolution-contract.md
  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
    implementation-architecture/
    IA-09-registry-federation-and-mesh-resolution-contract.md
    (§1, §3, §Findings, §Open Questions)
  .fugue/future/ED-30-registry-identity-addressability-resolution-
    semantics.md (L250-515)
  docs/adr/ADR-0151-registry-identity-model.md (prior session; full)
  docs/adr/ADR-0142-distributed-fabric-foundations.md (§Decision D-4)
  docs/adr/ADR-0143-node-and-mesh-membership-model.md (§Decision D-1)
  docs/adr/ADR-0126-discovery-model.md (header, Determinations 1/3)
  docs/adr/ADR-0099-common-resolution-vocabulary.md (full)
  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md
    (targeted sections)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md
    (ADR-ADDR-01 entry)
  .fugue/work/adr-candidates/CAND-0151-registry-identity-model-
    discovery-package.md (format precedent)

Code searches (E-1):
  chorais/chorais/**/*.py — `locator` (0 matches);
    `persona://|capability://|lens://|scena://` (0 matches);
    `://` in registry code (0 matches);
    `canonical_entry_identity|contract_type|ContractType`,
    `record_id|contract_type` (verified surfaces);
    `composed_registry_object_address|resolve_shorthand|
    resolve_reference` (14 matches, verified)
  chorais/chorais/natos/abyss.py — parse_abyss_ref / build_abyss_ref
  chorais/chorais/execution/registry_federation_readiness_contract.py
    — source_uri metadata
  chorais/chorais/registry_errors.py — typed error classes

Searched and NOT found (absence recorded):
  Any ratified locator grammar or locator schema ADR (docs/adr/ and
    corpus) — none exists
  Any wildcard/discovery-expression grammar in code or doctrine —
    none exists (corroborates RR-04 K-26)
  "locator" token in the chorais/chorais package — zero matches
  RegistryHub federation locator schemas delivered inside IA-09 —
    never delivered (ACA-07 D-6 assignment stands unexecuted)
```

---

# 14. Interim Determinations

No position is adopted on any commission question. The package records
only the discovery state:

```text
The layered model (Identity / Locator / Discovery Expression) is the
evidence-backed reading awaiting formal boundary ratification.

The locator schema space is unratified and owned by this ADR by
authority routing (ACA-07 D-6 → IA-09 → PRR-01 → ADR-ADDR-01).

Identity is settled and closed (ADR-0151); category vs namespace
rendering is an addressability-layer question (ID-OBS-01).

Every commission mandatory question (AQ-1..6) and addendum (A–H) has
sufficient evidence to proceed to analysis.

No doctrine conflict was found between ratified ADRs, adopted
programme doctrine, and the reconciliation corpus on addressability.
```

---

# 15. Authority Observation

A distinction repeats across every source examined: the ratified
doctrine consistently separates *what a thing is* from *how it is
reached* and *how a class of things is found* — identity, locator,
discovery expression — while the formal boundary between those layers
was never ratified anywhere in the corpus. The implementation
meanwhile coexists at least four rendering surfaces over one identity
without contradiction, which is consistent with — and only with — a
layered reading.

No final position is adopted.

---

END OF DISCOVERY PACKAGE

Status: SUBMITTED
