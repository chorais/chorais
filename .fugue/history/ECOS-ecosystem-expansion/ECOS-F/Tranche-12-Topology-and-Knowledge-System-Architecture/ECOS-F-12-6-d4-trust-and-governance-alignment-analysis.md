# ECOS-F-12-6-d4 — Trust and Governance Alignment Analysis

**Work Unit:** ECOS-F:12:6 — Federation Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-6-REVIEW-01 accepts).
**Consumes:** d1..d3; ADR-0134 (ratified — Federation Trust, Governance Alignment, taxonomies), ADR-0157 (ratified — registry trust, Layer A/B, provenance carriage), ADR-0135 (per-leg bridge records), ADR-0155 (TR-LAYER-1); I-4, I-5, I-6 (CB-4); TR-6 reclassified discipline (:12:5, AD-12-5-R7); C-10 (contradiction register; route :12:6 + :12:7, joint mapping by trust object); TR-10 Priority Item (AD-12-0-R7).
**Answers:** FQ-10, FQ-12, FQ-6/FQ-7 at the trust layer, RG-12-6-E adjacency.

---

## 1. The Role of Trust Alignment (FT-1 — answers FQ-10)

```text
FT-1  GOVERNANCE ALIGNMENT IS THE STRUCTURAL PRECONDITION
      OF FEDERATED CAPABILITY. Determined:

      (1) Governance Alignment = the recorded structural
          relationship between two governance models
          (ADR-0134, ratified) — identity, parties, level
          (0–3), basis (equivalence | mapping | negotiation),
          typed scoped directed mappings, agreement
          reference, lineage, status. Consumed unchanged as
          instrument I-6.

      (2) ROLE: alignment is GATE G-2 of the participation
          model (FP-2). It determines WHETHER federated
          capability may be discussed at all between two
          domains — Level 0 denies everything (no exchange,
          no federation, no subscription) — and at what
          mapped depth. It never determines outcomes,
          acceptance, visibility or trust.

      (3) ALIGNMENT IS NOT MERGER (ADR-0134): a Level 2
          mapping is held by each party; there is no
          canonical joint record; mappings are declarations
          relating model elements, never a unification of
          governance, meaning or authority.

      (4) ALIGNMENT IS NOT AUTHORITY: no alignment level
          creates, widens, narrows or transfers any
          authority; the six authority classes remain
          closed (ADR-0124 lineage); "alignment and trust
          remain independent inputs" — Level 1 equivalence
          never automatically implies trust equivalence.

      (5) ALIGNMENT RECORDS CROSS AS EVIDENCE ONLY (AB-2
          R-7): an alignment record held by party A about
          the A–B relationship crosses as read-only weighed
          evidence; party B evaluates it locally at use;
          B's record is B's own act (per-party records, no
          canonical joint record).
```

**Authority statement:** alignment exercises only each party's own governance-declaration authority; it lives in each party's record estate ("one holder, one record estate"); prohibited — merger readings, canonical-joint-record readings, alignment-as-authority readings.

## 2. The Two Trust Vocabularies, Mapped by Trust Object (FT-2 — C-10 disposition substance; FQ-12)

```text
FT-2  THE C-10 TRUST-OBJECT MAPPING IS DETERMINED. The two
      ratified trust vocabularies are PARALLEL and
      NON-INTERCHANGEABLE, distinguished BY TRUST OBJECT —
      and every F:12 record shall name the plane whenever
      "trust" is used:

      VOCABULARY A — FABRIC-PLANE TRUST (ADR-0134; I-4)
        Trust object: an independent fabric's reliability
        in governed cooperation (capability confidence
        toward another fabric).
        Record class: Trust Posture Record (holder, subject,
        level, confidence, basis, lineage, status).
        Evaluation points: exchange admission, response
        detail, federation behaviour, import weighting.
        Failure classes: stale-posture evaluation,
        symmetric inference, transitive inference (all
        prohibited evaluation failures).
        Adjacency: mesh-participation adjacent (C-10
        registration); gates federated capability.

      VOCABULARY B — REGISTRY-PLANE TRUST (ADR-0157; I-5)
        Trust object: whether an authority claim may be
        accepted (Layer A) and whether a capability may be
        exercised (Layer B) at registry scope.
        Record class: no posture record adopted — trust is
        a LOCAL, use-context evaluation posture producing
        Accepted/Refused conditions, not records; informed
        by the six-element provenance chain, never derived
        mechanically from it.
        Evaluation point: the Layer A gate at a boundary;
        Layer B remains INV-2-owned, local, sovereign,
        independent of federation arrangements.
        Failure classes: FF-3/FF-8/FF-9/FF-10.
        Adjacency: federation-adjacent (C-10 registration);
        gates acceptance of authority claims.

      THE MAPPING DISCIPLINE (binding on :12:6, :12:7 and
      all subsequent F:12 records):

      M-1  Name the plane: "fabric trust" (Vocabulary A) or
           "registry trust" (Vocabulary B). The bare word
           "trust" in a determination without plane
           qualification is a discipline violation (mirrors
           AD-12-1-R5 for "topology").

      M-2  Never merge: no unified trust doctrine, scale,
           gradation or pseudo-record spanning both
           vocabularies is created or assumed (F12-CR-8
           danger honoured; ADR-0157 explicitly adopts no
           trust-level scale; ADR-0134's five-level
           taxonomy is Vocabulary-A-scoped).

      M-3  Map by trust object, never by vocabulary
           borrowing: a fabric-plane posture may be INPUT
           EVIDENCE to a registry-plane Layer A evaluation
           (and vice versa) only as read-only weighed
           evidence under the carriage rules — never as a
           verdict, never as a substitute for local
           evaluation ("provenance is evidence, never
           obedience").

      M-4  Each vocabulary keeps its own: record classes,
           evaluation points, failure classes, and taxonomies.
           Cross-vocabulary equivalence claims are void.

      The mapping is PLANE-INDEPENDENT: it tells every
      downstream unit (including :12:7, whose trust
      postures Vocabulary A serves) HOW to speak about
      trust. No residual DETERMINATION work remains; the
      :12:7 role is application, not determination (d5 §2).
```

**Authority statement:** the mapping creates no authority and relocates none; it constrains which records may be inputs to which evaluations; both vocabularies keep authority exactly where it lives — in the evaluating domain (AB-1 L-5); prohibited — vocabulary merging, transitive or symmetric inference, observation-derived trust (DA-FC1), trust-as-authority.

## 3. Trust Alignment at the Federation Plane (FT-3 — FQ-6/FQ-7 at the trust layer)

```text
FT-3  FEDERATION TRUST POSTURE (Vocabulary A applied):

      (1) A Trust Posture Record is I-4: held by ONE fabric
          about another; agreement-anchored; evolved ONLY
          through governed events (Established, Reassessed,
          Adjusted, Suspended, Terminated — no silent drift,
          no elapsed-time decay, no observation-derived
          adjustment); NOT TRANSITIVE (A→B and B→C never
          imply A→C).

      (2) ROLE AT THE FEDERATION PLANE: trust EXTENDS
          CAPABILITY and never confers access (D-10
          conjunctive asymmetry: the trust gate extends;
          the visibility evaluation admits; both required;
          neither substitutes).

      (3) BRIDGE CASE: the four-leg posture graph (A→bridge,
          bridge→A, B→bridge, bridge→B) — every leg its own
          agreement anchor, its own posture record, its own
          evaluation at use, its own event history; no
          bridge-wide aggregate exists; transitive inference
          through a bridge is the named prohibited
          evaluation failure (ADR-0135).

      (4) TR-10 STATEMENT (Priority Item, AD-12-0-R7 — the
          four-part test at the federation/trust plane):
          WHERE AUTHORITY DOES NOT LIVE — in trust postures,
          alignment records, provenance, federation
          instruments, bridges, families, registries or the
          federation plane itself.
          WHERE AUTHORITY DOES LIVE — in each Authority
          Domain (DT-2); specifically: declaration of
          postures and alignments (each holder's recorded
          act), Layer A acceptance/refusal (evaluating
          domain), visibility admission (source domain).
          WHAT AUTHORITY IS EXERCISED — declaration,
          evaluation, acceptance/refusal, admission — each
          attributed to its declaring domain (AD-12-5-R1
          attribution extended: every federation instrument
          — Federation Agreement, alignment record, trust
          posture record, posture declaration — names its
          declaring Authority Domain; unattributed = VOID).
          WHAT AUTHORITY IS PROHIBITED — transfer, widening,
          aggregation, harmonisation, delegation of the
          prohibited set, and any new authority source
          (REG-10 continuity).
```

**Authority statement:** as recorded in FT-3 (4) — the trust plane is fully positively attributed; the mandate/declaration-mechanics residual remains GOV/:12:7 (unchanged route from AB-4).

## 4. Governance Model Consumption (FT-4)

The Governance Model (F:7, discovery draft) is consumed by reference and never ratified herein. What :12:6 adopts at the determination layer is exactly what the ratified corpus already carries: governance determines acceptance rather than content; delegation is a permission, not a collaboration or federation capability (AB-5); role/permission/RBAC/workflow/policy mechanics remain GOV-owned (F7-OQ1..OQ5 → GOV); cross-lattice/cross-mesh governance authority (F7-FC3/FC5) remains deferred — and nothing in :12:6 presumes it.

## 5. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): ADR-0134 and ADR-0157 reviewed at full-record grade; ADR-0135, ADR-0155, ADR-0158, ADR-0159 at full-record grade; the Governance Model at consumed-by-reference grade with its deferral register honoured. Digest enumerations are lossy and never authoritative; no determination relies on digest content.
