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
