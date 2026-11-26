# ADR-0152: Registry Addressability Model

**Status:** Accepted — AD-ADR-ADDR-01-SUBMISSION-01 (2026-11-25; AC-ADDR-1..14 all SATISFIED; O-4 Authority-Anchored Layered Addressability ADOPTED; ID-OBS-01 RESOLVED; Fabric Scope Clarification ADOPTED; Addressability Model ESTABLISHED)
**Date:** 2026-11-25
**Category:** Registry Architecture — Addressability
**Depends On:** ADR-0151 Registry Identity Model · ADR-0142 Distributed Fabric Foundations · ADR-0143 Node And Mesh Membership Model · ADR-0126 Discovery Model · ADR-0099 Common Resolution Vocabulary · ADR-0097 RegistryHub Architectural Role
**Blocks:** None
**Supersedes:** None (closes the ED-30 addressability residue, the RR-05 locator boundary gap, the IA-09 locator-schema debt (ACA-07 D-6, never delivered) and ID-OBS-01, without amending settled doctrine)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-ADDR-01-COMMISSION-01 with Addenda A–H (Authority: Tech Lead)
**Ratification:** AD-ADR-ADDR-01-SUBMISSION-01 — Authority Determination "Registry Addressability Model Submission Review" (Tech Lead, 2026-11-25): disposition ACCEPTED; promoted from candidate CAND-0152. O-4 adopted as standing architecture; ID-OBS-01 RESOLVED (classified form = reference-layer rendering; identity unchanged); Fabric Scope Clarification adopted (Fabric Scope ≠ Authority Designation); no specific global locator grammar adopted by the act.

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-ADDR-01-COMMISSION-01 with Addenda A–H (Authority: Tech Lead)
- Source Refs:
  - Context Package: `.fugue/work/adr-candidates/CAND-0152-registry-addressability-model-discovery-package.md` (D-ADDR-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0152-registry-addressability-model-analysis-package.md` (D-ADDR-2)
  - Fixed input: `docs/adr/ADR-0151-registry-identity-model.md` (identity = `{namespace, name, version}`; canonical `namespace/name@version`)
  - Ratified doctrine: ADR-0142 (D-4: locations have no semantic standing); ADR-0143 (D-1: membership ≠ authority ≠ placement); ADR-0126 (candidate construction); ADR-0099 (resolution vocabulary); ADR-0097 (RegistryHub role)
  - Federation doctrine (RA-FED:5 closure, AD-RA-FED-5-CLOSURE-01): FED-1, FED-4, DIS-5, DIS-8, CON-2, TR-2, TR-LAYER-1, INV-2, INV-4
  - Failure posture: FR-CAN-1 Canonical Failure Registry (FF-1..FF-10); OC-01B (fail closed)
  - Routed residuals: ED-30 addressability residue; IA-09 locator-schema debt; RR-04, RR-05 layered reading; ID-OBS-01 (routed by AD-ADR-ID-01-SUBMISSION-01 §12)
  - Disposition: AD-ADR-ADDR-01-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-ADDR-01-SUBMISSION-01.md`)
- Disposition Authority: external

**Evidence classes used in this ADR:**

```text
E-1  implementation evidence (conformance posture, never justification)
E-2  measured evidence
E-3  ratified doctrine (docs/adr/ and adopted programme determinations)
E-4  experienced judgement (declared where used)
E-5  authority determinations
E-6  informative/illustrative material (never evidence)
```

---

## Status

Accepted (Ratified) — AD-ADR-ADDR-01-SUBMISSION-01, 2026-11-25.

This ADR was produced by the commissioned sequence
Discover → Analyse → Draft (ADR-ADDR-01-COMMISSION-01 §7/§10),
submitted as D-ADDR-1/D-ADDR-2/D-ADDR-3, reviewed and ACCEPTED by
AD-ADR-ADDR-01-SUBMISSION-01. All fourteen acceptance criteria
(AC-ADDR-1..AC-ADDR-14) were determined SATISFIED. The Authority
adopted O-4 Authority-Anchored Layered Addressability as standing
architecture, RESOLVED ID-OBS-01 by adopting the recommended
determination (the classified form is a reference-layer rendering;
identity remains `namespace/name@version`), and adopted the
Fabric Scope Clarification (§14 of the determination): Fabric Scope
may participate in locator construction as locator context, locator
scope or operational boundary, but is never authority, authority
source or authority grant — where both are present, Fabric Scope
constrains context while Authority Designation determines authority
(incorporated at determination D-F). No specific global locator
grammar is adopted by the ratifying act. No doctrine is reopened and
no implementation is authorised by this ADR.

---

## Context

Registry identity is ratified and fixed. `ADR-0151` establishes
identity as the tuple `{namespace, name, version}`, canonically
rendered `namespace/name@version`, immutable after admission,
location-independent, and never crossing federation boundaries
unchanged in meaning. Namespace is an identity-scoping component
that confers no authority. This ADR treats that doctrine as a fixed
input and does not amend it.

What is not ratified is everything that makes an identity *usable*:
how a declared artefact is addressed, located, referenced and
distinguished from a discovery query. The evidence base for that
gap:

- The corpus has long attested a layered reading — identity,
  locator, discovery expression as distinct concerns — without ever
  ratifying the formal boundary between them (RR-05; the ED-30
  addressability residue). IA-09 §3.2 was assigned Locator Schemas
  and never delivered; the Programme Reconciliation Review ruled
  the residue OPEN and routed it to this ADR (AD-PRR-01-01).
- The prior internal contract IA-03
  (`implementation-architecture/IA-03-addressability-and-resolution-contract.md`)
  operated a four-concept model (Record / Reference / Address /
  Discovery Expression) with deterministic references, fail-closed
  resolution outputs and a registry addressability boundary — strong
  disciplines whose node/topology vocabulary predates and is
  superseded by the adopted federation doctrine (FED-1).
- The live implementation (Chorais RegistryHub, Python) already
  exercises four coexisting addressing surfaces without doctrine:
  a composed address `namespace.plugin.name@version`
  (`chorais/plugin_identity_contract.py` L151-169); loud typed
  shorthand resolution (`plugin_identity_contract.py` L179-205); an
  `abyss://` grammar (`chorais/natos/abyss.py` L418/L473); prefix
  dispatch over `path:/workspace:/plugin:/stdlib:`
  (`chorais/cognition/registry/resolve.py` L297); federation
  metadata URIs (`chorais/registry_federation_readiness_contract.py`
  L179-187 — cross-boundary addressing exists in practice); and a
  closed namespace vocabulary with alias normalisation
  (`chorais/registry_entry_boundary_adapter.py` L64-68). Object
  registries perform `name@version` lookup with semver-compatible
  variants (`chorais/registry/base_registry.py` L294+) and raise
  typed per-family errors (`chorais/registry/registry_errors.py`).
  No `locator` token, no `persona://` scheme and no wildcard grammar
  exist anywhere in the implementation.
- The submission review of the identity ADR determined the
  divergence between doctrinal identity (`namespace/name@version`)
  and the implementation's canonical entry string
  (`category:name@version`, `chorais/core_identity.py` L88-91) to be
  an addressability/rendering divergence, not an identity one, and
  routed the Classified Identity Rendering question to this ADR as
  ID-OBS-01 (AD-ADR-ID-01-SUBMISSION-01 §10-12).

Commissioned questions this ADR must answer (AQ-1..AQ-6), extended
by Addenda A–H: identifier vs locator; what constitutes a locator;
the discovery-expression relationship; reference rendering (with
explicit determination of ID-OBS-01); federated addressability; and
implementation neutrality — plus URI resolution semantics, the
locator failure model, the namespace model, local and mesh
addressability, sub-lattice addressability, and the addressability
layer model.

Constraints binding this ADR (commission §8): it does not redefine
identity, does not define transport protocols, does not authorise
implementation, and remains consistent with ADR-0151, CON-2, FED-4
and TR-LAYER-1.

---

## Problem Statement

Identity is ratified but addressability is not. Without a decided
model, four surfaces coexist in the implementation with no doctrine
saying which are architectural, which are renderings, which are
operational and which are discovery constructs; cross-boundary
addressing already happens (federation metadata URIs) with no
doctrine of what crossing an authority boundary by locator means;
failure handling is ad hoc per surface with no classification into
the canonical failure registry; and every downstream decision —
resolution regimes, discovery grammar, federation exchange, mesh
participation — must re-derive its own answer. The specific open
questions:

- What distinguishes an identifier from a locator (AQ-1)?
- What constitutes a registry locator (AQ-2) — and what is its
  architectural anchor: node, domain, or authority?
- How are addressability and discovery related and distinct (AQ-3)?
- Which reference rendering is canonical, and is the classified form
  `category:namespace/name@version` a rendering or an identity
  change (AQ-4; ID-OBS-01)?
- How do locators behave across visibility, discovery and resolution
  boundaries (AQ-5), including sub-lattice (bridge) addressing?
- Can the model survive Python, Go, different storage models and
  federated topologies (AQ-6)?

Left undecided, this gap blocks ADR-RES-01 (resolution consumes the
locator failure model), ADR-DISC-01 (discovery consumes the
discovery-expression boundary), ADR-FED-01 (federation consumes mesh
addressability), RegistryHub alignment and Lattice Stage 2.

---

## Decision Drivers

```text
D-1  Identity is fixed doctrine. ADR-0151's tuple and canonical
     form are inputs, not options. Category must never enter the
     identity tuple.
D-2  Locations have no semantic standing. ADR-0142 D-4: a location
     is an operational locator and never defines ownership,
     authority, trust or visibility. Placement independence is
     ratified (addressable by identity regardless of placement).
D-3  Membership is not authority. ADR-0143 D-1: membership ≠
     authority ≠ placement. Authority cannot flow from topology.
D-4  Authority Domains are the federation participants (FED-1) and
     the authority boundary is the federation boundary (FED-4).
     Cross-boundary addressing must therefore designate authority,
     not topology.
D-5  Visibility federates; resolution consults authority (DIS-5;
     CRI-1 adopted position in AD-PRR-01-01 §2). Addressing another
     domain is routine; addressing does not transfer authority.
D-6  Equivalent understanding is the convergence model (CON-2):
     semantic equivalence across differing representations is the
     conformance target; representation diversity is tolerated.
D-7  Trust is layered (TR-LAYER-1) and local (TR-3): locators may
     carry provenance context and authority designations, never
     trust outcomes or authority grants.
D-8  Failures are typed and fail closed (OC-01B), classified into
     the canonical registry FR-CAN-1 (FF-1..FF-10). No new failure
     classes may be invented.
D-9  The layered reading (identity / locator / discovery expression)
     is the most-attested unresolved structure in the corpus
     (RR-05; IA-03; ED-30) and is this ADR's owned gap.
D-10 Deterministic references persist; discovery expressions and
     locators do not (IA-03 §2.5/§9.4 discipline, corpus-standing).
D-11 Attested routing mechanisms exist (abyss grammar, prefix
     dispatch, metadata URIs): reference-class routing is an
     evidenced locator concern, not invention (E-1).
D-12 No grammar may be pre-selected where the commission defers it:
     namespace syntax, scheme vocabularies and discovery-expression
     grammar are deferred; the model fixes roles and constraints.
```

---

## Options Considered

Four credible whole-model options were generated and evaluated
against twelve constraints (C-1..C-12: identity fixed; ownership
never in identity; location no semantic standing; explicit
authority designation for boundary crossing; no authority transfer
by addressing; semantic-equivalence conformance; failure
classification; deterministic-reference persistence; cardinality
discipline; provenance-not-trust; membership-vocabulary
compatibility; no namespace syntax pre-selected). Full evaluations
are in D-ADDR-2 §3.

### Option O-1 — Status Quo: No Locator Layer Ratified

Nothing ratified; surfaces remain implementation-defined. Vacuously
satisfies the identity-side constraints but fails the boundary,
failure-classification and boundary-crossing constraints in
substance: cross-boundary addressing already occurs with no doctrine
of what crossing means, and failure handling stays per-surface ad
hoc. Leaves the owned gap open indefinitely and blocks the Wave 1
dependency chain.

### Option O-2 — IA-03 Revival: Reference/Address Model, Locator Term Retired

Ratify IA-03's four-concept model verbatim: references are fully
qualified deterministic identity expressions, addresses are
human-readable lookup forms, discovery expressions remain
discovery-owned, RegistryHub is the addressability boundary, and
"locator" is retired as a term. Gains a complete prior model with
strong failure and persistence discipline; but collides with
ADR-0142's ratified "operational locator" vocabulary, imports
pre-FED-1 node topology vocabulary already superseded by FED-1, has
no home for the three attested scheme-routing mechanisms, and
pressures syntactic conformance unless its reference forms are
framed as renderings.

### Option O-3 — Node-Anchored Mesh Locators

A locator grammar in which node identifiers appear in canonical
forms (`persona://node_id/core/Researcher@1.0`); authority derived
from node membership. Gains simple concrete addressing for physical
topologies; but gives location semantic standing in the canonical
form (contra ADR-0142 D-4), encodes authority into membership
(contra ADR-0143 D-1, FED-1), binds canonical grammar to unratified
identifier issuance (F10-OQ1/F10-FC8), and contradicts placement
independence.

### Option O-4 — Authority-Anchored Layered Addressability (RECOMMENDED)

A four-layer model (detailed in Decision) in which identity,
reference (with renderings), locator and discovery expression each
have a determined role; the locator's architectural anchor is the
authority designation; node and topology context survive only as
optional operational refinement. Every constraint is satisfied, the
strengths of each rejected alternative are absorbed (IA-03's
disciplines; node references as operational refinement), and the
implementation's four coexisting surfaces gain a doctrine home.

---

## Decision

**Adopted: Option O-4 — Authority-Anchored Layered Addressability**
(AD-ADR-ADDR-01-SUBMISSION-01 §5). The determinations below are
standing architecture.

### D-A. The Four-Layer Addressability Model (Addendum G)

```text
L1 IDENTITY (architectural)
   namespace/name@version — ratified, fixed (ADR-0151). The sole
   semantic conformance target: equivalence of understanding is
   evaluated against identity, never against a surface form.

L2 REFERENCE (architectural)
   The deterministic, persistable expression of identity in
   context. References resolve to zero or one artefact. The layer
   admits RENDERINGS — context-dependent surface forms over one
   identity — including the CLASSIFIED REFERENCE rendering
   (D-B). Rendering diversity is permitted; semantic equivalence
   is mandatory.

L3 LOCATOR (architectural)
   The operational construct that says where/how an identity is
   currently reachable:
     reference-class routing (scheme or equivalent)
     + authority designation (WHICH authority domain)
     + identity path (namespace/name@version or an L2-equivalent
       rendering)
     + optional operational context (node, placement, topology)
       as non-semantic refinement, never required for
       well-formedness.
   The authority designation is the architectural anchor (FED-1/
   FED-4). Locations and nodes carry NO semantic standing.
   Locators are operational and mutable by nature; they are never
   persisted where deterministic references are required.

L4 DISCOVERY EXPRESSION (discovery-layer construct)
   Query/filter/expansion forms evaluated to 0..n candidates.
   Owned by the discovery layer; this ADR fixes only the boundary:
   never persisted as references, never embedded in locators as
   identity, never mistaken for a locator.
```

Which layers are what (Addendum G): L1 and L2 (including the
classified rendering) are architectural; renderings are surface
expressions of L2, not separate layers; L3 is the locator layer; L4
is a discovery construct, not an addressability layer.

### D-B. ID-OBS-01 — Classified Identity Rendering (RESOLVED by AD-ADR-ADDR-01-SUBMISSION-01 §8)

```text
Determination (adopted):
  The classified form is a REFERENCE-LAYER RENDERING (an L2
  classified reference), not identity and not a locator.

  - Identity remains namespace/name@version. Category never
    enters the identity tuple (D-1).
  - Category is a CLASSIFICATION/SELECTION dimension: it selects
    the registry surface within which the identity is exercised.
    It is architecturally distinct from namespace (implementation:
    RegistryEntry carries category and namespace as distinct
    fields; the identity contract is per-category with namespace
    in the payload — E-1).
  - Canonical registry-reference rendering:
    category:namespace/name@version is SUPPORTED for
    registry-reference surfaces. It matches the live canonical
    entry-identity surface (core_identity.py L88-91), the
    submission-review ruling located the divergence in rendering
    rather than identity, and multiple reference renderings over
    one identity are doctrinally expected.
  - The unclassified rendering namespace/name@version remains the
    canonical IDENTITY rendering and the semantic conformance
    target.

  Alternative renderings (dotted qualified form, composed address,
  path form) are permitted contextual renderings at L2/L3 under
  the same semantic-equivalence rule; none is elevated to
  canonical, none is retired.
```

### D-C. Identifier vs Locator (AQ-1)

```text
Identifier (identity)  WHAT the thing is. Immutable after
                       admission; survives reorganisation; never
                       crosses federation boundaries. Carries no
                       location, no reachability, no authority
                       designation.
Locator                WHERE/HOW the thing is currently reachable.
                       Operational; mutable by nature; carries
                       authority designation and reference-class
                       routing; has NO semantic standing; never
                       persisted where deterministic references
                       are required.
```

Supporting tests: reorganisation does not create new identity but
does change reachability — so the locator must be re-derivable after
reorganisation without identity change; identity never crosses
federation boundaries but addressing another domain is routine — so
the thing that crosses is the locator, carrying a designation.
Request/shorthand forms are neither identity nor locator; they are
resolution inputs rendered at L2, loud-failing when unresolvable.

### D-D. Locator Structure and URI Resolution Semantics (AQ-2; Addendum A)

A locator consists of reference-class routing, authority
designation, identity path and optional operational context (D-A,
L3). It is not identity, not a reference, not a discovery
expression, and not an authority grant — a designation references
authority; it never confers it.

```text
URI authority interpretation:
  The URI authority component designates the Authority Domain
  whose declared state is addressed. It is a reference to
  authority, never a grant. When absent, the URI addresses the
  local resolution context.

Context establishment:
  Resolution context = the resolving domain's local authority
  context plus any explicit authority designation carried by the
  locator. Context is never derived from namespace (namespaces
  confer no authority), never from node placement, and never from
  scheme alone (schemes route reference class).

Resolution procedure (identity-first):
  1. Parse reference class (scheme/prefix).
  2. Extract authority designation (explicit or local).
  3. Extract identity from the path component.
  4. Consult the designated authority for the identity.
  5. Outcomes classify per the failure model (D-H) or produce a
     deterministic reference whose resolution continues under
     INV-4 / TR-LAYER-1 (authority trust, then use trust).

Scope constraint:
  A locator may not cross an authority boundary without explicit
  authority designation; absent designation = local resolution
  only. A locally designated locator addressing a non-local
  resource is an authority boundary violation (fail closed).
  Discovery can widen candidate SOURCES; resolution cannot widen
  authority SCOPE — visibility federates, resolution consults
  authority.
```

Scheme vocabularies and transport grammar are NOT fixed here;
schemes route reference class, and enumeration is adoption/
alignment work.

### D-E. Local Addressability (Addendum C)

Inside a single authority domain, locators address the local
domain's registry surfaces through reference-class routing (the
prefix dispatch and abyss grammar are live local instances — conformance
posture, not doctrine mandate). The identity path is
`namespace/name@version` or an equivalent rendering. Resolution
produces a deterministic reference or a typed failure. Version
lookup semantics (semver-compatible variant matching) are RESOLUTION
concerns (ADR-RES-01 scope); this ADR fixes only that Version Not
Found is a typed FF-4-classified failure, never a silent success at
a different identity. Informative example forms (E-6):
`persona://core/Researcher@1.0`, `capability://workspace/Search@2.1`
— these do not constitute adopted grammar.

### D-F. Mesh Addressability and Sub-Lattice Addressability (Addenda D, F; Fabric Scope Clarification adopted)

```text
Is node identity architectural?    NO — locational/operational.
Is node identity locational?       YES — node ids may appear as
                                   operational locator refinement
                                   (debugging, placement tooling),
                                   never as the canonical anchor.
Is domain identity sufficient?     YES for canonical forms — the
                                   authority designation is the
                                   architectural locator anchor.
Do nodes appear in canonical       NO — canonical forms carry
locator forms?                     authority designation + identity
                                   path; node context is optional
                                   operational refinement outside
                                   the canonical form.

Sub-lattice addressing:
  Fabric (lattice instance) identity participates at the LOCATOR
  layer only, as the SCOPE of the authority designation when
  addressing across fabric instances (bridge context):
    fabric scope → authority designation → identity path.
  Within one fabric instance, fabric scope is implicit (local
  context).

  Fabric Scope Clarification (adopted,
  AD-ADR-ADDR-01-SUBMISSION-01 §14):
    Fabric Scope ≠ Authority Designation.
    Fabric Scope may participate in locator construction as
    LOCATOR CONTEXT, LOCATOR SCOPE or OPERATIONAL BOUNDARY;
    Fabric Scope is NEVER authority, authority source or
    authority grant. Authority continues to derive from
    Authority Domains under FED-1/FED-4 — never from fabric
    placement, fabric identity, bridge participation, lattice
    membership or topology. Where both are present, Fabric
    Scope constrains context; Authority Designation determines
    authority.

  Lattice identity is context, never source: authority derives
  from domain governance, never from lattice position.
  Informative decompositions (E-6):
    lens://myorg-lattice/finance-lattice/account
      → class routing + fabric-scoped designation + identity path
    persona://research-lattice/core/Researcher@1.0
      → class routing + fabric-scoped designation + identity
```

### D-G. Namespace Model (Addendum E)

```text
Namespace meaning:     identity-scoping component (ADR-0151);
                       closed or open vocabulary is per-domain
                       configuration (conformance posture, not
                       doctrine mandate).
Namespace ownership:   participates by reference only; the
                       namespace string NEVER encodes ownership.
Namespace delegation:  delegation is an AUTHORITY ACT (a
                       governance instrument recorded in lineage/
                       provenance), never implied by namespace
                       syntax. A hierarchical namespace string
                       delegates nothing to its apparent parents.
Namespace hierarchy:   hierarchical notation is a KEY CONVENTION
                       inside the namespace string; the registry
                       need not understand namespace semantics;
                       hierarchy traversal belongs to discovery.
                       Single-level, hierarchical and delegated-
                       looking forms are all valid key conventions;
                       none alters identity semantics.
Namespace syntax:      NOT fixed by this ADR beyond opacity and
                       single-component participation in identity.
```

Structural namespace delegation is rejected: it would require the
registry to understand namespace internals, would encode governance
into strings, and would create identity-stability hazards under
reorganisation (identity stability holds only while hierarchy is
opaque to identity).

### D-H. Locator Failure Model (Addendum B)

Every commission-listed failure mode classifies into the canonical
failure registry FR-CAN-1. No new failure classes are created. All
classifications are typed and fail closed.

```text
Unknown Scheme        → FF-4 Resolution Failure (reference class
                        unroutable; no silent default route).
Unknown Authority     → FF-3 Authority Failure (the designation
                        does not resolve to a participating
                        authority domain).
Unknown Namespace     → FF-4 Resolution Failure (identity-component
                        lookup miss at the designated authority).
Unknown Node          → FF-4 Resolution Failure (operational
                        unavailability; never authority loss).
Unknown Resource      → FF-4 Resolution Failure (identity not found
                        at the designated authority).
Version Not Found     → FF-4 Resolution Failure (typed, loud; no
                        silent substitution of a different
                        version's identity).
Resolution Ambiguity  → FF-4 Resolution Failure, fail closed
                        (multiple candidates under a deterministic
                        reference intent is a failure, never an
                        implicit selection).
Authority Boundary    → precedence rule:
  Violation               FF-3 when the violation manifests as
                          unverifiable/contradicting authority
                          claims at evaluation;
                          FF-7 when a declared policy refuses the
                          crossing;
                          FF-8 when the crossing attempt itself
                          operates outside doctrine (detectable
                          before any authority consultation).
Visibility Failure    → FF-1 Advertisement Failure (precedes
                        resolution: a declaration that cannot be
                        made visible in a required context never
                        reaches locator construction).
```

Precedence summary: visibility-stage failures classify FF-1;
authority-evaluation-stage failures classify FF-3/FF-7/FF-8 per the
boundary-violation rule; identity/lookup-stage failures classify
FF-4. FF-2 applies upstream of locator construction (discovery
stage); FF-5, FF-6, FF-9 and FF-10 are downstream of addressability
and unchanged.

### D-I. Discovery-Expression Boundary (AQ-3)

```text
A form is a DISCOVERY EXPRESSION, not a locator, when:
  - it contains expansion constructs (wildcards, selectors,
    filters) that can bind to 0..n candidates;
  - it is evaluated (not resolved) and its output is a candidate
    set;
  - it is never persisted where deterministic references are
    required.
A form is a LOCATOR (or reference rendering) only when it is
DETERMINISTIC IN INTENT — addresses zero-or-one identity under a
designation.

Consequence: a wildcard-bearing scheme-shaped form (e.g.
lattice://a/*/perspective/finance) is a discovery expression
regardless of its surface. Scheme-shaped syntax does not make a
form a locator; determinism of intent does. The boundary is drawn
BEFORE any discovery grammar is ratified, preventing grammar churn
from becoming addressability churn.
```

### D-J. Federated Locator Behaviour (AQ-5)

```text
Across visibility:  a domain may become AWARE of a remote
                    declaration without holding authority over it;
                    visibility alone never constructs an implicit
                    locator right — seeing a declaration does not
                    make it locally addressable without designation
                    (visibility ≠ addressability).
Across discovery:   federated discovery may return candidates
                    sourced from remote domains, each carrying its
                    source authority context (provenance is
                    federated); the candidate → resolution handoff
                    converts candidate provenance into locator
                    authority designation. Discovery expressions
                    may span domains; locators remain
                    per-designation.
Across resolution:  the locator's authority designation selects
                    the remote authority domain — this IS the
                    federation boundary crossing (FED-4); identity
                    is read under equivalent identity reading,
                    never rewritten by the federation path;
                    authority trust is then evaluated from
                    provenance (trust is local); use trust remains
                    at invocation per INV-2, untouched by
                    addressability.
```

### D-K. Implementation Neutrality (AQ-6)

Layer roles are semantic, not syntactic: identity is a
language-neutral tuple; renderings permit surface diversity under
semantic-equivalence conformance; the locator's four structural
concerns are implementable in any language over any storage model
and prescribe no encoding, transport or storage layout; discovery
expressions are boundary-only here. Storage stays flat keyed
collections; namespace opacity keeps hierarchy out of storage;
locators need not persist. Authority designation is the single
cross-boundary mechanism, preserving placement independence. The
live surfaces become the conformance/validation targets for
CRI-LT-1 Stage 1 — implementations are validation targets, never
evidence for the architecture.

### Explicitly NOT decided by this ADR

```text
- Locator scheme vocabulary enumeration (adoption/alignment work).
- Version-selection regime (ADR-RES-01 scope).
- Discovery-expression grammar and evaluation (ADR-DISC-01 scope).
- Namespace delegation instruments, if ever demanded (governance/
  Families ADR; would arrive as an explicit authority act amending
  this model).
- Identity/fabric identifier issuance mechanics (F10-OQ1/F10-FC8).
```

---

## Consequences

**Gains**

- The corpus's oldest open addressability gap (RR-05/ED-30/IA-09
  locator-schema debt) is closed with a boundary consistent with
  every ratified ADR.
- RegistryHub and Lattice Stage 2 gain a ratifiable grammar
  structure and conformance targets; ADR-RES-01, ADR-DISC-01 and
  ADR-FED-01 are unblocked.
- ID-OBS-01 is resolved inside the layering model with a
  determination the implementation already conforms to — doctrine-
  level alignment cost near zero.
- Failure classifications give operators and validators a canonical
  vocabulary (FR-CAN-1) for addressability failures.
- The implementation's four coexisting surfaces gain a doctrine
  home without contradiction.

**Costs and trade-offs**

- Canonical locator SYNTAX is specified exemplarily, not
  exhaustively: the model fixes layer roles and constraints and
  defers grammar enumeration. This trades immediate concreteness
  for adoption safety (no namespace syntax pre-selected; scheme
  vocabularies deferred).
- A rendering-mapping obligation arises: the doctrine must carry
  and maintain the surface→layer mapping (D-A/D-B) as conformance
  surface area.
- Two canonical forms now coexist by design (identity rendering
  `namespace/name@version`; registry-reference rendering
  `category:namespace/name@version`) — a permanent documentation
  and conformance obligation, accepted because collapsing them
  would either put category into identity or force implementation
  divergence without a doctrine home.
- Mesh tooling habits (node-anchored debugging) must realign to
  operational-refinement status.

**Acceptance-criteria self-assessment (AC-ADDR-1..14)**

```text
Determined SATISFIED by AD-ADR-ADDR-01-SUBMISSION-01 §4.

```text
AC-ADDR-1  Identifier/locator boundary defined ........ D-C
AC-ADDR-2  Addressability model defined ............... D-A
AC-ADDR-3  Discovery relationship defined ............. D-I
AC-ADDR-4  Canonical rendering determined ............. D-B
AC-ADDR-5  Federated addressability defined ........... D-J
AC-ADDR-6  ED-30 residuals addressed/routed ........... D-A,
           (locator-schema debt closed; resolution,     D-E,
           version-selection, families residuals        D-G
           routed)
AC-ADDR-7  ID-OBS-01 dispositioned .................... D-B
           (RESOLVED — classified form is a
           reference-layer rendering)
AC-ADDR-8  Cross-language neutrality preserved ........ D-K
AC-ADDR-9  URI resolution semantics defined ........... D-D
AC-ADDR-10 Locator failure model defined .............. D-H
AC-ADDR-11 Namespace model defined .................... D-G
AC-ADDR-12 Local and mesh locator models defined ...... D-E,
                                                        D-F
AC-ADDR-13 Sub-lattice addressability defined ......... D-F
AC-ADDR-14 Addressability layering model determined ... D-A
```

---

## Risks

```text
R-1  Issuance deferral (F10-OQ1/F10-FC8): authority designations
     reference authority domains whose identifier issuance is
     deferred; grammar churn risk if denotation changes.
     Mitigation: designations may be symbolic; revision is
     ordinary ADR revision, never doctrine reopening.

R-2  Boundary drift by downstream ADRs: discovery grammar and
     family federation must respect the discovery-expression
     boundary and the designation-only crossing rule.
     Mitigation: the boundary statements in D-I/D-J are
     non-reopenable in this ADR's terms; violations by later ADRs
     require explicit authority action.

R-3  Namespace delegation pressure: if a Families ADR later
     requires structural namespace delegation, the opaque-
     namespace position may need revisiting.
     Mitigation: delegation is characterised as a governance
     instrument (D-G); structural delegation would arrive as an
     explicit authority act amending this model.

R-4  Category/namespace confusion at implementation level (both are
     string components).
     Mitigation: the distinct-role determination (D-B) and
     semantic-equivalence conformance testing.

R-5  Rendering diversity persists as permanent conformance surface
     (see Costs); drift between surfaces would surface as
     semantic-equivalence failures rather than silently.
```

---

## Alternatives Rejected

### O-1 — Status Quo (no locator layer ratified)

REJECTED. Fails the commission's governing question entirely;
leaves the owned gap (locator schemas) open indefinitely; leaves
cross-boundary addressing operating without doctrine (boundary
constraint unsatisfied in substance); leaves failure handling
per-surface ad hoc with no FR-CAN-1 classification; blocks the
Wave 1 dependency chain (ADR-RES-01, ADR-DISC-01, ADR-FED-01,
RegistryHub alignment, Lattice Stage 2).

### O-2 — IA-03 Revival (Reference/Address model, locator term retired)

REJECTED as a whole model. Collides with ADR-0142's ratified
"operational locator" vocabulary; imports pre-FED-1 node topology
vocabulary already superseded by FED-1; has no home for the three
attested scheme-routing mechanisms (abyss grammar, prefix dispatch,
metadata URIs), conflating reference-class routing with identity
rendering; and pressures syntactic conformance unless its reference
forms are demoted to renderings. Its four-concept skeleton and its
failure/persistence disciplines are ABSORBED into O-4 (acknowledged
inheritance, not silent adoption).

### O-3 — Node-Anchored Mesh Locators

REJECTED. Gives location semantic standing in canonical forms
(contra ADR-0142 D-4); derives authority from node membership
(contra ADR-0143 D-1 and FED-1 — federation participants are
Authority Domains, not nodes); binds canonical grammar to unratified
identifier issuance (F10-OQ1/F10-FC8), importing churn risk; and
contradicts ratified placement independence. Node ids survive only
as optional operational refinement within O-4 (D-F).

---

## Follow-On Considerations

**Downstream consumers**

```text
ADR-RES-01        consumes the locator failure model and the
                  authority-boundary rule; owns version-selection.
ADR-DISC-01       consumes the discovery-expression boundary;
                  owns expression grammar and evaluation.
ADR-FED-01        consumes mesh addressability and the designation
                  crossing rule.
ADR-FAM-01/02     consume the namespace/ownership interaction and
                  the delegation-as-governance-instrument position.
RegistryHub       consumes the rendering mapping and canonical
alignment         registry-reference determination.
Lattice Stage 2   consumes the layer structure for grammar
                  implementation.
CRI-LT-1 Stage 1  consumes the live surfaces as addressability
                  conformance targets.
```

**Standing boundary statements (non-reopenable here)**

```text
- Category never enters identity; the identity tuple is fixed.
- Locations and nodes carry no semantic standing; the authority
  designation is the locator's architectural anchor.
- Addressing never transfers authority or trust; designations
  reference authority, never confer it.
- Discovery can widen candidate sources; resolution cannot widen
  authority scope.
- Scheme-shaped syntax does not make a form a locator;
  determinism of intent does.
- Failures classify into FR-CAN-1 only; no new classes.
```

**Deferred (with owning surface)**

```text
Scheme vocabularies .......... adoption/alignment work
Version-selection regime ..... ADR-RES-01
Discovery-expression grammar . ADR-DISC-01
Namespace delegation ......... governance / Families ADR (if ever
                               demanded; explicit authority act)
Identifier issuance .......... F10-OQ1 / F10-FC8
```

All determinations in this ADR were adopted by
AD-ADR-ADDR-01-SUBMISSION-01 as standing Registry Architecture
doctrine unless displaced by future explicit Authority action.

---

END OF ADR-0152

Status: Accepted — AD-ADR-ADDR-01-SUBMISSION-01

Companion Source Material:

```text
D-ADDR-1  CAND-0152-registry-addressability-model-discovery-package.md
D-ADDR-2  CAND-0152-registry-addressability-model-analysis-package.md
```
