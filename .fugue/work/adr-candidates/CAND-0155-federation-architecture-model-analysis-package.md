# Architecture Analysis Package — Federation Architecture Model
## CAND-0155 Analysis Package (Deliverable D-FED-2)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-FED-01 — Federation Architecture Model
**Artefact:** CAND-0155-federation-architecture-model-analysis-package.md
**Commission Deliverable:** D-FED-2 (`adr-fed-01-analysis.md`) per ADR-FED-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-FED-01-COMMISSION-01
- Inputs: CAND-0155 Discovery Package (D-FED-1); ADR-FED-01-COMMISSION-01 §6 mandatory questions FQ-1..FQ-8
- Disposition Authority: external

---

# 1. Problem (Bounded)

The commission governing question (ADR-FED-01-COMMISSION-01 §4):

```text
How do independently authoritative domains interoperate?
```

while preserving:

```text
Local Authority
Equivalent Understanding
Authority Trust
Fail-Closed Behaviour
```

This is a **ratification and classification** problem, not a discovery
problem. The doctrine core (FED-1, FED-2, FED-4, DIS-5, DIS-8, CON-2,
TR-LAYER-1) is already adopted (E-4/E-5, D-FED-1 §3); the catalogue
classifies this ADR as a ratification ADR with no architectural open
questions (D-FED-1 K-12). The bounded problem is therefore:

```text
1. Determine what federation IS and IS NOT, as one
   adopted definition (FQ-1).
2. Determine how authority boundaries are represented
   and preserved (FQ-2).
3. Determine the visibility model at boundaries (FQ-3).
4. Determine what federated participation means (FQ-4).
5. Determine whether anything is missing beyond
   ADR-0153 RG-5 (FQ-5).
6. Determine the equivalent-understanding model (FQ-6).
7. Map federation failures onto FR-CAN-1 without new
   classes (FQ-7).
8. Classify topologies: architectural vs
   implementation-class (FQ-8).
```

Constraints honoured throughout (commission §9): no redefinition of
Identity, Addressability, Resolution or Declaration Admission
Governance; no implementation authorised.

---

# 2. Federation Definition Analysis (FQ-1)

## 2.1 The FED-4 Boundary Test

FED-4 (D-FED-1 K-2) makes the federation boundary test mechanical:

```text
FED-4
    Authority Boundary = Federation Boundary

If an interaction crosses an authority boundary,
federation doctrine applies.
If it does not cross an authority boundary,
federation doctrine does not apply.
```

Combined with FED-1 (participants are Authority Domains) and the
Authority Observation "Domains carry authority" (K-1), the definition
follows directly from adopted doctrine:

```text
Federation (recommended definition)
    Interaction among independent Authority Domains
    across an authority boundary, exchanging visibility,
    discovery candidates, provenance, and — on
    consultation — authoritative declared state; never
    transferring authority, ownership or trust.
```

## 2.2 What Is NOT Federation

Applying the FED-4 test to the recorded interaction classes:

```text
NOT federation:
  Same-domain multi-source aggregation
      RegistryHub ingress over LOCAL/REMOTE/TENANT/FEDERATED/
      EPHEMERAL sources (K-9) is a local construction-time
      aggregation inside one authority domain. It is
      Declaration Admission Governance territory (ADR-0154),
      not federation, regardless of where source data came from.
  Storage replication
      Replica placement is a storage/deployment mechanism;
      CON-1 establishes replica equality is not even required.
      No authority boundary is consulted; resolution still
      consults the domain's authority.
  Runtime peering / mesh plumbing
      Propagation modes, trace paths and consistency
      verification (K-11) are runtime coordination within a
      deployment shape. Nodes are locational (K-17). Where a
      runtime interaction crosses an authority boundary, the
      FED-4 test engages federation doctrine — the runtime
      peering itself is never the federating element.
```

The binding principle in all three cases is the same: topology and
mechanism do not federate; **authority boundaries** federate.

## 2.3 Determination (Recommended)

```text
O-FED definition adopted as recommendation (D-1):
  Federation = interaction among independent Authority
  Domains across an authority boundary (FED-4 test),
  exchanging visibility, candidates, provenance and
  authoritative declared state on consultation — never
  authority, ownership or trust transfer.

Not-federation list (D-1):
  same-domain multi-source aggregation, storage
  replication, runtime peering per se.
```

---

# 3. Authority Boundary Analysis (FQ-2)

## 3.1 Representation

Boundaries are **represented by authority designation** — already
adopted in ADR-0152 (K-2, K-7): the authority designation is the
canonical locator anchor; a locator may not cross an authority
boundary without explicit designation; absent designation, local
resolution only; a locally-designated locator addressing a non-local
resource is an authority-boundary violation, fail closed.

No new boundary representation is needed. ADR-FED-01 **ratifies**
designation as the boundary representation.

## 3.2 Preservation

Boundaries are preserved by four adopted mechanisms acting in concert:

```text
P-1  Designation-not-grant (ADR-0152 §10 URI resolution
     semantics): a locator designates authority; it never
     grants it.
P-2  Scope non-widening (ADR-0153 §16): "federation changes
     which authority is consulted, never how much authority
     the consumer holds."
P-3  Trust Layer A (TR-LAYER-1, K-6): foreign authority is
     accepted only after provenance verification against the
     TR-2 six-element chain.
P-4  Fail-closed violation classification: operating outside
     federation doctrine is FF-8 (D-16 FF framework, canonical
     K-8); unverifiable authority is FF-3; both typed, both
     fail closed (OC-01B).
```

## 3.3 Determination (Recommended)

```text
D-2: Boundaries are represented by authority designation
(ADR-0152, ratified) and preserved by designation-not-grant
+ scope non-widening + Authority Trust gating + fail-closed
FF-classified violation classification. No new boundary
mechanism is introduced.
```

---

# 4. Visibility Analysis (FQ-3)

## 4.1 The Adopted Chain

```text
DIS-5   a Domain may expose Visibility without exposing
        Authority or transferring Authoritative State (K-3)
FED-2   Visibility ≠ Propagation — seeing is not possessing
        (K-3)
DIS-6   Visibility ≠ Discoverability (D-FED-1 §3.2)
DIS-7   Discoverable ≠ Resolvable (D-FED-1 §3.2)
DIS-8   Domain advertises → Visibility → Discovery →
        Candidates → Resolution consults Authority →
        Authoritative Declared State (K-4)
```

The CRI-1 position adopted by AD-PRR-01-01 §2 is the governing
sentence (K-3):

```text
Authority remains local.
Authoritative declared state remains authoritative at source.
Visibility federates.
Resolution consults authority.
Trust remains local.
```

## 4.2 What May Become Visible / What Remains Local

```text
Visible across the boundary:
  whatever the domain DECLARES visible (AD-1: advertisement
  is declaration) — expressed through visibility,
  discovery and resolution relationships.

Never visible-transferred as possession:
  authority itself; the authoritative declared state except
  on consultation (DIS-5); trust (TR-3 — trust is local,
  provenance is federated).
```

## 4.3 Residual Routing

Per-relationship visibility policy — which relationships a specific
deployment exposes to a specific peer — is explicitly out of scope
(U-1); the catalogue routes it to ADR-DISC-01 and ADR-FAM-02 (K-12).

## 4.4 Determination (Recommended)

```text
D-3: Ratify DIS-5/FED-2 as the boundary visibility model.
Visibility federates; authority and trust remain local;
what becomes visible is what the domain declares visible.
Per-relationship visibility policy routes to
ADR-DISC-01 / ADR-FAM-02.
```

---

# 5. Federated Participation Analysis (FQ-4)

## 5.1 Participant Model

FED-1 fixes the participant class: **Authority Domains** (K-1). Nodes,
fabrics, lattices, meshes, hubs, bridges and runtimes are locational,
operational or governance constructs — none carries authority (K-1,
K-16, K-17, K-18).

## 5.2 Participation Obligations

What participation means, derived strictly from adopted doctrine:

```text
Participation =
  a. exposed visibility per the domain's declarations (§4)
  b. provenance carriage — TR-2 six-element chain available
     for evaluation (PR-1..PR-6; provenance is federated,
     TR-3) (K-6, K-8 sources)
  c. conformance obligations CL-9..CL-11 — equivalent
     provenance context, equivalent authority evaluation,
     equivalent failure classification (K-5/§3.5 sources)
```

And what participation does NOT imply (CON-7, K-5):

```text
Participation implies none of:
  trust, authority, compatibility.
```

Joining and leaving a federation arrangement is a governance act, not
an architectural state change — no architectural doctrine turns on
membership (extends CON-7 and the ADR-0152 D-F fabric-scope ruling).

## 5.3 Determination (Recommended)

```text
D-4: Participants are Authority Domains. Participation =
declared visibility + provenance carriage (TR-2, PR-1..6)
+ CL-9..11 conformance obligations. Participation implies
none of authority, compatibility or trust (CON-7). Join/
leave is governance, not architecture.
```

---

# 6. Federated Resolution Analysis (FQ-5)

## 6.1 RG-5 Completeness

RG-5 (K-7) already defines federated resolution completely:

```text
RG-5
  designation crosses the federation boundary;
  order of operations: Verify Provenance →
  Authority Trust → regime evaluation → committed
  result;
  authority scope never widens;
  outcome must satisfy equivalent understanding.
```

The TR-LAYER-1 integrated validation flow (K-6) situates this chain
relative to use-time gates: TR-4 extends federation architecture
upstream of INV-2 and does not replace it; Layer B Use Trust remains
local and sovereign.

## 6.2 What the Federation Layer Owns (Beyond RG-5)

Nothing new is needed at resolution semantics level. What the
federation layer contributes is already fixed by prior doctrine:

```text
F-FED-1  boundary designation semantics (ADR-0152 — §3 here)
F-FED-2  provenance carriage across boundaries (TR-2/TR-3;
         adoption ADR = ADR-TRUST-01, U-3)
F-FED-3  Authority Trust gate before regime evaluation
         (TR-LAYER-1 Layer A)
```

Introducing an "RG-6" would be doctrine proliferation with no
evidence need (Failure Mode B, AD-RA-ADR-1-SUBMISSION-01 §12). The
catalogue's ratification posture (K-12) supports this.

## 6.3 Determination (Recommended)

```text
D-5: RG-5 is complete; no additional federated-resolution
semantics are introduced. The federation layer owns boundary
designation, provenance carriage and the Authority Trust
gate — all already fixed by ADR-0152, TR-2/TR-3 and
TR-LAYER-1 respectively. No RG-6.
```

---

# 7. Equivalent Understanding Analysis (FQ-6)

## 7.1 The Contract

CON-2 (K-5) is the interoperability contract:

```text
Equivalent Understanding =
  equivalent interpretation, resolution, validation and
  failure outcomes for equivalent declared state —
  irrespective of encoding, storage, language, runtime
  or deployment.
```

CON-3 scopes it: authority agreement is a required component, not
complete convergence. CON-1 holds the historical line: replica
equality remains rejected. CON-4/FO-1..FO-4 supply the convergence
taxonomy; CON-6 makes disagreement information, not error.

## 7.2 Conformance Gates

CL-9..CL-11 (K-5/§3.5) are the operational gates that make CON-2
evaluable across implementations: equivalent provenance context,
equivalent authority evaluation, equivalent failure classification.
TR-5 (K-5/§3.5) supplies the trust-side analogue: equivalent
trust-evaluation capability, not equivalent trust outcomes.

## 7.3 Determination (Recommended)

```text
D-6: Ratify CON-2 as the federated equivalent-understanding
contract, scoped by CON-3, with CON-1 (replica equality
rejected) unchanged, FO-1..FO-4 as the outcome taxonomy,
CON-6 (disagreement is information), and CL-9..CL-11 as the
conformance gates. Empirical demonstration remains CRI-LT-1
scope (AD-PRR-01-01 §6; U-2).
```

---

# 8. Failure Analysis (FQ-7)

## 8.1 Mapping Rule

Commission FQ-7: no new failure classes without explicit
justification. The analysis finds **no justification for any new
class** — every federation failure already lands in a canonical FF
class (K-8). The mapping:

```text
Federation failure condition              Canonical class
----------------------------------------  ---------------
Advertisement fails / malformed
  advertisement across boundary           FF-1  Advertisement
Visibility/discovery exchange fails       FF-2  Discovery
Authority unverifiable or refuses;
  authority boundary violation            FF-3  Authority
Resolution fails under RG-5
  (regime evaluation, version absence)    FF-4  Resolution
Equivalent understanding not achieved;
  convergence outcome fails (FO-3/FO-4)   FF-5  Convergence
Use-time compatibility rejection
  downstream of federation                FF-6  Compatibility
Declared-policy failure                  FF-7  Policy
Operating outside federation doctrine;
  ungoverned boundary construction;
  attempting authority transfer           FF-8  Governance
Provenance missing/unintelligible
  (PR-1..PR-6 unmet)                      FF-9  Provenance
Authority Trust rejected
  (Layer A rejection)                     FF-10 Trust
```

## 8.2 Ownership Precedence Extension

ADR-0153 D-6 fixes the precedence: Discovery → Resolution → Trust →
Compatibility, earliest applicable layer, exactly one class per
failure. Federation boundaries introduce no fourth ordering — they
introduce **federated instances of the existing layers**. The
extension is a clarification, not a change:

```text
Federation precedence note (recommended):
  where a failure spans a federation boundary, classify at
  the earliest applicable layer of the existing precedence
  (Discovery → Resolution → Trust → Compatibility), with
  governance-class conditions (FF-8) taking precedence when
  the condition is that the interaction itself is outside
  federation doctrine — a boundary-construction failure
  precedes evaluation of anything that flowed across the
  misconstructed boundary.

Rationale: a boundary that violates doctrine (e.g. addressing
without designation) makes every downstream evaluation
meaningless; the earliest applicable layer is the boundary
itself, and its failure class is FF-8.
```

All failures remain: typed, fail-closed (OC-01B), conditions-not-
records (CON-5), classified through FR-CAN-1.

## 8.3 Determination (Recommended)

```text
D-7: Federation failures map entirely onto canonical
FF-1..FF-10; no new classes. Failure ownership follows
ADR-0153 precedence with the boundary-constructs-first FF-8
clarification above. All failures typed, fail-closed,
conditions-not-records.
```

---

# 9. Topology Analysis (FQ-8)

## 9.1 The Architectural Model

The architecture **is** a multi-authority peer model (K-1, K-2):
independent Authority Domains interoperating across boundaries, with
RG-5 + TR-LAYER-1 as the cross-boundary mechanics and CON-2 as the
interoperability contract. No topology grants authority — this
extends the Fabric Scope Clarification (ADR-0152 D-F, K-18) and the
Authority Observation (K-1).

## 9.2 Classification of Recorded Topology Shapes

```text
Multi-Authority peer   ARCHITECTURAL — this is FED-1/FED-4
                       themselves; the only topology class
                       with doctrinal content.

Hub                    IMPLEMENTATION-CLASS — RegistryHub is a
                       local aggregation entrypoint; PRR-01
                       verdict EXPLAINED/SUBSUMED by FED-1
                       (K-16); a hub deployment exercises
                       federation only when its inbound/outbound
                       interactions cross authority boundaries
                       (FED-4 test).

Mesh                   IMPLEMENTATION-CLASS (topology shape) —
                       mesh membership is locational-operational
                       (K-17); CON-7 bounds its implications
                       (K-5); IA-09 §1.4 Mesh Authority is
                       superseded (K-4). Where mesh interactions
                       cross authority boundaries, federation
                       doctrine engages via the FED-4 test —
                       "mesh" as such has no federation semantics.

Bridge                 IMPLEMENTATION-CLASS — bridge/lattice
                       pattern is fabric-scope context (K-18);
                       Fabric Scope participates in locator
                       construction as context only, never
                       authority (ADR-0152 D-F).

Proxy                  IMPLEMENTATION-CLASS — no dedicated
                       doctrine record exists (D-FED-1 U-4);
                       the 0052 invariants (deterministic
                       replay; non-bypass of local governance/
                       security/precedence surfaces) (K-15)
                       constrain any intermediary. A proxy
                       exercises federation doctrine exactly
                       when the FED-4 test fires; nothing
                       further is architecturally required.
```

The unifying principle: **deployment shapes are implementation-class;
authority boundaries are the only architectural topology** (FED-4).

## 9.3 Determination (Recommended)

```text
D-8: Multi-Authority peer interaction is the architecture
(FED-1/FED-4). Hub, mesh, bridge and proxy are
implementation-class deployment shapes; none grants
authority, and each engages federation doctrine only via
the FED-4 boundary test. Extends the Fabric Scope
Clarification: no topology element grants authority.
```

---

# 10. Cross-Domain Trust Interaction (AC-FED-9)

TR-LAYER-1 (K-6) already fixes the trust interaction; this ADR
ratifies it at federation scope and routes adoption detail:

```text
Layer A (Authority Trust)
    Gates federated acceptance: "May this authority be
    accepted?" — evaluated against the TR-2 provenance
    six-element chain; output Accepted/Rejected; rejection
    is FF-10, typed, fail closed.

Layer B (Use Trust)
    "May this capability be used?" — INV-2; remains local
    and sovereign regardless of federation arrangement.

TR-5    Equivalent understanding requires equivalent
    trust-evaluation capability, not equivalent trust
    outcomes.
```

Routing: the trust/provenance adoption ADR is **ADR-TRUST-01**
(Wave 2; U-3/U-5). Determination (recommended):

```text
D-9: Ratify TR-LAYER-1 at federation scope — Layer A gates
federated authority acceptance; Layer B remains local and
sovereign; equivalent trust-evaluation capability is
required (TR-5). Trust doctrine detail routes to
ADR-TRUST-01.
```

---

# 11. Options Considered

## O-FED-1 — Ratification ADR (RECOMMENDED)

Ratify the doctrine core (FED-1/FED-2/FED-4/DIS-5/DIS-8/CON-2/
TR-LAYER-1) as one adopted federation definition; classify
topologies; extend failure ownership with the FF-8 boundary
clarification; route residuals (ADR-DISC-01, ADR-TRUST-01,
ADR-FAM-02, CRI-LT-1).

```text
Supported by: catalogue ratification posture (K-12); PRR-01
Stream G finding that every federable question is already
answered (K-13); no-evidence-need for new doctrine.
```

## O-FED-2 — Introduce a hub-and-spoke federation doctrine

Adopt hub topology as architectural, with registry propagation as
the federation mechanism.

```text
Rejected: contradicts FED-1 (participants are Authority
Domains, not hubs); re-imports the superseded IA-09 §1.4
posture; conflicts with the PRR-01 RegistryHub verdict
(K-16); conflicts with FED-2 (propagation ≠ visibility).
```

## O-FED-3 — Adopt mesh-authority federation (IA-09 §1.4 revival)

Authority belongs to the mesh; nodes are participants.

```text
Rejected: §1.4 is SUPERSEDED by FED-1/FED-4 per PRR-01
Stream A (K-4); node identity is locational only (K-17);
CON-7 bounds mesh participation (K-5). Reopening would
violate commission AC-FED-10 (no doctrine reopened).
```

## O-FED-4 — Defer federation architecture to CRI-LT-1

Treat federation as unproven until empirical validation; author no
doctrine now.

```text
Rejected: the PRR-01 ruling already separated the two —
architecture-level sufficiency demonstrated, empirical
validation deferred to CRI-LT-1 (K-13; AD-PRR-01-01 §3/§6).
Deferral would leave Wave 2 (discovery, trust) without its
declared precondition and violate the catalogue's READY
classification (K-12).
```

---

# 12. Benefits

```text
- Establishes the ratified federation definition that
  ADR-DISC-01, ADR-TRUST-01, ADR-FAM-02 and ADR-MESH-01
  consume as precondition (Wave 2/3 dependency chain).
- Closes the boundary review items B-1..B-4 from discovery.
- Preserves CRI-1 (adopted position restated at federation
  scope, not re-derived).
- Keeps the failure registry closed (no new classes) while
  making boundary-construction failures classifiable.
- Leaves implementation untouched — no RegistryHub change,
  no Lattice authorisation, consistent with the migration
  boundary of ADR-0154 and the no-implementation constraint.
```

---

# 13. Risks

```text
R-1  Ratification ADRs can read as "nothing new" — mitigated:
     the topology classification (D-8) and the FF-8 boundary-
     constructs-first precedence note (D-7) are genuine
     determinations, and the not-federation list (D-1) is
     load-bearing for RegistryHub alignment.
R-2  Topology classification could be over-read as a verdict on
     specific deployments — mitigated: D-8 classifies shapes,
     not deployments; the FED-4 test is per-interaction.
R-3  Residual policy questions could resurface here — mitigated:
     U-1/U-3/U-5 are explicitly routed (D-3, D-9, §11 routing).
R-4  Empirical gap remains (U-2) — carried, not hidden: all
     empirical claims are scoped to CRI-LT-1, mirroring the
     PRR-01/AD-PRR-01-01 posture.
```

---

# 14. Consequences

```text
Positive:
  - Wave 2 obtains its federation precondition; discovery
    and trust adoption ADRs can proceed against a ratified
    boundary model.
  - The Single Logical Surface position becomes doctrine-
    traceable end to end (each federable question → adopted
    determination).
  - The not-federation list constrains future RegistryHub
    alignment work (aggregation ≠ federation).

Negative / carried:
  - Implementation-level sufficiency remains unproven
    (CRI-LT-1).
  - Provenance carriage format remains undetermined until
    ADR-TRUST-01.
  - Per-relationship visibility policy remains undetermined
    until ADR-DISC-01 / ADR-FAM-02.
```

---

# 15. Dependencies

```text
Consumes (fixed):
  ADR-0151, ADR-0152, ADR-0153, ADR-0154 (Wave 1)
  FED-1..FED-4, DIS-5..DIS-8, CON-1..CON-7, TR-1..TR-5,
    TR-LAYER-1, FR-CAN-1, OC-01B, AD-1, TM-1
  AD-PRR-01-01 (CRI-1 position; Single Logical Surface;
    payload finding)

Consumed by (projected):
  ADR-DISC-01 (per-relationship visibility policy)
  ADR-TRUST-01 (provenance carriage, trust doctrine adoption)
  ADR-FAM-02 (family federation, Wave 3)
  ADR-MESH-01 (mesh participation, Wave 3)
  CRI-LT-1 (empirical validation of this ADR's scope)
```

---

# 16. Constraints

```text
- No redefinition of Identity (ADR-0151), Addressability
  (ADR-0152), Resolution (ADR-0153) or Declaration Admission
  Governance (ADR-0154).
- No implementation authorised; code is E-1 conformance-
  posture evidence only.
- No new failure classes (FR-CAN-1 closed under FQ-7).
- No doctrine reopened (AC-FED-10).
- Authority disposes; every determination in the candidate
  ADR is a recommendation.
```

---

# 17. Recommendation Statement

The analysis recommends **O-FED-1**: a ratification ADR that adopts
one federation definition (D-1), ratifies authority designation as
the boundary representation (D-2), ratifies the visibility model
(D-3), fixes the participation model (D-4), confirms RG-5
completeness (D-5), ratifies the equivalent-understanding contract
(D-6), maps all federation failures onto FR-CAN-1 with a boundary-
constructs-first clarification (D-7), classifies topologies with
multi-authority peers as the only architectural class (D-8), and
ratifies TR-LAYER-1 at federation scope with trust detail routed to
ADR-TRUST-01 (D-9) — plus an explicit no-implementation boundary
(D-10).

```text
No position is adopted. The Authority disposes.
```
