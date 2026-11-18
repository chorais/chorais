# Pre-Future Concern Analysis — Follow-On

## RegistryHub As Topology Node
### vs
## RegistryHub As Registry Implementation

---

# Status

```text
Pre-Registration Analysis — Follow-On

Follows: registry-families-pre-concern-analysis-2026-11.md

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an implementation or technology selection
NOT an architecture change proposal
```

Subject: whether RegistryHub belongs in the federation hierarchy as a
visible topology node, or whether it is the implementation realising
an ownership domain's registry role and should be hidden from the
topology.

The registration decision remains the Authority's.

---

# The Structural Asymmetry

The illustrative topology that prompted this analysis:

```text
Federated Registry

├─ Chorais
│   └─ RegistryHub
│       ├─ Personas
│       ├─ Providers
│       └─ Interpolators
│
├─ Lattice
│   ├─ Lattice A
│   │   └─ RegistryHub
│   │       ├─ Perspectives
│   │       ├─ Lenses
│   │       └─ Collections
```

The asymmetry is itself evidence:

```text
Chorais shows ONE RegistryHub per family.
Lattice shows ONE RegistryHub per Lattice instance.

If RegistryHub were a topology entity — a peer of
ownership domains and runtime boundaries — it would
occupy a consistent position in the hierarchy.

It does not. It sits wherever an implementation
happens to sit: once per runtime boundary in Lattice,
and (in the illustration) once per family in Chorais.

A construct whose position in a hierarchy varies with
the shape of the system realising it is behaving like
an implementation detail, not a topology node.
```

---

# Required Analysis 1 — Topology Comparison

## Topology A — RegistryHub As Visible Node

```text
Properties:

  The federation hierarchy exposes the component
  used to realise each domain's registry.

  Registry categories appear as children of
  RegistryHub rather than of the ownership domain.

  The hierarchy conflates three different kinds of
  thing: ownership domain (Chorais), runtime boundary
  (Lattice A), and implementation component
  (RegistryHub).
```

Consequences:

```text
  Consumers of the topology picture must understand
  RegistryHub to navigate it.

  A change of registry implementation inside any
  domain rewrites the topology.

  The topology inherits RegistryHub's internal
  complexity by reference.
```

## Topology B — RegistryHub As Hidden Implementation

```text
Properties:

  The federation hierarchy exposes ownership
  domains and registry categories only.

  RegistryHub exists as the realisation of each
  domain's registry role, documented in
  implementation material rather than in the
  federation topology.

  The hierarchy contains one kind of thing at each
  level: federation (discovery), ownership domains
  (meaning and authority), runtime boundaries where
  they differ from the domain, and categories
  (declared scope).
```

Consequences:

```text
  Topology stability: implementations can be
  replaced, refactored, or duplicated without
  touching the federation picture.

  Honesty: the topology says who owns what and
  where boundaries run — nothing more.

  Implementation freedom: a domain could realise
  its registry role with RegistryHub, with a
  simpler substrate, or with a family of registries
  without a hub at all, and the federation topology
  would be unchanged.
```

---

# Required Analysis 2 — Architectural Or Implementation?

The programme record already answers this, on evidence.

## ECOS-C evidence

The registry-family census records `RuntimeRegistryHub` as:

```text
"Unified runtime registry facade.
 Holds one registry per category.
 Immutable after construction."

Core 9 categories: providers, memory, safety,
personas, clusters, pipes, pipe_chains, workspace,
scenas; optional ingress, governors; extensible via
extra_registries.
```

The resolution-convergence assessment (RC-5) classified
RegistryHub as a **composite responsibility surface**:

```text
Category-registry composition

Resolution-enforcement pipeline host

X.9 enforcement choke point

Termination/unwrap surface

Convergence target
```

and explicitly declined to classify it as:

```text
A registry-of-registries

A discovery surface

The authority
```

The intra-instance precedence layering recorded by the census —

```text
runtime_hub > workspace_overlay > scena_overlay >
plugin_override > loader_discovery > stdlib_default
```

— is resolution *mechanics*. It is exactly the kind of
detail the ADR-0142/ADR-0143 invariant/mechanics split
would place on the mechanics side.

## The distinction that matters

```text
The ENTRYPOINT ROLE is architectural.

  "A definitive local registry entrypoint for a
   singular Chorais instance" (ECOS O3) is a role
   consumers depend on: one addressable place to
   resolve a domain's registry entries, with
   governed resolution semantics.

The HUB COMPONENT is implementation.

  RegistryHub — the facade class, its category
  composition, its evaluator pipeline, its
  precedence layers, its coercion machinery — is
  one realisation of that role, evidenced within
  a single Chorais codebase.
```

```text
Conclusion:

RegistryHub is an implementation pattern realising
an architectural role.

The role may appear in architecture and topology.
The component should not appear in the federation
hierarchy.
```

This also resolves the naming trap: "RegistryHub" names the
component. The topology, if it represents anything here, should
name the role — a registry entrypoint of the domain — or simply
expose the domain's categories directly, which makes the role
implicit.

---

# Required Analysis 3 — Governance Implications

```text
G-1  Registry-Becoming-Authority exposure.

     A RegistryHub that appears as a federation
     topology node is visually positioned as a
     peer of ownership domains. Constructs placed
     at topology level acquire governance weight:
     they look like things that can own, decide,
     and govern.

     The recorded anti-pattern set (commissions and
     ratified corpus) repeatedly flags
     Registry-Becoming-Authority. Hiding the hub
     behind the ownership domain structurally
     forecloses that drift: authority remains
     visibly with the domain, not with the
     mechanism.

G-2  Governance truthfulness.

     Under Topology B, governance questions route
     to the owner of the registry — the family's
     system. Under Topology A, the picture invites
     governance questions to route to the hub,
     which ECOS-C established is not the authority
     and was never classified as such.

G-3  Precedence-layer leakage.

     If RegistryHub appears in the topology, the
     natural next question is "which RegistryHub
     wins?" — pulling the intra-instance precedence
     layer model into the federation discussion.
     That model is per-instance resolution
     mechanics; its leakage into federation
     topology would manufacture a cross-system
     precedence question that no ratified doctrine
     poses.

G-4  Topology churn.

     Implementation components change far more
     often than ownership. Placing a component in
     the hierarchy makes every implementation
     refactor a topology event, and topology
     artefacts are consumed by governance and
     authority processes.
```

---

# Required Analysis 4 — Locality And Ownership Implications

```text
O-1  Ownership.

     Registry categories are family-owned meaning.
     Under ADR-0140 D-6 (Registry Owns Meaning,
     absolute), the meaningful association is
     category-to-owner. Topology A inserts an
     intermediary between owner and meaning; the
     association remains true but is visually
     mediated by a mechanism.

O-2  Locality.

     RegistryHub is a local, per-runtime construct
     — "definitive local registry entrypoint for a
     singular chorais instance". Locality of a
     registry is a placement-evaluation fact
     (ADR-0144 D-3: physical, network, knowledge,
     service locality), not a hierarchy position.

     If locality matters to a consumer, it is
     resolved through discovery and placement
     evaluation — the locator holds where
     (ADR-0143 D-4) — not read off a topology
     diagram that names the implementation.

O-3  Asymmetry explained.

     The Chorais/Lattice asymmetry (one hub per
     family vs one hub per instance) is a
     statement about how each system's runtime is
     shaped — i.e. about runtime boundaries and
     implementation — not about the federation.
     A topology that hides RegistryHub absorbs the
     asymmetry naturally: Chorais's domain exposes
     its categories; each Lattice instance exposes
     its categories. No hierarchy distortion
     is required.

O-4  What the topology loses by hiding the hub:
     nothing that the federation needs. What the
     topology keeps: ownership, scope, and
     boundary truth.
```

---

# Required Analysis 5 — What Topology Nodes Should Represent

```text
Should topology nodes represent:

Ownership ............. YES.
  Ownership domains are the federation's primary
  citizens. Registry Families, if they become
  first-class, are ownership constructs.

Location .............. ONLY AS LOCATOR.
  Where a registry lives is discoverable via the
  locator discipline (ADR-0143 D-4: holds where,
  never who/what/authority). Topology may name
  runtime boundaries whose identity carries
  location meaning (e.g. "Lattice A"); it should
  not encode placement policy or locality
  evaluation into the hierarchy.

Runtime boundaries .... YES.
  Where a runtime boundary differs from the
  ownership domain (Lattice A within Lattice),
  the boundary is topology-worthy: it is where
  resolution, lifecycle, and availability
  actually happen, and it is a stable
  architectural fact, not a mechanism choice.

Implementation types .. NO.
  Which facade, substrate, or registry
  implementation realises a domain's registry is
  realisation. It belongs to implementation
  material. Placing it in the hierarchy leaks
  mechanics into architecture and creates
  topology churn (G-4).
```

```text
Rule of thumb:

A node belongs in the federation topology if it
would still exist after any reasonable change of
implementation.

RegistryHub fails that test; the entrypoint ROLE
passes it. Ownership domains, runtime boundaries,
and registry categories pass it.
```

---

# Required Analysis 6 — Revised Diagrams

## Revised Federation Topology (Topology B — hub hidden)

```mermaid
flowchart TD
    FED[Federated Registry]
    subgraph CHOR[Chorais Ownership Domain]
        P1[Personas]
        PR1[Providers]
        IN1[Interpolators]
    end
    subgraph LAT[Lattice Ownership Domain]
        subgraph LATA[Lattice A Runtime Boundary]
            PE[Perspectives]
            LE[Lenses]
            CO[Collections]
        end
    end
    FED --> CHOR
    FED --> LAT
```

Note: Chorais's categories hang directly from its domain. If
Chorais were ever split into multiple runtime boundaries the way
Lattice is, the same sub-boundary pattern applies — the topology
pattern is uniform, and the asymmetry in the original illustration
dissolves.

## Implementation View (separate material — not federation topology)

```mermaid
flowchart TD
    subgraph IMPL[Implementation View - per Runtime Boundary]
        ROLE[Domain Registry Entrypoint Role]
        HUB[RegistryHub]
        CAT[Category Registries]
        RES[Resolution Pipeline]
        ROLE -.realised today by.-> HUB
        HUB --> CAT
        HUB --> RES
    end
    DOM[Ownership Domain]
    DOM -.carries role.-> ROLE
```

```text
Reading:

The ownership domain CARRIES an entrypoint role.
The role is REALISED TODAY BY RegistryHub.
RegistryHub composes category registries and a
resolution pipeline.

The dashed relationships are implementation
substitution points. Swapping the realisation
changes nothing in the federation topology.
```

## Contrast — Original Topology A (for the record)

```mermaid
flowchart TD
    FED[Federated Registry]
    FED --> CH[Chorais]
    CH --> HUBC[RegistryHub]
    HUBC --> P1[Personas]
    HUBC --> PR1[Providers]
    HUBC --> IN1[Interpolators]
    FED --> LAT[Lattice]
    LAT --> LA[Lattice A]
    LA --> HUBL[RegistryHub]
    HUBL --> PE[Perspectives]
    HUBL --> LE[Lenses]
    HUBL --> CO[Collections]
```

---

# Required Analysis 7 — Alignment With The Ratified Corpus

## ADR-0140 — Canonical Lattice Object Schema

```text
ALIGNED.

Registry Owns Meaning (D-6) is absolute. Topology B
exposes the owner-to-category association directly,
with no implementation intermediary. RegistryHub as
a hidden realisation preserves D-6's precedence: the
hub interprets nothing and owns nothing; it
facilitates resolution of entries whose meaning is
owned by the registry.

Topology A's owner-to-hub-to-category chain visually
mediates meaning through a mechanism — compatible in
substance, weaker in expression.
```

## ADR-0142 — Distributed Fabric Foundations

```text
ALIGNED.

Fabric advertisement doctrine concerns capabilities,
not registry implementations. RegistryHub appearing
in a federation hierarchy would risk advertising an
implementation as a fabric-level fact — an
advertisement-class distortion. Under Topology B,
families advertise scope (what categories they hold)
exactly as capability-advertisement-shaped concerns.

The invariant/mechanics split supports the same
conclusion: hub composition and precedence layering
are mechanics; ownership domains and categories are
invariant-shaped.

Identity issuance remains reserved (F10-OQ1/F10-FC8);
nothing here touches it.
```

## ADR-0143 — Node And Mesh Membership Model

```text
ALIGNED — and directly load-bearing.

ADR-0143 D-4 ratified locator-registry discipline:
the registry holds WHERE, never who/what/authority;
discovery confers nothing; fail-closed.

The federation hierarchy in Topology B is exactly
this shape: the Federated Registry locates
ownership domains and runtime boundaries (where);
the domains hold meaning and authority (who/what).
RegistryHub does not belong at locator level because
it is not a location and not an authority — it is
how a domain resolves entries locally.

Topology A promotes a local resolution mechanism to
locator-level visibility — a small drift against
D-4's holding discipline.
```

## ADR-0144 — Placement Policy Framework

```text
ALIGNED.

Registry locality is a placement-evaluation fact
under D-3's four locality dimensions; it is
consumed by placement policy, not expressed by
federation hierarchy naming. Hiding RegistryHub
keeps placement inputs clean: placement would
consume family/domain advertisement (capability
advertisement) and locality dimensions — not
implementation component names.

No placement boundary (Placement ≠ Authority /
Trust / Membership / Visibility / Governance) is
touched by either topology; Topology B simply
presents fewer opportunities for those boundaries
to erode.
```

## Anti-Pattern Screen

```text
Registry-Becoming-Authority:
  Topology A is the exposure; Topology B forecloses
  it structurally (G-1).

Contract Authority Duplication:
  Neither topology creates contract classes or
  authority. ADR-0140 remains sole contract
  authority.

Silent Concern Closure:
  This analysis closes nothing. F10-OQ1, F10-FC8,
  and the pre-concern analysis of the previous
  report remain exactly where they were.
```

---

# Key Question Verdict

```text
Should RegistryHub appear in the federation
hierarchy at all?

NO — not as a topology node.

RegistryHub is the implementation realising an
ownership domain's registry-entrypoint role.

Federation topologies should expose:

  ownership domains
  runtime boundaries
  registry categories

and hide the registry implementation used to
realise them.

The entrypoint ROLE remains architecturally
meaningful and may be described in architecture
material — as a role, never as the named
component.
```

## Justification Summary

```text
1. Evidence — ECOS-C RC-5 classifies RegistryHub as a
   composite implementation surface; the census records
   it as a facade with intra-instance precedence
   mechanics. It was explicitly not classified as
   registry-of-registries, discovery surface, or
   authority.

2. Structure — the Chorais/Lattice asymmetry shows the
   hub's hierarchy position varying with runtime shape,
   the behaviour of an implementation, not a topology
   entity.

3. Governance — a visible hub node invites
   authority drift and precedence-layer leakage into
   federation questions no doctrine poses.

4. Doctrine — Topology B aligns more tightly with
   ADR-0140 D-6, ADR-0142 advertisement discipline,
   ADR-0143 D-4 locator discipline, and ADR-0144
   placement-input cleanliness.

5. Stability — implementation churn stops being
   topology churn.
```

---

# Constraints Confirmation

This analysis has:

```text
Created no ADR.
Created no authority.
Selected no implementation.
Selected no technology.
Proposed no architecture change.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
```

It refines the previous pre-concern analysis on one point: the
future-state federation topology should depict ownership domains
and registry categories directly, with RegistryHub recorded — as
it is in the programme evidence — as the implementation realising
each domain's registry role, documented separately from the
federation hierarchy.

The registration decision remains the Authority's.
