# ECOS-F-12-1-d1 — Topology Determination
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-1 of 7

Record class: **Work-unit determination record — review-ready.** Per charter §5.3 and AD-12-C-3, **no determination herein is effective until the corresponding Authority act (AUTHORITY-ECOS-F-12-1-REVIEW-01) accepts it.** Nothing herein implements topology, determines sub-lattices, addressing, registry architecture, federation or mesh.

---

## 1. Mandate

AUTHORITY-ECOS-F-12-1-COMMISSION-01 commissions ECOS-F:12:1 to determine the topology model of Lattice 1.0: what topology (authority-boundary sense) means, what constitutes a topology node, what authority implications topology carries, and which topology vocabularies survive or become subordinate. The commission's mandatory inputs — TM-1..TM-9, C-11, TR-1, TR-7, Annex D, AD-12-C-4, AD-12-OPEN-3 and the full topology interview corpus — are consumed; consumption is recorded in the execution record and cited per determination.

Determination ownership per charter §5.2 (each item addressed; coverage mapped in D-6):

- Node vocabulary + node test (→ D-2)
- Fabric identity model composition (ADR-0142) (→ D-5)
- Single-node reduction doctrine (ADR-0129 degenerate case as anchor) (→ D-6)
- Disposition of "topology-agnostic" and the two topological vocabularies (→ D-3, D-4)
- Location-semantics grade disambiguation (ADR-0142 D-4 vs ADR-0152 L3) (→ D-7)
- Explicit answer to the AD-12-OPEN-3 hypothesis as the unit's first review question (→ D-8, full assessment in D-5 deliverable)
- Authority-axis completeness test (A-2) (→ D-3; satisfied per §7)

The mandatory contradiction obligation (AD-12-0-R4/R5) is discharged at §6: **C-11 is the only contradiction routed to :12:1 and is dispositioned before the unit concludes.**

---

## 2. Determination D-1 (TQ-1) — The Authoritative Architectural Meaning of Topology

```text
DT-1  Topology (authority-boundary sense) is the canonical architectural
      meaning of topology for Lattice 1.0.

      Topology is the structure of independently governed authority
      domains and their relations. It is determined by where authority
      boundaries lie — not by how execution is placed, how runtimes are
      shaped, or how instances are networked.
```

Basis (all ratified):

- **ADR-0155 D-8** (the decisive ratified topology determination): *Multi-Authority Peer* is the only topology class with doctrinal content; Hub, Mesh, Bridge and Proxy are **implementation-class** shapes; the ratified clarification reads: *"deployment shapes are implementation-class; authority boundaries are the only architectural topology. No topology element grants authority"* (extending the Fabric Scope Clarification).
- **ADR-0142 D-4**: Location has *no semantic standing*; "No topology selection is ratified (operational; AB-04)" — the infrastructure record deliberately reserved the architectural question this unit now answers.
- **ADR-0142 AF-03**: "Fabric routes. Fabric does not decide." — the mechanism plane is explicitly non-deciding, therefore cannot carry architectural topology.
- **Nested-lattice analysis C-3** (TM-6): "the topology PRESENTS the nesting; it must not INVENT authority by nesting."
- **RA-06** (TM-7): "what is federated is exactly 'where'; what is local is exactly 'meaning and authority'" — the local/remote boundary is an authority boundary.

This determination confirms and extends ADR-0155 D-8: confirms, by adopting its ratified position as the F:12 canonical model; extends, by supplying what ADR-0155 deliberately left open — the node vocabulary, the node test, the vocabulary subordination and the composition rules with the ADR-0142/0143 mechanism plane (D-2, D-4, D-5).

---

## 3. Determination D-3 (with D-2) — Disposition of "Topology-Agnostic" (source F:10.10)

F:10.10 (TM-1 source estate): *"semantic behaviour is never altered by topology selection."* ADR-0129 D-2 ratifies the discipline: *"Topology selection is operational and must never alter discovery semantics."*

```text
DT-3  Topology-agnosticism is RETAINED and SUBORDINATED.

      Retained: as a ratified mechanism-plane discipline — selection,
      change and failure of deployment shapes must never alter ratified
      knowledge, discovery, understanding or governance semantics
      (F:10.10, F:10.20/F:10.31, ADR-0129 D-2, ADR-0143 lifecycle
      negations).

      Subordinated: it is NOT an architectural doctrine and does not
      mean "Lattice has no topology." The discipline constrains the
      selection of deployment shapes; the authority-boundary topology
      (DT-1) is precisely what does not vary with that selection.

      Corollary (authority axis): Lattice is topology-agnostic at the
      semantic layer with respect to deployment shape. Lattice is NOT
      authority-agnostic. Which authority domains exist, where their
      boundaries lie, and what they govern is architectural and is not
      free to vary. A deployment may reshape itself freely; it may not
      reshape authority.
```

This resolves the collision between the F:10.10 lineage (T-sense-5) and the ADR-0155 model: the two are layer-compatible once topology-agnosticism is graded as a mechanism-plane discipline rather than an architectural claim.

---

## 4. Determination D-4 (TQ-5/TQ-6 summary) — The Two Topological Vocabularies

Full survival/subordination disposition is recorded in D-4 (vocabulary disposition deliverable). The determination:

```text
DT-4  The authority-boundary vocabulary (ADR-0155 lineage: authority
      domain, authority boundary, participation) is the canonical
      vocabulary for all F:12 architectural usage.

      The fabric/infrastructure vocabulary (ADR-0142/0143 lineage:
      fabric instance, node, mesh, location, lease, membership) is
      PRESERVED as the subordinate mechanism-plane vocabulary, renamed
      in F:12 usage as "fabric/infrastructure topology" or "deployment
      topology". It is never architectural and never competes with the
      canonical vocabulary.

      C-11 is thereby dispositioned (§6).
```

---

## 5. Determination D-5 — Fabric Identity Model Composition

```text
DT-5  The ADR-0142 identity constructs compose with the authority-boundary
      topology as identity-of-mechanism, never as authority-bearing
      structure.

      - Fabric Id (ADR-0142 D-4, FF-A) denotes one logical Knowledge
        Fabric instance — a mechanism-plane construct. It is consumed
        by ADR-0134 Trust Posture Records, ADR-0135 bridge records and
        ADR-0130 exchange records as an identity referent. It denotes;
        it confers nothing (RM-5 lineage; ADR-0141 AF-04).
      - Node Id denotes one participating node; identity is
        participation-independent (ADR-0143 D-1 four-concept model:
        Identity / Membership / Participation / Authority-never-conferred).
      - Composition rule: authority topology is stated over authority
        domains (DT-2). Fabric instances are runtime instances operated
        within an authority context. The mapping of fabric instances to
        authority domains is recorded through ownership and registry
        posture, under the TR-3 alignment discipline (registry aligns
        with topology, never derives from it) — detailed mapping is
        :12:4's, not this unit's.
      - Identity issuance remains deferred (ADR-0142 D-4; F10-OQ1/
        F10-FC8) and is consumed by :12:3 under OQ-4. This unit fixes
        no issuance mechanism.
```

---

## 6. Contradiction Disposition — C-11 (mandatory under AD-12-0-R4/R5)

C-11 (two topological vocabularies — ADR-0142 vs ADR-0155), classified in :12:0 as T-3-primary (authority-layer difference), T-2-secondary (shared carrying word), and **partly false**.

```text
C-11 DISPOSITION (review-ready; effective upon Authority acceptance):

  Classification confirmed: T-3 primary, T-2 secondary, partly false.

  Resolution: RESOLVED-BY-SEPARATION.
    - The vocabulary collision dissolves: the two vocabularies name two
      different layers (authority plane vs mechanism plane) and are
      separated by the DT-4 usage rule.
    - The genuine residue — which vocabulary is canonical for F:12
      architectural usage — is determined by DT-1/DT-4: the
      authority-boundary vocabulary is canonical; the fabric/
      infrastructure vocabulary is subordinate and renamed-scoped.

  Register effect proposed: C-11 → RESOLVED (basis: ECOS-F-12-1-d1
  §6, DT-1, DT-4; Annex D v2 TD-2). The register entry is closed only
  by the accepting Authority act, never silently (AD-12-0-R2).
```

C-13's topology-homonym portion is discharged to Annex D discipline (TD-2 in the D-4 deliverable), not resolved here — consistent with the :12:0 review routing (C-13 → Annex D / :12:1).

---

## 7. Authority-Axis Completeness Test (A-2; AD-12-C-4; RF-12-0-6)

The test: *no topology determination is recorded unless the authority question it raises is resolved in the same determination.*

**Result: SATISFIED.** Each determination above carries its authority implication simultaneously:

- DT-1 defines topology *as* authority structure — the meaning and the authority question are one question.
- DT-2 defines the node *as* the authority-domain holder — nodehood and authority-holding are co-defined.
- DT-3 fixes what deployment reshaping may and may not touch — semantics yes, authority no.
- DT-4/DT-5 fix that vocabulary and identity constructs confer nothing.
- DT-6 anchors all reduction in the single-authority-domain case.
- DT-7 fixes that locators reference authority and never confer it.

**TR-10 priority-review statement (AD-12-0-R7), as required of every F:12 determination:**

```text
Where authority does NOT live (per this determination):
  - in topology elements or deployment shapes (ADR-0155 clarification;
    AR-7 of ADR-0142);
  - in fabric, node or location identity constructs (DT-5; ADR-0142 D-4;
    ADR-0152 D-D);
  - in membership standing, participation or lifecycle state
    (ADR-0143 D-1 verified negations);
  - in meshes, which are operational coordination contexts
    (ADR-0142 D-4);
  - in registry posture (RM-5);
  - in records (ADR-0141 AF-04).

Where authority DOES live (per the ratified negative doctrine, stated
consistently for :12:7's consumption):
  - in authority domains themselves — meaning and authority are held
    locally within a bounded domain (RA-06; ADR-0155 participant model);
  - exercised through governance under the ratified corpus
    (ADR-0124/0141), recorded in records that carry state and never
    confer authority.

Positive platform-authority attribution (the cataphatic posture)
remains the open TR-10 gap and the C-3 adjudication is :12:7's
(AD-12-0-R4). This unit states the topology model consistently with
the negative doctrine; it does not adjudicate IA-09.
```

---

## 8. Determination D-6 — Single-Node Reduction Doctrine

ADR-0129 D-2 ratifies the degenerate anchor: *"the degenerate single-node case — a standalone node hosting Knowledge Stewardship, Synaptic, Discovery and Understanding — is exactly the ADR-0126 model, and the distributed model must reduce to, never deviate from, the ratified single-fabric semantics."* ADR-0126 was ratified under an explicit single-logical-Lattice assumption.

```text
DT-6  F:12 reduction discipline: every topology, boundary, discovery,
      federation or mesh construct determined in F:12 must reduce
      cleanly to the single-authority-domain case — one authority
      domain governing the whole estate — mirroring ADR-0129's
      requirement that distributed models reduce to the ratified
      single-node case.

      The single-authority-domain case is the current realised posture
      (Lattice at 56e0536) and is the F:12 analogue of ADR-0126's
      single-logical-Lattice assumption.

      Constructs that cannot state their single-domain degenerate case
      are not determination-ready. This doctrine binds :12:2..:12:7 and
      is the mechanism by which the AD-12-OPEN-3 hypothesis (D-8)
      becomes enforceable rather than aspirational.
```

---

## 9. Determination D-7 — Location-Semantics Grade Disambiguation (ADR-0142 D-4 vs ADR-0152 L3)

```text
DT-7  No conflict exists between ADR-0142 D-4 Location and ADR-0152 L3
      LOCATOR; they are distinct layers and are disambiguated as
      follows:

      - ADR-0142 D-4 Location is a RUNTIME OPERATIONAL LOCATOR: where a
        node resides or an artefact instance is stored. It has NO
        semantic standing — never ownership, authority, trust,
        visibility, jurisdiction or meaning. Mechanism plane.
      - ADR-0152 L3 LOCATOR is an ARCHITECTURAL ADDRESSABILITY LAYER
        (Addendum G): reference-class routing + authority designation +
        identity path + optional operational context. It is "not
        identity, not a reference, not a discovery expression, and not
        an authority grant — a designation references authority; it
        never confers it."

      Usage rule: "location" (bare) refers to the ADR-0142 D-4 runtime
      sense; "locator (L3)" refers to the ADR-0152 architectural layer.
      Both are subordinate to the authority-boundary topology and both
      preserve designation-not-grant. The authority designation within
      L3 is a REFERENCE to an authority domain (DT-2 node), which is
      the point where the addressability model and the topology model
      meet — consumed by :12:3 under C-6/C-7/C-8 routing.
```

---

## 10. Determination D-8 (TQ-7) — The AD-12-OPEN-3 Hypothesis

Full assessment in D-5 (hypothesis assessment deliverable). The determination-grade answer prepared for Authority review:

```text
DT-8  The hypothesis "mesh semantics should first be explainable within
      a single Lattice before they are projected across a mesh"
      SURVIVES challenge against the full topology census and the
      ratified corpus, and is RECOMMENDED for adoption as the F:12
      architecture-shaping principle (OQ-7 — recommendation-grade;
      adoption is an Authority act).

      Constraint recorded: adoption of the hypothesis does NOT prove
      TR-1's mesh-reduction claim (mesh concerns reducible to
      sub-lattice concerns lifted across trust boundaries). TR-1
      remains OPEN and routes to :12:7. The hypothesis constrains
      explanation order; it does not assert reduction.
```

---

## 11. Scope Fences — What This Unit Does Not Determine

Per commission restrictions and AD-12-0-R4 routing:

- **Sub-lattices** (:12:2): the nesting discipline (TM-6: topology presents, never invents authority) is recorded as an inherited constraint; no sub-lattice reading is selected; C-1/C-2 remain routed.
- **Addressing and discovery** (:12:3): DT-7's L3 note is a layer disambiguation, not an addressing determination; identity issuance (C-7), reference semantics (C-6), discovery sequencing (TR-4) remain routed.
- **Registry architecture** (:12:4): TR-3 alignment discipline noted; no registry posture determined; C-4/C-5/C-9 remain routed.
- **Collaboration boundary** (:12:5): untouched; TR-10/TR-11 route there.
- **Federation** (:12:6): the authority-boundary-crossing definition (ADR-0155 Not-Federation Clarification) is consumed as ratified posture, not re-determined.
- **Mesh** (:12:7): C-3 (IA-01 vs IA-09) is NOT adjudicated here; DT-5/§7 state the topology model consistently with the negative doctrine, which is the frame :12:7 requires. IA-09 §1.4's recorded supersession (ADR-0155 D-8) is consumed as ratified posture, not re-executed.
- **Protected concept Topology** (TR-7): quarantined per TD-1; never defined by this unit; canonicalisation workflow remains outside F:12 authority.
- **Implementation**: none; the realised estate at Lattice `56e0536` is untouched.

---

## 12. Findings Register

| ID | Finding | Grade |
|---|---|---|
| TF-1 | The estate already contains a ratified topology determination (ADR-0155 D-8); :12:1's work is confirmation, extension and vocabulary subordination, not origination | Determination |
| TF-2 | Seven of nine census models are layer-compatible with the canonical model; only TM-8 (IA-09 mesh-authority) conflicts, and it is C-3's subject, routed :12:7 | Determination |
| TF-3 | Topology-agnosticism (F:10.10) is layer-compatible with authority-boundary topology once graded as a mechanism-plane discipline | Determination |
| TF-4 | ADR-0142 D-4 and ADR-0152 L3 are layer-distinct, not conflicting; bare-word "location" usage is the only drift risk | Determination |
| TF-5 | The single-authority-domain degenerate case is the F:12 reduction anchor, completing the ADR-0129 lineage at the authority plane | Determination |
| TF-6 | C-11 is fully dispositionable within :12:1 without any downstream unit's subject matter | Determination |
| TF-7 | The topology interview corpus (TOP-01..13; canonicalisation route TOP-03-C01) supplies candidate-grade wording only; nothing herein rests on interview authority | Analysis |

---

## 13. Website-Surface Note

The published Lattice surface (website `e0da87e`, inspected in :12:0, D-1 §7 WA-1..WA-8) carries no `concept:topology` lexicon entry — corroborating TR-7's quarantine posture (no canonical definition exists to publish). Nothing herein changes that posture. Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED.
# ECOS-F-12-1-d2 — Topology Node Model
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-2 of 7

Record class: **Work-unit determination record — review-ready.** Effective upon Authority acceptance only. Determines the topology node vocabulary and node test (charter §5.2 :12:1 ownership item 1). Does not determine sub-lattices (:12:2), addressing (:12:3), registry architecture (:12:4), federation (:12:6) or mesh (:12:7).

---

## 1. Mandate

TQ-2: *What constitutes a valid topology node?* This deliverable answers it under the canonical authority-boundary model (D-1 deliverable DT-1) and reconciles the node concept with the ADR-0142/ADR-0143 mechanism plane.

Inputs consumed: TM-2 (ADR-0155 participant model), TM-6 (nested-lattice analysis), TM-7 (RegistryHub/RA analyses and node test), TM-1/TM-3/TM-4 (ADR-0142/0129/0143 mechanism plane), Annex D, RF-12-0-7 (protected concept Topology ≠ architectural topology).

---

## 2. Determination N-1 — The Topology Node

```text
N-1  A topology node (authority-boundary sense) is an AUTHORITY DOMAIN:
     a bounded space within which meaning and authority are held
     locally, whose boundary marks where one governance context ends
     and another begins, and across which nothing — semantics, trust,
     acceptance, authority — crosses by default.
```

Basis:

- ADR-0155 D-8: the Multi-Authority Peer model's participants are **Authority Domains**; authority boundaries are the only architectural topology.
- ADR-0155 D-4 (consumed in :12:0): participants are authority domains; **participation ≠ trust ≠ acceptance ≠ convergence** — the participant relation carries none of these by construction.
- RA-06 (TM-7): "what is federated is exactly 'where', what is local is exactly 'meaning and authority'" — the node is exactly that which holds meaning and authority locally.
- The negative doctrine (RM-5; ADR-0141 AF-04; nested-lattice C-3): nothing inside or about a node confers authority; the node is *where authority lives*, not *what grants it*.

**TR-10 statement (AD-12-0-R7):** authority does not live in the node's name, address, identity, shape, size or runtime; it lives in the domain the node denotes, exercised through governance and recorded in records that carry state and never confer authority.

---

## 3. Determination N-2 — The Node Test

```text
N-2  NODE TEST: a candidate node construct qualifies as a topology node
     if and only if it would still exist after any reasonable change of
     implementation.

     Application discipline:
       - "Implementation" includes runtime, deployment shape, storage
         arrangement, transport, provider selection and networking.
       - "Reasonable change" includes any change not itself an
         authority act (a change of authority boundaries is not an
         implementation change — it is an architectural one).
       - A construct that fails the test is implementation-class or
         operational, and may never be stated as a topology node.
```

Provenance: the node test is the estate's own surviving discipline from the RegistryHub topology analyses (TM-7), where it excluded RegistryHub from nodehood. This determination adopts it as the general node-admission test for F:12, applied to every candidate construct in :12:2..:12:7.

---

## 4. Determination N-3 — Candidate Constructs Evaluated

| Candidate construct | Node test result | Disposition |
|---|---|---|
| Authority domain (ownership domain) | **PASS** — survives any implementation change; an authority act is required to create or dissolve one | **TOPOLOGY NODE** (N-1) |
| Fabric instance (ADR-0142) | FAIL — exists only as a runtime deployment of the mechanism plane; reshaping deployment dissolves and re-creates instances freely (F:10.26 topology change as expected operational condition) | Mechanism-plane construct; identities instances (DT-5), never nodes |
| Runtime node (ADR-0143 member) | FAIL — join, lease, lifecycle and retirement are operational (ADR-0142 D-4 deferral → ADR-0143 D-2) | Mechanism-plane participant; nodehood of the *authority* kind is not node membership |
| Mesh (ADR-0142 D-4) | FAIL — "the operational coordination context within which nodes participate" | Operational context, never a topology node |
| RegistryHub (TM-7) | FAIL — recorded in the source analysis: fails the node test; fenced | Implementation/ownership construct **within** an authority domain |
| Bridge (ADR-0135) | FAIL — "the bridge is Not A Topology Construct" (ratified); a deployment pattern over exchange doctrine | Implementation-class shape (ADR-0155) |
| Sub-lattice (candidate) | UNDETERMINED — deliberately not evaluated to determination grade here | Routed :12:2; must be evaluated against N-1/N-2 when :12:2 executes |
| Family (ADR-0158/0159) | N/A — "a Family forms NEITHER a lattice NOR a sub-lattice" (ADR-0159 D-2); governance construct, not topology construct | Outside topology entirely |

---

## 5. Determination N-4 — Reconciliation With the Mechanism Plane

The estate's two "node" words must never be conflated (F12-CR-7 discipline; Annex D v2):

```text
N-4  LAYER DISCIPLINE:

     Topology node   = authority domain (N-1). Architectural. Stated in
                       authority-boundary vocabulary.
     Runtime node    = an ADR-0143 membership subject: an identity
                       (Node Id) holding membership standing,
                       participating through advertisement + lease +
                       reachability, within a fabric instance.
                       Mechanism plane.

     Composition: runtime nodes are participants *within* fabric
     instances operated *under* an authority domain. The chain is:

       authority domain  (topology node — architectural)
         └─ operates fabric instance(s)  (mechanism plane; Fabric Id)
              └─ holds runtime nodes      (membership; Node Id)
                   └─ participate in mesh(es)  (operational context)

     Authority implications at every link (TR-10 statement):
       - domain → instance: operating a fabric instance confers no
         authority beyond what governance records already grant
         (ADR-0141 S-2 consumed read-only);
       - instance → runtime node: membership standing confers nothing
         (ADR-0143 D-1 verified negations: Membership ≠ Authority,
         ≠ Trust, ≠ Visibility, ≠ Placement, ≠ Capability, ≠ Health);
       - node → mesh: participation confers nothing (ADR-0129: absence
         is safe; presence grants nothing).

     The ADR-0143 four-concept model (Identity / Membership /
     Participation / Authority-never-conferred) is thereby confirmed as
     the mechanism-plane decomposition that composes correctly with the
     authority-boundary topology: it explains how a runtime node
     relates to a fabric instance without ever touching the authority
     question, which is answered one layer up.
```

---

## 6. Determination N-5 — Nesting Discipline (inherited constraint for :12:2)

```text
N-5  TM-6's ratified discipline is adopted as a standing constraint:

       "The topology PRESENTS the nesting; it must not INVENT authority
        by nesting."

     Consequence for :12:2: any sub-lattice construct must present an
     authority structure that already exists in the governance estate;
     it may not manufacture authority by structural containment. The
     node test (N-2) applies: a sub-lattice construct qualifies as
     topology only if it denotes an authority structure that survives
     implementation change. No sub-lattice reading is selected here.
```

---

## 7. Determination N-6 — Node Boundary Semantics

```text
N-6  An authority boundary is the edge of an authority domain. Across
     it, by default and by construction:

       - semantics do not flow (meaning is local — RA-06);
       - authority does not flow (no topology element grants authority);
       - trust does not flow (trust is a separate, recorded, evaluated
         posture — ADR-0134/0157 vocabularies, mapped :12:6/:12:7);
       - acceptance does not flow (Governance determines acceptance —
         ADR-0115 lineage; ADR-0155 D-4).

     What crossing a boundary IS: federation, by the ratified ADR-0155
     Not-Federation Clarification (authority-boundary crossing, not
     topology, transport, runtime shape or storage arrangement). The
     definition is consumed as ratified posture; its working-through
     is :12:6's.
```

---

## 8. Degenerate Case (DT-6 application)

The single-authority-domain case: one authority domain governing the whole estate, operating the fabric instance(s) it requires. This is the current realised posture (Lattice `56e0536`) and satisfies N-1 trivially — it is the F:12 reduction anchor (D-1 deliverable DT-6). Every multi-node construct must state this case and reduce to it.

---

## 9. Findings Register

| ID | Finding | Grade |
|---|---|---|
| NF-1 | The node vocabulary admits exactly one construct class: the authority domain. All other candidate constructs fail the node test or lie outside topology | Determination |
| NF-2 | The node test is adopted as F:12's general node-admission discipline, binding :12:2..:12:7 | Determination |
| NF-3 | The ADR-0143 four-concept model composes cleanly under the authority topology — no reconciliation conflict exists between the two planes | Determination |
| NF-4 | RegistryHub nodehood is finally and negatively settled by adoption of the node test (TM-7's finding becomes doctrine) | Determination |
| NF-5 | Sub-lattice nodehood is *not* determined; :12:2 owns it under N-1/N-2/N-5 | Scope record |
| NF-6 | Protected concept Topology (TR-7) is untouched; the node model defines architectural topology only, never the protected concept | Scope record |

---

## 10. Boundaries Observed

No implementation change (Lattice `56e0536` unchanged, clean). No Register mutation (RM-12). No sub-lattice, addressing, registry, federation or mesh determination. Register Revision 14; thirteen standing pauses UNLIFTED.
# ECOS-F-12-1-d3 — Authority-Topology Analysis
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-3 of 7

Record class: **Work-unit determination record — review-ready.** Answers TQ-3 and TQ-4. Consumes :12:0-d3 (authority-boundary analysis) and carries its findings forward at determination grade where :12:1 owns them. No authority is assigned, delegated or amended; the C-3 adjudication remains :12:7's.

---

## 1. The Two Questions

- **TQ-3.** What relationship exists between topology and authority?
- **TQ-4.** Can topology be determined without simultaneously determining authority?

AD-12-C-4 pre-commits the answer to TQ-4 (*no topology determination shall be considered complete unless its authority implications are simultaneously determined*), and RF-12-0-6 reaffirms it as a :12:0 review finding. The analysis below establishes *why* the constraint is correct on the estate's own evidence, and then performs the simultaneous determination (D-1 deliverable §7).

---

## 2. Why Topology and Authority Are One Question (TQ-3)

The census (TM-1..TM-9) shows that every topology model in the estate is implicitly an authority model:

- **TM-2 (ADR-0155)** states the relationship affirmatively: authority boundaries *are* the architectural topology. Its topology classes are classes of authority arrangement (Multi-Authority Peer has doctrinal content; the others are explicitly implementation-class because they arrange no authority).
- **TM-1 (ADR-0142)** demonstrates the negative case: the infrastructure record rigorously avoids topology doctrine (AB-03/AB-04; "No topology selection is ratified") precisely because topology selection in *its* plane would silently arrange nothing authoritative — its constructs (Fabric Id, Node Id, Mesh, Location) are defined with *no semantic standing* (D-4). The mechanism plane can state topology only as operational shape.
- **TM-6 (nested-lattice)**: "the topology PRESENTS the nesting; it must not INVENT authority by nesting" — nesting is authority presentation, never authority origination.
- **TM-7 (RegistryHub/RA)**: the node test separates constructs by whether they survive implementation change — which is a test of whether they carry authority structure. RegistryHub fails it because it is an ownership *implementation* within a domain.
- **TM-8 (IA-09)** is the counter-case: the one record asserting topology-plane authority ("Authority belongs to the Fabric… The Mesh remains authoritative") is precisely the estate's one authority conflict (C-3). A topology model that asserts authority is either a genuine authority model (needing adjudication) or an error. Either way the relationship is confirmed: topology claims and authority claims are inseparable.

**Finding (AT-1):** topology (authority-boundary sense) and authority are not related subjects; they are the same subject stated twice. A topology determination is an authority determination wearing geometric vocabulary. This is why AD-12-C-4's constraint is correct rather than merely procedural.

---

## 3. TQ-4 — Impossibility of Separation, Demonstrated

Determining topology without determining authority would leave one of three incoherencies:

1. **Vocabulary without referent** — "node", "boundary", "peer" would have no admission test (nothing to be a node *of*), collapsing into deployment-shape description, i.e. TM-1's plane, which ADR-0142 itself declines to call architectural.
2. **Hidden authority origination** — any structure presented as topology silently suggests containment, precedence or reach (TM-6's exact hazard). The negative doctrine (RM-5, ADR-0141 AF-04, C-3) exists because the estate has already observed this failure mode.
3. **Unadjudicated conflict** — the C-3 contradiction cannot even be *framed* without an authority-stated topology; :12:7's adjudication consumes :12:1's frame (AD-12-0-R4: C-3 → :12:7, with :12:1 supplying the topology frame per :12:0-d3 AF-2).

**Conclusion (AT-2, determination-grade):** TQ-4 answered *no* — topology cannot be determined without simultaneously determining authority. Compliance is demonstrated in D-1 §7, where every determination (DT-1..DT-8) carries its authority implication in the same record.

---

## 4. The Apophatic Chain — What This Determination Stands On

:12:0-d3 AF-1 (accepted, RF-12-0-5): the estate's authority doctrine is **strong apophatically** ("X never confers authority") and **weak cataphatically** (few positive attributions, conflicting at the distributed boundary). :12:1's topology determination is built deliberately on the apophatic chain, which is ratified, consistent and strong:

| Apophatic record | Content |
|---|---|
| RM-5 | Registry posture never grants authority |
| ADR-0141 AF-04 | Records carry state. Records never confer authority |
| ADR-0155 clarification | No topology element grants authority |
| ADR-0151 D-2 | Ownership never enters identity |
| ADR-0152 D-D | A locator designation references authority; it never confers it |
| ADR-0143 D-1 | Membership ≠ Authority, ≠ Trust, ≠ Visibility, ≠ Placement, ≠ Capability, ≠ Health |
| ADR-0142 D-4 | Location has no semantic standing |
| Nested-lattice C-3 | Topology presents; it does not invent authority by nesting |
| ADR-0133 | Visibility is not an authority |
| ADR-0129 | Absence is safe; presence grants nothing |

**Finding (AT-3):** the apophatic chain is sufficient to determine the topology model's *authority posture* completely (where authority does not live; what topology cannot do) without resolving the cataphatic question (the positive attribution conflict C-3). This is exactly the division of labour :12:0-d3 AF-2 anticipated: :12:1 supplies the frame; :12:7 adjudicates.

---

## 5. TR-10 Priority-Review Statements (AD-12-0-R7)

As a Priority Review Item, every F:12 determination shall explicitly state where authority does not live and where authority does live, where applicable. :12:1's consolidated statement:

```text
WHERE AUTHORITY DOES NOT LIVE (determination-grade, this unit):
  - in topology elements, shapes, structures or relations (ADR-0155);
  - in deployment, placement, transport or storage arrangement
    (ADR-0142 AB-03/AB-04; DT-3);
  - in identity constructs — Fabric Id, Node Id, Lattice Identifier —
    (DT-5; ADR-0151 D-2; issuance deferred, :12:3's OQ-4);
  - in locators and location (DT-7; ADR-0142 D-4; ADR-0152 D-D);
  - in membership standing, participation, lifecycle state
    (ADR-0143 D-1);
  - in meshes and operational coordination contexts (ADR-0142 D-4);
  - in registry posture (RM-5); in visibility (ADR-0133);
  - in records of any class (ADR-0141 AF-04).

WHERE AUTHORITY DOES LIVE (stated at the frame grade this unit owns):
  - in authority domains — meaning and authority are held locally
    within a bounded domain (RA-06; ADR-0155 participant model);
  - exercised through governance under the ratified corpus
    (ADR-0124/ADR-0141), recorded in records (which carry state,
    never confer it).

REMAINING OPEN (not this unit's):
  - the positive platform-authority attribution conflict C-3
    (IA-01 record-authoritative vs IA-09 mesh-authoritative) — :12:7;
  - positive attribution for specific actors/surfaces (auth-01 hold;
    Host/Boundary/Engine candidate lineage) — TR-10 gap, :12:5/:12:3
    routes, potentially requiring layer-2 Authority acts
    (:12:0-d3 AF-7).
```

---

## 6. Programme-Layer Note (layer separation)

Per :12:0-d3 §6, platform authority (layer 1) and programme governance authority (layer 2) are distinct and must not be conflated. :12:1's determinations are layer-2 records (executor determinations awaiting Authority acceptance); they determine layer-1 architecture. No layer-2 authority act occurs in this unit; no pause is lifted; no F:12-exceeding authority is exercised (commission §7 restrictions observed).

---

## 7. Consistency Statement for :12:7

The topology model stated in this unit is **consistent with the negative doctrine and agnostic between IA-01 and IA-09**: it fixes that authority lives in authority domains and never in topology elements, without determining whether the mesh plane holds authority. Both C-3 outcomes (record-authoritative reaffirmed; mesh-authoritative rejected or degenerated) are expressible within the DT-1 model. :12:7 therefore inherits a frame that does not pre-judge its adjudication — the correct handoff shape per AD-12-0-R4.

---

## 8. Findings Register

| ID | Finding | Grade |
|---|---|---|
| AT-1 | Topology (authority-boundary sense) and authority are the same subject stated twice; every census model is implicitly an authority model | Analysis |
| AT-2 | TQ-4 answered NO — separation is impossible for the three reasons in §3; compliance demonstrated per-determination | Determination |
| AT-3 | The apophatic chain fully determines the topology model's authority posture without resolving C-3 | Determination |
| AT-4 | The :12:1 frame is C-3-agnostic by construction; :12:7 inherits a non-prejudicial frame | Determination |
| AT-5 | TR-10 consolidated statement delivered (§5); the cataphatic gap remains open and routed | Scope record |

Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no mutation.
# ECOS-F-12-1-d4 — Topology Vocabulary Disposition
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-4 of 7

Record class: **Work-unit determination record — review-ready.** Answers TQ-5 and TQ-6; discharges charter F12-CR-7 ("terminology disambiguation table is a :12:1 first deliverable") and the C-13 topology portion routed to Annex D discipline. Effective upon Authority acceptance only.

---

## 1. The Five Senses of the Carrying Word

:12:0-d4 §2.1 recorded five senses of "topology" in the estate. :12:1's disposition of each:

| Sense | Estate source | Disposition |
|---|---|---|
| T-sense-1 | Protected concept `concept:topology` (TOP-01 candidate owner wording) | **QUARANTINED** (TR-7, TD-1 below) — outside F:12 authority; never defined, never used as doctrine by F:12 |
| T-sense-2 | Deployment/infrastructure topology (ADR-0142 plane; F:10 topology-agnosticism lineage) | **PRESERVED — SUBORDINATE MECHANISM PLANE**; F:12 usage name: "fabric/infrastructure topology" or "deployment topology"; never architectural (DT-1, DT-3) |
| T-sense-3 | Authority-boundary topology (ADR-0155) | **CANONICAL** — the only architectural sense (DT-1) |
| T-sense-4 | Documentation/visualisation usage ("the topology diagram") | Surface rendering only; may depict either sense 2 or 3; never load-bearing |
| T-sense-5 | Programme topology-agnosticism (F:10.10) | **RETAINED — SUBORDINATED** as a mechanism-plane discipline, not an architectural claim (DT-3) |

Usage rule (binding on all F:12 work units upon Authority acceptance): **the bare word "topology" is not permitted in F:12 determination text.** Determinations write "topology (authority-boundary sense)" or "topology (infrastructure sense)". Bare usage in quoted ratified material is preserved verbatim with the sense noted on first quotation.

---

## 2. TQ-5 — Census Model Survival (TM-1..TM-9)

| Model | Source | Disposition (TQ-5) |
|---|---|---|
| TM-1 | ADR-0142 fabric-instance model (routing/infrastructure plane) | **SURVIVES — SUBORDINATED.** Adopted as the subordinate mechanism-plane model (DT-4/DT-5); its identity constructs (Fabric Id, Node Id), boundary doctrine ("Fabric routes. Fabric does not decide.") and invariants are consumed unchanged; its topology non-selection is *resolved* by :12:1, not overridden — ADR-0142 reserved the architectural question; this unit answers it one plane up |
| TM-2 | ADR-0155 authority-boundary model | **SURVIVES — CANONICAL.** The Multi-Authority Peer model and the clarification (deployment shapes implementation-class; authority boundaries the only architectural topology) are confirmed and extended (DT-1, DT-2 node model) |
| TM-3 | ADR-0129 discovery/membership mechanics | **SURVIVES — LAYER-DISTINCT MECHANICS.** Consumed unchanged; its degenerate single-node case anchors DT-6; its partition mechanics feed :12:7 |
| TM-4 | ADR-0143 node/mesh membership model | **SURVIVES — LAYER-DISTINCT MECHANICS.** The four-concept model (Identity/Membership/Participation/Authority-never-conferred) composes cleanly with the authority topology (N-4); membership record classes and lifecycle remain mechanics |
| TM-5 | ADR-0144 placement policy framework | **DEFERRED — F:13.** Placement mechanics; uncommissioned; consumed only as lineage |
| TM-6 | Nested-lattice analysis | **SURVIVES — OPERATIONALISING INPUT.** Its discipline ("topology presents; never invents authority by nesting") adopted as standing constraint N-5; its sub-lattice conditions (C-1/C-2/C-3) remain :12:2's |
| TM-7 | RegistryHub/RA analyses | **SURVIVES — OPERATIONALISING INPUT.** The node test adopted as doctrine (N-2); RegistryHub nodehood settled negatively (NF-4); RA-06's local/remote boundary confirmed as an authority boundary |
| TM-8 | IA-09 fabric/mesh authority model | **NOT A TOPOLOGY MODEL — DEFERRED TO :12:7.** The record asserts authority for a topology plane (C-3's subject). ADR-0155 D-8's recorded supersession of IA-09 §1.4 is consumed as ratified posture. :12:1 neither adopts nor re-adjudicates it; the topology frame (AT-4) is agnostic between the C-3 outcomes |
| TM-9 | Protected concept Topology | **QUARANTINED.** TR-7/TD-1; no canonical definition exists; canonicalisation workflow unowned and outside F:12 authority |

**Summary (TQ-5):** seven survive (two canonical/operationalising, four subordinate mechanics, one deferred to F:13); one is deferred as a non-topology authority claim (:12:7); one is quarantined. **No census model is rejected outright** — the estate's topology material is layer-compatible once senses and planes are fixed, which was :12:0's census finding, now at determination grade.

---

## 3. TQ-6 — Subordinate / Rejected / Deferred Register

```text
SUBORDINATE (preserved, never architectural):
  TM-1 fabric/infrastructure model   → mechanism plane (DT-4)
  TM-3 discovery/membership mechanics → mechanics (feeds :12:7)
  TM-4 membership model               → mechanics (N-4)
  T-sense-2 deployment topology       → mechanism plane (renamed-scoped)
  T-sense-5 topology-agnosticism      → mechanism-plane discipline (DT-3)

DEFERRED:
  TM-5 placement (→ F:13, uncommissioned lineage)
  TM-8 IA-09 authority claim          → :12:7 (C-3)

QUARANTINED (outside F:12 authority):
  TM-9 / T-sense-1 protected concept Topology (TR-7)

REJECTED: none. No estate model is overturned by this unit.
```

---

## 4. Annex D v2 — Terminology Candidates (TD-1..TD-6)

:12:0-d4 §3 proposed six Annex D candidates at recommendation grade. :12:1 refines them into the review-ready Annex D v2 additions below. Per the charter, Annex D is ":12:1's first deliverable, binding thereafter" — binding upon the accepting Authority act.

```text
TD-1  "topology" / protected concept Topology
        The protected concept `concept:topology` (TOP-01 candidate
        wording) is QUARANTINED: no canonical definition exists; the
        canonicalisation workflow (source-owner review → protected-
        concept review → lexicon inclusion or equivalent recorded
        authority act → discovery validation, per TOP-03-C01) is
        UNOWNED and remains outside F:12 authority. F:12 records never
        define, use as doctrine, or cite the protected concept as
        authority. Flag remains: separate authority review required.

TD-2  "topology" (architectural usage)
        Canonical sense: authority-boundary topology (ADR-0155 D-8).
        Subordinate sense: fabric/infrastructure topology or
        deployment topology (ADR-0142 plane). Bare "topology" is not
        permitted in F:12 determination text. Discipline: sense
        qualified on first use in every record; quotations preserved
        verbatim with sense noted.

TD-3  "node"
        Topology node = authority domain (N-1); admission by node test
        (N-2). Runtime node = ADR-0143 membership subject. The two are
        never conflated; "runtime node" or "member node" is used for
        the mechanism-plane subject.

TD-4  "location" / "locator"
        "Location" = ADR-0142 D-4 runtime operational locator (no
        semantic standing). "Locator (L3)" = ADR-0152 architectural
        addressability layer (designation references authority, never
        confers it). Never interchangeable (DT-7).

TD-5  "membership"
        Sense 1: node membership in a fabric instance (ADR-0143;
        mechanics). Sense 2: authority-domain participation (ADR-0155;
        topology). Sense 3: family membership (ADR-0158; governance).
        Scope-qualified in every use; never conflated (three distinct
        record planes).

TD-6  "topology-agnostic"
        Retained ONLY as the mechanism-plane semantic-invariance
        discipline (F:10.10; ADR-0129 D-2). Never used as an
        architectural claim that Lattice lacks topology. The
        authority-boundary topology is determined and does not vary
        with deployment selection (DT-3).
```

---

## 5. Findings Register

| ID | Finding | Grade |
|---|---|---|
| VF-1 | The five-sense separation plus the two-plane model resolves every recorded topology vocabulary collision without rejecting any estate record | Determination |
| VF-2 | The bare-word ban is the operative F12-CR-7 mitigation for "topology"; TD-2 carries it | Determination |
| VF-3 | Annex D v2 is review-ready; binding upon Authority acceptance; F:13 entry-estate item per charter §9 | Determination |
| VF-4 | TM-8's disposition preserves :12:7's freedom: supersession consumed, adjudication not pre-judged | Scope record |

Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no mutation.
# ECOS-F-12-1-d5 — Hypothesis Assessment (AD-12-OPEN-3)
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-5 of 7

Record class: **Work-unit determination record — review-ready.** Answers TQ-7: does the AD-12-OPEN-3 hypothesis survive challenge? The hypothesis was recorded by the Authority as a **working architectural hypothesis only — not adopted doctrine** (AD-12-OPEN-3). This unit challenges it; any adoption remains an Authority act (OQ-7).

---

## 1. The Hypothesis Under Test

```text
H (AD-12-OPEN-3):
  "Mesh semantics should first be explainable within a single Lattice
   before they are projected across a mesh."
```

Charter OQ-7 assigns :12:1 the hypothesis as its first review question, with :12:6/:12:7 downstream consumers (under the ratified A-3 split, :12:6 Federation and :12:7 Mesh). The expected determination type is Architecture.

---

## 2. Challenge Method

The hypothesis is challenged against four evidence classes rather than accepted on its face:

1. **The topology census (TM-1..TM-9)** — does any estate model *require* mesh semantics to be defined multi-lattice-first?
2. **The ratified reduction lineage** — do the ratified distributed records actually reduce to single-lattice forms?
3. **The contradiction and tension estate** — does accepting H prejudice C-3, TR-1 or TR-2?
4. **The negative authority doctrine** — is H consistent with the apophatic chain and AD-12-C-4?

---

## 3. Challenge 1 — The Census

No census model asserts or requires multi-lattice-first semantics:

- TM-1 (ADR-0142) builds the fabric plane from identity and advertisement constructs that exist identically in the single-node case; meshes are "operational coordination contexts" (D-4) whose semantics are never defined cross-fabric.
- TM-3 (ADR-0129) ratifies distributed discovery *within one logical fabric*, explicitly preserving the single-logical-fabric doctrine and deferring all cross-fabric semantics (F9-FC3 → CAND-0135).
- TM-4 (ADR-0143) authors membership "assuming the single-mesh operational posture the corpus carries (F10-FC1 cross-mesh federation deferred, unchanged)" — the record *states* the intra-lattice-first posture.
- TM-2 (ADR-0155) defines authority topology over domains, which is well-formed for a single domain (the degenerate case).
- TM-8 (IA-09) is the only record whose authority claims are inherently multi-node — and it is the estate's contradiction (C-3), not its precedent.

**Result:** the census is *structurally aligned* with H — the estate already behaves as if H were true — but no record ratifies H as a principle.

---

## 4. Challenge 2 — The Reduction Lineage

The strongest evidence for H is that the estate's distributed records demonstrably reduce:

- **ADR-0126** was ratified under an explicit single-logical-Lattice assumption.
- **ADR-0129 D-2** ratifies the degenerate anchor: the distributed model "must reduce to, never deviate from, the ratified single-fabric semantics"; the single-node case "is exactly the ADR-0126 model".
- **ADR-0143** precludes nothing in the single-node case; membership standing and participation are defined so that a one-node fabric is simply the degenerate membership posture.
- **ADR-0134**'s no-record = None fail-closed posture makes cross-fabric trust a no-op in the single-fabric case (feasibility-report lineage).

**Result:** the single-lattice-first pattern is not merely consistent with the corpus — it is the corpus's *ratified construction method*. H generalises that method from discovery and membership to mesh semantics as a class.

---

## 5. Challenge 3 — Prejudice Check

- **C-3 (IA-01 vs IA-09):** H does not adjudicate it. H orders *explanation* (single-lattice semantics first), not *authority locus*. Both C-3 outcomes remain expressible within the DT-1 frame (AT-4). No prejudice.
- **TR-1 (mesh-reduction unproven):** H is weaker than TR-1's claim. H says mesh semantics must first be *explainable* within a single Lattice; TR-1's working assumption A-6 claims mesh concerns are *reducible* to sub-lattice concerns lifted across trust boundaries. Accepting H does **not** prove A-6 (a thing explainable single-lattice need not reduce to sub-lattices). TR-1 remains OPEN, routed :12:7. **This distinction is load-bearing and is recorded in DT-8.**
- **TR-2 (intra-fabric mesh without federation):** H is *compatible* with TR-2 and indeed illuminates it: if mesh semantics are first explained within a single Lattice, then intra-fabric mesh (no authority boundary crossed) is the primary case and cross-boundary projection is the derived one — which is exactly the evidence basis of the ratified :12:6/:12:7 split. H supports the split; the split does not depend on H.

**Result:** H prejudices no open contradiction; it sharpens TR-2's framing and leaves TR-1 untouched.

---

## 6. Challenge 4 — Authority Doctrine

H is consistent with the apophatic chain: explaining mesh semantics within a single Lattice first means explaining them where authority attribution is simplest (one domain, record-authoritative posture per IA-01) before any multi-domain attribution question arises. H also enforces the discipline that projection across meshes cannot smuggle authority across boundaries — the cross-mesh case must be *derived* from the single case plus explicitly determined crossing semantics (:12:6/:12:7), never assumed. Under DT-6 (single-authority-domain reduction discipline), H becomes the F:12-wide enforcement mechanism of exactly the construction method ADR-0129 ratified for discovery.

---

## 7. Assessment

```text
DT-8 (restated at assessment grade):

  VERDICT:  The hypothesis SURVIVES challenge on all four axes.

  RECOMMENDATION (OQ-7, recommendation-grade): adopt AD-12-OPEN-3 as
  the F:12 architecture-shaping principle, refined wording:

    "Mesh and federation semantics shall first be explainable within
     a single authority domain — the single-Lattice degenerate case —
     before being projected across authority boundaries; projection
     semantics are derived from the single-domain case plus explicitly
     determined crossing semantics, never assumed."

  (The refinement adds the DT-1 vocabulary and DT-6's reduction
  discipline; the Authority may adopt H verbatim, adopt the
  refinement, or record its own wording.)

  BINDINGS IF ADOPTED (for :12:6/:12:7 commissions):
    - :12:6 (Federation) and :12:7 (Mesh) shall each state the
      single-domain degenerate case of every construct they
      determine, per DT-6;
    - cross-boundary mesh/federation semantics shall be presented as
      derived, with the derivation recorded;
    - adoption does NOT prove TR-1; :12:7 still determines mesh
      independently of the sub-lattice determination (:12:2).
```

---

## 8. Findings Register

| ID | Finding | Grade |
|---|---|---|
| HF-1 | The census is structurally aligned with H but ratifies it nowhere; H is a generalisation of the corpus's ratified construction method, not a restatement of any single record | Analysis |
| HF-2 | The reduction lineage (ADR-0126 → ADR-0129 D-2 → ADR-0143 → ADR-0134 fail-closed) is affirmative evidence for H | Analysis |
| HF-3 | H ≠ TR-1: explainability-first does not entail reducibility; TR-1 remains OPEN for :12:7 | Determination |
| HF-4 | H is compatible with and supportive of the ratified :12:6/:12:7 split (TR-2) | Analysis |
| HF-5 | H prejudices no contradiction and is consistent with the apophatic authority doctrine and AD-12-C-4 | Analysis |

Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no mutation.
# ECOS-F-12-1-d6 — Determination Package
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-6 of 7

Record class: **Consolidated review package for AUTHORITY-ECOS-F-12-1-REVIEW-01.** Contains no new determination content; it consolidates D-1..D-5 for review, maps charter ownership coverage, records contradiction/tension dispositions, and lists the items requiring Authority action.

---

## 1. Determinations Summary

| ID | Determination | Deliverable | Grade |
|---|---|---|---|
| DT-1 | Topology (authority-boundary sense) is the canonical architectural meaning; ADR-0155 D-8 confirmed and extended | d1 §2 | Determination |
| DT-2 | Topology node = authority domain; admission by node test | d1 §2; d2 N-1/N-2 | Determination |
| DT-3 | Topology-agnosticism retained as mechanism-plane discipline; Lattice is NOT authority-agnostic | d1 §3 | Determination |
| DT-4 | Authority-boundary vocabulary canonical; fabric/infrastructure vocabulary subordinate, renamed-scoped | d1 §4; d4 §1 | Determination |
| DT-5 | Fabric identity model composes as identity-of-mechanism; confers nothing; issuance untouched | d1 §5 | Determination |
| DT-6 | Single-authority-domain reduction doctrine binding :12:2..:12:7 | d1 §8; d2 §8 | Determination |
| DT-7 | ADR-0142 D-4 Location vs ADR-0152 L3: layer-distinct, no conflict; usage rule fixed | d1 §9 | Determination |
| DT-8 | AD-12-OPEN-3 survives challenge; recommended for adoption (OQ-7); adoption ≠ TR-1 proof | d1 §10; d5 | Recommendation |
| N-1..N-6 | Node model: node definition, node test, candidate evaluation, mechanism-plane reconciliation, nesting discipline, boundary semantics | d2 | Determination |
| AT-1..AT-5 | Authority-topology findings: TQ-3/TQ-4 answered; apophatic chain sufficient; C-3-agnostic frame | d3 | Determination/Analysis |
| VF-1..VF-4 | Vocabulary disposition: five senses fixed; TM-1..TM-9 survival table; Annex D v2 (TD-1..TD-6) | d4 | Determination |

**TQ coverage:** TQ-1 → DT-1; TQ-2 → DT-2/N-1..N-3; TQ-3/TQ-4 → AT-1/AT-2 (d3); TQ-5 → d4 §2; TQ-6 → d4 §3; TQ-7 → DT-8 (d5). All seven mandatory questions answered.

---

## 2. Charter §5.2 :12:1 Ownership Coverage

| Charter-owned item | Where determined |
|---|---|
| Node vocabulary + node test | d2 N-1..N-3 |
| Fabric identity model composition (ADR-0142) | d1 DT-5 |
| Single-node reduction doctrine (ADR-0129 degenerate case anchor) | d1 DT-6; d2 §8 |
| Disposition of "topology-agnostic" and the two topological vocabularies | d1 DT-3, DT-4; d4 §1 |
| Location-semantics grade disambiguation (ADR-0142 D-4 vs ADR-0152 L3) | d1 DT-7; d4 TD-4 |
| Explicit AD-12-OPEN-3 hypothesis answer | d5 (DT-8) |
| Authority-axis completeness test (A-2) | d1 §7; d3 §3 — **SATISFIED** |

**Coverage: 7/7 complete. No charter-owned item is undetermined or deferred by :12:1.**

---

## 3. Contradiction and Tension Dispositions

| Item | Disposition (review-ready; effective on Authority acceptance) |
|---|---|
| **C-11** (only contradiction routed to :12:1 — AD-12-0-R4/R5 obligation) | **RESOLVED-BY-SEPARATION** — vocabulary separation (DT-4) + canonical-vocabulary selection (DT-1). Register entry closes only via the accepting act; never silently (AD-12-0-R2). d1 §6 |
| C-13 (topology homonym portion) | Discharged to Annex D discipline (TD-2/TD-3/TD-4), per :12:0 routing — not resolved here |
| TR-1 (mesh-reduction unproven) | :12:1's route share consumed (hypothesis assessment, d5); HF-3 records that hypothesis adoption ≠ reduction proof; **TR-1 remains OPEN for :12:7** |
| TR-7 (protected concept Topology) | Quarantine maintained (TD-1); untouched; separate-authority-review flag preserved |
| TR-10 (positive authority-attribution gap — Priority Review Item) | Consolidated where-authority-does/does-not-live statement delivered (d1 §7; d3 §5) in every determination; cataphatic gap remains OPEN, routed :12:5/:12:3, layer-2 act possibility flagged (AF-7) |
| TR-3 (registry alignment discipline) | Noted as standing constraint for :12:4 (d1 DT-5); untouched |
| TR-2 (intra-fabric mesh without federation) | Illuminated by d5 §5; determination remains :12:7's |

**AD-12-0-R5 compliance:** no contradiction routed to :12:1 remains undispositioned. The work unit may conclude.

---

## 4. Authority-Axis Completeness Test — Record

Per A-2/AD-12-C-4/RF-12-0-6: **SATISFIED.** Every determination (DT-1..DT-8, N-1..N-6) states its authority implication in the same record. The consolidated TR-10 statement (d1 §7, d3 §5) is the unit's standing authority posture. TQ-4 is answered NO with demonstrated impossibility (d3 §3).

---

## 5. Items Requiring Authority Action (for AUTHORITY-ECOS-F-12-1-REVIEW-01)

1. **Accept or amend the topology determination set** (DT-1..DT-8, N-1..N-6, AT/VF findings) — the core review decision.
2. **Confirm the C-11 disposition** (RESOLVED-BY-SEPARATION) and close the register entry by act.
3. **Adopt Annex D v2** (TD-1..TD-6) as binding terminology baseline (charter: Annex D binding thereafter).
4. **Determine OQ-7** — adopt AD-12-OPEN-3 verbatim, adopt the refined wording (d5 §7), or record alternative wording.
5. **Note the DT-6 reduction doctrine** as binding on :12:2..:12:7 commissions.
6. **Note the :12:7 handoff shape** — C-3-agnostic frame (AT-4); C-3, TM-8, TR-1, TR-2 all remain :12:7's.
7. **Note TR-10 posture** — the cataphatic attribution gap persists; future determinations carry the where-authority-lives statement; possible layer-2 act requirement flagged for :12:5/:12:3.
8. **Successor direction** — upon acceptance, AUTHORITY-ECOS-F-12-2-COMMISSION-01 (Sub-Lattice Determination) becomes eligible, consuming DT-1/DT-2/DT-6, N-1/N-2/N-5, C-1, C-2, TM-6 and Annex D v2.

---

## 6. F:13 Entry-Estate Items Generated by :12:1

- Annex D v2 terminology baseline (TD-1..TD-6) — carried per charter F12-CR-7.
- The node test (N-2) and reduction doctrine (DT-6) as standing F:12 disciplines, inheritable by F:13 conformance work.
- TM-5 placement deferral confirmed (F:13 lineage unchanged).
- The five-senses/bare-word usage rule as the F:13 terminology discipline.

---

## 7. State Record

Zero code change; Lattice `56e0536` (clean); Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no Register mutation; no pause lifted; no F:12-exceeding authority exercised. All determinations review-ready and ineffective until AUTHORITY-ECOS-F-12-1-REVIEW-01 accepts them (charter §5.3).
