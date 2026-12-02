# ECOS-F-12-6-d1 — Federation Definition

**Work Unit:** ECOS-F:12:6 — Federation Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-6-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 closure discipline).
**Consumes:** CB-1..CB-7, AB-1..AB-5, XE-1..XE-4 (AUTHORITY-ECOS-F-12-5-REVIEW-01 accepted), REG-5/REG-9/REG-18 (:12:4), DM-1..DM-10 (:12:3), DT-1/DT-2/DT-6, N-1/N-2/N-5 (:12:1), Annex D v2; ADR-0155 (ratified), ADR-0130, ADR-0134, ADR-0135, ADR-0157, ADR-0158, ADR-0159 (ratified inputs); Knowledge Exchange Model, Governance Model (consumed by reference, never ratified herein).
**Answers:** FQ-1, FQ-3, FQ-4 (partially — see d3), FQ-11 (fence only).

---

## 1. What Federation Is (FD-1 — answers FQ-1)

```text
FD-1  FEDERATION IS DETERMINED:

      Federation IS governed interaction among independent
      Authority Domains across an authority boundary (DT-1),
      via recorded instruments, in which:

        (a) every participating domain retains its full
            local-authority inventory (AB-1 L-1..L-7 —
            definition, admission, canonical arbitration,
            ownership, trust evaluation, visibility
            governance, acceptance — none of which ever
            crosses);

        (b) participation is DECLARED and EVALUATED at each
            interaction (FED-4 test, ADR-0155 — ratified):
            if no authority boundary is crossed, federation
            doctrine does not apply;

        (c) what crosses is limited to the reference
            inventory (AB-2 R-1..R-7): visibility per source
            declarations, discovery candidates with governed
            provenance, provenance under the carriage floor
            (ADR-0157), declared state on consultation —
            always as evidence and designation, never as
            authority;

        (d) nothing in the never-transfer set (AB-3 N-1..N-7:
            authority, ownership, trust; canonical meaning,
            acceptance, visibility doctrine, prohibited-set
            delegation) crosses, ever.

      DOCTRINAL PLACEMENT — federation is the authority
      boundary (DT-1) viewed from the PARTICIPATION PLANE,
      as collaboration (CB-1/CB-2) is the authority
      boundary viewed from the RELATIONSHIP PLANE:

        - Collaboration determines THAT a governed crossing
          exists (parties, instrument, governed evaluation).
        - Federation determines the SUSTAINED, DECLARED,
          CAPABILITY-BEARING class of such crossings: where
          participation is itself a recorded instrument
          (the Federation Agreement completing I-3's
          reserved instrument family), each interaction is
          gated (FED-4), and capability is extended only
          per alignment and trust evaluation (d4).

      Federation is therefore NOT a new boundary and NOT a
      new construct class: it is the ratified crossing
      discipline (CB-2) raised to a declared, evaluated,
      revocable participation posture. The ADR-0155
      definition is consumed and confirmed:

        "Federation = interaction among independent
        Authority Domains across an authority boundary"
        (ADR-0155, ratified).

        "Federation never transfers: authority, ownership,
        trust." (ADR-0155; identical to AB-3 N-1..N-3.)
```

**Authority statement (axis test):** authority does NOT live in federation, in the federation relationship, in any federation instrument, or in any participant's participation posture; authority lives exactly where it lived before the crossing — in each Authority Domain (DT-2, N-1); the authority exercised in any federation interaction is each declaring domain's own recorded authority (AD-12-5-R1 attribution); authority is prohibited from transferring, widening (P-2 scope non-widening), aggregating or originating at the federation plane (REG-10 continuity: no new authority surface).

## 2. What Federation Is Not (FD-2)

```text
FD-2  FEDERATION IS NOT (ratified negations consumed and
      adopted as the :12:6 determination posture):

      NOT MESH — mesh semantics are :12:7's subject (C-3
        reserved); federation and mesh are distinct planes;
        "distribution is within-lattice; federation is
        cross-lattice" (ADR-0130 D-8) is consumed as the
        boundary sentence; what mesh IS remains undetermined
        here (FQ-11 → d6 §5 fence).

      NOT AUTHORITY TRANSFER — the triad never moves; P-1
        designation-not-grant; participation implies none of
        trust, authority, compatibility (CON-7).

      NOT TRUST FEDERATION — trust verdicts never travel as
        provenance (ADR-0157 MUST-NOT-travel class); trust is
        evaluated locally or not at all.

      NOT REPLICATION, AGGREGATION, CACHING OR MIRRORING —
        "replicas and caches are not federation merely by
        existing" (ADR-0155; ADR-0159 Replication ≠
        Federation); Replica Equality REJECTED at
        ratification; aggregation is local construction,
        not federation (ADR-0155 PRR-01 consumption).

      NOT A TOPOLOGY CONSTRUCT — the topology is the
        Multi-Authority Peer structure (DT-1/DT-2); Hub,
        Mesh, Bridge, Proxy are IMPLEMENTATION-CLASS shapes
        (ADR-0155 topology classification); "topology and
        mechanism do not federate; authority boundaries
        federate."

      NOT VISIBILITY, NOT A MECHANISM, NOT AUTOMATIC RIGHTS
        — federation establishes governed cooperation and
        never automatically grants visibility, discovery or
        acceptance (ADR-0130 D-1 consumption; Level 0
        default-deny, ADR-0134).

      NOT COLLABORATION — collaboration without federation
        is determined (CB-5); federation is one instrument
        family within the collaboration plane (d1 §1), not
        the definition of cross-boundary interaction.
```

**Authority statement:** none of the negated readings creates or relocates authority; each negation is a prohibition on an authority-bearing misreading; where an implementation-class shape (hub, mesh, bridge, proxy) is used to imply authority, the construct is FF-8-classified fail-closed (ADR-0155).

## 3. The Engagement Test (FD-3 — answers FQ-3 partially, sharpens TR-2)

```text
FD-3  THE FED-4 ENGAGEMENT TEST is adopted as the governing
      :12:6 admission discipline:

      An interaction is FEDERATION if and only if it crosses
      an authority boundary (DT-1) between independently
      governed Authority Domains under a recorded instrument
      with governed evaluation at the boundary (CB-2
      elements). If no authority boundary is crossed,
      federation doctrine does not apply — whatever the
      deployment shape.

      SINGLE-DOMAIN GROUNDING (AD-12-1-R2; DT-6; REG-18;
      CB-5 (1)): every element of federation semantics is
      first explainable within ONE Authority Domain —
      agreements are local recorded acts (I-3), designation
      is local (I-2), visibility policy is local (I-1),
      trust evaluation is local (I-4/I-5), alignment records
      are held per party (I-6). Nothing in the federation
      model requires a second domain to be coherent. The
      federation component of the refined hypothesis
      (AD-12-1-R2) is SATISFIED; the mesh component remains
      AC-1 → :12:7.

      EFFECT ON TR-2 (Intra-Fabric Mesh without Federation —
      register): the FED-4 test sharpens the mesh/federation
      boundary to a clean statement — where no authority
      boundary is crossed, ANY remaining semantics are mesh-
      plane semantics and belong to :12:7. :12:6 does not
      determine what those semantics are (see d5 §3).
```

**Authority statement:** the engagement test creates no authority; it gates which doctrine applies; fail-closed by construction (an ungoverned boundary construction is FF-8).

## 4. Vocabulary Disposition (FD-4 — Annex D v2 discipline)

```text
FD-4  TERMINOLOGY DISCIPLINE (Annex D v2 continuation):

      - "Federation" shall be used only in the FD-1 sense
        (declared, evaluated interaction across an
        authority boundary). Bare uses that could describe
        deployment shape, replication or aggregation are
        prohibited in :12:6+ records.

      - "Registry Federation" (FQ-9) is DISPOSED in d3:
        no registry-federation mechanism exists as a
        separate architectural regime; registry-plane
        cross-domain behaviour is governed by ADR-0157
        carriage + Layer A evaluation and ADR-0159
        structural consumption. The term survives only as
        a label for that composed behaviour.

      - "Federation Trust" (ADR-0134) and "Registry Trust"
        (ADR-0157) are mapped BY TRUST OBJECT in d4 (C-10
        disposition); neither may be used unqualified.

      - "Sub-Lattice" does not appear except in quoted
        instruments (TD-7R). Bare "topology" is qualified
        throughout. "Mesh" is used only as a routed-subject
        label, never with determined semantics.
```

**Authority statement:** terminology discipline carries no authority; it prevents authority-bearing misreadings (the F12-CR-8 danger of merging the trust vocabularies into one pseudo-doctrine).

## 5. Notes on Consumed Ratified Inputs (ADR-0155 primacy; REG-9 fence discharge)

ADR-0155 is the ratified federation model; this work unit does not reopen, amend or extend it. What :12:6 adds is the F:12 determination layer that ADR-0155's own routing anticipated: the placement of federation within the determined topology (DT-1), the determined collaboration plane (CB-1..CB-4) and the determined inventories (AB-1..AB-3), plus the dispositions C-10/TR-2/TR-6 that the ratified corpus routed to a determination venue. REG-9's fence (ADR-0159 content is ratified constraint, not a determination substitute) is honoured throughout: family-federation content is consumed as constraint (d3), never re-determined.

## 6. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): ADR-0155, ADR-0130, ADR-0134, ADR-0135, ADR-0157, ADR-0158 and ADR-0159 were reviewed at full-record grade; the :12:5 determination estate (d1..d6) and the governing registers at full-record grade. Digest enumerations are lossy and never authoritative; no determination in this deliverable relies on digest content.
