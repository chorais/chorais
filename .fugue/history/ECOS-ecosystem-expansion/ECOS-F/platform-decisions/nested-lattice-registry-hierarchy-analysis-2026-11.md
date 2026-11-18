# Pre-Future Concern Analysis — Follow-On

## Nested Lattice Composition
### Lattice Core → Lattice A → Sub-Lattices X And Y
## Under The Hierarchical Registry Directory Approach

---

# Status

```text
Pre-Registration Analysis — Follow-On

Follows:
  registry-families-pre-concern-analysis-2026-11.md
  registryhub-topology-node-vs-implementation-analysis-2026-11.md

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an implementation or technology selection
NOT an architecture change proposal
```

Question posed by the Authority: assuming a Lattice Core that
contains two separate sub-Lattices — i.e. Lattice A contains
sub-Lattice X and sub-Lattice Y — can the exploratory hierarchical
registry directory approach support that?

Short answer: **yes, with conditions.** The node vocabulary of the
approach is recursive. What determines whether a nesting is sound is
not depth but what each level *is*: an ownership domain, a runtime
boundary, or a category. Locality-only partitions do not belong in
the registry hierarchy at any depth.

---

# Grounding: What Is Recorded About Lattice Core

PSU-001 (Lattice Core Platform Contract — Agreed Working Position)
records, among others:

```text
Lattice Core is the authoritative record platform for ECOS-F.

Lattice Core owns:
  Contract Registry
  Record Management
  Validation
  Reference Resolution
  Lifecycle Management
  Provenance Management
  ...

Deployment forms:
  Embedded / Local Service / Remote Service /
  Distributed Service

"Deployment topology shall not alter platform semantics."

Capability services consume the substrate.
They do not own their own record models.

Lattice Core stores delegation records.
It does not perform governance.
```

PSU-001 is a platform position — evidence for this analysis, not
authority. Two of its positions bear directly on the question:

```text
B-1  Deployment independence. If sub-Lattices are a
     DEPLOYMENT shape of one Lattice Core (e.g. a
     distributed Core spanning X and Y), PSU-001 says
     deployment topology shall not alter platform
     semantics — which implies sub-Lattices of that kind
     are locality/deployment facts, not registry
     hierarchy structure.

B-2  Core-owned registries. PSU-001 assigns the Contract
     Registry to Lattice Core. A sub-Lattice consuming the
     Core substrate does not thereby own its own contract
     registry — capability services do not own their own
     record models.
```

The sub-Lattice composition itself (Core → A → X, Y) is recorded
nowhere in the repository; the Authority's description is the
authoritative statement of it. The analysis therefore treats
"sub-Lattice" as **undetermined between three readings**, and
evaluates each.

---

# The Three Readings Of A Sub-Lattice

## Reading 1 — Sub-Lattices As Runtime Boundaries

X and Y are boundaries *within* Lattice A's runtime: places where
A's registry role is realised, resolution and lifecycle actually
execute, and availability is evaluated. A owns its meaning; X and
Y are where it lives and runs.

```text
Node kind:  runtime boundary
Hierarchy:  Lattice → Lattice A → X / Y → categories
Supported:  YES — directly.

This is exactly the boundary pattern already
established in the previous analysis (Lattice A
beneath the Lattice domain), applied one level
deeper. The pattern is uniform at any depth.

RegistryHub remains hidden: each boundary may
realise A's registry role with its own
implementation — or share one — and the topology
is unchanged either way.
```

## Reading 2 — Sub-Lattices As Sub-Ownership Domains

X and Y own their own registry categories — their own meaning. A is
then a *grouping* ownership domain above them, not the owner of
their categories.

```text
Node kind:  nested ownership domain
Hierarchy:  Lattice → A → X / Y (owners) → own categories
Supported:  YES — with two conditions (below).

The hierarchy can represent this, because the node
vocabulary is recursive: ownership domains may nest.

The conditions are what keep it sound.
```

```text
Condition 2a — Single ownership per category.

Every registry entry has exactly ONE owning
registry (ADR-0140 D-6, Registry Owns Meaning,
absolute). If a category (say Perspectives)
appears at both A and X, one of the following
must be true and explicit:

  - the entries are DIFFERENT entries and each
    level owns its own distinct set
    (partitioned scope), or

  - one level is authoritative and the other
    mirrors or caches it — which is replication
    or caching (the ADR-0144 acquisition trio),
    an operational choice, NOT a hierarchy
    structure.

Split ownership — two registries both owning
the same meaning — is the one shape this
reading cannot support, and the approach is
right to refuse it.

Condition 2b — Explicit ownership delegation.

Nesting of ownership domains is an ownership
decision. Whether X and Y own their categories
or hold them on A's behalf is a matter for
governance and authority records — consistent
with PSU-001's position that Core stores
delegation records and does not perform
governance. The topology PRESENTS the nesting;
it must not INVENT authority by nesting.
```

## Reading 3 — Sub-Lattices As Locality/Deployment Partitions

X and Y are deployment or locality partitions of one Lattice Core —
the distributed form PSU-001 already names.

```text
Node kind:  none — locality/deployment fact
Hierarchy:  Lattice → A → categories
            (X and Y do not appear)
Supported:  YES — by exclusion.

Per PSU-001 B-1, deployment topology shall not
alter platform semantics. Per the node test of
the previous analysis (a node belongs in the
topology only if it would survive any reasonable
implementation change), a locality partition is
a placement-evaluation fact (ADR-0144 D-3), held
by locators — not a hierarchy node.

This does not mean X and Y are invisible:
they are discoverable as where-facts, and they
matter intensely to placement, traversal
budgeting, and availability. They are simply
not REGISTRY HIERARCHY structure.
```

---

# Which Reading Applies Is Itself An Architectural Fact

```text
The same words — "Lattice Core contains two
sub-Lattices" — describe three materially
different architectures:

  Runtime boundaries  → A's registries run at X and Y.

  Ownership domains   → X and Y own meaning A does not.

  Locality partitions → one Core, two places.

The hierarchical registry directory approach supports
all three — but they must not be conflated, and a
single real system must CHOOSE per relationship.

The discipline for choosing is already recorded:

  Does the sub-Lattice own meaning?
    → ownership domain (Reading 2).

  Does it run the owner's registries without
  owning meaning?
    → runtime boundary (Reading 1).

  Is it only a place the owner's registries live?
    → locality fact, excluded from the hierarchy
      (Reading 3).
```

---

# Diagrams

## Reading 1 — Sub-Lattices As Runtime Boundaries

```mermaid
flowchart TD
    subgraph LAT[Lattice Ownership Domain]
        subgraph A[Lattice A Runtime Domain]
            subgraph X[Sub-Lattice X Runtime Boundary]
                CX[A Categories Resident At X]
            end
            subgraph Y[Sub-Lattice Y Runtime Boundary]
                CY[A Categories Resident At Y]
            end
        end
    end
    FED[Federated Registry]
    FED --> LAT
```

```text
One owner (A). Two boundaries. Categories owned
by A, resident and executable at X and Y.
RegistryHub hidden at each boundary.
```

## Reading 2 — Sub-Lattices As Sub-Ownership Domains

```mermaid
flowchart TD
    subgraph LAT[Lattice Ownership Domain]
        subgraph A[Lattice A Ownership Domain]
            subgraph X[X Ownership Domain]
                PX[X Categories]
            end
            subgraph Y[Y Ownership Domain]
                PY[Y Categories]
            end
        end
    end
    FED[Federated Registry]
    FED --> LAT
```

```text
Three ownership levels. Each category has exactly
one owning registry. A owns no categories of its
own unless declared — it is a grouping domain.
X and Y never both own the same meaning.
```

## Reading 3 — Sub-Lattices As Locality Partitions (excluded from hierarchy)

```mermaid
flowchart TD
    subgraph LAT[Lattice Ownership Domain]
        subgraph A[Lattice A]
            C1[Contract Registry]
            C2[Record Management]
            C3[Validation]
            C4[Reference Resolution]
        end
    end
    FED[Federated Registry]
    FED --> LAT
    XLOC[Sub-Lattice X - locality fact]
    YLOC[Sub-Lattice Y - locality fact]
    A -.resident at.-> XLOC
    A -.resident at.-> YLOC
```

```text
The hierarchy shows A and its Core-owned
responsibilities. X and Y appear only as
where-facts via locators — dashed, outside the
registry hierarchy. Placement and traversal
consume them; the registry topology does not
display them.
```

---

# Consequences And Watch-Items

```text
W-1  Addressability depth.

     Each ownership level adds a namespace segment.
     Reading 2 makes identifiers three-to-four
     segments deep (lattice → a → x → category).
     This extends the commitment recorded in the
     first pre-concern analysis (T-4): every
     segment is an addressability decision that
     propagates into locators, exchange records
     and contracts, and becomes a breaking
     identity migration if the nesting is later
     reorganised. Depth should reflect genuine
     ownership structure — never organisational
     or locality convenience.

W-2  Reference resolution.

     PSU-001 assigns Reference Resolution to
     Lattice Core. Nested sub-ownership domains
     mean references may cross ownership levels
     (an X-owned record referencing an A-owned
     record, or a Y-owned one). Cross-level
     reference semantics — version pinning across
     levels, resolution when a referenced level
     reorganises — are unrecorded and would be
     part of the same future concern space as
     cross-family references (N-1 of the first
     analysis).

W-3  Traversal cost is real but bounded by
     doctrine.

     Deeper hierarchies mean more hops for
     discovery and resolution. ADR-0144's
     traversal-budget doctrine (F9-FC10 resolved;
     degrade-or-suspend, never silent truncation)
     already governs exactly this; nesting does
     not require new doctrine, it exercises
     existing doctrine more.

W-4  Failure modes compose, not compound.

     Locator discipline (ADR-0143 D-4) holds at
     every level: each level's locator holds
     where; resolution is fail-closed at each
     hop. A two-level "where" resolution is two
     fail-closed hops, not one ambiguous one.

W-5  Governance nesting must be explicit.

     If X and Y are sub-ownership domains, who
     owns what — and whether A may reassign or
     dissolve X's ownership — is a governance/
     authority matter requiring records. The
     hierarchy presents structure; it confers
     nothing (consistent with ADR-0143 D-4:
     discovery confers nothing).

W-6  Core-owned registries do not nest by default.

     The Contract Registry is Core-owned (PSU-001).
     A sub-Lattice does not own its own contract
     registry merely by being a sub-Lattice. If X
     or Y ever needed scoped contract registries,
     that would be an explicit ownership decision
     under Condition 2b — not a default of
     nesting.
```

---

# Ratified Corpus Alignment

## ADR-0140 — Registry Owns Meaning

```text
ALIGNED, with Condition 2a as the load-bearing
requirement. Nesting is sound exactly insofar as
each category entry retains exactly one owning
registry. Readings 1 and 3 never threaten D-6.
Reading 2 threatens it only under split
ownership, which the approach refuses.
```

## ADR-0142 — Distributed Fabric Foundations

```text
ALIGNED. Nesting adds no advertisement-class
distortion: families/domains advertise scope as
before. Sub-Lattice locality facts feed
placement evaluation as locality dimensions
(ADR-0144 D-3), not as new advertisement
constructs. Identity issuance remains reserved
(F10-OQ1/F10-FC8); W-1 addressability depth
interacts with that reservation and must
respect it.
```

## ADR-0143 — Locator Discipline And Membership

```text
ALIGNED at every level. Each nesting level that
appears in the hierarchy is an ownership or
boundary fact — the locator side still holds
where, never who/what/authority. Discovery
confers nothing regardless of depth. Fail-closed
resolution composes across levels (W-4).
```

## ADR-0144 — Placement Policy Framework

```text
ALIGNED. Sub-Lattice locality is a placement
input consumed under D-3's four locality
dimensions. Reading-3 partitions are precisely
the shape locality doctrine expects: real,
evaluable, and absent from ownership topology.
Traversal nesting exercises the ratified budget
doctrine (W-3). No placement boundary is
touched.
```

---

# Verdict

```text
YES — the hierarchical registry directory
approach supports Lattice Core containing
sub-Lattices, under three conditions:

  C-1  Each hierarchy level must be an
       ownership domain, a runtime boundary, or
       a category. Locality/deployment
       partitions (Reading 3) are locator and
       placement facts — they never become
       registry hierarchy nodes, consistent
       with PSU-001's deployment-independence
       position.

  C-2  Exactly one owning registry per category
       entry, at every level. Mirrored or cached
       entries across levels are replication or
       caching — operational choices under
       ADR-0144 — never dual ownership.

  C-3  Ownership nesting (Reading 2) is an
       explicit governance/authority decision,
       recorded — the topology presents it and
       confers nothing.
```

```text
What the approach does NOT resolve — and should
ride with the same recommended future concern
as the first pre-concern analysis:

  The addressability/namespace commitment of
  nested ownership (W-1, extending N-1).

  Cross-level reference resolution semantics
  (W-2).

  Whether any sub-Lattice composition in the
  real system is Reading 1, 2 or 3 — that is a
  per-relationship architectural determination
  for the owning authority, not something the
  directory approach decides.
```

---

# Constraints Confirmation

```text
Created no ADR.
Created no authority.
Selected no implementation.
Selected no technology.
Proposed no architecture change.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
Determined nothing about which reading applies
  to any real sub-Lattice — that remains the
  owning authority's determination.
```

The registration decision remains the Authority's.
