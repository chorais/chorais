# ADR Catalogue 01 — Registry Adoption
## Artefact: D-ADR-1 — adr-catalogue-01.md

**Programme:** REGISTRY-ARCHITECTURE  
**Tranche:** RA-ADR:1 — Registry Adoption ADR Discovery  
**Status:** SUBMITTED  
**Date:** 2026-11-25  
**Executor:** ZED  
**Tech Lead:** Authority  

---

# 1. Purpose

This artefact answers:

```text
Which ADRs are required?
```

before answering:

```text
What should those ADRs contain?
```

It converts adopted doctrine (RA-CORE:1 → RA-FED:5)
and the reconciliation ruling (AD-PRR-01-01) into a
governed ADR inventory: scope, dependencies,
ownership, sequencing and readiness.

It does not author any ADR. It does not create
implementations, runtime designs or doctrine. It does
not resolve CRI-LT-1 except by identifying ADR
dependencies on its evidence.

---

# 2. Settled Inputs

Not reopened.

## Adopted Doctrine

```text
TM-1     Domains Own
FM-7     Families Hold
TY-8     Type Is Declared
RL-M     Relationships From References
AD-1     Advertisement Is Declaration
AP-M     Declarations Are Exercised
INV-2    Seven-Gate Exercise Chain
INV-4    Discovery Yields Candidates
CAP-1
CMP-2    Declared-Policy Compatibility
FED-1    Authority Domain Federation
FED-2    Visibility ≠ Propagation
FED-4    Authority Boundary = Federation Boundary
DIS-1..DIS-8
CON-2    Equivalent Understanding
CON-3    Authority Agreement
TR-1..TR-5
TR-LAYER-1
FR-CAN-1 Failure Registry FF-1..FF-10
OC-01 / OC-01A / OC-01B
FED-Q1, CL-1..CL-11, MESH-1, CRI-LT-1
```

## Ruling

```text
AD-PRR-01-01

  CRI-1 RESOLVED
  CRI-2 PARTIALLY VALIDATED
  ED-29 SUBSTANTIALLY EXPLAINED (retired)
  ED-30 PARTIALLY RESOLVED (retired)
  Single Logical Surface ARCHITECTURALLY ACHIEVABLE
  ARM-01 Readiness Matrix
  ADR Sequencing Waves 1–3
  CRI-LT-1 Validation Plan Stages 1–5
  AP-M/INV-2 explicit reconciliation commissioned
```

## Open ADR Sources

```text
ED-29 residuals  → family governance/lifecycle,
                   sub-lattice, flattening, mechanics
ED-30 residuals  → identity stability (KQ-05),
                   reference churn (RIA-10),
                   contextual resolution
ED-33            → precedence-overlay reconciliation
                   (no silent migration)
```

---

# 3. Catalogue Method

## Readiness Rule (§10)

```text
READY      traceable doctrine exists; the ADR
           ratifies or decides within it

PARTIAL    doctrine inputs exist but open
           questions are large relative to
           settled positions

PREMATURE  no traceable doctrine base; or
           completion blocked on evidence the
           programme has not produced
```

No ADR is marked READY without cited doctrine.

## Evaluation Areas (§8)

Every ADR carries: Scope, Doctrine Inputs,
Open Questions, Success Criteria, Implementation
Impact (RegistryHub, Lattice, Federation, CRI-LT-1).

## Merge/Split Discipline (§9)

A proposal is merged when the merged ADR decides
one concept boundary against one doctrine base and
a split would invert dependency or duplicate inputs.
A proposal is split when a distinct authority
commission, a distinct decision object, or a
distinct evidence base exists.

---

# 4. Domain Map (AC-ADR-7)

| Domain | ADRs |
|---|---|
| Identity | ADR-ID-01 |
| Addressability | ADR-ADDR-01 |
| Resolution | ADR-RES-01, ADR-RES-02 |
| Federation | ADR-FED-01 |
| Discovery | ADR-DISC-01 |
| Trust | ADR-TRUST-01 |
| Families | ADR-FAM-01, ADR-FAM-02 |
| Mesh Participation | ADR-MESH-01 |

Explicitly excluded from the eight domains:

```text
IA-09 Mesh Re-Evaluation subsystem
     PREMATURE — knowledge-evolution domain,
     separate track (ARM-01; PRR-01 §5 A-1)
```

---

# 5. Inventory Review (§9) — Merge/Split Determinations

Thirteen proposals were evaluated. Ten ADRs result.

| §9 Proposal | Determination | Evidence |
|---|---|---|
| Identity Model | **ADR-ID-01** | Ratification of adopted grammar; doctrine base: RA-CORE:1 identity, TY-8, RL-M, FED-1 |
| Identity Stability | **MERGED → ADR-ID-01** (second decision axis) | Stability (KQ-05, RIA-10) is decided against the same identity grammar and doctrine base; a split ADR would have to restate the grammar first — dependency inversion |
| Addressability Model | **ADR-ADDR-01** | Locator concept ratification (RR-05 boundary); doctrine base: RL-M, FED-4, DIS-8 |
| Locator Grammar | **MERGED → ADR-ADDR-01** | The grammar is the core decision content of addressability; a model without its grammar would be empty; RR-05 treats Identifier/Locator as one boundary |
| Resolution Model | **ADR-RES-01** | Resolution = authority consultation at source (DIS-3, DIS-8); doctrine base: INV-2, INV-4, TR-LAYER-1 |
| Resolution Regimes | **MERGED → ADR-RES-01** (sub-decision) | Regime taxonomy (RR-03, RC-04/RC-05) presupposes the resolution model; a regimes-only ADR inverts dependency |
| AP-M/INV-2 Reconciliation | **SPLIT → ADR-RES-02** | Explicitly commissioned as a distinct authority activity (AD-PRR-01-01 §8; ED-33 registered) with a no-silent-migration gate; targets a specific recorded conflict in existing mechanics — merging would bury a commissioned activity inside a ratification ADR |
| Federation Model | **ADR-FED-01** | Ratification of FED-1/FED-2/FED-4/DIS-5 |
| Discovery Model | **ADR-DISC-01** | Ratification of DIS-1..DIS-8, AD-1 chain |
| Trust & Provenance | **ADR-TRUST-01** | Ratification of TR-1..TR-5, TR-LAYER-1, PR-1..PR-6 |
| Family Governance | **ADR-FAM-01** | FFM-01/02 residuals; governance boundaries under TM-1/FM-7 |
| Family Lifecycle | **MERGED → ADR-FAM-01** | Lifecycle decisions (creation, retirement, member-domain disposition) are governance decisions over the same holding boundaries; splitting separates who-may from what-happens artificially |
| Family Federation | **ADR-FAM-02** | FFM-06/07/08 residuals; flattening, sub-lattice, mechanics — distinct decision object from governance, matching AD-PRR-01-01 Wave 3 naming |

Result: **10 ADRs** — 7 READY, 3 PARTIAL, 1
explicit exclusion (PREMATURE).

---

# 6. ADR Inventory

---

## ADR-ID-01 — Registry Identity Model

**Domain:** Identity · **Readiness:** READY · **Priority:** P1 · **Wave:** 1

### Scope

Ratify the registry identity model in ADR form:

```text
registry identity grammar
    namespace/name@version

identity as declaration (TY-8 alignment)

identity reservation and default namespace

the Identifier concept of the layered
    Identifier / Locator / Discovery Expression
    boundary (RR-05), ratified in form
```

Second decision axis (absorbed Identity Stability):

```text
identity stability under reorganisation (KQ-05)

reference churn repair policy (RIA-10)
    cross-linked to RL-M and ADR-RES-01
```

### Doctrine Inputs

```text
RA-CORE:1 identity doctrine
TY-8    Type Is Declared
RL-M    Relationships From References
FED-1   Authority Domains as participants
ED-30 residuals (retired; KQ-05, RIA-10)
```

### Open Questions

```text
Issuance mechanics posture (who may mint,
    reserve, retire identities)
Identity stability policy under family or
    namespace reorganisation (KQ-05)
Reference churn repair obligations and
    their failure semantics (RIA-10)
Ownership-in-identity posture (whether
    ownership is encoded in or referenced
    by identity)
```

### Success Criteria

```text
Identity grammar ratified without runtime,
    language or storage coupling
Stability position recorded with typed
    failure semantics consistent with
    OC-01B / FR-CAN-1
No reopened doctrine
```

### Implementation Impact

```text
RegistryHub   identity machinery already conforms
              (PRR-01 §5 A-4) — validation target,
              no redesign implied
Lattice       Stage 2 must implement the grammar
              from doctrine alone (CRI-LT-1 Stage 2
              success criterion)
Federation    identity is the provenance anchor
              (PR-1/PR-2) consumed by
              ADR-TRUST-01
CRI-LT-1      Stage 1 identity evidence; grammar is
              a Stage 2 pass condition
```

---

## ADR-ADDR-01 — Registry Addressability Model

**Domain:** Addressability · **Readiness:** READY · **Priority:** P1 · **Wave:** 1

### Scope

Ratify the addressability model and locator grammar
(absorbed Locator Grammar):

```text
the Locator concept of the layered boundary
    (RR-05), ratified in form

locator grammar for addressing declared state

addressability distinct from identity and
    from discoverability (DIS-6, DIS-7)

wildcard grammar boundary

ownership-in-identity posture
```

### Doctrine Inputs

```text
RL-M    Relationships From References
FED-4   Authority Boundary = Federation Boundary
DIS-8   Federated Discovery Model
INV-4   Discovery Yields Candidates
RA-CORE:1 record/identity structure
ED-30 residuals (retired; locator discipline)
```

### Open Questions

```text
Locator schema set — IA-09's locator schemas
    were never delivered (ACA-07 D-6;
    recorded internal inconsistency). The ADR
    must decide the canonical locator grammar
    without inheriting that debt
Wildcard/addressing-policy boundary
How locators reference across authority
    boundaries without transferring authority
    (FED-4 consistency)
```

### Success Criteria

```text
Locator grammar ratified; addressability
    demonstrably distinct from identity and
    discoverability
Cross-boundary addressing consistent with
    FED-4 and fail-closed posture
```

### Implementation Impact

```text
RegistryHub   addressability surfaces align to the
              ratified grammar; existing reference
              structures (RL-M) carry over
Lattice       Stage 2 implements locator grammar;
              prerequisite for resolution
Federation    locators are the discovery-selection
              substrate consumed by ADR-DISC-01
CRI-LT-1      Stage 1 addressability evidence
```

---

## ADR-RES-01 — Registry Resolution Model

**Domain:** Resolution · **Readiness:** READY · **Priority:** P1 · **Wave:** 1

### Scope

Ratify the resolution model and decide the regime
questions (absorbed Resolution Regimes):

```text
resolution = authority consultation at source
    (DIS-3, DIS-8); resolution never fabricates
    local authority

regime taxonomy: the five recorded regimes and
    their divergent "latest" semantics (RR-03)
    must be reconciled into one model with
    consistent meaning (RC-04)

negotiation polarity: min-version vs max-version
    resolved to one doctrine-consistent posture

failure posture: silent fallback ELIMINATED in
    favour of INV-2 conditions-not-records and
    OC-01B fail-closed (RC-05 resolution)

contextual-resolution scope (ED-30 residual):
    how resolution context is chosen and
    constrained
```

### Doctrine Inputs

```text
INV-2   Seven-Gate Exercise Chain
INV-4   Discovery Yields Candidates
DIS-3   Resolution Creates Authority Access
DIS-8   Federated Discovery Model
TR-LAYER-1  Layered Trust
FR-CAN-1    FF-4 Resolution Failure
AP-M    Declarations Are Exercised
RR-03 / RC-04 / RC-05 (reconciliation corpus)
ED-30 residuals (retired; contextual resolution)
```

### Open Questions

```text
Canonical regime set and per-regime semantics
Negotiation polarity decision
Context selection and constraint rules
Interaction of resolution context with
    compatibility evaluation (CMP-2)
```

### Success Criteria

```text
One resolution model; regime-consistent
    "latest" semantics; one negotiation polarity
Silent fallback classified as a governance
    failure path, not an acceptable default
Every resolution failure typed per FR-CAN-1
```

### Implementation Impact

```text
RegistryHub   the precedence-overlay funnel is
              resolution mechanics — this ADR sets
              the model ADR-RES-02 reconciles
              against; overlay tests encode current
              mechanics and will require rework
              (inference from test names, PRR-01
              Stream E)
Lattice       Stage 2 resolution implementation;
              prerequisite for federation stages
Federation    cross-estate resolution is defined
              here and consumed by ADR-FED-01
CRI-LT-1      Stage 1 resolution evidence; Stage 3
              authority resolution across estates
```

---

## ADR-RES-02 — AP-M / INV-2 Reconciliation (ED-33)

**Domain:** Resolution · **Readiness:** READY · **Priority:** P1 · **Wave:** 1 (after ADR-RES-01)

### Scope

Perform the explicitly commissioned reconciliation:

```text
the RegistryHub precedence-overlay chain
runtime_hub > workspace_overlay > scena_overlay >
plugin_override > loader_discovery > stdlib_default
with its governed coercion funnel terminating in
hub construction

reconciled against
AP-M    Declarations Are Exercised
INV-2   seven-gate chain; failures are conditions,
        not records; fail-closed
```

The ADR decides what the overlay mechanics must
become to be doctrine-conformant. Per AD-PRR-01-01 §8:

```text
REQUIRES EXPLICIT AUTHORITY RECONCILIATION

NO SILENT MIGRATION PERMITTED
```

### Doctrine Inputs

```text
AP-M, INV-2, OC-01B, INV-4, FR-CAN-1
ED-33 (registered commission)
PRR-01 §5 A-4 (recorded conflict; TOP L192-194
    verified)
AD-PRR-01-01 §8
```

### Open Questions

```text
Which overlay layers are declarations (and thus
    exercisable per AP-M) versus coercion inputs
Whether hub construction terminates a resolution
    (a condition) or silently substitutes meaning
The chord-stdlib governed-handoff exception
    (loader_discovery / stdlib_default layer)
    requires an explicit doctrine-compatible
    reading
```

### Success Criteria

```text
Recorded conflict resolved by explicit authority
    act — no silent migration
Resulting mechanics classifiable under
    FR-CAN-1 with typed failures
Contract tests encoding the old mechanics
    reworked to encode the reconciled behaviour
```

### Implementation Impact

```text
RegistryHub   direct: this is the alignment ADR for
              RegistryHub resolution mechanics
              (CRI-LT-1 Stage 1 precondition)
Lattice       indirect: Lattice builds from doctrine
              and must not inherit the conflict
Federation    conformant failure posture is a
              federation participation condition
CRI-LT-1      Stage 1 (single-implementation
              alignment) gates on this ADR
```

---

## ADR-FED-01 — Registry Federation Model

**Domain:** Federation · **Readiness:** READY · **Priority:** P1 · **Wave:** 2

### Scope

Ratify the federation architecture in ADR form:

```text
FED-1  Authority Domains are the federation
       participants
FED-2  Visibility ≠ Propagation
FED-4  Authority Boundary = Federation Boundary
DIS-5  Authority Visibility Model — state
       authoritative at source; visibility
       federates
federation payload: authoritative declared state
       expressed through visibility, discovery
       and resolution relationships
       (AD-PRR-01-01 §13 AC-FED-2)
```

### Doctrine Inputs

```text
FED-1, FED-2, FED-4, DIS-5, DIS-8
CON-2, CON-3, TR-LAYER-1
TM-1, AD-1, AP-M
OC-01 / OC-01A / OC-01B
FR-CAN-1
```

### Open Questions

```text
None architectural — this is a ratification ADR.
Residual policy questions (per-relationship
    visibility choices) route to ADR-DISC-01 and
    ADR-FAM-02, not here.
```

### Success Criteria

```text
Federation model ratified with no language,
    runtime, transport or implementation
    dependence
Replica Equality remains rejected; Equivalent
    Understanding (CON-2) unchanged
```

### Implementation Impact

```text
RegistryHub   no distributed machinery exists to
              unwind (contract-only surfaces) —
              ratification is forward-looking
Lattice       Stages 2–3 federation implementation
              derives scope directly from this ADR
Federation    the governing ADR for the domain
CRI-LT-1      Stages 3–5 validate against this
              model; dependencies identified, not
              resolved (§3 non-purpose)
```

---

## ADR-DISC-01 — Registry Discovery Model

**Domain:** Discovery · **Readiness:** READY · **Priority:** P2 · **Wave:** 2

### Scope

Ratify the discovery architecture:

```text
visibility chain: Advertise → Visible → Discover
    → Resolve → Validate → Invoke (extended by
    TR-4 provenance/trust insertion)

DIS-1  discovery consumes visibility
DIS-2  advertisements create visibility (AD-1)
DIS-6  visibility ≠ discoverability
DIS-7  discoverable ≠ resolvable
discovery yields candidates only (INV-4)

visibility policy scoping residue (NEST N-3):
    per-activity visibility policy as a
    declared-policy concern (CMP-2 alignment)
```

### Doctrine Inputs

```text
DIS-1..DIS-8, AD-1, INV-4, CMP-2
NEST residue (per-activity visibility policy)
```

### Open Questions

```text
Visibility policy expression surface — what is
    declared, where policy is attached, and how
    policy refusal is classified (FF-7 Policy
    Failure consistency)
```

### Success Criteria

```text
Discovery model ratified; visibility policy
    questions resolved within declared-policy
    doctrine without new mechanisms
```

### Implementation Impact

```text
RegistryHub   discovery surfaces align; existing
              advertisement declarations carry over
Lattice       Stage 2 discovery; Stage 3 discovery
              federation
Federation    federated visibility defined by
              ADR-FED-01; this ADR consumes it
CRI-LT-1      Stage 3 visibility/discovery
              federation evidence
```

---

## ADR-TRUST-01 — Registry Trust & Provenance

**Domain:** Trust · **Readiness:** READY · **Priority:** P2 · **Wave:** 2

### Scope

Ratify the trust and provenance architecture:

```text
TR-1   trust requires provenance
TR-2   authority provenance model
TR-3   trust is local; provenance is federated
TR-4   federated trust chain
TR-5   equivalent understanding requires
       equivalent provenance-evaluation
       capability (not equivalent trust
       outcomes)
TR-LAYER-1  Authority Trust ≠ Use Trust;
       local policy sovereign
PR-1..PR-6  minimum provenance requirements;
       Integrity Requirement specified,
       not Integrity Mechanism
Provenance ≠ Trust
```

### Doctrine Inputs

```text
TR-1..TR-5, TR-LAYER-1, PR-1..PR-6
RP-3/RP-4/RP-5 lineage, C-7 trust at use
INV-2 (Use Trust gate), FR-CAN-1 (FF-9/FF-10)
```

### Open Questions

```text
Integrity Requirement expression (what must be
    determinable, decoupled from mechanism)
CL-9..CL-11 conformance binding for provenance
    exchange
```

### Success Criteria

```text
Trust model ratified with layered structure
    intact; no trust mechanism mandated;
    provenance exchange requirements
    implementation-neutral
```

### Implementation Impact

```text
RegistryHub   provenance contract surfaces exist
              (contract-style tests observed);
              alignment validation target
Lattice       Stage 3 provenance exchange
              implementation
Federation    trust evaluation is a participation
              condition, not a transfer
CRI-LT-1      Stage 3 provenance exchange and trust
              evaluation evidence
```

---

## ADR-FAM-01 — Family Governance & Lifecycle

**Domain:** Families · **Readiness:** PARTIAL · **Priority:** P2 · **Wave:** 3

### Scope

Decide family governance and lifecycle (absorbed
Family Lifecycle):

```text
family governance boundaries under
    TM-1 (Domains Own) and FM-7 (Families Hold)

family lifecycle: creation, evolution,
    retirement; member-domain disposition on
    lifecycle events

family-ownership re-attribution: the corpus
    phrase "families own" is superseded by the
    Domains-own/Families-hold split — the ADR
    decides what family authority actually is
    (ED-29 FFM-01/02 residuals)
```

### Doctrine Inputs

```text
TM-1, FM-7, TY-8, FED-4
ED-29 residuals (retired; FFM-01/02)
PRR-01 §5 A-3 (FAM superseded phrasing)
```

### Open Questions (why PARTIAL)

```text
The family governance model itself was never
    designed — only its boundaries were held by
    doctrine. The ADR has traceable doctrine
    inputs but large genuinely-open decision
    space: family authority scope, lifecycle
    authority, member disposition rules
```

### Success Criteria

```text
Governance model recorded that neither grants
    families ownership nor leaves holding
    boundaries undefined; lifecycle transitions
    typed and fail-closed
```

### Implementation Impact

```text
RegistryHub   family/ownership re-attribution is a
              recorded Stream E friction point
Lattice       family structure only as consumed by
              federation stages
Federation    family governance bounds who may
              federate (FED-1 participation)
CRI-LT-1      not gated; Stage 5 mesh surface may
              exercise family structure
```

---

## ADR-FAM-02 — Family Federation

**Domain:** Families · **Readiness:** PARTIAL · **Priority:** P2 · **Wave:** 3 (after ADR-FAM-01, ADR-FED-01)

### Scope

Decide family federation mechanics (ED-29 residuals
FFM-06/07/08) and the nesting residue:

```text
sub-lattice specifics (FFM-06)
flattening / flattened-mirror posture —
    superseded in principle by FED-2/DIS-5
    (state does not propagate); the ADR decides
    what remains (FFM-07)
replication/caching mechanics — superseded in
    principle by FED-2/CON-2; the ADR decides
    permitted local caching of visibility versus
    authoritative state (FFM-08)
per-relationship nesting reading choices and
    W-2 cross-level references (NEST residue)
```

### Doctrine Inputs

```text
FED-1, FED-2, FED-4, DIS-5, CON-2
FM-7, TM-1
ED-29 residuals (retired; FFM-06/07/08)
NEST residue
ADR-FED-01, ADR-FAM-01 outputs
```

### Open Questions (why PARTIAL)

```text
Mechanics space is open relative to doctrine:
    doctrine fixes the principle (no state
    transfer; visibility federates) but not the
    permitted mechanics. Depends on ADR-FAM-01
    governance model and ADR-FED-01 ratification
```

### Success Criteria

```text
Family federation mechanics recorded that
    operate purely through visibility,
    discovery, resolution, provenance and trust;
    no state-ownership transfer
```

### Implementation Impact

```text
RegistryHub   family participation surfaces only
Lattice       Stage 3+ cross-family federation
Federation    extends ADR-FED-01 into family
              topology
CRI-LT-1      Stage 3/5 cross-family scenarios
              derive scope here
```

---

## ADR-MESH-01 — Mesh Participation

**Domain:** Mesh Participation · **Readiness:** PARTIAL · **Priority:** P3 · **Wave:** 3 (evidence-gated)

### Scope

Decide mesh participation conformance:

```text
what participation in the mesh requires
    (MESH-1 conformance reading)

how participation relates to trust (FG-4:
    participation does not imply trust)

the single logical surface posture:
    ARCHITECTURALLY ACHIEVABLE (AD-PRR-01-01
    §6) — the ADR decides the conformance
    contract for realising it
```

### Doctrine Inputs

```text
MESH-1, CRI-LT-1, FG-4, CL-1..CL-11
FED-1, DIS-8, TR-LAYER-1, CON-2
AD-PRR-01-01 §6 and CRI-LT-1 Validation Plan
```

### Open Questions (why PARTIAL)

```text
Completion is blocked on evidence the
    programme has not produced: CRI-LT-1
    conformance results. The ADR can be drafted
    in Wave 3 but its decision content is
    bounded until CRI-LT-1 Stage 3+ evidence
    exists or the Authority explicitly defers
    the evidence gate
```

### Success Criteria

```text
Participation contract recorded with typed
    failure semantics (FF-8 Governance Failure
    boundary); conformance criteria mapped to
    CRI-LT-1 stages
```

### Implementation Impact

```text
RegistryHub   participation surface, contract-only
              today
Lattice       Stage 3–5 participant
Federation    mesh is the visibility-and-resolution
              surface between Authority Domains —
              never an authority holder (IA-09-N2
              superseded)
CRI-LT-1      Stages 3–5 are this ADR's evidence
              base; dependency identified, not
              resolved
```

---

# 7. Dependency Graph

```mermaid
graph TD
    ID01["ADR-ID-01<br/>Identity Model"]
    ADDR01["ADR-ADDR-01<br/>Addressability Model"]
    RES01["ADR-RES-01<br/>Resolution Model"]
    RES02["ADR-RES-02<br/>AP-M/INV-2 Reconciliation"]
    FED01["ADR-FED-01<br/>Federation Model"]
    DISC01["ADR-DISC-01<br/>Discovery Model"]
    TRUST01["ADR-TRUST-01<br/>Trust &amp; Provenance"]
    FAM01["ADR-FAM-01<br/>Family Governance"]
    FAM02["ADR-FAM-02<br/>Family Federation"]
    MESH01["ADR-MESH-01<br/>Mesh Participation"]

    ID01 --> ADDR01
    ADDR01 --> RES01
    RES01 --> RES02
    ID01 --> TRUST01
    RES01 --> TRUST01
    RES01 --> FED01
    TRUST01 --> FED01
    FED01 --> DISC01
    ADDR01 --> DISC01
    ID01 --> FAM01
    FED01 --> FAM02
    FAM01 --> FAM02
    FED01 --> MESH01
    DISC01 --> MESH01
    TRUST01 --> MESH01
```

## Dependency Table

| ADR | Depends on (hard) | Depends on (soft) | Feeds |
|---|---|---|---|
| ADR-ID-01 | — | — | ADDR-01, TRUST-01, FAM-01 |
| ADR-ADDR-01 | ID-01 | — | RES-01, DISC-01 |
| ADR-RES-01 | ID-01, ADDR-01 | — | RES-02, TRUST-01, FED-01 |
| ADR-RES-02 | RES-01 | RegistryHub mechanics evidence | RegistryHub alignment; CRI-LT-1 Stage 1 |
| ADR-TRUST-01 | ID-01, RES-01 | — | FED-01, MESH-01 |
| ADR-FED-01 | RES-01, TRUST-01 | — | DISC-01, FAM-02, MESH-01 |
| ADR-DISC-01 | ADDR-01, FED-01 | — | MESH-01 |
| ADR-FAM-01 | ID-01 | FED-01 | FAM-02 |
| ADR-FAM-02 | FAM-01, FED-01 | DISC-01 | CRI-LT-1 Stage 3/5 scenarios |
| ADR-MESH-01 | FED-01, DISC-01, TRUST-01 | CRI-LT-1 Stage 3+ evidence | Single Logical Surface conformance |

---

# 8. Sequencing (AC-ADR-4)

Per AD-PRR-01-01 ADR Sequencing, with the catalogue's
placements:

## Wave 1 — Foundational

```text
ADR-ID-01     Registry Identity Model
ADR-ADDR-01   Registry Addressability Model
ADR-RES-01    Registry Resolution Model
ADR-RES-02    AP-M/INV-2 Reconciliation
              (after ADR-RES-01; commissioned
              activity, no silent migration)
```

Intra-wave order follows the dependency table:
ID-01 → ADDR-01 → RES-01 → RES-02.

## Wave 2 — Federation Adoption

```text
ADR-FED-01    Registry Federation Model
ADR-DISC-01   Registry Discovery Model
ADR-TRUST-01  Registry Trust & Provenance
```

Intra-wave order: TRUST-01 and FED-01 may proceed
in parallel once RES-01 closes; DISC-01 follows
FED-01.

## Wave 3 — Structural

```text
ADR-FAM-01    Family Governance & Lifecycle
ADR-FAM-02    Family Federation
ADR-MESH-01   Mesh Participation (evidence-gated
              on CRI-LT-1 Stage 3+, or explicit
              authority deferral of that gate)
```

## Sequencing Notes

```text
Wave boundaries are authority-set (AD-PRR-01-01);
the catalogue adds only intra-wave ordering from
the dependency graph.

ADR-RES-02 is placed in Wave 1 despite not
appearing in the ruling's Wave 1 list: ED-33's
commission (AD-PRR-01-01 §8) and its consumption
stage (before any RegistryHub realignment) make
early sequencing the evidence-supported reading.
The placement is a recommendation for Authority
confirmation at submission review.

No ADR authoring is authorised by this tranche.
```

---

# 9. Ownership

```text
All ten ADRs are owned by the REGISTRY-ARCHITECTURE
Architecture Adoption phase.

Authoring occurs under per-ADR authority
commissions in subsequent adoption tranches,
deriving scope directly from this catalogue
(commission §12).

Special ownership note:

ADR-RES-02 — the reconciliation act itself is an
Authority determination (AD-PRR-01-01 §8). The
ADR records it; the Authority performs it. The
Executor SHALL NOT self-execute the reconciliation
of RegistryHub mechanics.

ADR-MESH-01 — evidence gate owned by the
Authority: CRI-LT-1 operationalisation or
explicit deferral.
```

---

# 10. PRR-01 Routed-Item Accounting (AC-ADR-2)

Every routed item from PRR-01 and its ruling is
accounted:

| Routed Item | Source | Catalogue Destination |
|---|---|---|
| ED-29 FFM-01/02 governance & lifecycle | AD-PRR-01-01 §4 | ADR-FAM-01 |
| ED-29 FFM-06 sub-lattice | AD-PRR-01-01 §4 | ADR-FAM-02 |
| ED-29 FFM-07 flattening | AD-PRR-01-01 §4 | ADR-FAM-02 |
| ED-29 FFM-08 replication/caching mechanics | AD-PRR-01-01 §4 | ADR-FAM-02 |
| ED-30 KQ-05 identity stability | AD-PRR-01-01 §5 | ADR-ID-01 |
| ED-30 RIA-10 reference churn repair | AD-PRR-01-01 §5 | ADR-ID-01 |
| ED-30 contextual-resolution scope | AD-PRR-01-01 §5 | ADR-RES-01 |
| ED-30 concept-boundary ratification | AD-PRR-01-01 §5 | ADR-ID-01 (Identifier), ADR-ADDR-01 (Locator), ADR-DISC-01 (Discovery Expression) |
| ED-33 precedence-overlay reconciliation | AD-PRR-01-01 §8 | ADR-RES-02 |
| RR-03 regimes / RC-04 consistency | PRR-01 §5 A-2 | ADR-RES-01 |
| RC-05 silent fallback | PRR-01 §5 A-2 | ADR-RES-01 |
| IA-09 locator schemas (ACA-07 D-6) | PRR-01 §5 A-1 | ADR-ADDR-01 |
| NEST per-relationship readings, W-2 cross-level refs | PRR-01 §5 A-3 | ADR-FAM-02 |
| NEST per-activity visibility policy (N-3) | PRR-01 §6 | ADR-DISC-01 |
| RegistryHub family-ownership re-attribution | PRR-01 §9 | ADR-FAM-01 |
| Chord-stdlib governed-handoff exception | PRR-01 §9 | ADR-RES-02 |
| IA-09 Mesh Re-Evaluation subsystem | PRR-01 §5 A-1 | EXCLUDED — PREMATURE, separate track (§12) |

Nothing routed by PRR-01 is left unaccounted.

---

# 11. Implementation Readiness Path (AC-ADR-8)

Identified without authorising implementation
activity (B1 remains in force).

## RegistryHub Path

```text
1. Wave 1 ADRs close (ID-01, ADDR-01, RES-01)
2. ADR-RES-02 reconciles the precedence-overlay
   mechanics by explicit authority act
3. Alignment work may then be commissioned —
   a separate authority decision (CRI-LT-1
   Stage 1)
Existing contract-style tests (provenance,
   authoritative storage, security gate) are
   expected to align; overlay/precedence tests
   encode pre-reconciliation mechanics and are
   expected to require rework (inference from
   test names — PRR-01 Stream E)
```

## Lattice Path

```text
1. Wave 1 + Wave 2 ADRs close
2. Stage 2 (independent Go registry) builds
   from doctrine + ratified ADRs alone;
   success criteria: no RegistryHub internal
   dependence; passes CL-1..CL-11
3. Stage 3–5 federation and surface validation
   consume ADR-FED-01/DISC-01/TRUST-01/MESH-01
Requires B1 lift within a successor authorised
   to implement — not granted here
```

## CRI-LT-1 Path

```text
Stage 1  gated on ADR-RES-02 (alignment) and
         Wave 1 ratifications
Stage 2  gated on Wave 1 + Wave 2 ADRs
Stage 3  consumes ADR-FED-01, ADR-DISC-01,
         ADR-TRUST-01
Stage 4  validates CON-2 in evidence
Stage 5  evidence base for ADR-MESH-01
         completion
Operationalisation of CRI-LT-1 requires
   authorisation outside this tranche;
   dependencies only are identified here
```

---

# 12. Explicit Exclusions

```text
IA-09 Mesh Re-Evaluation subsystem

    PREMATURE.
    Knowledge-evolution domain, outside registry
    federation scope (PRR-01 §5 A-1; ARM-01).
    No ADR proposed. Separate track.

Runtime designs, storage technologies, network
transports, programming languages

    Excluded by commission §3 and OC-01.
```

---

# 13. Acceptance Mapping

| Criterion | Finding |
|---|---|
| AC-ADR-1 ADR inventory completed | SATISFIED — 10 ADRs, §6 |
| AC-ADR-2 Every PRR-01 routed item accounted | SATISFIED — §10 table, 17 items, none unaccounted |
| AC-ADR-3 Dependency graph produced | SATISFIED — §7 graph + table |
| AC-ADR-4 Wave sequencing produced | SATISFIED — §8 (with one placement recommendation flagged for Authority confirmation) |
| AC-ADR-5 No doctrine reopened | SATISFIED — §2 settled inputs; every ADR ratifies or decides within doctrine |
| AC-ADR-6 No implementation designs introduced | SATISFIED — implementation impact stated as validation-target effects only |
| AC-ADR-7 Every ADR mapped to the eight domains or excluded | SATISFIED — §4 domain map; one exclusion stated (§12) |
| AC-ADR-8 Implementation readiness path identified without authorising | SATISFIED — §11; B1 unlifted; no implementation commissioned |

---

# 14. Authority Observation

The catalogue's shape follows the doctrine's own
separations:

```text
Identity is decided before addressability,
    addressability before resolution,
    resolution before federation,
    federation before the mesh.

Trust rides alongside resolution because
    provenance is what resolution returns.

Families come late because governance must
    exist before federation of family
    structure can be decided.
```

The one deliberate tension is ADR-RES-02: a
reconciliation activity wearing an ADR's clothing.
It is placed with the Wave 1 ratifications because
the RegistryHub path cannot begin without it, but it
remains an Authority act, not an authoring act.

No position is adopted.

---

END OF ARTEFACT

Status: SUBMITTED

Next Authority Event:
RA-ADR:1 Submission Review
