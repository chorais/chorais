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
