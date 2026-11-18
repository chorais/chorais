# Pre-Future Concern Analysis — Registry Identity, Addressability And Resolution Semantics

## ECOS-F Platform Decisions Artefact

---

# Status

```text
Pre-Registration Analysis

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an Architecture Change
NOT a Technology Selection
```

Commissioned by the ECOS-F Architecture Authority under the
Pre-Future Concern Analysis Request.

Objective: determine whether Registry Identity And Addressability is

```text
An existing concern already covered

A subset of ED-29

A distinct future concern

A significant future concern
```

The registration decision remains the Authority's.

---

# Inputs Consumed

## Registered And Preserved Concerns

```text
ED-29 — Registry Family Federation Model
(.fugue/future/ED-29-registry-family-federation-model.md,
 including its Explicit Non-Scope)

F10-OQ1 — RegistryHub Ownership Model
F10-FC8 — Bootstrap Registry Dependency
(Future Concerns Register,
 shared-understanding/distributed-fabric-model.md)

F11-FC12 — Registry Synchronisation / Federation /
           Registry Exchange / Cross-Lattice Registry
           Governance
(Future Concerns Register,
 shared-understanding/knowledge-exchange-model.md)
```

## Ratified Corpus (verified anchors)

```text
ADR-0140 — Canonical Lattice Object Schema
  D-3   nine contract elements; identity semantics owned
        by the Architecture Layer (semantic ADRs), per
        the identifier grade each owning ADR ratifies
  D-4   Identity And Reference Discipline (IR-1…IR-8),
        including IR-2: identifier semantics are owned by
        the semantic ADRs; the schema records presence,
        type and uniqueness — never minting, scoping or
        resolution semantics
  IR-3  references never embeddings
  IR-4  every cross reference typed by the contract of
        its target class
  IR-5  reference integrity is a schema-grade structural
        check
  IR-6  canonical records always win
  IR-7  serialisation never mints identity

ADR-0143 — Node And Mesh Membership Model
  D-4   mesh discovery is a locator process: the
        registry surface "holds where the mesh may be
        found, never who may join, never what any
        participant means and never any authority";
        discovery confers nothing; fail-closed

ADR-0119 — Relationship Vocabulary
  Registry Owns Meaning; one canonical entry per
  meaning; the vocabulary is an open enumeration
  resolved by registry reference

ADR-0126 — Discovery Model
  Discovery = Candidate Knowledge Construction;
  monotonic narrowing; fail-closed

ADR-0144 — Placement Policy Framework
  traversal budgets are placement-policy constructs;
  degrade-or-suspend, never silent truncation
  (F9-FC10 resolved)
```

## Programme Evidence

```text
ECOS-C-1-B resolution-convergence assessment
  (intra-instance identity machinery: registration-time
  identity contracts with computed identity hashes;
  namespace grammar namespace.Name@version; namespace
  reservation; registration namespace default
  "workspace"; precedence layering)

Prior platform-decision analyses:
  registry-families-pre-concern-analysis-2026-11.md
  registryhub-topology-node-vs-implementation-analysis-2026-11.md
  nested-lattice-registry-hierarchy-analysis-2026-11.md

PSU-001 — Lattice Core Platform Contract
  (Core owns Identity Attribution; contract principle)

ED-29 registration record and register entry
```

---

# Framing — Three Concepts Against Four Ratified Seams

The request observes that federation work keeps surfacing three
potentially distinct concepts:

```text
Identifier

Locator

Discovery Expression
```

The ratified corpus already owns a seam for each — but has never
ratified the boundary *between* them for registry addressing:

```text
Identifier  — who/what, and whose meaning it carries.
              Owned: Registry Owns Meaning (ADR-0119); the
              identifier grade of every contracted object is
              owned by its semantic ADR (ADR-0140 D-3/D-4,
              IR-1/IR-2). Per-class identifier semantics are
              RATIFIED.

Locator     — where.
              Owned: ADR-0143 D-4 fixes the locator
              discipline for mesh discovery surfaces —
              holds where, never who/what/authority,
              confers nothing, fail-closed. Locator
              discipline for MESH DISCOVERY is RATIFIED;
              locator discipline for REGISTRY OBJECT
              ADDRESSING is not.

Discovery Expression — how consumers search.
              Owned: discovery is candidate knowledge
              construction, monotonic narrowing, fail-closed
              (ADR-0126); traversal cost is budget-governed
              (ADR-0144, F9-FC10 resolved). Discovery
              doctrine is RATIFIED.
```

```text
Core finding:

The examples the request cites — persona://planner,
chorais://persona/planner, lattice://a/x/perspective/finance,
lattice://a/*/perspective/finance — each conflate
different subsets of the three concepts.

The platform's instability is not that the concepts
are unowned; it is that the BOUNDARY between the
owned concepts is unowned for registry addressing.

Whoever resolves "what is persona://planner?" must
decide, for one expression, which ratified seam
applies — and no record currently owns that
decision.
```

---

# RIA-01 — Identifier vs Query

What `persona://planner` may represent, and implications:

```text
A unique identifier
  Implies: exactly-one-object semantics, matching the
  IR-1 posture (exactly one canonical identifier per
  contracted object). Stable, but then the expression
  must be globally unambiguous — which immediately
  raises the cross-family collision question (RIA-02)
  and the scoping question (RIA-05).

A query alias
  Implies: the expression names a resolution process
  whose outcome may vary by context — in tension with
  Registry Owns Meaning honesty (the same expression
  would carry different meaning depending on who
  resolves it) and with cross-family reference
  integrity (a reference minted under one alias
  policy may not survive another node's policy).

A shorthand locator
  Implies: the expression is a where-form — in tension
  with the locator discipline if it also carries
  who/what (persona is a taxonomy claim).

A discovery expression
  Implies: the expression narrows candidates — the
  ADR-0126 posture — but discovery confers nothing,
  so a discovery expression cannot be load-bearing
  as a stored reference (IR-3/IR-4 references must
  resolve deterministically).
```

```text
Assessment:

persona://planner is most honestly described as an
UNRATIFIED COMPOSITE: it reads as an identifier,
behaves as a shorthand, and would be consumed by
some consumers as a discovery expression.

Whether the platform should bless the composite,
split it, or layer it is precisely the unowned
decision. Implications only; no standard selected.
```

---

# RIA-02 — Taxonomy Ownership

Whether registry taxonomies belong to specific families:

```text
Persona    → Chorais
Perspective → Lattice
Lens       → Lattice
Interpolator → Chorais
```

```text
Alignment with ratified doctrine:

Registry Owns Meaning (ADR-0119) plus "one canonical
entry per meaning" points strongly toward
SINGLE-OWNERSHIP per taxonomy: a taxonomy is registry
meaning, and meaning has exactly one owning entry.

The registry categories exposed in the ED-29 candidate
topology are family-declared scope — each family
declares the categories it holds.

Implications of multiple families implementing the
same taxonomy:

  - category collision: two families each holding
    "Perspective" makes every cross-family reference
    to "a Perspective" ambiguous at the reference-typing
    seam (IR-4 types references by the target class's
    contract — with two candidate contracts, typing
    becomes family-relative);

  - silent duplication: two entries for one meaning
    violates the one-canonical-entry-per-meaning
    posture unless the families' meanings genuinely
    differ — which is an authority determination,
    not a federation default;

  - a shared-taxonomy venue: if the ecosystem ever
    needs a taxonomy implemented across families, that
    is an explicit authority act creating an owned
    shared registry surface — not something identity
    semantics can grant by convenience.

Assessment: taxonomy ownership is single-ownership by
default under ratified doctrine; multi-family taxonomies
are possible only by explicit authority. This is a
bounded, well-shaped question — implications recorded,
nothing selected.
```

---

# RIA-03 — Addressability Hierarchy

Implications of ownership-aware hierarchical addresses:

```text
chorais://persona/planner
lattice://a/perspective/finance
lattice://a/x/perspective/finance
```

```text
What hierarchy levels imply:

  family segment     — which Registry Family owns the
                       referent (ownership honesty; aligns
                       with Registry Owns Meaning by
                       making the owner visible in the
                       address)

  domain segment     — which ownership domain within the
                       family (Lattice A)

  sub-domain segment — nested ownership or runtime
                       boundary (sub-Lattice X)

  taxonomy segment   — the category within the owner's
                       declared scope

  local segment      — the owner's local entry name

Ownership implications:

  - the address states ownership, which is honest —
    but it also ENTRENCHES ownership structure into
    identity: every ownership reorganisation becomes
    an identity migration (RIA-10);

  - each additional segment is an addressability
    decision that propagates into every locator,
    exchange record and cross reference (the W-1
    commitment recorded in the nested-lattice
    analysis).

Address stability implications:

  - the deeper the ownership nesting expressed in the
    address, the more reorganisations break addresses;

  - the shallowest stable form (family + taxonomy +
    local name) survives sub-Lattice reorganisation;
    the deepest form does not. This gradient is an
    architectural fact worth recording, whichever
    standard is eventually chosen.
```

---

# RIA-04 — Nested Ownership Domains

Interaction of addressability with nested lattices, sub-lattices,
ownership domains and runtime boundaries:

```text
Continuity with recorded analysis:

The nested-lattice analysis (W-1, W-2) already
recorded the two governing facts:

  - address depth must reflect genuine ownership
    structure, never organisational or locality
    convenience; and

  - cross-level references (an X-owned record
    referencing an A-owned record) have no recorded
    semantics — version pinning across levels,
    resolution when a referenced level reorganises.

Identity-specific addition:

  - runtime boundaries must NOT appear in
    identifiers. A sub-Lattice that is a runtime
    boundary (the nested-lattice analysis Reading 1)
    is a where-fact; baking it into identity would
    make identity track deployment topology,
    contradicting PSU-001's deployment-independence
    position and the locator discipline's separation
    of what from where.

  - ownership domains MAY appear in identifiers
    (Reading 2), at the recorded addressability
    cost.

Assessment: the addressability/ownership interaction
is a real, bounded design space already half-shaped by
recorded analysis; it belongs with the identity
concern, not with federation.
```

---

# RIA-05 — Canonical Addressing

Three candidate postures, implications only:

```text
Always contain ownership:

  + ownership-honest (Registry Owns Meaning visible
    in every address)
  + deterministic cross-family references
  - entrenches family/domain names into identity
    (RIA-10 migration exposure)
  - deepest addresses; most churn on reorganisation

Optionally contain ownership:

  + ergonomic locally; matches the recorded
    intra-instance precedent (chord namespace
    grammar with reservation; registration namespace
    default "workspace"; contextual fallback inside
    the single resolver path)
  - context-dependent resolution: the same
    expression carries different meaning by
    resolution context — in tension with Registry
    Owns Meaning honesty and with cross-family
    reference integrity (RIA-06, RIA-09)
  - requires an unowned precedence/policy layer to
    define what "unprefixed" means mesh-wide

Resolve ownership through discovery:

  + aligns with the locator discipline — registry
    surfaces hold where, identifiers stay
    family-agnostic, discovery resolves ownership
  + most stable under reorganisation
  - every resolution becomes a lookup (cost, and
    traversal-budget exposure per ADR-0144)
  - unqualified identifiers colliding across
    families push ambiguity into discovery — and
    discovery confers nothing, so ambiguous
    candidates must fail closed rather than
    silently resolve

Assessment: the three postures map cleanly onto the
three ratified seams (identifier / context machinery /
locator). That mapping is itself evidence that the
space is bounded and ratifiable. No posture selected.
```

---

# RIA-06 — Cross-Family References

Implications of references spanning Registry Families:

```text
Persona references Perspective
Perspective references Persona
Lens references Collection
```

```text
What is already ratified:

  IR-3/IR-4: references never embeddings; every
  cross reference typed by the target class's
  contract. Within the ratified corpus — where
  classes and their owning ADRs are known — this
  is complete.

What is unowned:

  - cross-FAMILY typing: IR-4 typing assumes one
    contract per target class. Across families,
    "the target class's contract" is
    family-relative (RIA-02) unless taxonomy
    ownership is single-valued;

  - cross-family integrity: IR-5's referential
    existence check assumes the target is
    reachable and resolvable. Across families,
    existence checks acquire availability,
    reachability and trust-adjacent semantics —
    each of which has an owning doctrine (ADR-0143
    D-4, ADR-0134) that the reference semantics
    must consume, never redefine;

  - cross-family version pinning: whether a
    reference binds to a version, a family, or a
    canonical entry — unrecorded;

  - authority characteristics: an intra-family
    reference and a cross-family reference cross
    different governance boundaries. Whether
    identity semantics make that visible (typed
    reference classes) or hide it (uniform
    references) is an unowned decision with
    governance implications.

Assessment: identity semantics DO become different
when ownership spans families — not in the identifier
itself, but in typing, integrity, and authority
visibility of references. This is genuinely new
concern space; no preserved concern owns it.
```

---

# RIA-07 — Wildcards And Discovery

```text
lattice://a/*/perspective/finance
```

```text
Assessment:

A wildcard form cannot be an address in the IR-1
sense: it does not identify exactly one object, and
IR-1/IR-4 require stored references to resolve
deterministically.

It is a discovery expression: candidate construction
over a scope, exactly the ADR-0126 posture
(candidate knowledge construction, monotonic
narrowing). Its cost is traversal, which is already
budget-governed by ratified doctrine (ADR-0144;
degrade-or-suspend, never silent truncation).

The useful boundary the request asks about:

  the presence of a wildcard (or any
  non-identifying segment) marks the expression
  as DISCOVERY, not ADDRESSABILITY. That boundary
  is clean, matches ratified doctrine on both
  sides, and needs no new doctrine — it needs
  ratification and enforcement discipline.

Implication: a grammar boundary between
identifying forms and discovering forms is
load-bearing (references must never be accepted
where discovery expressions were intended — an
IR-4-grade structural check). Whether that
boundary is syntactic or semantic is unowned.
```

---

# RIA-08 — Resolution Responsibility

Where identity resolution belongs — implications per candidate:

```text
Federated Registry
  - matches the locator discipline (holds where);
    but identity resolution is who/what — the
    federated registry resolving identity would
    concentrate who/what outside the owning
    family, drifting against Registry Owns
    Meaning unless it resolves only to the owning
    family (a locator act).

Registry Family
  - matches Registry Owns Meaning and IR-2
    (identifier semantics owned by the meaning
    owner). Identity resolution terminating at
    the owning family is the posture most
    consistent with ratified doctrine.

Registry Entrypoint
  - the entrypoint role (per the topology-node
    analysis) is the family's local resolution
    surface — a realisation detail; resolution
    RESPONSIBILITY is the family's regardless of
    the entrypoint implementation.

Discovery Layer
  - discovery narrows candidates (ADR-0126); it
    does not resolve identity deterministically;
    discovery confers nothing. Discovery cannot
    own resolution without violating its own
    ratified doctrine.

Candidate Selection
  - a downstream consumption act; even further
    from resolution than discovery.

Assessment: ratified doctrine already points to a
layered answer — identity resolution belongs to the
owner; location resolution to locators; candidate
narrowing to discovery. The unowned question is the
FORMAL BOUNDARY and hand-off between those layers
for registry addressing — not the location of
resolution itself.
```

---

# RIA-09 — Local vs Mesh Resolution

```text
persona://planner resolving locally / mesh-wide /
federated / contextually, without ownership prefixes.
```

```text
Recorded precedent:

Intra-instance contextual resolution already exists
on evidence — namespace reservation, registration
namespace defaults, and documented fallback inside
the single resolver path when the hub does not
carry the requested actor (ECOS-C-1-B C4).

Implications of extending contextual resolution
mesh-wide or federated:

  - the same expression resolves differently at
    different nodes — a reference minted locally
    may silently bind to a different object
    elsewhere, breaking cross-family reference
    integrity (RIA-06) and Registry Owns Meaning
    honesty (the meaning becomes context-relative);

  - the fail-closed doctrine (ADR-0126, ADR-0143
    D-4) suggests unqualified identifiers should
    fail closed when context cannot disambiguate
    — rather than silently resolve contextually.
    Whether the platform wants that strictness is
    an unowned policy decision;

  - contextual resolution and canonical addressing
    (RIA-05) are the same question seen from the
    consumer side; the concern should treat them
    as one decision surface.

Assessment: contextual resolution is viable
INTRA-instance (recorded, bounded, governed by
precedence machinery that exists); mesh-wide or
federated contextual resolution is where the
integrity hazards concentrate. Implications only.
```

---

# RIA-10 — Addressability Stability

Long-term implications of reorganisation, renaming and nesting
changes:

```text
Continuity with recorded analysis (T-4, W-1):

  - every ownership segment in an address is an
    identity migration exposure; family renaming,
    sub-Lattice reorganisation and nested ownership
    changes compound segment by segment;

  - the mitigation DIRECTION consistent with
    ratified doctrine is identity/location
    decoupling: identifiers own meaning-stable
    naming; locators carry where; reorganisation
    touches locators, not identity (the ADR-0143
    D-4 shape). Whether the platform adopts that
    direction is an unowned decision — recorded
    here as an implication, not a selection.

New identity-specific implication:

  - references embed addresses. Address churn is
    therefore reference churn (IR-3/IR-4): every
    stored reference to a reorganised object must
    be migrated or re-resolved. IR-6 (canonical
    records win) bounds the damage intra-family,
    but cross-family reference churn has no
    recorded repair doctrine — a genuine gap the
    identity concern should own.
```

---

# Required Deliverables

## Concern Summary

```text
Registry identity, addressability and resolution
semantics: the boundary between identifier, locator
and discovery expression for registry addressing;
ownership-aware addressability and its stability
cost; cross-family reference semantics (typing,
integrity, version pinning, authority visibility);
cross-family taxonomy ownership; the resolution
responsibility boundary across federation layers;
the scope of contextual resolution; and reference
churn under ownership reorganisation.

Per-class identifier semantics are already owned
(semantic ADRs, ADR-0140 D-3/D-4) and are NOT part
of this concern. Locator discipline for mesh
discovery is already owned (ADR-0143 D-4) and is
NOT part of this concern. Discovery semantics are
already owned (ADR-0126) and are NOT part of this
concern.

The concern is the BOUNDARY and the CROSS-FAMILY
and CROSS-LEVEL residue between the owned seams.
```

## Concern Classification

```text
A DISTINCT FUTURE CONCERN.
```

## Relationship To ED-29

```text
Sibling, not subset. Neither contains the other.

ED-29's Explicit Non-Scope states that Identifier
Formats, URI Schemes, Addressability Rules and
Canonical References "belong to separate future
work" — this concern IS that separate future work.

They intersect at two points:

  FFM-03 (Family Advertisement): advertisement
  expressions are discovery-shaped and consume
  identifier/locator semantics.

  FFM-04 (Federated Registry Responsibilities):
  "Location" in the federated registry's owned
  set is a locator-semantics question.

ED-29 cannot be fully resolved without identity
semantics; identity semantics do not need ED-29.
Identity/addressability is the LOWER LAYER.
```

## Relationship To F10-OQ1

```text
Adjacent, not overlapping. F10-OQ1 owns the
RegistryHub VENUE question (Chorais capability vs
shared ecosystem capability). The identity concern
CONSUMES its outcome (which venue holds which
registries) but owns none of it. Registration of
the identity concern must not pre-empt or
re-scope F10-OQ1.
```

## Relationship To F10-FC8

```text
Adjacent. F10-FC8 owns the bootstrap registry
dependency. Identity bootstrapping (the first
identifiers issued before any registry exists;
bootstrap identity anchoring) touches its
territory but is a distinct semantic question.
Consume F10-FC8's outcome; do not absorb it.
```

## Relationship To F11-FC12

```text
Adjacent consumer. F11-FC12 owns registry
synchronisation, federation, exchange and
cross-lattice registry governance. Exchange
records will carry cross-family references —
F11-FC12's eventual work CONSUMES the reference
semantics this concern would define. Order of
resolution matters: reference semantics before
exchange semantics.
```

## Ownership Assessment

```text
OWNED — not part of the new concern:

  per-class identifier grades and semantics
    (semantic ADRs; ADR-0140 D-3, IR-1, IR-2)

  meaning of registry entries; one canonical
    entry per meaning (ADR-0119)

  locator discipline for mesh discovery
    (ADR-0143 D-4)

  discovery semantics (ADR-0126); traversal
    budgets (ADR-0144)

  references never embeddings; typed references;
    canonical records win; serialisation never
    mints identity (ADR-0140 IR-3, IR-4, IR-6,
    IR-7)

UNOWNED — the residue this concern would own:

  the identifier/locator/discovery-expression
    boundary for registry addressing

  ownership-aware addressability and its
    stability policy

  cross-family reference semantics (typing,
    integrity, version pinning, authority
    visibility)

  cross-family taxonomy ownership postures

  the resolution responsibility boundary across
    federation layers

  contextual-resolution scope beyond a single
    instance

  reference churn and repair doctrine under
    ownership reorganisation
```

## Addressability Assessment

```text
Summarised from RIA-03/04/05/10:

Ownership-aware hierarchical addresses are
doctrine-aligned (they make Registry Owns Meaning
visible) but entrench ownership structure into
identity with compounding migration cost. Depth
should reflect genuine ownership only; runtime
boundaries and locality must stay out of identity.
The identity/location decoupling direction is the
ratified-doctrine-consistent stability posture,
unselected. Contextual resolution is viable
intra-instance and hazardous mesh-wide.
```

## Discovery Assessment

```text
Summarised from RIA-01/07:

Wildcard and non-identifying forms are discovery
expressions — candidate construction under ADR-0126,
traversal-budget-governed under ADR-0144 — never
addresses, and never load-bearing as stored
references (IR-3/IR-4). The identifying-vs-
discovering grammar boundary is clean against
ratified doctrine on both sides; its enforcement
discipline is unowned and load-bearing.
```

## Resolution Assessment

```text
Summarised from RIA-08/09:

Ratified doctrine already points to a layered
resolution model — identity resolution to the
owner, location resolution to locators, candidate
narrowing to discovery, fail-closed throughout.
The unowned residue is the formal boundary and
hand-off between layers for registry addressing,
and the scope of contextual resolution beyond a
single instance.
```

---

# Key Question

```text
Has the platform reached a point where Registry
Federation and Registry Identity & Addressability
are separate architectural concern spaces?
```

```text
YES — and the platform has already said so itself.

ED-29's Explicit Non-Scope carves identity,
addressability and canonical references out of the
federation concern as "separate future work". That
is a recorded separation, made by the same process
that registered ED-29.

They are separate spaces with a defined interface:

  federation consumes identity semantics at
  FFM-03/FFM-04 and through every cross-family
  exchange;

  identity semantics do not consume federation.

They are NOT merely different views of one concern:
federation is about how independently owned
registry surfaces connect; identity is about what
names refer to and how references bind. The first
is topology-shaped; the second is meaning-shaped.
```

---

# Verdict

```text
A DISTINCT FUTURE CONCERN
```

## Justification

```text
1. Not already covered. No preserved concern owns
   identity/addressability/resolution semantics.
   F10-OQ1 and F10-FC8 own venue and bootstrap,
   not semantics. F11-FC12 owns sync/federation/
   exchange, not reference semantics. ADR-0140 owns
   per-class identifier grades and explicitly
   excludes resolution semantics (IR-2). The residue
   is genuinely unowned.

2. Not a subset of ED-29. ED-29's own Explicit
   Non-Scope declares the separation; the two
   concerns are siblings with a defined interface,
   identity being the lower layer.

3. Distinct rather than significant. The space is
   strongly bounded by ratified doctrine at every
   seam (IR discipline, locator discipline, Registry
   Owns Meaning, discovery doctrine, traversal
   budgets), the residue is well-shaped, and ED-29
   already anticipated it. No ratified record is
   strained and no doctrine requires amendment.
   That places it at "distinct future concern" —
   not "significant" — by the same calibration used
   in the registry-families analysis.

   Priority observation (non-binding): the concern
   is foundational. ED-29's FFM-03/FFM-04, any
   future exchange work under F11-FC12, and
   platform implementation record identity (PSU-001)
   all consume it. The Authority may reasonably
   consider resolving it BEFORE or alongside ED-29's
   federation questions — identity semantics before
   exchange semantics — without this analysis
   creating any obligation.
```

## Recommended Shape Of The Future Concern

Advisory only:

```text
A single future concern scoped to the unowned
residue (the concept boundary, ownership-aware
addressability, cross-family references and
taxonomy ownership, resolution responsibility
boundary, contextual-resolution scope, reference
churn), explicitly consuming:

  ADR-0140 IR discipline (never amended)
  ADR-0143 D-4 locator discipline (never amended)
  ADR-0119 Registry Owns Meaning (never amended)
  ADR-0126 discovery doctrine (never amended)
  ADR-0144 traversal budgets (never amended)

and explicitly supplementing — never absorbing —
ED-29, F10-OQ1, F10-FC8 and F11-FC12.
```

---

# Constraints Confirmation

```text
Created no ADR.
Created no authority.
Chose no URI standards.
Chose no identifier formats.
Chose no addressing schemes.
Chose no technology.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
```

The registration decision remains the Authority's.
