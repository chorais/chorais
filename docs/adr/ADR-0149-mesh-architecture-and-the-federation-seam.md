CONV-05
Mesh Architecture and the Federation Seam

Status: Ratified — AUTHORITY-ADR-CONVERGENCE-REVIEW-01 (AD-CONV-8, 2026-12-02); published under AUTHORITY-ADR-CONVERGENCE-01 (convergence publication)
Ratification: AUTHORITY-ADR-CONVERGENCE-REVIEW-01 — RATIFIED (2026-12-02)
 Date: 2026-12-02
 Category: Architecture Convergence Doctrine — Mesh and the Federation Seam
 Depends On: ADR-0145 (Authority-Boundary Topology of Lattice 1.0 — convergence predecessor); ADR-0148 (Collaboration and Federation Across Authority Boundaries — convergence predecessor); ADR-0124 (Governance Stewardship Model); ADR-0132 (Mesh Re-Evaluation and Contradiction Model); ADR-0134 (Federation Trust and Governance Alignment Model); ADR-0141 (Governance Framework Implementation Form); ADR-0142 (Distributed Fabric Foundations); ADR-0143 (Node and Mesh Membership Model); ADR-0155 (Federation Architecture Model)
 Blocks: None
 Commission: AUTHORITY-ADR-CONVERGENCE-01
 Numbering: ADR-0149 reserved by AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (AD-NR-2)
**Provenance:**
  Origin: authority-act (ECOS — ECOS-ecosystem-expansion)
  Source Refs:
    - AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (ECOS Programme Authority, 2026-12-02) — reserves ADR-0145..ADR-0150 (AD-NR-2); maps ADR-0149 = CONV-05 Mesh Architecture and the Federation Seam
    - AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02) — commissions this ADR with acceptance criteria AC-CONV-05-1..7
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-7-REVIEW-01.md` — the review act accepting the promoted estate (RF-12-7-3..RF-12-7-11; AD-12-7-R1..R3; estate acceptance AD-12-7-R11; tranche completion AD-12-7-R12)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-7-d1-mesh-definition.md` — source of MD-1..MD-5
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-7-d2-mesh-authority-analysis.md` — source of MA-1..MA-4
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-7-d3-federation-mesh-comparison.md` — source of MF-1..MF-4
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-7-d4-trust-and-mesh-analysis.md` — source of MT-1..MT-4
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/ECOS-F-12-7-d5-contradiction-and-tension-disposition.md` — source of the C-3, TR-1 and TR-2 dispositions

---

## 1. Purpose

This record is a convergence publication: it promotes the accepted mesh determinations of ECOS-F:12:7 (Mesh Determination), work unit ECOS-F:12:7 of tranche ECOS-F:12, into the promoted ADR corpus as ADR-0149 (CONV-05). It introduces no new doctrine, terminology, architecture, authority surface or construct. Every determination below is either the verbatim text of the accepted F:12:7 deliverables or a short quote-with-citation from them.

The record exists so that the mesh architecture of Lattice 1.0 — the operational coordination context of a single logical fabric instance, existing below both the authority boundary and the trust boundary and exercising no authority — and the mesh/federation seam are available in the promoted corpus, mapped against the legacy mesh doctrine (ADR-0132, ADR-0142, ADR-0143), without modification or supersession of any legacy file.

## 2. Authority Basis

- **Commission:** AUTHORITY-ADR-CONVERGENCE-01 (ECOS Programme Authority, 2026-12-02) — commissions the convergence ADRs ADR-0145..ADR-0150, including CONV-05, with acceptance criteria AC-CONV-05-1..7.
- **Numbering reservation:** AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 (ECOS Programme Authority, 2026-12-02) — AD-NR-2 reserves ADR-0145..ADR-0150 for the Architecture Convergence programme and maps ADR-0149 = CONV-05 Mesh Architecture and the Federation Seam.
- **Accepting review act:** AUTHORITY-ECOS-F-12-7-REVIEW-01 (`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-7-REVIEW-01.md`), Effect: EFFECTUAL UPON ISSUE. It records AC-12-7-1..AC-12-7-10 SATISFIED (RF-12-7-1), accepts MD-1..MD-4 (RF-12-7-3..RF-12-7-6), MA-2 (RF-12-7-7), MA-1/MA-3/MA-4 (RF-12-7-8), MF-1 (RF-12-7-9), MF-2/MF-3/MF-4 (RF-12-7-10), MT-1..MT-4 (RF-12-7-11), determines C-3 RESOLVED-BY-PLANE-SEPARATION (AD-12-7-R1), TR-1 RESOLVED-NEGATIVE (AD-12-7-R2), TR-2 RESOLVED (AD-12-7-R3), and accepts the whole Mesh determination estate (AD-12-7-R11) with ECOS-F:12:7 COMPLETE ACCEPTED (AD-12-7-R12).
- **Tranche state:** ECOS-F:12 is CLOSED; work units ECOS-F:12:1..ECOS-F:12:8 are all COMPLETE and ACCEPTED.

## 3. Accepted Inputs

The promoted estate accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, all under base path `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/`:

- `ECOS-F-12-7-d1-mesh-definition.md` — MD-1..MD-5
- `ECOS-F-12-7-d2-mesh-authority-analysis.md` — MA-1..MA-4
- `ECOS-F-12-7-d3-federation-mesh-comparison.md` — MF-1..MF-4
- `ECOS-F-12-7-d4-trust-and-mesh-analysis.md` — MT-1..MT-4
- `ECOS-F-12-7-d5-contradiction-and-tension-disposition.md` — dispositions C-3, TR-1, TR-2 (among others)
- `AUTHORITY-ECOS-F-12-7-REVIEW-01.md` — the accepting review act

Legacy ratified doctrine consumed as determination grounds (unchanged, cited by the deliverables): ADR-0124, ADR-0132, ADR-0134, ADR-0141, ADR-0142, ADR-0143, ADR-0155; the :12:6 accepted estate (FD-1..FD-4, FP-1..FP-5, FE-1..FE-4); IA-09 (implementation-architecture candidate, consumed as review subject); F:10 distributed-fabric-model (candidate-grade, corroboration only).

## 4. Promoted Determinations

Each determination below is the verbatim text of the cited deliverable section (reproduced without alteration, including the source record's line wrapping). No wording has been added, removed or paraphrased.

### 4.1 Mesh Definition (MD-1..MD-5)

#### MD-1 — What Mesh Is

```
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

**Citation:** `ECOS-F-12-7-d1-mesh-definition.md` §1 "What Mesh Is (MD-1 — answers MQ-1, MQ-2)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-3.

#### MD-2 — What Mesh Is Not

```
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

**Citation:** `ECOS-F-12-7-d1-mesh-definition.md` §2 "What Mesh Is Not (MD-2 — answers MQ-3, MQ-5, MQ-9, MQ-11, MQ-12 partially)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-4 (which records: "Mesh is not: An Authority Domain / A Trust Surface / A Federation Participant / An Authority Surface / A Topology Node").

#### MD-3 — The Mesh-Scope Boundary (the Mesh/Federation Seam)

```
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

**Citation:** `ECOS-F-12-7-d1-mesh-definition.md` §3 "The Mesh-Scope Boundary (MD-3 — answers MQ-2, MQ-6; completes TR-2)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-5 (which records the seam rule verbatim: "No authority boundary crossed → Mesh doctrine applies. Authority boundary crossed → Federation doctrine applies.").

#### MD-4 — First-Class Construct Determination (Non-Elevation)

```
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

**Citation:** `ECOS-F-12-7-d1-mesh-definition.md` §4 "First-Class Construct Determination (MD-4 — answers MQ-12)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-6 (which records: "The elevation test is satisfied and failed. Mesh is not elevated into a first-class architectural construct.").

#### MD-5 — Vocabulary Disposition

```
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

**Citation:** `ECOS-F-12-7-d1-mesh-definition.md` §5 "Vocabulary Disposition (MD-5 — Annex D v2 discipline)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01 at estate level: "The Mesh determination estate is accepted" (AD-12-7-R11; AD-12-7-R12 records ECOS-F:12:7 COMPLETE ACCEPTED). MD-5 is not named by an individual RF item in the review act.

### 4.2 Mesh Authority Posture (MA-1..MA-4)

#### MA-1 — The Four-Part Authority-Axis Statement for the Mesh Layer

```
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

**Citation:** `ECOS-F-12-7-d2-mesh-authority-analysis.md` §1 "The Four-Part Authority-Axis Statement for the Mesh Layer (MA-1 — answers MQ-8, MQ-10, MQ-11)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-8.

#### MA-2 — C-3: The Three-Plane Separation

```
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

**Citation:** `ECOS-F-12-7-d2-mesh-authority-analysis.md` §2 "C-3 — The Three-Plane Separation (MA-2 — answers MQ-8 fully; disposes the Authority Locus contradiction)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-7.

#### MA-3 — What the Mesh Layer Holds

```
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

**Citation:** `ECOS-F-12-7-d2-mesh-authority-analysis.md` §3 "What the Mesh Layer Holds (MA-3 — completes MA-1)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-8.

#### MA-4 — TR-10 at the Mesh Layer

```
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

**Citation:** `ECOS-F-12-7-d2-mesh-authority-analysis.md` §4 "TR-10 at the Mesh Layer (MA-4 — the final F:12 plane of the positive-attribution inventory)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-8.

### 4.3 The Federation Seam (MF-1..MF-4)

#### MF-1 — Plane Comparison

```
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

**Citation:** `ECOS-F-12-7-d3-federation-mesh-comparison.md` §1 "Plane Comparison (MF-1 — answers MQ-6 first part)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-9 ("Mesh and Federation are adjacent but non-overlapping planes.").

#### MF-2 — Participant Comparison

```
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

**Citation:** `ECOS-F-12-7-d3-federation-mesh-comparison.md` §2 "Participant Comparison (MF-2 — answers MQ-6 second part)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-10.

#### MF-3 — Registry Relationship

```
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

**Citation:** `ECOS-F-12-7-d3-federation-mesh-comparison.md` §3 "Registry Relationship (MF-3 — answers MQ-6 third part)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-10.

#### MF-4 — The Crossing Ledger at the Mesh Layer

```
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

**Citation:** `ECOS-F-12-7-d3-federation-mesh-comparison.md` §4 "The Crossing Ledger at the Mesh Layer (MF-4 — answers MQ-9)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-10.

### 4.4 Trust at the Mesh Layer (MT-1..MT-4)

#### MT-1 — No Trust Posture at the Mesh Layer; the Evidence Contract

```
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

**Citation:** `ECOS-F-12-7-d4-trust-and-mesh-analysis.md` §1 "No Trust Posture at the Mesh Layer; the Evidence Contract (MT-1 — answers MQ-7)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-11.

#### MT-2 — Trust-Object Mapping Applied at the Mesh Layer

```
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

**Citation:** `ECOS-F-12-7-d4-trust-and-mesh-analysis.md` §2 "Trust-Object Mapping Applied at the Mesh Layer (MT-2 — TR-6 chain completed at the mesh plane)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-11 ("The trust-object mapping is successfully applied to the mesh layer. No mesh-specific trust vocabulary is required.").

#### MT-3 — Cross-Mesh Behaviour

```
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

**Citation:** `ECOS-F-12-7-d4-trust-and-mesh-analysis.md` §3 "Cross-Mesh Behaviour (MT-3)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-11.

#### MT-4 — Trust-Plane Authority-Axis Statement

```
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

**Citation:** `ECOS-F-12-7-d4-trust-and-mesh-analysis.md` §4 "Trust-Plane Authority-Axis Statement (MT-4 — completes the DP-12-5-10 requirement for the trust dimension)" — accepted by AUTHORITY-ECOS-F-12-7-REVIEW-01, RF-12-7-11.

### 4.5 Contradiction and Tension Dispositions (C-3, TR-1, TR-2)

#### C-3 — Authority Locus: RESOLVED-BY-PLANE-SEPARATION

```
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

**Citation:** `ECOS-F-12-7-d5-contradiction-and-tension-disposition.md` §1 "C-3 — Authority Locus (disposes commission ownership item)" — determined by AUTHORITY-ECOS-F-12-7-REVIEW-01, AD-12-7-R1: "C-3 RESOLVED-BY-PLANE-SEPARATION. The contradiction register entry is closed." (AD-12-7-R7 records C-3 CLOSED.)

#### TR-1 — Mesh Reduction Hypothesis: RESOLVED-NEGATIVE

```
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

**Citation:** `ECOS-F-12-7-d5-contradiction-and-tension-disposition.md` §2 "TR-1 — Mesh Reduction Hypothesis (disposes the AD-12-1-R2 refined hypothesis)" — determined by AUTHORITY-ECOS-F-12-7-REVIEW-01, AD-12-7-R2: "TR-1 RESOLVED-NEGATIVE. The mesh-reduction hypothesis is disproven."

#### TR-2 — Intra-Fabric Mesh Without Federation: RESOLVED

```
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

**Citation:** `ECOS-F-12-7-d5-contradiction-and-tension-disposition.md` §3 "TR-2 — Intra-Fabric Mesh Without Federation (disposes the sharpened open tension)" — determined by AUTHORITY-ECOS-F-12-7-REVIEW-01, AD-12-7-R3: "TR-2 RESOLVED. The content boundary between Mesh and Federation is now explicit."

## 5. Superseded Sources

No legacy file is overwritten, edited or superseded. This record maps legacy mesh doctrine into the convergence corpus by pointer; every legacy ADR below remains ratified and unmodified, and remains the authority for its own determinations. The F:12:7 deliverables are the accepted determination records consolidated here verbatim.

| Legacy source | Relationship | Pointer |
| --- | --- | --- |
| ADR-0132 (Mesh Re-Evaluation and Contradiction Model, ratified) | Consumed as determination grounds — mesh re-evaluation doctrine confirmed at the mesh layer (MD-1(a), MD-2.8, MD-2.9, MA-3, MF-4, MT-3); not superseded, not modified | `docs/adr/ADR-0132-mesh-re-evaluation-and-contradiction-model.md`; cited clauses D-1, D-4, D-8, D-10 |
| ADR-0142 (Distributed Fabric Foundations, ratified) | Consumed as determination grounds — the ratified mesh definition D-4 is the foundation of MD-1; D-2/D-3/D-5/D-6, FF-B, AR-6 load-bearing throughout; not superseded, not modified | `docs/adr/ADR-0142-distributed-fabric-foundations.md` |
| ADR-0143 (Node and Mesh Membership Model, ratified) | Consumed as determination grounds — membership standing, seven-state lifecycle, discovery, one-way evidence contract (MD-1(a)/(b), MD-2.5/2.6, MA-3, MT-1); not superseded, not modified | `docs/adr/ADR-0143-node-and-mesh-membership-model.md`; cited clauses D-1..D-4, D-6, D-7, D-11 |
| ADR-0134 (Federation Trust and Governance Alignment Model, ratified) | Consumed as determination grounds — inter-fabric-only trust relations underpin MD-1(b), MD-2.5, MT-1, MT-2 (Vocabulary A); not superseded, not modified | `docs/adr/ADR-0134-federation-trust-and-governance-alignment-model.md` |
| ADR-0155 (Federation Architecture Model, ratified) | Consumed as determination grounds — meshes as implementation-class deployment shapes (MD-2.4, MF-2); federation test = authority-boundary crossing (MD-3(c)); not superseded, not modified | `docs/adr/ADR-0155-federation-architecture-model.md` |
| ADR-0124 (Governance Stewardship Model, ratified) | Consumed as authority-plane doctrine — role-based authority with identity-based attribution; the authority-class taxonomy the mesh layer is measured against (MA-1(ii)/(iii), MA-2 plane 3); not superseded, not modified | `docs/adr/ADR-0124-governance-stewardship-model.md` |
| ADR-0141 (Governance Framework Implementation Form, ratified) | Consumed as authority-plane doctrine — "Records carry state. Records never confer authority" (AF-04), load-bearing in MA-2 and MA-3; not superseded, not modified | `docs/adr/ADR-0141-governance-framework-implementation-form.md` |
| F:12:7 deliverables d1–d5 (paths under §3 Accepted Inputs) | Accepted determination records consolidated verbatim into §4 of this record; they remain the authoritative source record for their own text | ECOS-F-12-7-d1..d5 under `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/` |
| AUTHORITY-ECOS-F-12-7-REVIEW-01 | The review act accepting the promoted estate; the acceptance of every determination in §4 rests on it and on nothing else | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-7-REVIEW-01.md` |
| IA-09 (implementation-architecture candidate) | Interpreted within F:12 scope by MD-5(b) and MA-2: §1.4/§4.2/N2/AC2 wordings read only as responsibility-plane attribution; §3.3 preserved unchanged (MF-3). IA-09 remains a candidate; nothing here ratifies it | Consumed per d1 §6, d2 §5, d3 §5 |

## 6. Authority Axis

The four-part authority-axis statement for the mesh layer is MA-1 (quoted verbatim in §4.2), completed for the trust dimension by MT-4 (quoted verbatim in §4.4). The four explicit answers, verbatim from the promoted estate:

- **Where authority does not live:** "not at the mesh layer; not in membership standing, advertisement records, locator processes, lease indicators, stewardship responsibilities, re-evaluation triggers or re-evaluation outcomes; not in any mesh-shaped deployment (ADR-0155 implementation-class shapes); not in the fabric-as-coordination-context." (MA-1(i), `ECOS-F-12-7-d2-mesh-authority-analysis.md` §1)
- **Where authority does live:** "in Authority Domains alone (DT-2, :12:1), role-based with identity-based attribution (ADR-0124), exercised as Recorded Exercises Of Ratified Authority (ADR-0141: 'Records carry state. Records never confer authority'). This is unchanged by every determination in :12:7." (MA-1(ii), same source)
- **What authority is exercised** at the mesh layer: "NONE. No ADR-0124 authority class is exercised by the mesh plane, by mesh-layer records, or by any mesh-layer capability (MD-1(c), MD-2.1/MD-2.2)." (MA-1(iii), same source)
- **What authority is prohibited** at the mesh layer: "every conferral, transfer, acceptance, gating and widening act; every escalation-destination, reviewer, approver or delegated-authority role (ADR-0142 D-5; ADR-0143 D-6); every trust-posture holding (ADR-0142 D-6; ADR-0134); every verdict import across mesh contexts (ADR-0132 D-8)." (MA-1(iv), same source)

In short, per the review act itself (RF-12-7-8): "The mesh layer exercises no authority and introduces no authority source." Where authority does live is unchanged by every determination promoted here.

## 7. Non-Responsibilities

Verbatim from the promoted estate, the mesh layer is determined NOT to be (MD-2, `ECOS-F-12-7-d1-mesh-definition.md` §2; accepted RF-12-7-4):

- NOT an authority; NOT an authority surface (MD-2.1, MD-2.2).
- NOT an Authority Domain and NOT a topology node (authority-boundary sense) (MD-2.3).
- NOT a federation participant (MD-2.4).
- NOT a trust surface and NOT a trust scope; holds no Trust Posture Record and no Alignment Record; membership state cannot become a trust proxy (MD-2.5; MT-1).
- NOT a membership scope (MD-2.6).
- NOT a fabric class (MD-2.7).
- NOT governance, NOT conflict resolution, NOT acceptance, NOT visibility, NOT understanding, NOT analytics, NOT ranking input (MD-2.8).
- NOT a transfer mechanism (MD-2.9; MF-4: "NOTHING CROSSES VIA THE MESH").
- NOT a new first-class architectural construct (MD-2.10; MD-4: "MESH IS NOT ELEVATED").
- NOT a deployment doctrine (MD-2.11).

This record itself additionally: introduces no new authority surface, no new record class, no new participant class, no new trust vocabulary ("No mesh-specific trust vocabulary is required", RF-12-7-11), no new doctrine, and does not elevate the mesh (MD-4). It does not modify any legacy ADR.

## 8. Successor Direction

Quoted verbatim from the accepting review act (`AUTHORITY-ECOS-F-12-7-REVIEW-01.md`):

- SD-12-7-R1: "The next eligible Authority activity shall be: AUTHORITY-ECOS-F-12-8-COMMISSION-01."
- SD-12-7-R2: "Lattice 1.0 Completeness and Terminal-State Determination shall explicitly consume: C-12, F12-RFC-REG-01, TR-10 residual, Deferred Concern Inventory, F10-OQ3, F10-OQ1, F10-OQ8, DF-C."
- SD-12-7-R3: "No further architectural determination work units remain after :12:8."

Quoted verbatim from d5 (`ECOS-F-12-7-d5-contradiction-and-tension-disposition.md` §4), the TR-10 residual routing this record inherits as context: "What remains of TR-10 is NOT architectural: it is the GOV-owned mechanics of assignments, mandates and authorisation instruments (AUTH-HOLD-01; TEN-03 governance workstream). TR-10's architectural component is determined; the tension itself REMAINS OPEN, routed to GOV" (MA-4, `ECOS-F-12-7-d2-mesh-authority-analysis.md` §4); and AD-12-7-R4 of the review act: "The positive-authority-attribution problem is resolved at the architectural layer. The remaining residual is: Governance Mechanisms / Assignments / Mandates / Authorisation Instruments. Route remains: GOV."

Successor consumers of this record: the remaining convergence ADRs of the Architecture Convergence programme (ADR-0145..ADR-0150, per AUTHORITY-ADR-NUMBERING-RECONCILIATION-01 AD-NR-2), and any successor completeness or terminal-state determination that consumes the mesh/federation seam doctrine.

## 9. Acceptance Criteria Self-Check

Mirrors the acceptance criteria of AUTHORITY-ADR-CONVERGENCE-01 for CONV-05:

| AC | Criterion | Result | Evidence |
| --- | --- | --- | --- |
| AC-CONV-05-1 | Mesh definition promoted | Satisfied | MD-1, MD-2 and MD-5 promoted verbatim in §4.1 from `ECOS-F-12-7-d1-mesh-definition.md` §1, §2, §5; acceptance RF-12-7-3, RF-12-7-4 (MD-5 at estate level AD-12-7-R11/R12) |
| AC-CONV-05-2 | Mesh authority posture promoted | Satisfied | MA-1..MA-4 promoted verbatim in §4.2 from `ECOS-F-12-7-d2-mesh-authority-analysis.md` §1–§4, including the three-plane separation (MA-2); acceptance RF-12-7-7, RF-12-7-8 |
| AC-CONV-05-3 | Mesh/federation seam promoted | Satisfied | MD-3 (§4.1) and MF-1..MF-4 (§4.3) promoted verbatim; the seam rule recorded verbatim by the review act at RF-12-7-5; acceptance RF-12-7-5, RF-12-7-9, RF-12-7-10 |
| AC-CONV-05-4 | C-3 resolution captured | Satisfied | C-3 disposition RESOLVED-BY-PLANE-SEPARATION captured verbatim in §4.5 from `ECOS-F-12-7-d5-contradiction-and-tension-disposition.md` §1, with MA-2 in §4.2; determination AD-12-7-R1, closure AD-12-7-R7 |
| AC-CONV-05-5 | TR-1 disposition captured | Satisfied | TR-1 RESOLVED-NEGATIVE (disproven, three grounds) captured verbatim in §4.5 from d5 §2; determination AD-12-7-R2 |
| AC-CONV-05-6 | TR-2 disposition captured | Satisfied | TR-2 RESOLVED captured verbatim in §4.5 from d5 §3; determination AD-12-7-R3 |
| AC-CONV-05-7 | No new doctrine introduced | Satisfied | Every promoted determination in §4 is the verbatim text of the cited F:12:7 deliverable section (source line wrapping preserved) or a verbatim quote-with-citation from the review act (§2, §6, §8); no new doctrine, terminology, architecture, authority surface or construct appears in this record; all cited legacy ADRs remain unmodified per §5 |

All seven acceptance criteria: **Satisfied.**
