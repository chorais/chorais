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
# ECOS-F-12-7-d2 — Mesh Authority Analysis

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** Same estate as d1 (see ECOS-F-12-7-d1 header): FD/FP/FE/FT (:12:6 accepted estate); DT-1/DT-2/DT-6, N-1/N-2/N-5 (:12:1); REG-1/REG-10/REG-11 (:12:4); AB-1..AB-4 (:12:5); C-3 full record (:12:0-d1); TR-10 full record (:12:0-d5); ADR-0124, ADR-0141, ADR-0142, ADR-0143, ADR-0132, ADR-0134, ADR-0155 (ratified); IA-09 (candidate — §1.4, §4.2, N2, AC2); F:10 distributed-fabric-model (candidate-grade).
**Decision principles (commission §7):** binding throughout; the TR-10 four-part authority-axis statement (DP-12-5-10) appears in every determination section.
**Terminology (Annex D v2):** bare "topology" qualified throughout.

---

## 1. The Four-Part Authority-Axis Statement for the Mesh Layer (MA-1 — answers MQ-8, MQ-10, MQ-11)

```text
MA-1  AUTHORITY-AXIS STATEMENT — MESH LAYER (DP-12-5-10, full form):

      (i)   WHERE AUTHORITY DOES NOT LIVE: not at the mesh layer;
            not in membership standing, advertisement records,
            locator processes, lease indicators, stewardship
            responsibilities, re-evaluation triggers or re-
            evaluation outcomes; not in any mesh-shaped deployment
            (ADR-0155 implementation-class shapes); not in the
            fabric-as-coordination-context.

      (ii)  WHERE AUTHORITY DOES LIVE: in Authority Domains alone
            (DT-2, :12:1), role-based with identity-based
            attribution (ADR-0124), exercised as Recorded
            Exercises Of Ratified Authority (ADR-0141: "Records
            carry state. Records never confer authority"). This is
            unchanged by every determination in :12:7.

      (iii) WHAT AUTHORITY IS EXERCISED at the mesh layer: NONE.
            No ADR-0124 authority class is exercised by the mesh
            plane, by mesh-layer records, or by any mesh-layer
            capability (MD-1(c), MD-2.1/MD-2.2).

      (iv)  WHAT AUTHORITY IS PROHIBITED at the mesh layer:
            every conferral, transfer, acceptance, gating and
            widening act; every escalation-destination, reviewer,
            approver or delegated-authority role (ADR-0142 D-5;
            ADR-0143 D-6); every trust-posture holding (ADR-0142
            D-6; ADR-0134); every verdict import across mesh
            contexts (ADR-0132 D-8).
```

**Authority statement:** this section IS the authority determination for the mesh layer; it re-affirms, and does not relocate, the accepted authority topology (DT-1/DT-2), and it closes MQ-10 (none exercised) and MQ-11 (no authority ever exists at the mesh layer) in the negative.

## 2. C-3 — The Three-Plane Separation (MA-2 — answers MQ-8 fully; disposes the Authority Locus contradiction)

```text
MA-2  C-3 (AUTHORITY LOCUS) IS RESOLVED BY THREE-PLANE SEPARATION.

      The recorded contradiction (:12:0-d1): IA-01 §1.1 "Lattice is
      Record Authoritative" versus IA-09 §1.4 "Authority belongs to
      the Fabric… The Mesh remains authoritative". T-1 assessed it a
      true contradiction; T-3 assessed an authority-layer secondary.

      The determination: the two claims are TRUE ON DIFFERENT
      PLANES, and neither is an authority-source claim:

      PLANE 1 — STATE PLANE. IA-01's "Record Authoritative" is
      authoritative for STATE: records are the authoritative carrier
      of what is the case. Ratified doctrine supports exactly this:
      "Records carry state. Records never confer authority"
      (ADR-0141 AF-04). The state-plane claim makes no conferral.

      PLANE 2 — RESPONSIBILITY PLANE. IA-09 §1.4 and F:10.3's
      "Authority belongs to the Fabric / The Mesh remains
      authoritative" are stewardship-RESPONSIBILITY attribution
      within the fabric plane: the ratified form is ADR-0142 D-2
      (the fabric "assumes responsibility for stewardship and
      evaluation" from admission onward) and ADR-0143 D-2
      ("Responsibilities belong to the mesh"). Responsibility is a
      duty to perform coordination work — it is not an ADR-0124
      authority class, holds no instrument, and confers nothing.

      PLANE 3 — AUTHORITY PLANE. Authority lives in Authority
      Domains alone (DT-2), role-based with identity-based
      attribution (ADR-0124), exercised as recorded exercises of
      ratified authority (ADR-0141). Six accepted determinations
      (:12:1..:12:6) each fixed a plane where authority does NOT
      live; none relocated it.

      WHY THIS IS NOT VOCABULARY-ONLY (AD-12-C-4 test): the
      separation rests on ratified negative doctrine (ADR-0142 D-2/
      D-3, ADR-0143 D-1/D-2/D-6, ADR-0132 Determination 1 and D-10,
      ADR-0141 AF-04) and on the six accepted :12:1..:12:6
      determinations fixing where authority lives. It is a binding
      interpretation of IA-09 within F:12 scope: within the
      programme, §1.4/§4.2/N2/AC2 wordings shall be read only as
      responsibility-plane attribution (MD-5(b)).

      DOCTRINE SAFETY: no determination here violates DT-1, DT-2,
      DT-6, AA-1..AA-6, DM-1..DM-10, REG-10, CB-3 or FD-2. The
      authority plane is untouched; the state plane is preserved
      unchanged; the responsibility plane is named for what it
      already was in ratified doctrine.
```

**Authority statement:** authority does NOT live in the state plane and does NOT live in the responsibility plane — plane separation names where authority never lived; authority does live solely in Authority Domains (DT-2); the mesh layer exercises no authority (plane 2 duties are obligations to act, never powers to decide); every conferral reading is prohibited.

## 3. What the Mesh Layer Holds (MA-3 — completes MA-1)

```text
MA-3  COMPLETE INVENTORY OF MESH-LAYER HOLDINGS — all
      behaviour/standing grade, NONE authority-bearing:

      FF-C membership records and the seven-state lifecycle
      (ADR-0143) — standing evidence, confers nothing (D-1/D-6).
      Participation and capability advertisement (ADR-0142 FF-B) —
      availability declaration, not authorisation (D-4).
      Mesh discovery, four modes (ADR-0143 D-4) — "It finds; it
      does not admit, authorise, trust or place."
      Lease indicators — liveness evidence, not permission.
      Stewardship responsibilities (ADR-0143 D-2) — duties of
      coordination; stewardship ≠ authority (MA-2 plane 2).
      Re-evaluation triggers and outcomes (ADR-0132 D-4/D-10) —
      closed sets; "Outcomes carry no authority."
      Event-driven reassessment (ADR-0132 D-8) — local evaluation
      only; never verdict import.

      Each holding is a record of state or a duty to act. Under
      ADR-0141 AF-04 none can confer authority; under MA-1 none
      exercises it.
```

**Authority statement:** the inventory is exhaustive at the architectural grade and every entry sits below the authority boundary; where authority does live is unchanged (Authority Domains, DT-2); the mesh layer is prohibited from converting any holding into an authority surface.

## 4. TR-10 at the Mesh Layer (MA-4 — the final F:12 plane of the positive-attribution inventory)

```text
MA-4  POSITIVE-AUTHORITY-ATTRIBUTION INVENTORY — MESH LAYER
      COMPONENT DETERMINED; TR-10 MESH-LAYER COMPONENT CLOSED.

      :12:1..:12:6 each produced a plane-by-plane positive
      statement of where authority lives and what it is exercised
      by. :12:7 completes the final architectural plane:

      At the mesh layer, the positive attribution is EMPTY BY
      DETERMINATION: no authority is exercised (MA-1(iii)), no
      authority-bearing record exists (MA-3), and the only
      positive language in the estate ("Authority belongs to the
      Fabric", IA-09 §1.4) is determined to be responsibility-
      plane attribution (MA-2), never authority-class conferral.

      CONSEQUENCE FOR TR-10: the gap is now closed AT EVERY
      ARCHITECTURAL PLANE of Lattice 1.0 — topology (:12:1),
      sub-lattice/posture (:12:2), addressing/discovery (:12:3),
      registry (:12:4), collaboration/cross-estate (:12:5),
      federation (:12:6), mesh (:12:7). What remains of TR-10 is
      NOT architectural: it is the GOV-owned mechanics of
      assignments, mandates and authorisation instruments
      (AUTH-HOLD-01; TEN-03 governance workstream). TR-10's
      architectural component is determined; the tension itself
      REMAINS OPEN, routed to GOV (see d5).
```

**Authority statement:** the empty mesh-plane attribution is itself the required positive statement — the commission's four questions are answered affirmatively-complete for the mesh layer: authority does not live there; it lives in Authority Domains; nothing is exercised at the mesh layer; everything conferral-shaped is prohibited.

## 5. Notes on Consumed Inputs

- **C-3 full record (:12:0-d1)** consumed: T-1/T-3 assessments, consummation dependency (discharged — AD-12-OPEN-3 and AD-12-1-R2 estate accepted at :12:1), and the four negative-doctrine items (RM-5; ADR-0141 AF-04; nested-lattice C-3; ADR-0155 implementation-class shapes) — each now load-bearing in MA-2.
- **IA-09 (candidate)** consumed as review subject: §1.4 and §4.2 interpreted under MA-2; N2 and AC2 read as responsibility-plane statements; §3.3 registry-ownership-for-entry-semantics preserved unchanged (MF-3, d3); §7 non-normative per ACA-09 ADR-C12.
- **F:10 (candidate-grade)** consumed through its ratified form (ADR-0142 D-2) only; no determination rests on candidate grade (TF-7).
- **ADR-0124 / ADR-0141 (ratified)** consumed for the authority-plane model (role-based identity-attributed authority; records-never-confer).
- **Topology interview corpus (candidate-grade)** corroboration only (IA-1, IA-7); no determination rests on it.

## 6. TR-13 Digest-Depth Statement

This deliverable was produced at full-record grade: the C-3 and TR-10 register entries, ADR-0141, ADR-0142, ADR-0143, ADR-0132 and IA-09 were digested in full via two independent full-record digests cross-checked against the :12:6 accepted estate; ADR-0124 and ADR-0134 were consumed through the accepted estate with direct re-verification of the clauses cited. No determination rests on summary-grade consumption of a load-bearing input.
# ECOS-F-12-7-d3 — Federation–Mesh Comparison

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** Same estate as d1 (see ECOS-F-12-7-d1 header); in particular FD-1..FD-4, FP-1..FP-5, FE-1..FE-4 (:12:6 accepted estate); REG-1/REG-10 (:12:4); ADR-0155, ADR-0142, ADR-0143, ADR-0132 (ratified); IA-09 (candidate — §3.3).
**Decision principles (commission §7):** binding throughout; the TR-10 four-part authority-axis statement (DP-12-5-10) appears in every determination section.
**Terminology (Annex D v2):** bare "topology" qualified throughout.

---

## 1. Plane Comparison (MF-1 — answers MQ-6 first part)

```text
MF-1  MESH AND FEDERATION OCCUPY ADJACENT, NON-OVERLAPPING PLANES:

      MESH: intra-fabric. Operates within one logical fabric
      instance (ADR-0142 D-4), strictly BELOW the authority
      boundary and BELOW the trust boundary. Membership attaches
      per (Fabric Id, Node Id) to the fabric instance (ADR-0143
      D-3); trust relations exist between fabric instances only
      (ADR-0134; ADR-0143 D-7).

      FEDERATION: cross-boundary. Governed interaction among
      independent Authority Domains ACROSS an authority boundary
      via recorded instruments (FD-1), admitted only where the
      FED-4 engagement test is met (FD-3/AD-12-6-R1).

      SEAM CONFIRMATION (both sides): MD-3 (this work unit)
      supplies the no-crossing half — mesh doctrine governs
      wherever no authority boundary is crossed. FD-3 (:12:6)
      supplies the crossing half — federation doctrine governs
      wherever one is. The two doctrines are jointly exhaustive
      and mutually exclusive; neither intrudes on the other.

      CONSEQUENCE (MQ-3, MQ-5): the relationship requires NO new
      concept on either side. Federation was determined without
      mesh (:12:6); mesh is determined without federation
      concepts beyond the seam location (MD-3).
```

**Authority statement:** the seam is an authority-axis statement (MD-3(d)): below it no authority exists at all; above it only the participating Authority Domains' own authority, never transferred (FP-3). Where authority does live is unchanged; the mesh layer exercises none and is prohibited every class.

## 2. Participant Comparison (MF-2 — answers MQ-6 second part)

```text
MF-2  PARTICIPANT MODELS ARE DIFFERENT IN KIND:

      MESH participants: nodes and participants holding membership
      standing (ADR-0143) — a standing-and-lifecycle model.
      Membership confers nothing (D-1/D-6); it is evidence of
      availability and lifecycle position, never permission.

      FEDERATION participants: Authority Domains ONLY (FP-1),
      admitted through the three-gate model — Instrument Gate,
      Alignment Gate, Evaluation Gate (FP-2) — with the Crossing
      Ledger and Never-Transfer Set adopted unchanged (FP-3) and
      participation implying nothing (FP-4/FP-5, fail-closed).

      NO CONVERSION PATH: no amount of membership standing
      aggregates into federation eligibility. Federation admission
      is an act of the participating Authority Domains via
      recorded instruments; mesh standing is not an input to any
      gate. ADR-0155 confirms meshes are implementation-class
      shapes, never participant classes.
```

**Authority statement:** the participant asymmetry is the authority asymmetry — only Authority Domains can hold or exercise authority, so only Authority Domains can be federation participants; the mesh layer's standing model exercises no authority and is prohibited from acquiring any through aggregation.

## 3. Registry Relationship (MF-3 — answers MQ-6 third part)

```text
MF-3  REGISTRIES PARTICIPATE IN MESH AS ARTEFACTS, NEVER AS
      AUTHORITY SOURCES:

      A Registry is the governed meaning-plane surface of an
      Authority Domain (REG-1, :12:4); Registry Authority is an
      Exercise Point, not an Authority Source (AD-12-4-R3);
      registry architecture introduces NO NEW AUTHORITY SURFACE
      (REG-10).

      In the mesh plane, registry artefacts (holdings, entries,
      families) are exactly what MA-3's inventory classifies:
      records of state and capabilities subject to advertisement
      and discovery — participating as mesh-layer artefacts with
      nil authority. Mesh discovery may surface registry
      artefacts (ADR-0143 D-4 four-mode discovery); the surfacing
      confers nothing.

      IA-09 §3.3 (registry ownership authoritative for entry
      semantics) is PRESERVED UNCHANGED: the owning Authority
      Domain's registry governs meaning; the mesh plane neither
      interprets nor re-authorises it. Registry Federation
      remains a composed behaviour, not a mechanism (FE-2), and
      no distinct authority surface (AD-12-6-R2) — unchanged by
      mesh determination.
```

**Authority statement:** meaning authority lives where :12:4 placed it — governed admission at the owning registry of the owning Authority Domain (REG-15/REG-16); the mesh layer exercises no authority over registry artefacts and is prohibited from acquiring interpretive, arbitral or conferral authority over meaning.

## 4. The Crossing Ledger at the Mesh Layer (MF-4 — answers MQ-9)

```text
MF-4  NOTHING CROSSES VIA THE MESH.

      The mesh layer transfers: no authority (MD-2.9, ADR-0132
      D-8), no ownership, no trust (MD-2.5, ADR-0134), no
      acceptance, no visibility grant, no verdicts between mesh
      contexts (ADR-0132 D-8), no membership standing between
      estates (ADR-0143 D-3).

      Everything that crosses an authority boundary crosses under
      federation/exchange doctrine (:12:6) via recorded
      instruments with a Declaring Authority Domain (AD-12-5-R1).
      The mesh plane contains no instrument class and therefore
      no crossing capability.

      MQ-9 ANSWER: YES — mesh exists entirely without introducing
      authority transfer, ownership transfer or trust transfer;
      the Never-Transfer Set (AB-3) is trivially satisfied at the
      mesh layer because nothing is transferable there at all.
```

**Authority statement:** the null crossing inventory is the mesh layer's authority posture in full: where authority does live is unchanged (Authority Domains); nothing is exercised at the mesh layer; every transfer-shaped act is prohibited — and additionally impossible, since no instrument class exists at the plane.

## 5. Notes on Consumed Inputs

- **:12:6 accepted estate** consumed as binding doctrine (FD-1..FD-4, FP-1..FP-5, FE-1..FE-4); ADR-0155/0134/0135 re-verified at the cited clauses.
- **ADR-0142/0143/0132 (ratified)** consumed at ratified grade for the intra-fabric side of each comparison.
- **IA-09 (candidate)** consumed for §3.3 only; preserved unchanged within MF-3.

## 6. TR-13 Digest-Depth Statement

This deliverable was produced at full-record grade: the :12:6 accepted estate was consumed in full from the filed review record; ADR-0142, ADR-0143, ADR-0132, ADR-0155, ADR-0134 and IA-09 were digested in full via the two independent full-record digests cross-checked against the accepted estate. No determination rests on summary-grade consumption of a load-bearing input.
# ECOS-F-12-7-d4 — Trust and Mesh Analysis

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** Same estate as d1 (see ECOS-F-12-7-d1 header); in particular FT-1..FT-4 and AD-12-6-R3 (M-1..M-4 binding, :12:6); TR-6 closed record; ADR-0134 (fabric trust, ratified), ADR-0143 D-7 (one-way evidence contract), ADR-0132 D-8 (cross-mesh behaviour), ADR-0142 D-6 (no trust posture at mesh).
**Decision principles (commission §7):** binding throughout; the TR-10 four-part authority-axis statement (DP-12-5-10) appears in every determination section.
**Terminology (Annex D v2):** bare "topology" qualified throughout.

---

## 1. No Trust Posture at the Mesh Layer; the Evidence Contract (MT-1 — answers MQ-7)

```text
MT-1  THE MESH LAYER HOLDS NO TRUST POSTURE.

      Trust relations exist between fabric instances only
      (ADR-0134; ADR-0143 D-7): there is no node-level trust
      relation, no mesh-level trust relation, and no mesh-held
      Trust Posture Record or Alignment Record (ADR-0142 D-6).
      Membership state cannot become a trust proxy (ADR-0143 D-7).

      The one-way contract (ADR-0143 D-7) is preserved verbatim:
      membership evidence MAY be consumed by governance as
      CANDIDATE EVIDENCE in a trust evaluation; the evaluation
      itself is performed by the competent governance authority;
      and the consumption never runs backwards — trust is never
      inferred INTO membership, and membership standing is never
      an output of trust.

      MQ-7 ANSWER: the relationship between Mesh and Trust is an
      EVIDENCE relationship, one-directional, from mesh-layer
      standing records to governance trust evaluation — never an
      authority or posture relationship.
```

**Authority statement:** trust authority (granting, aligning, evaluating) lives where :12:6 placed it — locally evaluated by the competent Authority Domain's governance, non-transitive (FT-3); the mesh layer exercises no trust authority, holds no trust object, and is prohibited from every posture-holding and proxy-forming act.

## 2. Trust-Object Mapping Applied at the Mesh Layer (MT-2 — TR-6 chain completed at the mesh plane)

```text
MT-2  M-1..M-4 (AD-12-6-R3, BINDING) APPLIED:

      M-1 NAME THE PLANE: mesh-layer trust vocabulary belongs to
      Vocabulary A — the fabric-plane vocabulary of ADR-0134
      (fabric-to-fabric trust). "Mesh trust" is NOT estate
      vocabulary (MD-5(d)).

      M-2 NEVER MERGE: the fabric plane (Vocabulary A) and the
      governance plane (Alignment/trust-object vocabulary, :12:6)
      remain separate; no mesh-layer construct merges them.

      M-3 MAP BY TRUST OBJECT: the only trust objects at the mesh
      layer are fabric-instance trust relations and their
      candidate-evidence inputs (MT-1); membership standing,
      advertisement and lease indicators are EVIDENCE objects,
      never trust objects.

      M-4 PRESERVE VOCABULARY SEPARATION: where :12:7 records
      speak of trust near the mesh, they shall name the plane —
      "fabric trust (Vocabulary A)" or "governance trust
      evaluation" — never an unqualified "mesh trust".

      EFFECT: the TR-6 resolution chain (:12:5 reclassification →
      :12:6 resolution via trust-object mapping) is completed at
      its final architectural plane. No new trust vocabulary is
      created; none is needed.
```

**Authority statement:** the mapping discipline is an authority guard: it forecloses vocabulary-driven authority inflation at the mesh plane (the estate's recorded leakage pattern). Where authority does live is unchanged; the mesh layer exercises no trust authority and is prohibited from minting trust vocabulary or objects.

## 3. Cross-Mesh Behaviour (MT-3)

```text
MT-3  CROSS-MESH REASSESSMENT ONLY — NEVER VERDICT IMPORT.

      Where multiple mesh contexts exist within one fabric
      instance (permitted; ADR-0142 D-4 — mesh semantics never
      fragment fabric identity), each mesh performs LOCAL
      event-driven reassessment of its own members (ADR-0132 D-8)
      and reaches its own outcomes; outcomes carry no authority
      (D-10). A mesh NEVER imports another mesh's verdicts (D-8)
      — there is no verdict-transfer channel, and none may be
      created at this plane.

      CONSEQUENCE: the mesh layer is structurally incapable of
      becoming a distributed authority — coordination without
      adjudication. This is the trust-side twin of MF-4's null
      crossing inventory.
```

**Authority statement:** adjudication authority lives solely with competent governance of Authority Domains; the mesh layer exercises none and is prohibited from accepting, aggregating or relaying verdicts; where authority does live is unchanged.

## 4. Trust-Plane Authority-Axis Statement (MT-4 — completes the DP-12-5-10 requirement for the trust dimension)

```text
MT-4  AUTHORITY-AXIS STATEMENT — TRUST DIMENSION OF THE MESH
      LAYER (DP-12-5-10, full form):

      (i)   WHERE AUTHORITY DOES NOT LIVE: not in mesh-layer
            standing, evidence or reassessment; not in "mesh
            trust" (no such object exists); not in cross-mesh
            observation.
      (ii)  WHERE AUTHORITY DOES LIVE: in the competent
            governance of Authority Domains (DT-2), which grants
            and aligns trust locally, non-transitively (FT-3),
            via recorded exercises (ADR-0141).
      (iii) WHAT AUTHORITY IS EXERCISED at the mesh layer over
            trust: NONE.
      (iv)  WHAT AUTHORITY IS PROHIBITED: trust granting,
            alignment, evaluation, import, aggregation, proxy
            formation and posture holding at the mesh plane.
```

**Authority statement:** this section completes the four-part statement for the trust dimension; it preserves the :12:6 trust doctrine untouched and closes the mesh-side gap.

## 5. Notes on Consumed Inputs

- **:12:6 trust estate** consumed as binding (FT-1..FT-4; AD-12-6-R3 M-1..M-4); the TR-6 closed record confirmed as complete through :12:7's plane.
- **ADR-0134, ADR-0142 D-6, ADR-0143 D-7, ADR-0132 D-8/D-10 (ratified)** consumed at ratified grade; clauses re-verified directly.

## 6. TR-13 Digest-Depth Statement

This deliverable was produced at full-record grade: ADR-0134, ADR-0142, ADR-0143 and ADR-0132 were digested in full via the two independent full-record digests cross-checked against the :12:6 accepted estate; the :12:6 trust estate was consumed in full from the filed review record. No determination rests on summary-grade consumption of a load-bearing input.
# ECOS-F-12-7-d5 — Contradiction and Tension Disposition

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** Same estate as d1 (see ECOS-F-12-7-d1 header); in particular the C-3 full record (:12:0-d1), TR-1/TR-2/TR-10 full records (:12:0-d5), AC-1/AC-5 (:12:1 review §9), AD-12-1-R2, AD-12-6-R1, FD-3, MD-3, MA-2.
**Decision principles (commission §7):** binding throughout; the TR-10 four-part authority-axis statement (DP-12-5-10) appears in every determination section.
**Terminology (Annex D v2):** bare "topology" qualified throughout.
**Closure discipline:** under AD-12-0-R2 all dispositions in this record are RECOMMENDATIONS; closure takes effect only on acceptance by AUTHORITY-ECOS-F-12-7-REVIEW-01.

---

## 1. C-3 — Authority Locus (disposes commission ownership item)

```text
C-3 DISPOSITION (RECOMMENDED): RESOLVED-BY-PLANE-SEPARATION.

    The recorded contradiction (IA-01 §1.1 "Lattice is Record
    Authoritative" vs IA-09 §1.4 "Authority belongs to the
    Fabric… The Mesh remains authoritative") is resolved by MA-2:

    - STATE PLANE: records authoritative for STATE (IA-01,
      preserved; ADR-0141 AF-04 — records never confer authority).
    - RESPONSIBILITY PLANE: "mesh-authoritative" = stewardship-
      responsibility attribution (ADR-0142 D-2; ADR-0143 D-2),
      bound by MD-5(b) vocabulary discipline.
    - AUTHORITY PLANE: Authority Domains alone (DT-2), unchanged.

    Each claim is true on its own plane; neither is an
    authority-source claim; the separation rests on ratified
    doctrine and the six accepted :12:1..:12:6 determinations
    (not vocabulary convenience — AD-12-C-4 satisfied).

    EFFECT: C-3 was the LAST open true contradiction in the
    register (C-2 closed :12:2; C-4..C-10 closed :12:4..:12:6).
    On acceptance, C-1..C-11 are ALL CLOSED; C-12 (routed to
    :12:8) remains the register's only open entry.

    No determination in :12:7 violates DT-1, DT-2, DT-6, AA-1..
    AA-6, DM-1..DM-10, REG-10, CB-3 or FD-2 (commission §12
    compliance stated in d6 §7).
```

**Authority statement:** the resolution does not relocate authority; it names where authority never lived (state and responsibility planes) and affirms where it lives (Authority Domains, DT-2); the mesh layer exercises none and is prohibited every conferral reading.

## 2. TR-1 — Mesh Reduction Hypothesis (disposes the AD-12-1-R2 refined hypothesis)

```text
TR-1 DISPOSITION (RECOMMENDED): RESOLVED-NEGATIVE — DISPROVEN.

    The refined hypothesis (AD-12-1-R2): "Mesh is reducible to
    node concerns lifted across trust boundaries."

    DISPROOF, three independent grounds:

    (1) BOUNDARY MISLOCATION. Trust relations exist between
        fabric instances only (ADR-0134; ADR-0143 D-7); mesh is
        intra-fabric (MD-1). There IS no trust boundary inside a
        fabric instance for node concerns to be lifted across;
        the hypothesis's operative boundary does not exist at
        the mesh plane.

    (2) SUBJECT-MATTER MISLOCATION. The "node concerns" the
        hypothesis pointed at (sub-lattice nodehood) were
        determined NEGATIVE at :12:2 (AC-2; SL-2: no candidate
        satisfies the N-2 Node Test; Authority Domains remain
        the sole admitted topology nodes). There are no
        sub-lattice node concerns to lift.

    (3) INDEPENDENT DETERMINATION SUCCEEDED. MQ-2's question —
        what remains for mesh after federation is determined —
        is fully answered by MD-1/MD-3 and the MA/MF/MT estates
        WITHOUT the reduction hypothesis: intra-fabric standing,
        participation, locator processes, stewardship-responsibility
        movement and re-evaluation. Reduction is unnecessary as
        well as false.

    MQ-4 ANSWER: NO — mesh cannot exist entirely as node
    concerns lifted across trust boundaries.
```

**Authority statement:** the disproven hypothesis is retired without disturbing any accepted doctrine; where authority does live is unchanged; the mesh layer exercises none — reduction would in fact have risked re-inflating node-concern language into authority language, which MD-5 forecloses.

## 3. TR-2 — Intra-Fabric Mesh Without Federation (disposes the sharpened open tension)

```text
TR-2 DISPOSITION (RECOMMENDED): RESOLVED.

    The sharpened question (:12:6): the CONTENT boundary — what
    mesh IS when no authority boundary is crossed.

    ANSWERED BY MD-1/MD-2/MD-3: the mesh layer IS the intra-
    fabric operational coordination context — standing and
    lifecycle, participation and advertisement, locator
    processes, stewardship-responsibility movement, re-
    evaluation — none of it authority-bearing; MD-3 supplies the
    governing rule (mesh doctrine governs wherever no authority
    boundary is crossed; federation doctrine wherever one is).

    Joint exhaustiveness with FD-3 confirmed (MF-1); the seam is
    authority-axis-complete on both sides (MD-3(d), MF-1).
```

**Authority statement:** the resolution is stated entirely on the authority axis — no authority below the seam, only declaring-domain authority above it (FP-3); where authority does live is unchanged.

## 4. TR-10 — Positive Authority Attribution Gap (final F:12-plane disposition)

```text
TR-10 DISPOSITION (RECOMMENDED): ARCHITECTURAL COMPONENT
      DETERMINED; TR-10 REMAINS OPEN — ROUTED TO GOV.

    DETERMINED (this tranche, complete plane-by-plane positive
    inventory): where authority lives and what is exercised is
    now stated affirmatively at every architectural plane of
    Lattice 1.0 — topology (:12:1 DT-1/DT-2), sub-lattice
    posture (:12:2 SL-3), addressing/discovery (:12:3 AA-1..AA-6,
    AD-12-3-R9), registry (:12:4 REG-10/AD-12-4-R3),
    collaboration (:12:5 AB-1..AB-4), federation (:12:6 FP-2/FP-3),
    mesh (:12:7 MA-1/MA-3/MA-4, MT-4). The architectural layer
    of the gap is closed.

    REMAINING (non-architectural, GOV-owned): the mechanics of
    positive attribution in governance practice — authority
    assignments, mandates, authorisation instruments
    (AUTH-HOLD-01), and the TEN-03 governance workstream. These
    are GOV concerns under the standing routing (:12:3 AD-12-3-R12,
    :12:4 AD-12-4-R9, :12:5 AD-12-5-R9, :12:6 AD-12-6-R6); :12:7
    confirms and finalises that route. The mesh plane adds a
    final narrowing: no architectural plane attributes authority
    to anything but Authority Domains and their governance
    organs.
```

**Authority statement:** the disposition is itself the DP-12-5-10 statement in full for the whole estate: authority lives solely in Authority Domains and their governance organs; every architectural plane exercises or prohibits explicitly; the mesh layer exercises none and is prohibited everything conferral-shaped.

## 5. AC-1 and AC-5 (disposes the two open assumptions)

```text
AC-1 (MESH COMPONENT OF AD-12-1-R2) DISPOSITION (RECOMMENDED):
     DISCHARGED — AD-12-1-R2 SATISFIED IN FULL.

     The refined hypothesis required that mesh semantics be
     explainable without federation-first concepts and that
     cross-boundary projection be determined. :12:7 satisfies
     both halves: mesh is explainable entirely WITHIN a single
     authority domain (intra-fabric — MD-1, nil authority), and
     cross-boundary projection IS federation, determined at
     :12:6 (FD-1..FP-5) with the seam confirmed from both sides
     (MD-3/MF-1). The federation component was satisfied at
     :12:6 (AD-12-6-R7); the mesh component is satisfied here.

AC-5 (WHOLE-SYSTEM AUTHORITY ATTRIBUTION) DISPOSITION
     (RECOMMENDED): SATISFIED AT THE ARCHITECTURAL LAYER.

     Positive attribution is now expressed consistently across
     all seven F:12 planes (TR-10 disposition, §4) without
     reintroducing C-3 (resolved by MA-2, not by attribution
     fudge). The GOV mechanics residual matches the TR-10
     residual and shares its route. No architectural gap
     remains.

F12-RFC-REG-01: not materially advanced by :12:7 (the concern
     is not owned by this work unit; mesh determination neither
     opens nor closes capability areas). Standing disposition
     unchanged: final closure at :12:8 (AD-12-5-R12,
     AD-12-6-R8).
```

**Authority statement:** both assumptions close with the authority axis complete at every plane; where authority does live is stated affirmatively and unchanged; the mesh layer exercises none and is prohibited every conferral, transfer, acceptance and gating act.

## 6. Disposition Register Summary (recommendation-grade, AD-12-0-R2)

- **C-3 — RESOLVED-BY-PLANE-SEPARATION** (closes the last true contradiction; C-1..C-11 all closed on acceptance).
- **TR-1 — RESOLVED-NEGATIVE / DISPROVEN** (three independent grounds).
- **TR-2 — RESOLVED** (content boundary = MD-3; jointly exhaustive with FD-3).
- **TR-10 — REMAINS OPEN; architectural component determined; routed to GOV** (assignments/mandates/AUTH-HOLD-01/TEN-03).
- **AC-1 — DISCHARGED** (AD-12-2 … AD-12-1-R2 satisfied in full).
- **AC-5 — SATISFIED at the architectural layer** (GOV residual shares TR-10 route).
- **F12-RFC-REG-01 — unchanged; final closure at :12:8.**
- **Projected register after acceptance:** C-1..C-11 CLOSED; C-12 OPEN (→:12:8); TR-2, TR-6 closed; TR-3 standing constraint; TR-10 open → GOV; AC-1, AC-5 discharged (architectural layer).

## 7. Notes on Consumed Inputs

- **C-3 full record (:12:0-d1)** and **TR-1/TR-2/TR-10 full records (:12:0-d5)** consumed in full; each disposition cites its record's own framing.
- **AC-1/AC-5 (:12:1 review §9)** and **AD-12-1-R2** consumed as the hypothesis of record.
- No new inputs introduced beyond the d1 estate.

## 8. TR-13 Digest-Depth Statement

This deliverable was produced at full-record grade: the C-3, TR-1, TR-2 and TR-10 register entries, the :12:1 review assumptions record, ADR-0141, ADR-0142, ADR-0143, ADR-0132, ADR-0134 and IA-09 were digested in full via the two independent full-record digests cross-checked against the :12:1..:12:6 accepted estates. No determination rests on summary-grade consumption of a load-bearing input.
# ECOS-F-12-7-d6 — Determination Package

**Work Unit:** ECOS-F:12:7 — Mesh Determination
**Record class:** Architectural determination package (review-ready; ineffective until AUTHORITY-ECOS-F-12-7-REVIEW-01 accepts — charter §5.3).
**Consumes:** d1..d5 of this work unit; the full estate listed in the ECOS-F-12-7-d1 header.
**Decision principles (commission §7):** compliance recorded in §7 below.
**Terminology (Annex D v2):** bare "topology" qualified throughout.
**Closure discipline:** under AD-12-0-R2 all dispositions are RECOMMENDATIONS; effect only on review acceptance.

---

## 1. Consolidated Determination Register

```text
MESH-DEFINITION ESTATE (d1):
  MD-1   Mesh = the operational coordination context of a single
         logical fabric instance; intra-fabric; below the
         authority boundary and below the trust boundary; nil
         authority.                              [answers MQ-1, MQ-2]
  MD-2   Eleven negations (MD-2.1..MD-2.11): not an authority,
         not an authority surface, not a topology node
         (authority-boundary sense), not a federation
         participant, not a trust surface, not a membership
         scope, not a fabric class, not governance, not a
         transfer mechanism, not first-class, not a deployment
         doctrine.                          [MQ-3, MQ-5, MQ-9, MQ-11]
  MD-3   Mesh-scope boundary (FED-4 mirror): mesh doctrine
         governs wherever NO authority boundary is crossed;
         federation doctrine wherever one is. Jointly exhaustive
         with FD-3; completes TR-2's content boundary. [MQ-2, MQ-6]
  MD-4   Elevation test run and failed on all three questions —
         Mesh NOT a first-class construct; designation over the
         ratified DF-cluster constructs.               [MQ-12]
  MD-5   Vocabulary discipline: mesh = MD-1 sense;
         "mesh-authoritative" = responsibility-plane reading
         (MA-2); "mesh trust" is not estate vocabulary. [MQ-7]

MESH-AUTHORITY ESTATE (d2):
  MA-1   Four-part authority-axis statement for the mesh layer:
         authority does not live there; lives in Authority
         Domains (DT-2); nothing exercised; every conferral/
         transfer/acceptance/gating act prohibited. [MQ-8, MQ-10,
         MQ-11]
  MA-2   C-3 resolution: three-plane separation — State
         (IA-01, records authoritative for state), Responsibility
         (mesh-authoritative = stewardship duty), Authority
         (Authority Domains only). Not vocabulary-only; rests on
         ratified negative doctrine + six accepted determinations.
  MA-3   Complete mesh-layer holdings inventory — membership,
         advertisement, discovery, lease indicators,
         stewardship responsibilities, re-evaluation: all
         behaviour/standing grade, none authority-bearing.
  MA-4   Positive-attribution inventory completed at the final
         architectural plane; TR-10 mesh-layer component
         determined; architectural layer of TR-10 closed.

FEDERATION-MESH ESTATE (d3):
  MF-1   Plane comparison: mesh intra-fabric / federation
         cross-boundary; seam confirmed from both sides
         (MD-3 + FD-3).                               [MQ-6]
  MF-2   Participant comparison: standing-and-lifecycle model vs
         Authority-Domain-only three-gate admission; no
         conversion path; meshes are implementation-class shapes
         (ADR-0155).
  MF-3   Registries participate in mesh as artefacts, never
         authority sources; IA-09 §3.3 meaning-authority
         preserved; FE-2 unchanged.
  MF-4   Null crossing inventory: nothing crosses via the mesh;
         all cross-boundary movement is federation/exchange
         doctrine. MQ-9 answered YES.

TRUST-MESH ESTATE (d4):
  MT-1   No trust posture at the mesh layer; one-way membership →
         trust candidate-evidence contract (ADR-0143 D-7). [MQ-7]
  MT-2   M-1..M-4 applied at the mesh layer; mesh-layer trust
         vocabulary = Vocabulary A (fabric plane, ADR-0134);
         TR-6 chain completed at its final plane.
  MT-3   Cross-mesh: local reassessment only, never verdict
         import (ADR-0132 D-8); coordination without
         adjudication.
  MT-4   Four-part authority-axis statement for the trust
         dimension of the mesh layer.

DISPOSITIONS (d5 — RECOMMENDATION-GRADE, AD-12-0-R2):
  C-3    RESOLVED-BY-PLANE-SEPARATION (MA-2).
  TR-1   RESOLVED-NEGATIVE / DISPROVEN (three grounds).  [MQ-4: NO]
  TR-2   RESOLVED (content boundary = MD-3).
  TR-10  REMAINS OPEN — architectural component determined;
         residual routed to GOV (assignments, mandates,
         AUTH-HOLD-01, TEN-03).
  AC-1   DISCHARGED — AD-12-1-R2 satisfied in full.
  AC-5   SATISFIED at the architectural layer (GOV residual
         shares TR-10 route).
  F12-RFC-REG-01   unchanged; final closure at :12:8.
```

## 2. Acceptance Criteria Compliance (commission §10)

| AC | Requirement | Status | Grounds |
|---|---|---|---|
| AC-12-7-1 | Mesh determined | SATISFIED | MD-1..MD-5 |
| AC-12-7-2 | Mesh authority posture determined | SATISFIED | MA-1..MA-4, MT-4 |
| AC-12-7-3 | Mesh/federation relationship determined | SATISFIED | MF-1..MF-4, MD-3 |
| AC-12-7-4 | C-3 dispositioned | SATISFIED | d5 §1 (RESOLVED-BY-PLANE-SEPARATION, recommended) |
| AC-12-7-5 | TR-1 dispositioned | SATISFIED | d5 §2 (DISPROVEN, recommended) |
| AC-12-7-6 | TR-2 dispositioned | SATISFIED | d5 §3 (RESOLVED, recommended) |
| AC-12-7-7 | TR-10 dispositioned | SATISFIED | d5 §4 (architectural component determined; OPEN → GOV) |
| AC-12-7-8 | AC-1 answered | SATISFIED | d5 §5 (DISCHARGED, recommended) |
| AC-12-7-9 | AC-5 answered | SATISFIED | d5 §5 (satisfied at architectural layer, recommended) |
| AC-12-7-10 | Authority-axis completeness | SATISFIED | MA-1, MT-4 + statement in every determination section |

## 3. Commission §11 Review-Checklist Answers

```text
□ What is Mesh?                MD-1: the intra-fabric operational
                               coordination context of a single
                               logical fabric instance.
□ Is Mesh a first-class        NO — MD-4; designation over ratified
  construct?                   DF-cluster constructs.
□ Does Mesh introduce          NO — MA-1/MA-3/MT-4; nil authority,
  authority?                   every conferral act prohibited.
□ Does C-3 survive?            NO — resolved by three-plane
                               separation (MA-2), recommended.
□ Does TR-1 survive?           NO — disproven on three grounds (d5 §2).
□ Does TR-2 survive?           NO — resolved by MD-3; jointly
                               exhaustive with FD-3.
□ Does TR-10 survive?          YES, in residual form only — the
                               architectural layer is closed across
                               all seven F:12 planes; the remaining
                               mechanics are GOV-owned (assignments,
                               mandates, AUTH-HOLD-01, TEN-03).
□ What remains for :12:8?      C-12 (sole open contradiction);
                               F12-RFC-REG-01 final closure; Lattice
                               1.0 completeness and terminal-state
                               determination; deferred-concern
                               accounting — including F10-OQ3
                               (re-evaluation deployment model,
                               Deferred/UNASSIGNED — must not be
                               silently claimed), F10-OQ1
                               (RegistryHub), F10-OQ8 (distributed
                               governance integration), and DF-C
                               placement doctrine (bound, not
                               commissioned).
```

## 4. Authority-Axis Consolidation (whole-estate, post-:12:7)

```text
WHERE AUTHORITY DOES NOT LIVE: not in sub-lattices (:12:2), not in
addresses or locators (:12:3), not in discovery (:12:3), not in
registries as sources (:12:4), not in collections, families or
bridges (:12:2/:12:4), not in collaboration instruments (:12:5),
not in federation mechanisms (:12:6), and — determined here — not
at the mesh layer in any holding, record, event or capability
(MA-1/MA-3).

WHERE AUTHORITY DOES LIVE: in Authority Domains alone (DT-2,
:12:1), role-based with identity-based attribution (ADR-0124),
exercised as Recorded Exercises Of Ratified Authority (ADR-0141),
with meaning authority at the owning registry (REG-15) and trust
authority in competent local governance (FT-3).

WHAT AUTHORITY IS EXERCISED: by Authority Domains and their
governance organs only — at the mesh layer, NOTHING.

WHAT AUTHORITY IS PROHIBITED: at the mesh layer, every conferral,
transfer, acceptance, gating, trust-posture and verdict-import
act (MA-1(iv), MD-2, MF-4, MT-3); programme-wide, every
unattributed instrument (AD-12-5-R1) and every mechanism-to-
authority inference (DP-12-5-1..DP-12-5-4).
```

## 5. Handoffs

- **To :12:8 (Lattice 1.0 Completeness and Terminal-State Determination):** C-12 (sole open contradiction, on acceptance of C-3); F12-RFC-REG-01 final closure; the completed plane-by-plane authority-attribution inventory (§4); deferred-concern accounting obligations (F10-OQ3/F10-OQ1/F10-OQ8, DF-C); the terminology estate (MD-5, TD-7R, Annex D v2).
- **To GOV:** the TR-10 residual (authority assignments, mandates, authorisation instruments — AUTH-HOLD-01; TEN-03 governance workstream); the AC-5 governance-mechanics residual (same route); the TR-5 records-hygiene note (standing).
- **To F:13 (per charter boundary):** implementation-grade realisation of the determined mesh behaviours remains outside F:12; no F:13 authority exercised here.

## 6. Restriction Compliance (commission §12)

Not reopened: topology, addressability, discovery, registry architecture, collaboration boundary, federation — each consumed as binding doctrine; the seam determinations (MD-3, MF-1) define boundaries without re-deciding either side. Not implemented: no mesh capability, no runtime topology, no protocol specification, no record class created. No F:13 authority exercised. Register Revision 14 untouched; the thirteen pauses remain UNLIFTED; protected-concept Topology untouched.

## 7. Decision-Principle Compliance (commission §7)

DT-1/DT-2/DT-6: affirmed at MA-1/MA-2 (authority plane untouched; MD-2.3). AA-1..AA-6 and DM-1..DM-10: extended, not violated (MD-2.2's non-conferral mirrors AA/DM doctrine at the mesh plane). REG-10: preserved (MF-3). CB-3: preserved (MD-2.4, MF-2 — federation participants are Authority Domains). FD-2: preserved (MF-4 — no transfer at the mesh layer). DP-12-5-10: satisfied via the four-part statements in every determination section (MA-1, MT-4 and the per-section authority statements).

## 8. Inputs

As recorded in the ECOS-F-12-7-d1 header; d2..d5 input notes enumerate the clause-grade consumption. No new inputs were introduced after d1.

## 9. TR-13 Digest-Depth Statement

Every determination in this package rests on inputs consumed at full-record grade (two independent full-record digests of ADR-0142, ADR-0143, ADR-0132, IA-09, ADR-0141, the C-3 record and the TR-1/TR-2/TR-10 register entries, cross-checked against the :12:1..:12:6 accepted estates) with candidate-grade material (F:10 model, interview corpus) used for corroboration only. No determination rests on summary-grade consumption of a load-bearing input.
