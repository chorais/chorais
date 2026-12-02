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
