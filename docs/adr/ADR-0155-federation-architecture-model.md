# ADR-0155: Federation Architecture Model — Ratified Federation Doctrine for Registry Architecture

**Status:** Accepted — AD-ADR-FED-01-SUBMISSION-01 (2026-11-25; AC-FED-1..10 all SATISFIED; O-FED-1 Federation Ratification Model ADOPTED; Federation ESTABLISHED; RG-6 REJECTED; Replica Equality REJECTED; Not-Federation, Participation, Boundary-Constructs and Topology Clarifications ADOPTED; Wave 2 IN PROGRESS)
**Date:** 2026-11-25
**Category:** Registry Architecture — Federation
**Depends On:** ADR-0151 Registry Identity Model · ADR-0152 Registry Addressability Model · ADR-0153 Registry Resolution Model · ADR-0154 Resolution Overlay Reconciliation · RA-FED:5 doctrine (FED-1..FED-4, DIS-5..DIS-8, CON-1..CON-7, TR-1..TR-5, TR-LAYER-1)
**Blocks:** None directly; precondition for — ADR-DISC-01 (per-relationship visibility policy), ADR-TRUST-01 (provenance carriage), ADR-FAM-02 (family federation, Wave 3), ADR-MESH-01 (mesh participation, Wave 3), CRI-LT-1 empirical validation
**Supersedes:** None (ratification and classification ADR; no adopted doctrine reopened; the superseded IA-09 §1.4 posture was already superseded by PRR-01/AD-PRR-01-01 and is not re-litigated here)
**Origin:** REGISTRY-ARCHITECTURE — Architecture Adoption — Wave 2 — ADR-FED-01-COMMISSION-01 (Authority: Tech Lead)
**Ratification:** AD-ADR-FED-01-SUBMISSION-01 — Authority Determination "Federation Architecture Model Submission Review" (Tech Lead, 2026-11-25): disposition ACCEPTED; promoted from candidate CAND-0155. O-FED-1 Federation Ratification Model adopted as standing architecture; the federation definition adopted (§6) with the Not-Federation Clarification adopted and incorporated at D-1 (§7); authority-boundary model adopted (§8); visibility model and restated CRI-1 position adopted (§9); participation model adopted (§10) with the Participation Clarification adopted and incorporated at D-4 (§11); RG-5 COMPLETE and RG-6 REJECTED (§12); equivalent-understanding contract adopted with Replica Equality REJECTED (§13); failure semantics adopted — all federation failures through FR-CAN-1, no new classes (§14) with the Boundary-Constructs Clarification adopted and incorporated at D-7 (§15); topology model adopted (§16) with the Topology Clarification adopted and incorporated at D-8 (§17); TR-LAYER-1 ratified at federation scope (§18). Federation ESTABLISHED (§20). Wave 2 IN PROGRESS.

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE — Architecture Adoption — ADR-FED-01-COMMISSION-01 (Authority: Tech Lead)
- Source Refs:
  - Discovery Package: `.fugue/work/adr-candidates/CAND-0155-federation-architecture-model-discovery-package.md` (D-FED-1)
  - Analysis Package: `.fugue/work/adr-candidates/CAND-0155-federation-architecture-model-analysis-package.md` (D-FED-2)
  - Fixed inputs: `docs/adr/ADR-0151-registry-identity-model.md`; `docs/adr/ADR-0152-registry-addressability-model.md` (authority designation; locator boundary L400–415; Fabric Scope Clarification L432–477); `docs/adr/ADR-0153-registry-resolution-model.md` (RG-5 L387–392; failure-ownership precedence L500–535); `docs/adr/ADR-0154-resolution-overlay-reconciliation.md`
  - Programme doctrine: RA-FED:5 record — `.fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/registry-federation-model-v1.md` (FED-1 L404–417; FED-2 L622–654; FED-4 L805–825; Authority Observation L1082–1110), `registry-discovery-model-v1.md` (DIS-5 L645–704; DIS-8 L824–875), `registry-convergence-model-v1.md` (CON-1..CON-7; FF framework L661–855), `registry-trust-model-v1.md` (TR-1..TR-5; PR-1..PR-6; CL-9..CL-11 L826–883)
  - Authority instruments: ADR-FED-01-COMMISSION-01; TR-LAYER-1 — `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md` §8–§13; AD-PRR-01-01 (§2 CRI-1; §6 Single Logical Surface)
  - Reconciliation corpus: PRR-01 findings (`.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md` — Stream G L751–800; Stream A RegistryHub verdict L377–380); IA-09 (ECOS-F implementation-architecture — §1.4 superseded)
  - Catalogue posture: `.fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/adr-catalogue-01.md` L515–560 (Federation READY; ratification ADR)
  - Code evidence (conformance posture, never justification): `chorais/execution/registry_federation_readiness_contract.py` (source/trust/conflict taxonomies L19–78); `chorais/execution/federation_metadata_bridge.py` (metadata carriage and distributed validation L239+, L416+); `chorais/execution/mesh_propagation.py` (propagation mechanics L19–470)
  - Disposition: AD-ADR-FED-01-SUBMISSION-01 (`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-ADR-FED-01-SUBMISSION-01.md`)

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

Accepted (Ratified) — AD-ADR-FED-01-SUBMISSION-01, 2026-11-25.

This ADR was produced by the commissioned sequence Discover →
Analyse → Draft (ADR-FED-01-COMMISSION-01 §11), submitted as
D-FED-1/D-FED-2/D-FED-3, reviewed and ACCEPTED by
AD-ADR-FED-01-SUBMISSION-01. All ten acceptance criteria
(AC-FED-1..AC-FED-10) were determined SATISFIED. The Authority
adopted O-FED-1 Federation Ratification Model as standing
architecture and determined Federation ESTABLISHED — Registry
Architecture now possesses ratified doctrine for Identity,
Addressability, Resolution, Declaration Admission Governance and
Federation.

Four clarifications were adopted by the ratifying act and are
incorporated at their determinations: the Not-Federation
Clarification (federation is determined by authority boundary
crossing, not topology, transport, runtime shape or storage
arrangement; aggregators, replicas, caches, meshes, bridges and
proxies are not federation merely by existing — incorporated at
D-1); the Participation Clarification (Participation ≠ Acceptance ≠
Trust ≠ Convergence; participation establishes the possibility of
interaction — incorporated at D-4); the Boundary-Constructs
Clarification (Boundary Construct Failure precedes Boundary
Evaluation; FF-8 takes precedence; a malformed federation boundary
invalidates every downstream evaluation that depends upon it —
incorporated at D-7); and the Topology Clarification (Authority
Topology ≠ Deployment Shape; classification concerns authority
relationships, not runtime, storage, network or execution layout —
incorporated at D-8). RG-6 is REJECTED; Replica Equality is
REJECTED. Wave 2 is IN PROGRESS. No implementation is authorised;
no doctrine was reopened.

---

# 1. Title

```text
ADR-0155 — Federation Architecture Model

Federation is the interaction of independent Authority
Domains across authority boundaries (FED-4 test) —
exchanging visibility, discovery candidates, provenance
and authoritative declared state on consultation; never
transferring authority, ownership or trust. Authority
boundaries are the only architectural topology; hub,
mesh, bridge and proxy are implementation-class shapes.
```

---

# 2. Status

```text
Accepted (Ratified) — AD-ADR-FED-01-SUBMISSION-01,
2026-11-25.

Produced by the commissioned sequence
Discover → Analyse → Draft (D-FED-1, D-FED-2,
D-FED-3); reviewed and ACCEPTED; O-FED-1 ADOPTED
(Federation Ratification Model); Federation
ESTABLISHED; RG-6 REJECTED; Replica Equality
REJECTED; Not-Federation Clarification ADOPTED;
Participation Clarification ADOPTED;
Boundary-Constructs Clarification ADOPTED; Topology
Clarification ADOPTED.

Wave 2 IN PROGRESS. No implementation authorised.
No doctrine reopened. No silent migration
authorised.
```

---

# 3. Context

The Registry Architecture programme completed Wave 1 (ADR-0151
Identity, ADR-0152 Addressability, ADR-0153 Resolution, ADR-0154
Declaration Admission Governance) and entered Wave 2 with federation
as its first concern, because all subsequent cross-boundary concerns
(discovery, trust, family federation, mesh participation) consume
federation semantics (commission §2).

The doctrine core is already adopted: FED-1 (Authority Domains are
participants), FED-2 (Visibility ≠ Propagation), FED-4 (Authority
Boundary = Federation Boundary), DIS-5 (Authority Visibility Model),
DIS-8 (federated discovery chain), CON-2 (Equivalent Understanding)
and TR-LAYER-1 (layered trust) were determined by RA-FED:5 and
ratified through PRR-01 / AD-PRR-01-01, which also fixed the CRI-1
position: authority remains local; authoritative declared state
remains authoritative at source; visibility federates; resolution
consults authority; trust remains local.

PRR-01 Stream G found that every federable question is already
answered by adopted doctrine — the Single Logical Surface is
ARCHITECTURALLY ACHIEVABLE, with empirical validation reserved to
CRI-LT-1. The adopted catalogue classifies ADR-FED-01 as a
**ratification ADR** with no architectural open questions, routing
residual policy to ADR-DISC-01, ADR-TRUST-01 and ADR-FAM-02.

---

# 4. Problem Statement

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

The problem was not to invent federation doctrine — it exists — but
to convert it into one ratified, implementation-neutral federation
model that Wave 2/3 ADRs consume, answering FQ-1..FQ-8 without
redefining identity, addressability, resolution or declaration
admission governance, and without opening doctrine.

---

# 5. Decision Drivers

```text
DD-1  FED-1/FED-4 fix the participant class and the boundary
      test; the ADR ratifies, not re-derives (no doctrine
      reopened — AC-FED-10).
DD-2  The catalogue ratification posture (Federation READY;
      ratification ADR) bounds the work to classification.
DD-3  The PRR-01 CRI-1 adopted position is binding; the ADR
      restates it at federation scope, never contradicts it.
DD-4  FR-CAN-1 is closed: no new failure classes without
      explicit justification (FQ-7); analysis found none.
DD-5  IA-09 §1.4 Mesh Authority is superseded; the ADR must
      not revive node-participant or mesh-authority postures.
DD-6  Cross-language neutrality: the model must survive
      different runtimes, languages and storage models.
DD-7  No implementation authorised: code is conformance-
      posture evidence only (E-1).
DD-8  Wave 2/3 dependency chain: ADR-DISC-01, ADR-TRUST-01,
      ADR-FAM-02 and ADR-MESH-01 each consume a piece of this
      ADR; residuals are routed, not absorbed.
```

---

# 6. Options Considered

```text
O-FED-1  Ratification ADR — ADOPTED
         One adopted federation definition + topology
         classification + failure-ownership clarification,
         residuals routed. Supported by catalogue posture and
         the Stream G completeness finding.

O-FED-2  Hub-and-spoke federation doctrine
         Rejected — contradicts FED-1, FED-2 and the PRR-01
         RegistryHub verdict; re-imports a superseded posture.

O-FED-3  Mesh-authority federation (IA-09 §1.4 revival)
         Rejected — §1.4 superseded by FED-1/FED-4; node
         identity is locational only; reopening would violate
         AC-FED-10.

O-FED-4  Defer federation architecture to CRI-LT-1
         Rejected — the PRR-01 ruling already separated
         architecture-level sufficiency (demonstrated) from
         empirical validation (CRI-LT-1); deferral would
         strand Wave 2 and contradict the READY
         classification.
```

(Detail: analysis package §11.)

---

# 7. Decision

The Authority adopted determinations D-1 through D-10 as standing
architecture (AD-ADR-FED-01-SUBMISSION-01 §§5–18).

## D-1 — Federation Definition (FQ-1; AC-FED-1) — ADOPTED

```text
Federation = interaction among independent Authority
Domains across an authority boundary — the FED-4 test
defines engagement: if no authority boundary is crossed,
federation doctrine does not apply.

Federation exchanges:
  visibility, discovery candidates, provenance, and
  authoritative declared state on consultation.

Federation never transfers:
  authority, ownership, trust.

NOT FEDERATION CLARIFICATION (adopted, determination §7;
  incorporated here):
  Federation is determined by authority boundary
  crossing, and NOT by topology, transport, runtime
  shape or storage arrangement.

  The following are therefore not federation merely by
  existing:
    aggregators, replicas, caches, meshes, bridges,
    proxies.

  Such constructs participate in federation only when
  an interaction crosses an authority boundary.

By the same test, and consistently with the clarification:
  - same-domain multi-source aggregation (RegistryHub
    ingress is Declaration Admission Governance territory,
    ADR-0154 — aggregation is local construction, not
    federation, regardless of source origin)
  - storage replication (CON-1: replica equality not even
    required; resolution still consults authority)
  - runtime peering / mesh plumbing per se (nodes are
    locational; where a runtime interaction crosses an
    authority boundary, the FED-4 test engages federation
    doctrine — the peering itself is never the federating
    element)

Binding principle: topology and mechanism do not
federate; authority boundaries federate.
```

## D-2 — Authority Boundaries (FQ-2; AC-FED-2) — ADOPTED

```text
Boundaries are REPRESENTED by authority designation
(ADR-0152 ratified: the canonical locator anchor) and
PRESERVED by four adopted mechanisms acting in concert:

  P-1  designation-not-grant (a locator designates
       authority; it never grants it — ADR-0152)
  P-2  scope non-widening (federation changes which
       authority is consulted, never how much authority
       the consumer holds — ADR-0153)
  P-3  Authority Trust gating (Layer A accepts foreign
       authority only after TR-2 provenance verification —
       TR-LAYER-1)
  P-4  fail-closed violation classification (outside-
       doctrine operation = FF-8; unverifiable authority =
       FF-3; both typed, fail closed — OC-01B)

No additional authority-boundary mechanism is adopted.
```

## D-3 — Visibility (FQ-3; AC-FED-3) — ADOPTED

```text
DIS-5/FED-2 ratified as the boundary visibility model:
  - visibility federates; authority and trust remain local
  - what becomes visible is what the domain DECLARES
    visible (AD-1: advertisement is declaration)
  - visibility ≠ propagation (FED-2): seeing is not
    possessing
  - visibility ≠ discoverability ≠ resolvability
    (DIS-6/DIS-7): the DIS-8 chain owns candidate
    generation; resolution consults authority

Restated CRI-1 position (adopted, determination §9;
AD-PRR-01-01 §2):
  authority remains local;
  authoritative declared state remains authoritative at
    source;
  visibility federates;
  resolution consults authority;
  trust remains local.

ROUTED: per-relationship visibility policy (which
relationships a deployment exposes to which peer) →
ADR-DISC-01 and ADR-FAM-02.
```

## D-4 — Federated Participation (FQ-4; AC-FED-4) — ADOPTED

```text
Participants are Authority Domains (FED-1 ratified).
Participation comprises:

  a. exposed visibility per the domain's declarations
  b. provenance carriage — the TR-2 six-element chain
     (Authority Origin, Authority Domain, Lineage,
     Evidence, Delegation, Integrity Context) available
     for peer evaluation (TR-3: trust is local, provenance
     is federated)
  c. conformance obligations CL-9..CL-11 — equivalent
     provenance context, equivalent authority evaluation,
     equivalent failure classification

Participation implies NONE of: trust, authority,
compatibility (CON-7 ratified).

PARTICIPATION CLARIFICATION (adopted, determination §11;
incorporated here):
  Participation ≠ Acceptance.
  Participation ≠ Trust.
  Participation ≠ Convergence.

  Participation establishes the possibility of
  interaction. All subsequent evaluations remain
  governed by Trust, Resolution, Compatibility and
  Conformance as independent concerns.

Joining and leaving federation arrangements is a
governance act, not an architectural state change.
```

## D-5 — Federated Resolution (FQ-5; AC-FED-5) — ADOPTED

```text
RG-5 (ADR-0153) is COMPLETE; no additional federated-
resolution semantics are introduced.

RG-6 is REJECTED (determination §12).

The federation layer contributes only what prior doctrine
already fixes:
  - boundary designation semantics (ADR-0152)
  - provenance carriage across boundaries (TR-2/TR-3;
    adoption detail → ADR-TRUST-01)
  - the Authority Trust gate before regime evaluation
    (TR-LAYER-1 Layer A)

and nothing further to resolution semantics.

TR-4 extends federation architecture upstream of INV-2;
it does not replace use-time gates (TR-LAYER-1 §10).
```

## D-6 — Equivalent Understanding (FQ-6; AC-FED-6) — ADOPTED

```text
The federated interoperability contract (determination §13):

  CON-2   Equivalent Understanding = equivalent
          interpretation, resolution, validation and
          failure outcomes for equivalent declared state —
          irrespective of encoding, storage, language,
          runtime or deployment.
  CON-3   authority agreement is a required component, not
          complete convergence
  CON-1   Replica Equality is REJECTED (determination §13;
          confirmed standing position)
  CON-4   Federation Convergence definition; FO-1..FO-4
          outcome taxonomy (Converged / Partially
          Converged / Non-Converged / Unknown)
  CON-6   disagreement is information, not error
  CL-9..CL-11  the conformance gates that make CON-2
          evaluable across implementations
  TR-5    equivalent understanding requires equivalent
          trust-evaluation capability, not equivalent
          trust outcomes

Equivalent understanding remains the governing
interoperability requirement.

Empirical demonstration of equivalent understanding
remains CRI-LT-1 scope (AD-PRR-01-01 §6).
```

## D-7 — Failure Semantics (FQ-7; AC-FED-7) — ADOPTED

```text
Every federation failure maps onto canonical FR-CAN-1
classes; no new failure classes. The mapping:

  advertisement failure across a boundary ............ FF-1
  visibility / discovery exchange failure ............. FF-2
  authority unverifiable, refusing, or boundary
    violation ......................................... FF-3
  resolution failure under RG-5 (regime evaluation,
    version absence) .................................. FF-4
  equivalent understanding not achieved
    (FO-3 / FO-4 outcome) ............................. FF-5
  use-time compatibility rejection downstream
    of federation ..................................... FF-6
  declared-policy failure ............................. FF-7
  operating outside federation doctrine; ungoverned
    boundary construction; attempted authority
    transfer .......................................... FF-8
  provenance missing or unintelligible
    (PR-1..PR-6 unmet) ................................ FF-9
  Authority Trust rejected (Layer A rejection) ........ FF-10

Ownership precedence: ADR-0153 precedence applies
(Discovery → Resolution → Trust → Compatibility; earliest
applicable layer; exactly one class per failure) with the
adopted federation clarification:

  BOUNDARY-CONSTRUCTS CLARIFICATION (adopted,
  determination §15; incorporated here):
    Boundary Construct Failure precedes Boundary
    Evaluation.

    Where an interaction is itself constructed outside
    federation doctrine, FF-8 Governance Failure takes
    precedence. A malformed federation boundary
    invalidates every downstream evaluation that depends
    upon it.

    This clarification extends ADR-0153 failure ownership
    precedence without creating a new failure class.

All failures remain: typed, fail-closed (OC-01B),
conditions-not-records (CON-5), classified through
FR-CAN-1.
```

## D-8 — Topology Model (FQ-8; AC-FED-8) — ADOPTED

```text
The architecture is a MULTI-AUTHORITY PEER model — this is
FED-1/FED-4 themselves; it is the only topology class with
doctrinal content.

Classification of recorded shapes:

  Multi-Authority peer   ARCHITECTURAL (FED-1/FED-4)
  Hub                    IMPLEMENTATION-CLASS — RegistryHub
                         is a local aggregation entrypoint
                         (PRR-01 verdict: implementation,
                         not topology node; EXPLAINED/
                         SUBSUMED by FED-1); engages
                         federation only per the FED-4 test
  Mesh                   IMPLEMENTATION-CLASS — membership
                         is locational-operational; CON-7
                         bounds implications; IA-09 §1.4
                         superseded
  Bridge                 IMPLEMENTATION-CLASS — fabric-scope
                         context only (Fabric Scope
                         Clarification, ADR-0152 D-F)
  Proxy                  IMPLEMENTATION-CLASS — constrained
                         by the 0052 invariants (deterministic
                         replay; non-bypass of local
                         governance/security/precedence
                         surfaces); engages federation only
                         per the FED-4 test

TOPOLOGY CLARIFICATION (adopted, determination §17;
incorporated here):
  Authority Topology ≠ Deployment Shape.

  Topology classification concerns authority
  relationships. It does not concern runtime layout,
  storage layout, network layout or execution layout.

  The FED-4 test applies per interaction.

Unifying principle: deployment shapes are implementation-
class; authority boundaries are the only architectural
topology. No topology element grants authority (extends
the Fabric Scope Clarification).

Note: this classifies SHAPES, not deployments.
```

## D-9 — Cross-Domain Trust Interaction (AC-FED-9) — ADOPTED

```text
TR-LAYER-1 ratified at federation scope:

  Layer A (Authority Trust)
    gates federated acceptance — "May this authority be
    accepted?" — evaluated against the TR-2 provenance
    six-element chain (including Integrity Context);
    output Accepted/Rejected; rejection is FF-10, typed,
    fail closed.

  Layer B (Use Trust)
    "May this capability be used?" — INV-2; remains local,
    sovereign and independent of federation arrangements.

TR-5 applies: equivalent understanding requires equivalent
trust-evaluation capability, not equivalent trust outcomes.

ROUTED: trust/provenance adoption doctrine → ADR-TRUST-01
(Wave 2).
```

## D-10 — Implementation Boundary — ADOPTED

```text
No implementation is authorised by this ADR. Observed
estate surfaces — the federation readiness contract
(source/trust/conflict taxonomies), the federation
metadata bridge (metadata carriage, distributed
validation), and mesh propagation mechanics — are
recorded as E-1 conformance-posture evidence only; they
are never justification.

Downstream consumption (routing confirmed by the
ratifying determination §21):
  ADR-DISC-01   per-relationship visibility policy
  ADR-TRUST-01  provenance carriage and trust doctrine
                adoption
  ADR-FAM-02    family federation (Wave 3)
  ADR-MESH-01   mesh participation (Wave 3)
  CRI-LT-1      empirical validation of this ADR's scope

No doctrine is reopened; no silent migration is authorised.
```

---

# 8. Consequences

```text
Positive:
  - Wave 2 obtains its federation precondition; discovery,
    trust, family-federation and mesh ADRs proceed against a
    ratified boundary model.
  - The Single Logical Surface position is doctrine-
    traceable end to end: each federable question resolves
    to an adopted determination.
  - The not-federation clarification (D-1) constrains future
    RegistryHub alignment: aggregation ≠ federation.
  - Failure registry stays closed (D-7) while boundary-
    construction failures become classifiable.

Carried:
  - Implementation-level sufficiency remains unproven;
    empirical validation is CRI-LT-1 scope.
  - Provenance carriage format remains undetermined until
    ADR-TRUST-01.
  - Per-relationship visibility policy remains undetermined
    until ADR-DISC-01 / ADR-FAM-02.
```

---

# 9. Risks

```text
R-1  Ratification ADRs can read as "nothing new" — mitigated:
     D-1's not-federation clarification, D-7's boundary-
     constructs clarification and D-8's topology
     classification are genuine adopted determinations.
R-2  Topology classification over-read as a deployment verdict
     — mitigated: D-8 classifies shapes and concerns
     authority relationships only; the FED-4 test is
     per-interaction.
R-3  Residual policy questions resurfacing here — mitigated:
     routing is explicit (D-3, D-9, D-10).
R-4  Empirical gap — carried openly: all empirical claims are
     CRI-LT-1-scoped, mirroring the PRR-01 / AD-PRR-01-01
     posture.
```

---

# 10. Alternatives Rejected

```text
O-FED-2  Hub-and-spoke federation doctrine — contradicts
         FED-1/FED-2 and the PRR-01 RegistryHub verdict.
O-FED-3  Mesh-authority federation (IA-09 §1.4 revival) —
         superseded posture; reopening violates AC-FED-10.
O-FED-4  Defer to CRI-LT-1 — strands Wave 2; contradicts the
         catalogue READY classification and the PRR-01
         separation of architecture-level from empirical
         sufficiency.

(Detail: analysis package §11.)
```

---

# 11. Follow-On Considerations

```text
- ADR-DISC-01 (Wave 2): per-relationship visibility policy;
  discovery grammar and surfaces.
- ADR-TRUST-01 (Wave 2): provenance carriage format; trust
  doctrine adoption; FF-9/FF-10 operational detail.
- ADR-FAM-02 (Wave 3): family federation consuming D-1/D-3.
- ADR-MESH-01 (Wave 3): mesh participation consuming D-4/D-8.
- CRI-LT-1: empirical validation — federation scenarios across
  Chorais and independent implementations, including Single
  Logical Surface demonstration (AD-PRR-01-01 §6).
- RegistryHub alignment (future authority act): aggregation
  surfaces are DAG territory, not federation; no change
  authorised here.
```

---

# 12. Acceptance Criteria Assessment

All determined SATISFIED by AD-ADR-FED-01-SUBMISSION-01 §4.

```text
AC-FED-1   Federation definition determined ......... D-1
AC-FED-2   Authority-boundary model defined ......... D-2
AC-FED-3   Visibility model defined ................. D-3
AC-FED-4   Participation model defined .............. D-4
AC-FED-5   Federated-resolution semantics defined ... D-5
AC-FED-6   Equivalent-understanding model defined ... D-6
AC-FED-7   Federation failure semantics defined ..... D-7
AC-FED-8   Topology model defined ................... D-8
AC-FED-9   Cross-domain trust interaction defined ... D-9
AC-FED-10  No doctrine reopened ..................... determination §4
```

---

# 13. Governance Independence Note

```text
This ADR was produced under ADR-FED-01-COMMISSION-01 by
the Discover → Analyse → Draft sequence and ratified by
AD-ADR-FED-01-SUBMISSION-01. It does not redefine
identity, addressability, resolution or declaration
admission governance; it does not authorise
implementation; it does not reopen doctrine. No
implementation change, no test change, and no doctrine
change accompanied promotion.
```

```text
END OF ADR-0155
```
