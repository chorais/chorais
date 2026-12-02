# ECOS-F-12-7-d1 — Mesh Definition

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** FD-1..FD-4, FP-1..FP-5, FE-1..FE-4, FT-1..FT-4 (:12:6 accepted estate); DT-1/DT-2/DT-6, N-1/N-2/N-5 (:12:1); TD-7R, Annex D v2; AM/DM/AKS/AA estates (:12:3); REG estate (:12:4); CB/AB/XE estates (:12:5); C-3 (:12:0-d1, full record); TR-1, TR-2, TR-10 (:12:0-d5, full record); AC-1, AC-5 (:12:1 review §9); AD-12-1-R2 (refined hypothesis, binding); ADR-0155 (federation architecture, ratified); ADR-0142 (distributed fabric foundations, ratified); ADR-0143 (node and mesh membership model, ratified); ADR-0132 (mesh re-evaluation and contradiction model, ratified); ADR-0134 (fabric trust, ratified); ADR-0135 (bridge lattice pattern, ratified); IA-09 (implementation-architecture candidate — §1.4 Mesh Authority Principle, §4.2, N2, AC2); distributed-fabric-model (F:10, Discovery Draft — candidate-grade); discovery-model (F:9) and knowledge-exchange-model (F:11) mesh-relevant doctrines; mesh-re-evaluation materials (ADR-0132 trigger/outcome doctrine, ACA-09 addenda); topology interview corpus (:12:0-d1 §6.1, IA-1..IA-9, candidate-grade — no determination rests on interview authority).
**Decision principles (commission §7):** DT-1, DT-2, AA-1..AA-6, DM-1..DM-10, REG-10, CB-3, FD-2 are binding constraints throughout; the TR-10 four-part authority-axis statement (DP-12-5-10) appears in every determination section.
**Terminology (Annex D v2):** the bare word "topology" is qualified throughout — "topology (authority-boundary sense)" where DT-1 applies.

---

## 1. What Mesh Is (MD-1 — answers MQ-1, MQ-2)

```text
MD-1  MESH is the OPERATIONAL COORDINATION CONTEXT of a single
      logical fabric instance: the intra-fabric plane within which
      membership standing (ADR-0143), participation and capability
      advertisement (ADR-0142 FF-B), mesh discovery (ADR-0143 D-4),
      stewardship responsibility (ADR-0143 D-2: "Responsibilities
      belong to the mesh") and mesh re-evaluation (ADR-0132)
      operate — strictly BELOW the authority boundary and BELOW the
      trust boundary, exercising NO authority of any class.

      Determination grounds:

      (a) RATIFIED DEFINITION. ADR-0142 D-4 (ratified): "The mesh
          is the operational coordination context within which
          nodes participate and responsibilities are exercised."
          Mesh semantics "never fragment fabric identity" — there
          is one logical Knowledge Fabric regardless of how many
          mesh contexts a deployment defines.

      (b) INTRA-FABRIC BOUNDING. Membership attaches per
          (Fabric Id, Node Id) to the fabric instance, never per
          mesh (ADR-0143 D-3; AR-8 rejected per-mesh membership).
          Trust relations exist between fabric instances only
          (ADR-0134; ADR-0143 D-7): there is no node-level or
          mesh-level trust relation. The mesh plane therefore sits
          below both boundaries that federation (:12:6) governs.

      (c) NIL AUTHORITY. Every ratified mesh-layer construct
          carries an explicit non-conferral discipline:
          membership confers nothing (ADR-0143 D-1/D-6);
          discovery confers nothing (ADR-0143 D-4: "It finds; it
          does not admit, authorise, trust or place"); the fabric
          routes and never decides (ADR-0142 D-3); re-evaluation
          outcomes carry no authority (ADR-0132 D-10). The mesh
          exercises no ADR-0124 authority class and holds no
          instrument.

      (d) WHAT REMAINS FOR MESH AFTER FEDERATION (MQ-2). With
          federation determined (:12:6) as the governed
          interaction ACROSS authority boundaries, the mesh layer
          retains exactly the intra-fabric coordination
          responsibility: standing and lifecycle, participation
          and advertisement, locator processes, movement of
          mesh-owned responsibilities between nodes, and event-
          driven reassessment. None of it is authority-bearing.
```

**Authority statement:** authority does NOT live at the mesh layer; authority does live in Authority Domains (DT-2), role-based with identity-based attribution (ADR-0124), exercised as Recorded Exercises Of Ratified Authority (ADR-0141); the mesh layer exercises no authority and is prohibited every authority class and instrument.

## 2. What Mesh Is Not (MD-2 — answers MQ-3, MQ-5, MQ-9, MQ-11, MQ-12 partially)

```text
MD-2  MESH IS NOT — ratified and adopted negations:

      MD-2.1  NOT an authority. The mesh exercises no ADR-0124
              authority class, holds no instrument, is never an
              escalation destination, reviewer, approver or
              delegated authority (ADR-0142 D-5; ADR-0143 D-6).
      MD-2.2  NOT an authority surface (MQ-3: NO). No mesh-layer
              record, state, event or capability grants, gates or
              widens anything (ADR-0142 D-3/D-6; ADR-0143 D-3/D-7).
      MD-2.3  NOT an Authority Domain and NOT a topology node
              (authority-boundary sense). DT-2 admits only
              Authority Domains as nodes (:12:1); the mesh is a
              coordination context within one fabric instance.
      MD-2.4  NOT a federation participant (MQ-6). FP-1 admits
              Authority Domains only; meshes are implementation-
              class deployment shapes (ADR-0155: "hub, mesh, bridge
              and proxy are implementation-class shapes").
      MD-2.5  NOT a trust surface and NOT a trust scope (MQ-7).
              Trust is inter-fabric (ADR-0134); the mesh holds no
              Trust Posture Record and no Alignment Record
              (ADR-0142 D-6); membership state cannot become a
              trust proxy (ADR-0143 D-7).
      MD-2.6  NOT a membership scope. Membership attaches per
              (Fabric Id, Node Id), never per mesh (ADR-0143 D-3,
              AR-8).
      MD-2.7  NOT a fabric class. "Mesh as a distinct fabric
              class" is a rejected alternative (ADR-0142 AR-6):
              treating meshes as separate fabrics would fragment
              the single-logical-fabric doctrine and multiply
              per-fabric trust surfaces without authority.
      MD-2.8  NOT governance, NOT conflict resolution, NOT
              acceptance, NOT visibility, NOT understanding, NOT
              analytics, NOT ranking input (ADR-0132 Determination
              1 seven negations; ADR-0143 D-6).
      MD-2.9  NOT a transfer mechanism (MQ-9: YES — mesh exists
              without introducing authority transfer, ownership
              transfer or trust transfer). "No outcome transfers,
              inherits or federates authority, trust or acceptance"
              (ADR-0132 D-8); membership standing in one estate
              "confers nothing in another estate" (ADR-0143 D-3).
      MD-2.10 NOT a new first-class architectural construct
              (MQ-12: NO — see MD-4).
      MD-2.11 NOT a deployment doctrine. Intra-fabric mechanics
              (lease timers, discovery wiring, placement policy,
              re-evaluation deployment) are implementation or
              deferred-policy concerns (ADR-0142 D-10; ADR-0143
              D-10; F10-OQ3 Deferred/Unassigned).
```

**Authority statement:** nothing on the negation list exercises, holds, confers, transfers or gates authority; where authority does live is unchanged by this determination (Authority Domains, ADR-0124 roles, recorded exercises); the mesh layer is prohibited from every conferral, transfer, acceptance and gating act in MD-2.

## 3. The Mesh-Scope Boundary (MD-3 — answers MQ-2, MQ-6; completes TR-2)

```text
MD-3  THE MESH-SCOPE BOUNDARY (the FED-4 mirror):

      Mesh doctrine applies WITHIN a fabric instance, wherever NO
      authority boundary is crossed. Where an authority boundary
      IS crossed, federation doctrine governs (FD-1..FP-5, :12:6
      accepted) and mesh doctrine does not extend.

      Determination grounds:

      (a) FD-3 (:12:6, accepted via AD-12-6-R1): federation
          applies only when an Authority Boundary is crossed;
          where no boundary is crossed, federation doctrine does
          not apply. MD-3 supplies the complementary half: what
          DOES govern the no-crossing case — the mesh layer.

      (b) TR-2's recorded open question was "the CONTENT boundary
          (what mesh is when no boundary is crossed)". MD-1/MD-2/
          MD-3 answer it: the mesh layer is the intra-fabric
          coordination doctrine — standing, participation,
          locator processes, stewardship responsibility movement
          and re-evaluation — none of it authority-bearing.

      (c) ESTATE CONFIRMATION. ADR-0143's advertisement ∧
          availability membership mechanics operate below any
          authority-boundary crossing; ADR-0155's federation test
          is authority-boundary crossing, not mesh shape. Both
          were recorded as TR-2 evidence; both are consumed and
          ratified here as determination grounds.

      (d) TR-10 authority-axis consequence: the boundary is
          itself an authority statement — NO authority exists on
          either side of the mesh/federation seam: the mesh side
          exercises none (MD-1); the federation side exercises
          only the declaring Authority Domain's own authority
          (AD-12-6-R1 estate, FP-2/FP-3).
```

**Authority statement:** the mesh/federation seam is drawn entirely on the authority axis — below it no authority exists at all; above it the only authority is the participating Authority Domains' own, never transferred (FP-3). No determination here relocates, invents or weakens authority on either side.

## 4. First-Class Construct Determination (MD-4 — answers MQ-12)

```text
MD-4  MESH IS NOT ELEVATED. The DP-12-5-7 elevation test is run
      explicitly and fails on all three questions:

      (1) Why does the existing composition fail? It does not.
          The ratified DF cluster already provides every mesh-layer
          construct the estate requires: fabric identity and the
          coordination-context boundary (ADR-0142 D-4), membership
          standing and the seven-state lifecycle (ADR-0143),
          capability advertisement (ADR-0142 FF-B), mesh discovery
          (ADR-0143 D-4), re-evaluation with its closed trigger
          and outcome sets (ADR-0132).

      (2) What new capability would elevation add? None. Every
          mesh-layer behaviour is already determined at
          behaviour/architecture grade; elevation would add only
          a name.

      (3) What contradiction becomes impossible to resolve
          without elevation? None. C-3 resolves by plane
          separation (MA-2), not by creating a mesh construct;
          TR-1 resolves by disproving reduction; TR-2 resolves by
          the MD-3 boundary.

      CONSEQUENCE. "Mesh" is determined as a DESIGNATION over
      ratified constructs — the name of the intra-fabric
      coordination context (ADR-0142 D-4) — not a new primitive,
      not a record class, not a participant class, not an
      authority surface. This parallels the Addressable Knowledge
      Space posture (:12:3 AKS-2, :12:5 AD-12-5-R2): exists as a
      composition; elevation rejected.
```

**Authority statement:** elevation is refused on the authority axis — a first-class mesh construct would risk becoming a new authority surface (the estate's recorded leakage pattern); the composition posture keeps every mesh-layer artefact at behaviour/standing grade with nil authority. Where authority lives is unchanged.

## 5. Vocabulary Disposition (MD-5 — Annex D v2 discipline)

```text
MD-5  TERMINOLOGY DISCIPLINE FOR ALL F:12 RECORDS FROM :12:7
      ONWARD:

      (a) "Mesh" shall be used only in the MD-1 sense (the
          intra-fabric operational coordination context). Mesh as
          deployment shape remains implementation-class vocabulary
          (ADR-0155) and shall be marked as such when used.

      (b) "Mesh-authoritative" and "Authority belongs to the
          Fabric / The Mesh remains authoritative" (IA-09 §1.4;
          F:10.3) shall be written or read ONLY as stewardship-
          responsibility attribution within the fabric plane (MA-2)
          — never as authority-class conferral. Where the un-
          qualified wording must be quoted, it shall be annotated:
          "mesh-authoritative (responsibility plane — MA-2)".

      (c) The bare word "topology" remains governed by Annex D v2
          (authority-boundary sense unless qualified); TD-7R
          Sub-Lattice discipline continues to apply.

      (d) "Mesh trust" is not estate vocabulary: trust objects at
          the mesh layer belong to Vocabulary A (fabric-plane,
          ADR-0134) under the trust-object mapping M-1..M-4 (MT-2).
```

**Authority statement:** the vocabulary discipline is itself an authority guard — it forecloses the reading of mesh-layer responsibility language as authority conferral, which is the exact leakage the ratified negative doctrine prohibits.

## 6. Notes on Consumed Ratified Inputs

- **ADR-0142 (ratified)** consumed at ratified grade: D-2 (responsibility model; Mesh Authority Principle ratified as the admission-onward invariant), D-3 (boundary doctrine "Fabric routes. Fabric does not decide."), D-4 (mesh = operational coordination context; AR-6), D-5/D-6 (governance/trust composition), AR-6 (mesh-as-fabric-class rejected). MN-3's admission-trigger route was discharged by ADR-0143.
- **ADR-0143 (ratified)** consumed at ratified grade: D-1 (four-concept model; membership ≠ authority/trust/visibility/placement), D-2 (seven-state lifecycle; "Responsibilities belong to the mesh"), D-3 (mesh admission trigger; per-(Fabric Id, Node Id) standing), D-4 (four-mode discovery; "Discovery confers nothing"), D-6/D-7 (governance/trust composition; one-way evidence contract), D-11 (placement boundary AB-05).
- **ADR-0132 (ratified)** consumed at ratified grade: Determination 1 (seven negations), 4 (closed trigger and outcome sets; "Outcomes carry no authority"), 8 (cross-mesh behaviour: "never by importing another mesh's verdicts"), 10 (governance participation: legitimate challenger only). ACA-09 addenda consumed (admission scope; trigger-set primacy over IA-09 §7 illustrations).
- **IA-09 (implementation-architecture candidate)** consumed as a review subject, not as doctrine: §1.4 (Mesh Authority Principle — interpreted under MA-2), §4.2 ("Authority belongs to: The Mesh"), N2, AC2 — all determined to denote responsibility-plane attribution, bound by this work unit's determination within F:12 scope. IA-09 §3.3 (registry ownership authoritative for entry semantics) is preserved unchanged (MF-3). IA-09 §7 trigger examples are non-normative illustration per the ACA-09 ADR-C12 cross-reference.
- **F:10 distributed-fabric-model (Discovery Draft, candidate-grade)** consumed as supporting evidence only: the F:10.3 Mesh Authority Principle wording is consumed through its ratified form in ADR-0142 D-2; no determination rests on candidate grade (TF-7 discipline).
- **ADR-0155, ADR-0134, ADR-0135 (ratified)** consumed through the :12:6 accepted estate (FD-1..FT-4) plus direct re-verification of the mesh-relevant clauses cited above.
- **Topology interview corpus (:12:0-d1 §6.1, candidate-grade)** consumed for corroboration only: IA-1 (descriptive-not-normative boundary) and IA-7 (conflation bounds) corroborate the plane separation; no determination rests on interview authority.

## 7. TR-13 Digest-Depth Statement

This deliverable was produced at full-record grade: ADR-0142, ADR-0143, ADR-0132, IA-09 and the C-3/TR-1/TR-2/TR-10 register entries were read and digested in full (two independent full-record digests, cross-checked against the :12:6 accepted estate); ADR-0155, ADR-0134 and ADR-0135 were consumed through the :12:6 accepted estate with direct re-verification of cited clauses; F:9/F:10/F:11 models and the interview corpus were consumed at candidate grade for corroboration only. No determination in this record rests on summary-grade consumption of a load-bearing input.
