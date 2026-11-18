# Pre-Future Concern Analysis — Registry Families, Federation, Locality And Mesh Discovery

## ECOS-F Platform Decisions Artefact

---

# Status

```text
Pre-Registration Analysis

NOT a Future Concern Registration
NOT an ADR
NOT an Authority Act
NOT an implementation or technology selection
```

Commissioned by the ECOS-F Architecture Authority under the
Pre-Future Concern Analysis Request.

Deliverable location note: the commissioning act records the path
`ECOS-ecosysytem-expansion` (with a doubled "s"). The real programme
directory is `ECOS-ecosystem-expansion`; this report is stored there,
in `platform-decisions/`, as directed in substance.

---

# Inputs Consumed

## Recorded Programme Material

```text
ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md
(ECOS-C successor charter; O3 and O8 recordings, §2–3)

ECOS-C/ECOS-C-1-REGISTRY-FAMILY-CENSUS.md
(F1–F11 registry-family census; §5 C-R2; §7 census observations)

ECOS-C/ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md
(RC-1 entry-surface census; RC-2 convergence map; RC-5 hub
classification; RC-6 binding points)

ECOS-F-01 Concern Register
(F10-OQ1, F10-FC8 — deferred preserved concerns)
```

## Platform Shared Understanding Material

Evidence, not authority:

```text
.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/
distributed-fabric-model.md
(RegistryHub sections; RegistryHub Integration Note; F10-OQ1)

knowledge-exchange-model.md
(F11-FC12 — Registry Synchronisation, Registry Federation,
Registry Exchange, Cross-Lattice Registry Governance)

collection-model.md
(F8-D9 — Collection discovery is primarily a Registry concern)
```

## Ratified Corpus

```text
ADR-0140 — Canonical Lattice Object Schema
(D-6: Registry Owns Meaning precedence)

ADR-0142 — Distributed Fabric Foundations
(D-4: identity issuance not ratified; D-9)

ADR-0143 — Node And Mesh Membership Model
(D-4: registry-anchored discovery)

ADR-0144 — Placement Policy Framework
(D-2: placement inputs; D-3: locality doctrine)
```

## Caveat On The Emerging Observation

The emerging Registry Family model (Chorais / Lattice / Synaptic
registry families, first-class systems owning their own runtime
registries) was **not located in any repository artefact**. No
recorded material describes that specific model. This report therefore
treats the commissioning act's description of the emerging model as
the authoritative statement of it, and analyses that stated model
against the recorded and ratified corpus.

---

# Terminology Disambiguation

The phrase "registry family" carries **two distinct senses** in the
programme record. Conflating them is the primary accuracy hazard of
this analysis, and this report separates them throughout.

## Sense 1 — Intra-Instance Registry Family (ECOS-C sense)

The family of registries **inside one Chorais instance**:

```text
Canonical Registry

Runtime Registry

Federation Registry

Provider Registry

Capability Registry
```

This is the sense used by the ECOS programme O3 recording
("unify the registry family … under a single resolution model") and by
the ECOS-C registry-family census. Its scope is a singular Chorais
instance.

## Sense 2 — Cross-System Registry Families (Emerging sense)

Families owned by **first-class systems across the ecosystem**:

```text
Chorais Registry Family

Lattice Registry Family

Synaptic Registry Family

Future Registry Families
```

each owning its own runtime registries — for example:

```text
Perspective Registry

Lens Registry

Collection Registry

Contract Registry
```

This is the sense of the emerging Platform Shared Understanding
observation under analysis. Every use of "Registry Families" (plural,
capitalised, system-named) in this report means Sense 2.

---

# RA-01 — Current RegistryHub Model

## Narrative

### What is recorded

The recorded programme posture for RegistryHub is scoped to a
**singular Chorais instance**. ECOS programme outcome O3 records:

```text
One deterministic registry hub —
registry family unified;
semantic (capability-aware) resolution;
RegistryHub as the definitive local registry
entrypoint for a singular chorais instance;
canonical registry layer serving blueprints,
providers, capabilities, extensions
```

(`ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3, quoting
`programme-completion-model.md` §2). The programme map records
RegistryHub (Registry of Registries) as "the definitive local Registry
entrypoint for a singular chorais instance".

ECOS-C executed this posture on evidence:

```text
Entry-surface census (RC-1): twelve evidenced resolution entry
surfaces (E1–E12), all accounted; the package-wide get_entry and
get_backend greps closed.

Resolution convergence (RC-2): runtime resolution is hub-funnelled.
All hub accessors converge into the single get_entry pipeline.
Legacy surfaces enter via governed coercion terminating in hub
construction. The CLI loader composes stdlib and hub sources. The
chord stdlib domain participates via governed handoff only — no
structural convergence.

Hub classification (RC-5): RegistryHub is a composite responsibility
surface — category-registry composition, resolution-enforcement
pipeline host, X.9 enforcement choke point, termination/unwrap
surface, convergence target. Explicitly NOT classified as a
registry-of-registries, NOT as a discovery surface, and NOT as
the authority.
```

Distributed and federation surfaces were recorded by the census as
**FENCED / CONTRACT-ONLY** — no distributed registry absorption
behaviour is evidenced doctrine.

### What is assumed (the act's stated prior assumption)

The commissioning act records the prior mesh assumption:

```text
RegistryHub becomes a flattened mirror of the mesh.

As participants joined a mesh,
personas, interpolators, providers, capabilities
and other registry entries
became visible through RegistryHub.
```

This flattened-mirror-across-mesh model provides:

```text
Location-independent discovery

Simplified candidate selection

Simplified Scena execution

Simplified provider selection
```

with the consumer interacting largely with RegistryHub rather than
with individual mesh participants.

### Precision finding

The flattened-mirror-across-mesh assumption is **broader than the
recorded posture**. The recorded doctrine scopes RegistryHub as the
definitive local entrypoint for one instance, with distributed and
federation surfaces fenced/contract-only. The "remote registry
absorption" behaviour described in the act is an assumption about a
future mesh posture, not evidenced behaviour. This distinction matters
for the verdict: the comparison below is between an *assumed future
flattened mesh topology* and the *emerging Registry Family topology* —
neither is ratified doctrine.

## Current-State Diagram

Flattened RegistryHub topology (as assumed in the act):

```mermaid
flowchart TD
    subgraph Mesh[Mesh]
        A[Chorais Participant A]
        B[Chorais Participant B]
        L[Lattice Participant]
    end
    subgraph RegA[Participant A Local Registries]
        RA1[Personas]
        RA2[Providers]
        RA3[Capabilities]
    end
    subgraph RegB[Participant B Local Registries]
        RB1[Personas]
        RB2[Providers]
        RB3[Capabilities]
    end
    subgraph RegL[Participant L Local Registries]
        RL1[Perspectives]
        RL2[Collections]
        RL3[Capabilities]
    end
    subgraph Hub[RegistryHub]
        ABS[Remote Registry Absorption]
        FLAT[Flattened Registry Mirror]
        RES[Resolution Pipeline]
    end
    CON[Consumer]
    A --> RA1
    A --> RA2
    A --> RA3
    B --> RB1
    B --> RB2
    B --> RB3
    L --> RL1
    L --> RL2
    L --> RL3
    RA1 --> ABS
    RA2 --> ABS
    RA3 --> ABS
    RB1 --> ABS
    RB2 --> ABS
    RB3 --> ABS
    RL1 --> ABS
    RL2 --> ABS
    RL3 --> ABS
    ABS --> FLAT
    FLAT --> RES
    CON --> RES
```

Candidate-selection flow under this model: the consumer queries
RegistryHub alone; the flattened mirror makes every participant's
entries appear location-independent; candidate selection, Scena
execution and provider selection all resolve through the hub's single
resolution pipeline.

---

# RA-02 — Registry Family Model

## Narrative

The emerging model, as stated in the act, replaces a single
absorbing hub with **federated ownership**:

```text
First-class systems own their own runtime registries.

Registry Families exist for:

Chorais
Lattice
Synaptic
future first-class systems

A Federated Registry stands above the families.
```

Under this model:

```text
Perspectives and Lenses are owned by the Chorais Registry Family.

Collections and Contracts are owned by the Lattice Registry Family.

Each family's runtime registries remain first-class and owned.

Consumers discover across families through the
Federated Registry rather than through absorption.
```

The defining shift is from **absorption** (entries are copied or
mirrored into a single hub view) to **federation** (entries remain
owned where they live; discovery reaches across ownership
boundaries).

## Future-State Diagram

```mermaid
flowchart TD
    subgraph ChoraisFamily[Chorais Registry Family]
        CP[Perspective Registry]
        CL[Lens Registry]
        CS[Scena Registry]
    end
    subgraph LatticeFamily[Lattice Registry Family]
        LP[Collection Registry]
        LC[Contract Registry]
    end
    subgraph SynapticFamily[Synaptic Registry Family]
        SR[Synaptic Runtime Registries]
    end
    subgraph FutureFamily[Future Registry Families]
        FF[Unowned Today]
    end
    FED[Federated Registry]
    CON[Consumer]
    FED --> CP
    FED --> CL
    FED --> CS
    FED --> LP
    FED --> LC
    FED --> SR
    FED --> FF
    CON --> FED
```

Candidate-selection flow under this model: the consumer queries the
Federated Registry; the Federated Registry locates which family holds
candidate entries; resolution occurs against the owning family's
registry; the consumer may interact with the family directly for
execution.

---

# RA-03 — Topology Comparison

| Dimension | Flattened RegistryHub | Registry Families | Assessment |
|---|---|---|---|
| **Complexity** | Low at the consumer seam; high at the hub (absorption, deduplication, precedence across absorbed entries) | Distributed: each family owns its own resolution; federation adds a discovery layer | Families trade hub complexity for federation complexity; hub complexity currently has no evidenced distributed design at all |
| **Ownership** | Ambiguous — absorbed entries carry their origin but resolve under the hub; ECOS-C explicitly withheld authority designation | Crisp — each family owns its registries; ownership is visible in the topology | Families are a clear improvement; the flattened model sits uneasily with Registry Owns Meaning (ADR-0140 D-6) |
| **Autonomy** | Participants surrender registry autonomy to the hub view | Families remain sovereign; federation is their choice | Families improve autonomy |
| **Discoverability** | Maximal apparent simplicity — one entrypoint, location-independent | Requires traversal across families; complexity depends on federation boundary design (RA-06) | Flattened wins on apparent simplicity; families win on truthfulness of what is discovered |
| **Scalability** | Hub becomes a scaling bottleneck and single point of divergence; absorption cost grows with mesh size | Families scale independently; federation load grows with families, not with entries | Families improve scalability |
| **Governance** | Hub risks becoming de facto governance surface — Registry-Becoming-Authority anti-pattern | Governance stays with owning systems; federation conveys location, not authority | Families align with ratified doctrine |
| **Mesh alignment** | Conflicts with ADR-0143 D-4 posture (registry holds where, never who/what/authority); absorption pulls who/what into the hub | Aligns — families hold who/what; federation holds where | Families are mesh-aligned; the flattened model drifts against ADR-0143 |

## Candidate Selection Assessment

```text
Flattened model:
  Candidate selection is trivially simple
  but silently transcribes ownership:
  the consumer cannot tell whether a candidate
  is authoritative, mirrored, or stale.

Registry Families model:
  Candidate selection is ownership-explicit:
  every candidate resolves through its owning family.
  Consumer simplicity depends on the quality of the
  Federated Registry interface, not on absorption.
```

The flattened model's simplicity is real but paid for by transcription
risk; ECOS-C's convergence evidence showed how much governance
machinery (security gate, precedence arbitration, enforcement hooks)
is needed to make hub-funnelled resolution safe *within one instance*.
No equivalent machinery has ever been designed for cross-mesh
absorption.

## Overall Classification

```text
Registry Families relative to the flattened
RegistryHub assumption:

Improvement    — ownership, autonomy, scalability,
                 governance alignment, mesh alignment
Refinement     — discoverability remains simple in
                 principle; location transparency is
                 preserved through federation rather
                 than absorption
Deviation      — from the act's stated prior assumption,
                 yes; but the assumption itself was never
                 evidenced doctrine and sits against
                 ADR-0140 D-6 and ADR-0143 D-4
Regression     — none identified
Incompatibility — none identified; alignment with the
                 ratified corpus is strong (RA-09)
```

---

# RA-04 — Replication Model

Implications only. No solution is prescribed.

| Model | Description | Flattened Model Implication | Families Model Implication |
|---|---|---|---|
| **Mirror replication** | Full copy of remote registry state | The default posture — the hub *is* a mirror. Divergence between origin and mirror is structural: every update needs propagation, and precedence arbitration must resolve origin-vs-mirror conflicts. Version staleness is invisible to consumers. | Unnecessary as a default. Each family holds authoritative state; the Federated Registry needs only location and reachability, not content. If mirror replication were adopted between families, it would recreate the flattened model's divergence problem inside the federation. |
| **Partial replication** | Selected entries replicated (e.g. frequently used capabilities) | Selection criteria become an undeclared policy layer — who chooses what replicates, and by what precedence? This is placement policy arriving through the back door (ADR-0144 D-2 input discipline would apply). | Natural fit for hot-path optimisation: a family may cache a remote family's entries while the origin remains authoritative. Selection criteria remain the *consuming* family's operational concern, consistent with locality-as-optimisation doctrine. |
| **Cache replication** | Entries cached at point of use with expiry | The hub's cache would need eviction semantics for absorbed entries; staleness windows become part of the consumer contract implicitly. | Cleanest fit. Caching is already a distinct acquisition concern separated from hydration and replication by ADR-0144 (F10-OQ4 ratification). Cache replication preserves authority at the origin by construction. |
| **Full mesh replication** | Every participant holds every registry | Maximises availability, maximises divergence risk, and makes every update a mesh-wide event. This is the flattened model taken to its limit. | Would dissolve the family model — if everything replicates everywhere, ownership becomes nominal. Full mesh replication is the one posture that families and flattening converge on, and both inherit the same divergence problem. |

```text
Key implication:

Replication pressure is what makes the flattened
model expensive. The flattened model converts a
discovery question ("where does this live?") into
a data-movement question ("copy this everywhere").

Registry Families keep discovery a location question
and make replication an opt-in operational optimisation.
```

---

# RA-05 — Delegation Model

Implications only.

| Model | Description | Complexity | Consumer Impact | Failure Modes |
|---|---|---|---|---|
| **RegistryHub delegates** | Hub forwards lookups to participant registries at query time | Hub must track participant reachability, timeouts, and fallback precedence — effectively a distributed resolution pipeline with no recorded design | Consumer experience preserved (single entrypoint) but latency and availability now depend on remote participants | Participant unreachable → hub must choose between fail, degrade, or serve stale mirror. Each choice is a semantic decision the flattened model never authored. |
| **Federated Registry delegates** | Federation layer routes to the owning family | Same tracking problem, but bounded: delegation is family-to-family, not entry-to-entry. Ownership makes routing deterministic. | Consumer queries the federation, resolves through the owning family. One more hop than the flattened model, but the hop is ownership-honest. | Family unreachable → federation reports location with unavailable status. Fail-closed is natural and matches ADR-0143 D-4's fail-closed discovery posture. |
| **Registry Family delegates** | A family forwards to another family for specific entry classes | Deepest coupling — cross-family delegation chains can form; cycles need prevention | Consumer may not know which family ultimately resolved | Delegation chains blur ownership again, recreating the flattened model's opacity problem inside a family topology. |

```text
Key implication:

Delegation under the flattened model must invent
fallback semantics, because absorption and delegation
compete (is the mirror or the origin authoritative
when they disagree?).

Delegation under Registry Families composes with
ownership: the origin is authoritative by construction,
so failure semantics are fail-closed with a location
report, matching ratified discovery doctrine.
```

---

# RA-06 — Federation Boundaries

Candidate boundaries for both approaches. Explicitly indicative.

## Flattened Model Boundary

```text
Local:      nothing beyond the hub's own administration.
            All registry content becomes federated
            by absorption.

Federated:  everything — personas, providers,
            capabilities, perspectives, collections,
            contracts.

Authoritative: structurally ambiguous.
            The origin registers; the hub resolves.
            Authority is implicit in precedence
            configuration rather than visible in
            topology.

Discoverable: everything the hub has absorbed,
            regardless of origin freshness.
```

```mermaid
flowchart TD
    subgraph Flattened[Flattened Boundary]
        HUB[RegistryHub]
        ORIGIN[Origin Participant Registries]
        EVERYTHING[All Registry Content]
        ORIGIN --> HUB
        HUB --- EVERYTHING
        NOTE1[Authoritative at origin]
        NOTE2[Resolvable at hub]
    end
```

## Registry Families Boundary (candidate)

```text
Local:      each family's runtime registries —
            authoritative state, resolution semantics,
            lifecycle, and versioning stay with the
            owning system.

Federated:  location and reachability of families;
            family-level advertisement of what each
            holds. Entry content stays local.

Authoritative: always the owning family.
            The Federated Registry holds where,
            never who/what/authority — the same
            discipline ADR-0143 D-4 ratified for
            locator registries.

Discoverable: family existence, family scope,
            and entry locators. Resolution depth
            is the consumer's choice.
```

```mermaid
flowchart TD
    subgraph Families[Federated Families Boundary]
        FED[Federated Registry]
        LOCAL1[Family A Authoritative State]
        LOCAL2[Family B Authoritative State]
        LOC1[Location of A]
        LOC2[Location of B]
        FED --> LOC1
        FED --> LOC2
        LOC1 -.stays local.-> LOCAL1
        LOC2 -.stays local.-> LOCAL2
        NOTE3[Federation holds where only]
    end
```

```text
Key implication:

The Registry Family boundary is a strict
improvement in boundary honesty:

what is federated is exactly "where",
what is local is exactly "meaning and authority".

The flattened boundary federates meaning itself,
which is precisely the transcription risk
that Registry Owns Meaning (ADR-0140 D-6)
exists to prevent.
```

---

# RA-07 — Registry Locality

Whether locality should be hidden, visible, or partially visible,
per consumption context:

| Context | Recommendation | Rationale |
|---|---|---|
| **Provider discovery** | **Hidden** at the consumer seam, **visible** to the Federated Registry | The consumer asks "who provides this capability?"; the federation resolves which family. Locality is a routing detail. Hidden locality preserves the flattened model's genuine benefit without absorption. |
| **Candidate selection** | **Partially visible** | Ownership family should be visible (it is provenance, not location). Physical/network placement of the candidate should not be, unless the consumer is itself a placement policy consumer (ADR-0144 D-2 permits capability advertisement as a placement input; placement policy may legitimately consume locality dimensions per D-3). |
| **Scena execution** | **Visible** at the execution boundary | Execution is where locality becomes operational reality — latency, availability, and traversal cost are real. A Scena executing against a remote family's registry participates in a different locality envelope than a local one. Execution-context visibility is consistent with ADR-0144 D-3's treatment of locality as an evaluation dimension, not hidden doctrine. |
| **Registry traversal** | **Visible** | Traversal budget (F9-FC10, resolved by ADR-0144) exists precisely because cross-node/cross-family traversal costs are real. Budget accounting is meaningless if locality is hidden from the traversing agent. |

```text
Consistency check against ratified doctrine:

Hidden-at-discovery / visible-at-execution matches
ADR-0143 D-4 (discovery confers nothing, holds where
not who/what) and ADR-0144 D-3 (locality is an
evaluation dimension, operational optimisation
encouraged, semantic optimisation prohibited).

Locality visible to traversal budgeting matches
ADR-0144's traversal-budget doctrine.

Nothing in this table requires doctrine change.
```

---

# RA-08 — Identity And Addressability

Implications only. No standards are defined.

The act offers candidate addressability shapes:

```text
persona://planner
chorais://planner
chorais://local/persona/planner
lattice://finance/perspective/security
```

## Implications Under The Flattened Model

```text
Absorption erases namespace: a persona absorbed from
participant B and a persona registered locally cannot
be distinguished by identifier alone unless the hub
invents origin-qualifying names — which is
namespace-fragmentation through the back door.

The flattened model must either accept ambiguity
(two persona://planner entries from two participants)
or mutate identifiers during absorption —
a transcription act on identity itself.
```

## Implications Under Registry Families

```text
Family-scoped namespaces (chorais://, lattice://,
synaptic://) make ownership part of identity.
Identity becomes honest: an identifier states which
first-class system owns the referent.

Path-qualified forms (chorais://local/persona/planner,
lattice://finance/perspective/security) introduce
scope-hierarchy within a family — local vs federated
scope, and partition scoping.

Each additional path segment is an addressability
decision that will propagate into every registry,
locator, exchange record, and contract that carries
identifiers.
```

## Tensions To Record

```text
T-1  Identity issuance remains unratified.
     F10-OQ1 and F10-FC8 preserve the registry venue
     and bootstrap questions, and ADR-0142 D-4
     explicitly declined to ratify identity issuance.
     Namespace schemes under Registry Families are
     identity-issuance-adjacent. Any future concern
     must respect that boundary.

T-2  ADR-0140 D-6 Registry Owns Meaning is absolute.
     Family-scoped namespaces *reinforce* this
     precedence (the identifier names the owner),
     which is a point of alignment, not tension.

T-3  Cross-family references create a new identity
     relationship: a Lattice artefact referencing a
     Chorais-owned persona. Today's record model has
     no recorded semantics for cross-system
     identifier resolution, version pinning across
     families, or what happens when a referenced
     family's entry version-forks.

T-4  Addressability stability: family namespaces
     entrench first-class system names into
     identifiers. Renaming, splitting, or merging
     families later becomes a breaking identity
     migration. The flattened model has the same
     problem with the hub's own identity; families
     multiply the instances of it.
```

```text
Key implication:

Identity/addressability is the dimension where
Registry Families create genuinely new
architecture-facing questions that no preserved
concern's recorded scope currently names.
```

---

# RA-09 — Mesh Compatibility Assessment

Compatibility against the ratified distributed-fabric doctrine,
without proposing architecture changes:

## ADR-0142 — Distributed Fabric Foundations

```text
COMPATIBLE.

Registry Families do not touch fabric identity,
capability advertisement, routing discipline, or
fabric invariants. Family advertisement of scope
("this family holds perspectives and lenses") is
a capability-advertisement-shaped concern and composes
with ADR-0142 D-2/D-3 advertisement doctrine.

No doctrine of ADR-0142 is challenged. Identity
issuance remains reserved (T-1 above), consistent
with ADR-0142's deliberate deferral.
```

## ADR-0143 — Node And Mesh Membership Model

```text
COMPATIBLE — and load-bearing.

ADR-0143 D-4 ratified registry-anchored discovery:
the locator registry holds WHERE, never who/what or
authority; discovery confers nothing; fail-closed;
no exclusive dependence on broadcast.

Registry Families instantiate exactly this shape at
ecosystem scale: the Federated Registry is a locator
surface holding where; the families hold who/what and
authority. Membership, participation, availability and
lifecycle doctrine are consumed unchanged.

The flattened model, by contrast, pulls who/what INTO
the resolving surface — a drift against D-4's
holding discipline.
```

## ADR-0144 — Placement Policy Framework

```text
COMPATIBLE.

Registry Families consume placement doctrine rather
than altering it: family locality (which envelope a
registry occupies) is a legitimate placement input
dimension under D-3's four locality dimensions, and
registry-replication/cache placement decisions are
exactly the acquisition-trio doctrine (hydration /
caching / replication) ratified under F10-OQ4.

Placement policy would consume family advertisement
as capability advertisement; no new authority, trust,
membership, or visibility construct is created by
the family model itself.

Caveat: if locality visibility policy (RA-07) were
later treated as governance rather than as
placement-evaluation posture, it would collide with
ADR-0144's Placement ≠ Visibility boundary. The
family model does not require that collision; the
analysis records it as a watch-item.
```

## Anti-Pattern Screen

```text
Registry-Becoming-Authority:
  The flattened model is the exposure — an absorbing
  hub is structurally positioned to become a
  de facto authority over all registry meaning.
  Registry Families structurally foreclose this by
  keeping authority with owning systems.

Contract Authority Duplication:
  Registry Families create no contract class and no
  contract authority. ADR-0140 remains sole contract
  authority. Family registry entries that ARE contract
  artefacts (e.g. Lattice Contract Registry) remain
  schema-governed by ADR-0140 unchanged.

Silent Concern Closure:
  Nothing here closes F10-OQ1, F10-FC8, or any
  preserved concern. This analysis registers nothing
  and dispositions nothing.
```

## Mesh Compatibility Verdict

```text
Registry Families are compatible with the ratified
corpus — ADR-0142, ADR-0143, ADR-0144 — without
doctrine amendment, and are structurally MORE aligned
with ADR-0140 D-6 and ADR-0143 D-4 than the flattened
model is.

The flattened-mirror mesh assumption is the posture
that sits in tension with ratified doctrine, not the
family model.
```

---

# Coverage Against The Preserved Concern Record

Before the verdict: how much of the emerging model's space is
already owned by preserved concerns?

```text
F10-OQ1  RegistryHub Ownership Model
         (RegistryHub as Chorais Capability vs
         Shared Ecosystem Capability — deferred,
         preserved)
         Registry Families are effectively a third
         answer that dissolves the binary: no single
         hub owns the ecosystem's registries; each
         first-class system owns its own, and the
         federation is a locator surface. Directly
         relevant to how this concern is eventually
         dispositioned.

F10-FC8  Bootstrap Registry Dependency
         (RegistryHub Shared Ecosystem Fabric
         candidate — deferred, preserved; trigger
         now satisfied)
         Registry Families reshape this candidate:
         the shared-ecosystem-fabric role moves from
         "one hub absorbing everything" to
         "federation of owned families". Directly
         relevant.

F11-FC12 Registry Synchronisation / Federation /
         Exchange / Cross-Lattice Registry Governance
         (preserved in the F:11 knowledge-exchange
         shared-understanding register — evidence,
         not authority)
         Directly covers registry federation and
         cross-system registry governance dimensions.

F10-FC3  Knowledge Distribution Networks
         (preserved)
         Adjacent: registry replication across
         families is a distribution-network-shaped
         concern.
```

```text
Coverage conclusion:

The ownership, bootstrap-dependency, federation and
exchange dimensions of the Registry Family model
are already owned by preserved concerns.

The dimensions NOT named by any preserved concern's
recorded scope:

  N-1  Family-scoped identity/addressability
       namespaces and cross-family reference
       semantics (RA-08, T-1 through T-4).

  N-2  Family advertisement as a first-class
       advertisement class in the fabric model —
       what a Registry Family advertises, and how
       family advertisement composes with
       ADR-0142 capability advertisement.

  N-3  Registry-locality visibility policy across
       discovery / selection / execution / traversal
       (RA-07), as distinct from knowledge-locality
       doctrine already ratified in ADR-0144 D-3.
```

---

# Final Recommendation

```text
FUTURE CONCERN RECOMMENDED
```

## Justification Against The Act's Axis

```text
Improvement     Registry Families improve ownership,
                autonomy, scalability, and governance
                alignment relative to the flattened
                assumption.

Refinement      Location-independent discovery — the
                flattened model's genuine benefit — is
                preserved under families through a
                locator-style federation rather than
                absorption. This is a refinement of the
                intent, not a loss of it.

Deviation       The model deviates from the act's
                stated prior assumption. But the
                assumption was never evidenced doctrine:
                the recorded posture (ECOS O3, ECOS-C
                census) scopes RegistryHub to a singular
                Chorais instance with distributed surfaces
                fenced/contract-only. The deviation is
                from an assumption, not from doctrine —
                and the direction of deviation is TOWARD
                ratified doctrine (Registry Owns Meaning;
                registry-holds-where).

Regression      None identified.

Incompatibility None identified. Registry Families are
                compatible with ADR-0142, ADR-0143 and
                ADR-0144 without doctrine amendment, and
                resolve toward the anti-pattern screen
                rather than against it.
```

## Why "Future Concern" And Not "Significant Future Concern"

```text
1. The significant architecture-facing substance —
   registry ownership venue (F10-OQ1), bootstrap
   registry dependency (F10-FC8), registry
   federation/exchange (F11-FC12), distribution
   (F10-FC3) — is already owned by preserved
   concerns. A new concern would partially duplicate
   owned space.

2. The ratified corpus bounds the emerging model well:
   it is compatible with ADR-0142/0143/0144 as
   recorded, and its risky directions (absorption-as-
   authority, semantic federation) are already
   foreclosed by ratified doctrine and the recorded
   anti-pattern set.

3. What remains genuinely NEW and unowned is narrow:
   family identity/addressability namespaces (N-1),
   family advertisement class (N-2), and
   registry-locality visibility policy (N-3). These
   are real, architecture-facing, and currently named
   by no preserved concern — but they are bounded
   questions, not open-ended ones.
```

## Recommended Shape Of The Future Concern

Advisory only — the registration decision is the Authority's:

```text
A single future concern scoped to the three unowned
dimensions (N-1, N-2, N-3), explicitly consuming
F10-OQ1 and F10-FC8 as adjacent preserved concerns
rather than superseding them, and explicitly bound by:

  ADR-0140 D-6 (Registry Owns Meaning)
  ADR-0142 D-4 (identity issuance reserved)
  ADR-0143 D-4 (locator holds where, never who/what)
  ADR-0144 D-2/D-3 (placement inputs; locality
                    as evaluation dimension)
```

---

# Constraints Confirmation

This analysis has:

```text
Created no ADR.
Created no authority.
Selected no implementation.
Selected no technology.
Registered no concern.
Dispositioned no preserved concern.
Modified no doctrine.
```

Its sole output is the determination that the Registry Family model
represents **improvement and refinement, with deviation from an
unratified assumption but no regression and no incompatibility** —
and that the unowned residue of that model is worth a future concern.

The registration decision remains the Authority's.
