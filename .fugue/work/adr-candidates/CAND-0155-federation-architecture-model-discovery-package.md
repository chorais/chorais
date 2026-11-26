# ADR Context Package — Federation Architecture Model
## CAND-0155 Discovery Package (Deliverable D-FED-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption — Wave 2
**ADR:** ADR-FED-01 — Federation Architecture Model
**Artefact:** CAND-0155-federation-architecture-model-discovery-package.md
**Commission Deliverable:** D-FED-1 (`adr-fed-01-discovery.md`) per ADR-FED-01-COMMISSION-01 §7
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0155 (reserved at discovery time; highest existing number across `docs/adr/` — ADR-0154 — and the candidate corpus — CAND-0154, with CAND-0151–CAND-0154's candidates consumed by promotion and only their packages retained — is 0154, so next free is 0155, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-FED-01-COMMISSION-01
- Source Refs: ADR-FED-01-COMMISSION-01; AD-ADR-RES-02-SUBMISSION-01; ADR-0151; ADR-0152; ADR-0153; ADR-0154; AD-PRR-01-01; PRR-01 findings (Streams A/B/G/F, disposition table); RA-FED:5 record (D-14 federation model, D-15 discovery model, D-16 convergence model, D-17 trust model); AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01 (TR-LAYER-1); IA-09; ARM-01; adr-catalogue-01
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
```

---

# 1. Purpose

This package fulfils the discovery stage of the sequence commissioned by
ADR-FED-01-COMMISSION-01 §11:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Federation Architecture
Model, containing the discovery outputs required by commission §7:

```text
Federation Doctrine Summary
Federation Evidence Matrix
Boundary Review
Topology Inventory
```

The governing question — *how do independently authoritative domains
interoperate, while preserving Local Authority, Equivalent
Understanding, Authority Trust and Fail-Closed Behaviour* — is an
analysis and Authority question. This package is read-only with
respect to architecture: it establishes what doctrine already says,
what the corpus and observed estate show, and where the open surfaces
are. Commission §9 binding constraints:

```text
The ADR SHALL NOT redefine Identity
The ADR SHALL NOT redefine Addressability
The ADR SHALL NOT redefine Resolution
The ADR SHALL NOT redefine Declaration
  Admission Governance
The ADR SHALL NOT authorise implementation
```

Classification follows the discovery discipline: Known claims carry
path + locator citations; Unknown is preferred over invention; Assumed
claims are labelled with provenance.

---

# 2. Settled Inputs

Not reopened. All are binding inputs per commission §5.

## Fixed Wave 1 Doctrine (E-2; promoted)

```text
ADR-0151  Identity = { namespace, name, version }; canonical form
          namespace/name@version; identity preserved across
          federation boundaries — federation requires Equivalent
          Identity Reading, neither rewriting nor reinterpreting
          identity
ADR-0152  Four-layer addressability (Identity / Reference /
          Locator / Discovery Expression); authority designation
          is the canonical locator anchor; a locator may not cross
          an authority boundary without explicit authority
          designation — absent designation, local resolution only;
          violation is fail-closed; node identity is locational/
          operational, not architectural (D-F); Fabric Scope ≠
          Authority Designation — fabric scope is locator context
          only, never authority; namespace = identity scope;
          hierarchy in namespace syntax is key convention, not
          authority or delegation
ADR-0153  Resolution = Authority Consultation under canonical
          regimes RG-1..RG-5; RG-5 Federated — designation crosses
          the federation boundary; order of operations: Verify
          Provenance → Authority Trust → regime evaluation →
          committed result; authority scope SHALL NOT widen during
          resolution ("federation changes which authority is
          consulted, never how much authority the consumer holds");
          resolution context = authority designation + regime rule
          reference + declared policy inputs; Failure Ownership
          precedence: Discovery → Resolution → Trust →
          Compatibility, earliest applicable layer, exactly one FF
          class per failure
ADR-0154  Declaration Admission Governance — pre-resolution
          infrastructure (construct → ingest → validate → arbitrate
          → coerce precedes Discovery); DAG is not Discovery,
          Selection, Resolution or Compatibility; no eighth gate;
          consumes compatibility records, follows CMP-2 doctrine
```

## Standing RA-FED:5 Doctrine (E-4)

```text
FED-1  Federation participant = Authority Domain
FED-2  Visibility ≠ Propagation
FED-3  Visibility hypothesis (what a domain makes visible
       need not be what it propagates or holds)
FED-4  Authority Boundary = Federation Boundary
DIS-5  Authority Visibility Model — a Domain may expose
       Visibility without exposing Authority or transferring
       Authoritative State
DIS-6  Visibility ≠ Discoverability
DIS-7  Discoverable ≠ Resolvable
DIS-8  Federated Discovery chain: Domain advertises →
       Visibility → Discovery → Candidates → Resolution
       consults Authority → Authoritative Declared State
CON-1  Replica equality not required
CON-2  Equivalent Understanding = equivalent interpretation,
       resolution, validation and failure outcomes for
       equivalent declared state; encoding, storage, language,
       runtime and deployment may differ
CON-3  Authority agreement is a required component, not
       complete convergence
CON-4  Federation Convergence definition
FO-1..FO-4  Converged / Partially Converged / Non-Converged /
       Unknown
CON-5  Failures are conditions, not records
CON-6  Disagreement is information
CON-7  Mesh participation does not imply trust, authority
       or compatibility
TR-1   Trust requires provenance
TR-2   Authority provenance model — six-element chain
       (Authority Origin, Authority Domain, Lineage, Evidence,
       Delegation, Integrity Context)
TR-3   Trust is local; provenance is federated
TR-4   Federated trust chain: Advertise → Visible → Discover →
       Resolve → Verify Provenance → Establish Trust → Validate
       → Invoke
TR-5   Equivalent understanding requires equivalent
       trust-evaluation capability, not equivalent trust outcomes
CL-9..CL-11  Equivalent provenance context / equivalent authority
       evaluation / equivalent failure classification
TR-LAYER-1  Trust Is Layered — Layer A Authority Trust ("May
       this authority be accepted?") vs Layer B Use Trust ("May
       this capability be used?", INV-2); local policy remains
       sovereign
```

## Failure Doctrine (E-4)

```text
FR-CAN-1  Canonical Failure Registry FF-1..FF-10:
          FF-1 Advertisement · FF-2 Discovery · FF-3 Authority ·
          FF-4 Resolution · FF-5 Convergence · FF-6 Compatibility ·
          FF-7 Policy · FF-8 Governance (including operating
          outside federation doctrine) · FF-9 Provenance ·
          FF-10 Trust
OC-01B    Fail-closed operation class
CON-5     Failures are conditions, not records
```

Canonical-classification note: D-16's intermediate failure framework
was reconciled to the FR-CAN-1 canonical classes at RA-FED:5 closure
(and consumed by ADR-0153 D-6). The canonical numbering above is used
throughout this corpus; D-16 §11's original numbering is historical
and is not re-imported.

---

# 3. Federation Doctrine Summary

The RA-FED:5 record (E-4) is the primary doctrine surface for this
ADR. Its federation-bearing content:

## 3.1 Federation Model (D-14, `registry-federation-model-v1.md`)

```text
FED-1   Authority Domain = federation participant
        (L404–417; interim statement L928–936). Federation is an
        interaction among independently authoritative domains —
        not among nodes, runtimes, deployments or storage engines.

FED-2   Visibility ≠ Propagation (L622–654; L939–947). What one
        domain can see of another is not what that other domain
        propagates, stores or holds. Seeing is not possessing.

FED-3   Visibility hypothesis (L665–703). Visibility is the
        declared exposure surface of a domain; it neither
        transfers state nor grants authority.

FED-4   Authority Boundary = Federation Boundary
        (L805–825; L961–968). The boundary at which authority
        changes hands is exactly the boundary at which federation
        semantics begin. If no authority boundary is crossed,
        federation doctrine is not engaged.

Payload finding
        The federation payload is authoritative declared state,
        expressed through visibility, discovery and resolution
        relationships (interim PARTIALLY SUPPORTED at L717–765;
        resolved via D-15/D-16 and recorded in the adopted
        catalogue payload finding per AD-PRR-01-01 §13 AC-FED-2).
        Federation never transfers authority itself.

Propagation models PM-A..PM-D (L443–596)
        Recorded enumeration of push/pull/publish/relay models —
        evaluated, not adopted as architecture; propagation is a
        mechanism class beneath visibility semantics (FED-2).

Federation hypotheses FH-1..FH-4 (L868–920)
        Recorded candidate federation positions; superseded in
        substance by the adopted FED-1..FED-4 determinations.

Authority Observation (L1082–1110)
        "Domains carry authority." Nodes, fabrics, lattices and
        meshes do not. This is the observation from which FED-1
        and FED-4 were determined.
```

## 3.2 Discovery Model (D-15, `registry-discovery-model-v1.md`)

```text
DIS-5   Authority Visibility Model (L645–704). A Domain may
        expose Visibility without exposing Authority and without
        transferring Authoritative State. Visibility is exposure,
        not surrender.

DIS-6   Visibility ≠ Discoverability (L714–770). Being visible
        to a peer does not make a declaration discoverable; the
        discovery layer owns candidate generation (DIS-8 chain,
        ADR-0152 L4 layer).

DIS-7   Discoverable ≠ Resolvable (L776–815). A discovered
        candidate is not a resolved result; resolution consults
        authority (ADR-0153).

DIS-8   Federated Discovery chain (L824–875). Domain advertises
        → Visibility → Discovery → Candidates → Resolution
        consults Authority → Authoritative Declared State.

Routed matters (L1074–1121)
        CRI-1 interactions; Equivalent Understanding, Replica
        Equality, Convergence and Federation Outcomes routed to
        D-16 (received there).
```

## 3.3 Convergence Model (D-16, `registry-convergence-model-v1.md`)

```text
CON-1   Replica equality not required (L386ff).
CON-2   Equivalent Understanding (L435–481) — the interoperability
        contract: equivalent interpretation, resolution,
        validation and failure outcomes for equivalent declared
        state, irrespective of encoding, storage, language,
        runtime or deployment.
CON-3   Authority agreement is a required component of
        convergence, not the whole of it (L488–529).
CON-4   Federation Convergence definition (L536–586).
FO-1..FO-4  Convergence outcome taxonomy (L592–654).
CON-5   Failures are conditions, not records (L862).
CON-6   Disagreement is information (L882).
CON-7   Mesh participation does not imply trust, authority or
        compatibility (L905–930).
```

## 3.4 Trust Model (D-17, `registry-trust-model-v1.md`)

```text
TR-1    Trust requires provenance (L350–381).
PR-1..PR-6  Provenance requirements: Authority Origin, Authority
        Domain, Lineage, Evidence, Delegation, Integrity Context
        (L391–493). Integrity is a requirement, not a mechanism.
TR-2    Authority provenance model (L499–534).
TR-3    Trust is local; provenance is federated (L541–584).
TR-4    Federated trust chain (L593–641) — provenance verification
        is the step that makes federated acceptance evaluable.
TR-5    Equivalent understanding requires equivalent
        trust-evaluation capability, not equivalent trust
        outcomes (L647–695).
CL-9..CL-11  Conformance gates: equivalent provenance context,
        equivalent authority evaluation, equivalent failure
        classification (L826–883).
```

## 3.5 Trust Layering (E-5, TR-LAYER-1)

`AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md` §8–§11 (L360–545):
Trust Is Layered — Layer A Authority Trust gates whether a foreign
authority may be accepted at all (inputs: the TR-2 provenance
six-element chain including Integrity Context); Layer B Use Trust is
the INV-2 gate ("May this capability be used?") and remains local and
sovereign. TR-4 extends federation architecture upstream of INV-2 and
does not replace it. RF-1/RF-2 RESOLVED (§12–§13).

---

# 4. Federation Evidence Matrix

Evidence class legend: E-1 code, E-2 ADR, E-3 reconciliation record,
E-4 programme doctrine, E-5 authority instrument.

## Known

```text
K-1   FED-1 participant model: Authority Domain is the
      federation participant; Authority Observation "Domains
      carry authority" (L1082–1110)
      E-4  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
           registry-federation-model-v1.md L404–417, L928–936,
           L1082–1110
      Ratified by AD-PRR-01-01 (Stream A settled inputs L99–102;
      IA-09 §1.4 Mesh Authority superseded per L270–290).

K-2   FED-4 boundary identity: Authority Boundary = Federation
      Boundary
      E-4  registry-federation-model-v1.md L805–825, L961–968
      Consumed operationally by ADR-0152 locator boundary rule
      (docs/adr/ADR-0152 L400–415): a locator may not cross an
      authority boundary without explicit authority designation.

K-3   FED-2 / DIS-5 visibility doctrine: visibility federates,
      authority remains local
      E-4  registry-federation-model-v1.md L622–654, L939–947;
           registry-discovery-model-v1.md L645–704
      Adopted as the CRI-1 position by AD-PRR-01-01 §2: authority
      remains local; authoritative declared state remains
      authoritative at source; visibility federates; resolution
      consults authority; trust remains local.

K-4   DIS-8 federated discovery chain
      E-4  registry-discovery-model-v1.md L824–875
      Corpus prior art: IA-09 federation contract
      (E-3  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
           implementation-architecture/
           IA-09-registry-federation-and-mesh-resolution-contract.md
           §1.1–§1.3 principles — Single Fabric, Logical Unity,
           Topology Neutrality — remain coherent with FED-1/FED-4;
           §1.4 Mesh Authority is SUPERSEDED per PRR-01 Stream A).

K-5   CON-2 / CON-4 interoperability contract and federation
      convergence definition; FO-1..FO-4 outcomes; CON-7
      participation implication boundary
      E-4  registry-convergence-model-v1.md L435–481, L536–586,
           L592–654, L905–930

K-6   TR-LAYER-1 two-layer trust; Layer A gates federated
      authority acceptance via TR-2 provenance chain; Layer B
      (INV-2) remains local and sovereign
      E-5  .fugue/history/REGISTRY-ARCHITECTURE/
           programme-history/
           AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md
           §8–§11 (L360–545)

K-7   RG-5 federated resolution semantics already ratified —
      designation crosses the boundary; provenance → authority
      trust → regime evaluation → committed result; scope never
      widens
      E-2  docs/adr/ADR-0153-registry-resolution-model.md
           L387–392, L464–498 (D-5), L605–625 (D-8)

K-8   Failure doctrine settled: canonical FF-1..FF-10; exactly
      one class per failure; earliest-applicable-layer ownership
      precedence (Discovery → Resolution → Trust → Compatibility)
      E-2  ADR-0153 D-6 (L500–535); E-4 FR-CAN-1; D-16 FF
      framework incl. FF-8 "operating outside federation
      doctrine" (registry-convergence-model-v1.md L661–855,
      canonicalized at RA-FED:5 closure)

K-9   Observed federation conformance posture in the estate —
      source taxonomy, trust levels, fail-closed conflict policy,
      deterministic replay posture
      E-1  chorais/execution/registry_federation_readiness_contract.py
           L19–24 (source types LOCAL/REMOTE/TENANT/FEDERATED/
           EPHEMERAL), L27–31 (trust levels), L34–37 (conflict
           policies FAIL_CLOSED/LOCAL_AUTHORITY_FIRST/
           TRUST_THEN_PRECEDENCE), L63–78 (precedence hierarchy;
           layered_no_bypass overlay), L87 (deterministic
           replay-safe flag)

K-10  Observed federation metadata carriage and distributed
      validation surface
      E-1  chorais/execution/federation_metadata_bridge.py
           L239+ (validate_federation_metadata; trust levels;
           boundary "local"; source_lineage), L416+
           (DistributedFederationContext;
           validate_distributed_federation_trust)

K-11  Observed mesh propagation mechanics (mode negotiation,
      trace, consistency verification, distributed coordinator)
      E-1  chorais/execution/mesh_propagation.py L19–470

K-12  Catalogue ratification posture for ADR-FED-01: READY;
      scope = ratification ADR for FED-1/FED-2/FED-4/DIS-5 +
      payload finding; residual policy questions (per-relationship
      visibility) route to ADR-DISC-01 and ADR-FAM-02
      E-4  .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/
           adr-catalogue-01.md L515–560

K-13  Single Logical Surface finding: each federable question is
      already answered by adopted doctrine (visibility federates
      — DIS-5/FED-2; discovery federates — DIS-8/INV-4;
      resolution federates — DIS-3/DIS-8/FED-4; provenance
      survives — TR-2/TR-3, PR-1..6; equivalent understanding —
      CON-2/CON-4); ARCHITECTURALLY ACHIEVABLE, not yet
      empirically demonstrated (empirical validation is CRI-LT-1
      scope)
      E-3/E-5  PRR-01 Stream G (prr-01-findings-v1.md L751–800);
               AD-PRR-01-01 §6

K-14  Stream F posture: independent implementations are greenfield
      or partially capable against doctrine; no implementation
      exists yet to validate against
      E-3  PRR-01 Stream F (prr-01-findings-v1.md L725–748)

K-15  Corpus prior art in docs/adr/ (ratified, Status: Accepted):
      0048 Federation Trust Model; 0049 Federation Precedence
      Model; 0052 Federation Invariants (deterministic replay,
      provenance/version/security/precedence/governance awareness,
      non-bypass of local governance/security/precedence
      surfaces); 0008 Federation Readiness Contract; 0129
      Distributed Discovery Model; 0130 Federated Discovery
      Exchange Model; 0133 Visibility Model; 0134 Federation
      Trust And Governance Alignment Model; 0135 Bridge Lattice
      Pattern; 0142 Distributed Fabric Foundations; 0143 Node And
      Mesh Membership Model; 0144 Placement Policy Framework
      E-2  docs/adr/ (headers confirmed; consumed as prior art —
           no line-level claims made here)

K-16  Topology-class evidence: RegistryHub hub posture is
      implementation aggregation, not a topology authority;
      recorded verdict EXPLAINED / SUBSUMED by FED-1 (PRR-01
      Stream A L377–380; ADR-0097 role baseline)
      E-3  PRR-01 findings; E-2 docs/adr/ADR-0097

K-17  Node / mesh membership is locational-operational, not
      architectural authority
      E-2  ADR-0152 D-F (L432–477) — node identity not
           architectural, domain identity sufficient; corpus
           prior art ADR-0143 (Node And Mesh Membership Model)

K-18  Bridge/lattice participation is fabric-scope context, not
      authority designation
      E-2  ADR-0152 D-F Fabric Scope Clarification (L432–477);
           corpus prior art ADR-0135 (Bridge Lattice Pattern)
```

## Unknown

```text
U-1   Per-relationship visibility policy — what specific
      relationships a domain chooses to expose to a specific
      peer is a policy/selection question. Doctrine establishes
      that visibility federates (K-3) but not which relationships
      any given deployment exposes. Catalogue routes this to
      ADR-DISC-01 and ADR-FAM-02 (K-12). Unknown here by
      design — out of ADR-FED-01 scope.

U-2   Empirical federation behaviour — no federated deployment
      across independent implementations exists to observe
      (K-14). Architecture-level sufficiency is demonstrated
      (K-13); implementation-level sufficiency remains unproven
      and is CRI-LT-1 scope (AD-PRR-01-01 §3/§6).

U-3   Provenance carriage format — TR-2 defines the six required
      provenance elements as a requirement, not a wire format;
      ADR-TRUST-01 (Wave 2) owns the trust/provenance adoption
      ADR. Unknown here by design.

U-4   Multi-authority peer runtime behaviour under conflict —
      observed estate records conflict policies (K-9) but the
      architectural conflict doctrine across peer authorities
      (as distinct from local precedence, ADR-0154 territory)
      has no dedicated adoption ADR beyond FED-1/FED-4. Whether
      any further determination is required is an analysis /
      Authority question, not a discovery gap.

U-5   Wave 2 companion ADR content (ADR-DISC-01, ADR-TRUST-01)
      — not yet commissioned or authored; their consumption of
      this ADR is projected, not yet extant.
```

## Assumed

```text
A-1   The federation payload finding recorded in the adopted
      catalogue ("authoritative declared state expressed through
      visibility, discovery and resolution relationships") is the
      resolved form of the interim PARTIALLY SUPPORTED payload
      status at D-14 — resolved via D-15/D-16 and PRR-01. A-1 is
      asserted on catalogue + determination provenance (K-12,
      K-13), not re-derived here.

A-2   D-16's intermediate failure numbering is fully reconciled to
      FR-CAN-1 canonical classes (Section 2 Failure Doctrine note;
      ADR-0153 D-6 consumption). Assumed from RA-FED:5 closure
      records; no conflicting record found.
```

---

# 5. Boundary Review

The commission §8 explicit review items, examined against evidence:

```text
FED-1        K-1, K-16 — participant model ratified; hub posture
             is implementation, not participant class
FED-4        K-2, K-7 — boundary identity ratified and already
             operationally consumed by ADR-0152 locator rules
DIS-5        K-3 — authority visibility model ratified (CRI-1
             position adopted)
DIS-8        K-4 — federated discovery chain ratified; IA-09
             residue §1.4 superseded, §1.1–§1.3 coherent
TR-LAYER-1   K-6 — trust layering ratified; Layer A / Layer B
             division with local sovereignty
RG-5         K-7 — federated resolution semantics complete in
             ADR-0153; consumed, not redefined
Authority Trust      K-6, K-7 — Layer A gate; TR-2 provenance
             chain; ADR-TRUST-01 owns the adoption ADR
Equivalent Understanding  K-5, K-13 — CON-2/CON-4 with CL-9..11
             conformance gates; FO-1..4 outcomes
```

Open boundary surfaces carried to analysis (not answered here):

```text
B-1  Federation definition edge — what interactions are NOT
     federation (same-domain multi-source aggregation, storage
     replication, runtime peering) given FED-4's boundary test
B-2  Participation model — what membership and obligations a
     participant carries beyond FED-1's class statement
B-3  Topology classification — hub/mesh/bridge/proxy/multi-
     authority: architectural vs implementation-class
B-4  Failure ownership extension — where FF-1/FF-2/FF-5/FF-8 sit
     relative to ADR-0153's precedence when a federation
     boundary is the failing element
```

---

# 6. Topology Inventory

Recorded topology shapes and their evidence posture:

```text
Hub        Observed: RegistryHub is a local aggregation entrypoint
           over multiple sources (LOCAL/REMOTE/TENANT/FEDERATED/
           EPHEMERAL ingress — K-9), not a federation authority
           (K-16). PRR-01 verdict: "RegistryHub is an
           implementation, not a topology node" — EXPLAINED /
           SUBSUMED by FED-1.

Mesh       Recorded: CON-7 — mesh participation does not imply
           trust, authority or compatibility (K-5); ADR-0152 D-F
           — node identity is locational (K-17); observed
           propagation mechanics are runtime plumbing (K-11).
           IA-09 §1.4 Mesh Authority superseded (K-4).

Bridge     Recorded: bridge/lattice pattern is fabric-scope
           context (K-18; ADR-0135 prior art). Fabric Scope
           participates in locator construction as context only,
           never authority (ADR-0152 D-F).

Proxy      No dedicated doctrine record located in this discovery.
           Recorded posture exists only indirectly: 0052
           invariants (deterministic replay; non-bypass of local
           governance/security/precedence surfaces) constrain any
           intermediary behaviour (K-15). Whether a distinct
           proxy determination is required is an analysis /
           Authority question.

Multi-Authority
           The FED-1/FED-4 architecture is itself a multi-
           authority peer model: independent Authority Domains
           interoperating across boundaries (K-1, K-2). RG-5 and
           TR-LAYER-1 supply the cross-boundary mechanics (K-6,
           K-7).
```

---

# 7. Sources Examined

```text
Doctrine (E-4)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
    registry-federation-model-v1.md       (D-14; cited locators)
    registry-discovery-model-v1.md        (D-15; cited locators)
    registry-convergence-model-v1.md      (D-16; cited locators)
    registry-trust-model-v1.md            (D-17; cited locators)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/
    adr-catalogue-01.md                   L515–560

Authority instruments (E-5)
  ADR-FED-01-COMMISSION-01 (filed programme-history record)
  AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md §8–§13
  AD-PRR-01-01 (filed; §2 CRI-1 position, §6 Single Logical
    Surface, §13 payload finding)
  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
    prr-01-findings-v1.md  L99–102, L244–440, L377–380,
    L480–540, L626–630, L725–748, L751–800, L925–940

Ratified ADRs (E-2)
  docs/adr/ADR-0151-registry-identity-model.md
  docs/adr/ADR-0152-registry-addressability-model.md
  docs/adr/ADR-0153-registry-resolution-model.md
  docs/adr/ADR-0154-resolution-overlay-reconciliation.md
  docs/adr/ADR-0097-registryhub-architectural-role.md
  docs/adr/0048/0049/0052/0008/0129/0130/0133/0134/0135/0142/
    0143/0144 (prior art; headers confirmed, no line-level claims)

Reconciliation corpus (E-3)
  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
    implementation-architecture/
    IA-09-registry-federation-and-mesh-resolution-contract.md

Code (E-1)
  chorais/execution/registry_federation_readiness_contract.py
  chorais/execution/federation_metadata_bridge.py
  chorais/execution/mesh_propagation.py
  chorais/execution/discovery.py (federated discovery surfaces;
    grep-level only — no line-level federation claims made)
```

---

# 8. Authority Observation

No position is adopted in this package.

The discovery establishes that the federation question is already
substantively answered by adopted doctrine — FED-1/FED-2/FED-4/DIS-5/
DIS-8/CON-2/TR-LAYER-1 and the Wave 1 ADRs that consume them — and
that the remaining surfaces are classification and ratification work:
the federation definition edge, the participation model, topology
classification, and the federation failure-ownership extension.

Whether those surfaces receive the determinations recommended by the
analysis package — and what the Authority adopts — is reserved to
D-FED-2, D-FED-3 and the Authority's disposition of ADR-FED-01.

```text
No position is adopted.
```
