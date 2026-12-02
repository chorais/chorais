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
# ECOS-F-12-6-d2 — Federation Participation Model

**Work Unit:** ECOS-F:12:6 — Federation Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-6-REVIEW-01 accepts).
**Consumes:** d1 (FD-1..FD-4); CB-4 (I-1..I-8), AB-1..AB-3, AB-5, XE-1..XE-4; ADR-0155 (FED-1, FED-4, participation gates, CON-7, FF-8), ADR-0130 (XB-1..XB-6, participation gates), ADR-0134 (Level 0 default-deny, alignment taxonomy), ADR-0135 (bridge = venue, four postures, per-leg records), ADR-0157 (Layer A gate, carriage floor), ADR-0158/ADR-0159 (family participation structure), REG-5, DM-10.
**Answers:** FQ-2, FQ-5, FQ-6, FQ-7 (with d4), RG-12-6-B, RG-12-6-C (framing; full answer in d6 §3).

---

## 1. Participants (FP-1 — answers FQ-2)

```text
FP-1  PARTICIPANTS ARE AUTHORITY DOMAINS. ONLY. (FED-1,
      ratified; ADR-0159 D-7 — "the only federation
      participants are Authority Domains".)

      PARTIES  — Authority Domains (DT-2 nodes), exactly as
        in the collaboration plane (CB-4 P-1). Each party
        holds its local-authority inventory (AB-1) in full
        before, during and after every interaction.

      SURFACES — collections, Addressable Knowledge Spaces
        (compositions, AKS-1/E-3), registries, registry
        holdings: participate as SOURCES and TARGETS of
        federated interactions, never as parties. A surface
        holds no authority to federate WITH (CB-4 P-2
        continuity; DP-12-5-4).

      FAMILIES — a Registry Family participates STRUCTURALLY
        ONLY: declared family structure crosses as governed
        declared state, consumed by participants (ADR-0159
        D-1 Family Federation = consumption of declared
        family structure); a family is NEVER a federation
        participant, gate or mechanism (ADR-0158/0159
        ratified negations; REG-7 continuity: families own
        nothing, grant nothing, transfer nothing). Family
        membership does NOT imply participation, acceptance
        or trust (ADR-0158 D-7).

      VENUES — a Bridge Lattice is a venue, not a
        participant: a purpose-scoped governance estate
        (ADR-0135) through which a crossing is TWO exchange
        events (publish-into-bridge, consume-from-bridge),
        each governed under the full exchange discipline,
        with per-leg records and no bridge-level aggregate
        (no bridge-wide trust or alignment posture; no
        transitive inference through a bridge — the named
        prohibited evaluation failure).

      ESTATES — the Lattice↔Chorais boundary is an authority
        boundary (XE-1); the two estates participate as
        independent Authority Domains under the same
        participation model, with cross-estate taxonomy
        assignment operating by recorded governance
        instrument (XE-2). No special cross-estate federation
        regime exists.
```

**Authority statement:** authority lives only in the participating domains; surfaces, families and venues hold none and acquire none by participating; every instrument names its declaring domain (AD-12-5-R1); prohibited — any reading in which participation, family membership, bridge connectivity or estate adjacency confers authority, trust, visibility or compatibility (CON-7; F:11.23).

## 2. Participation Gates (FP-2 — FQ-6 adjacency)

```text
FP-2  THREE GATES, ALL REQUIRED, ALL FAIL-CLOSED (ADR-0130
      participation gates consumed; ADR-0134 Level 0
      default-deny):

      G-1  INSTRUMENT GATE — an explicit, revocable,
           recorded instrument authorises the interaction:
           the FEDERATION AGREEMENT (completing I-3's
           reserved instrument family — CB-5 (3) fence
           discharged) and/or the applicable exchange,
           subscription or bridge agreement. Joining and
           leaving federation arrangements is a GOVERNANCE
           ACT, not an architectural state change
           (ADR-0155).

      G-2  ALIGNMENT GATE — governance alignment is
           evaluated per interaction (alignment levels 0–3,
           ADR-0134 D-6/D-7): Level 0 (No Trust) DENIES —
           no exchange, no federation, no subscription
           (F:11.12 ratified at architectural grade);
           alignment is a recorded structural relationship,
           never a merger and never authority.

      G-3  EVALUATION GATE — trust and admissibility are
           evaluated locally at use, per party: the Layer A
           gate (may this authority claim be accepted?)
           under ADR-0157; requester admissibility under the
           source's visibility policy (I-1, ADR-0133);
           cross-fabric admission is the INTERSECTION of the
           two admissibility decisions, never a union
           (XB-2).

      No gate may be waived by topology, family membership,
      deployment shape, prior participation or any other
      interaction (F:11.23; ADR-0158 D-7; ADR-0135 D-9).
```

**Authority statement:** each gate exercises the evaluating domain's own authority (admission, trust evaluation, visibility governance — AB-1 L-2/L-5/L-7); no gate creates authority; alignment and trust records are evidence, never obedience (ADR-0157).

## 3. What Crosses and What Never Crosses (FP-3 — answers FQ-5, FQ-7)

```text
FP-3  THE CROSSING LEDGER (AB-2/AB-3 applied at the
      federation plane):

      CROSSES (evidence and designation only):
        - visibility ADMITS per source declarations
          (source-enforced, XB-1; never a receiver claim);
        - discovery candidates with governed provenance
          (DM-10; ADR-0130 Exchange Response);
        - provenance under the six-element carriage floor
          (ADR-0157; floor failure = FF-9, fail closed);
        - authoritative declared state ON CONSULTATION —
          the source remains authoritative at source;
          consultation never implies acceptance;
        - declared family structure as governed declared
          state (ADR-0159), carrying standard provenance;
        - trust and governance metadata as READ-ONLY
          weighed evidence (trust posture record existence,
          alignment records — AB-2 R-4/R-7).

      NEVER CROSSES (AB-3 N-1..N-7, unchanged and extended
        to every federation pattern):
        - authority (N-1) — no grant, no widening, no
          aggregation;
        - ownership (N-2) — source knowledge remains the
          publishing domain's; replicas are never
          authoritative;
        - trust (N-3) — verdicts, acceptance decisions and
          posture records as authority never travel;
          Use Trust (Layer B) never federates at all
          (ADR-0157: "local, sovereign and independent of
          federation arrangements");
        - canonical meaning (N-4) — meaning becomes
          canonical only through governed admission at the
          owning registry (REG-15);
        - acceptance (N-5) — imports are re-governed
          locally; an import never carries source
          acceptance;
        - visibility doctrine (N-6) — the receiver's
          doctrine is the receiver's own;
        - prohibited-set delegation (N-7) — cross-family
          and cross-domain delegation of authority,
          authority evaluation, use evaluation, resolution
          or ownership does not exist as an architectural
          regime (ADR-0159).
```

**Authority statement:** the crossing ledger is a pure negative-authority instrument — it enumerates what never moves so that no federation pattern can be read as authority motion; every crossed item is evidence or designation referencing the declaring domain's authority (DP-12-5-1/3/4).

## 4. Participation Postures (FP-4)

```text
FP-4  PARTICIPATION IS NOT ACCEPTANCE, NOT TRUST, NOT
      CONVERGENCE, NOT COMPATIBILITY (CON-7, ratified):

      - Participation ≠ Acceptance: a party may participate
        and refuse an individual claim (refusal is lawful
        despite complete provenance, ADR-0157).
      - Participation ≠ Trust: trust is evaluated per
        interaction, per party; joining does not create a
        posture (postures arise only through governed
        events, ADR-0134 D-8).
      - Participation ≠ Convergence: Equivalent
        Understanding (CON-2) is an evaluation outcome,
        never a participation effect; disagreement is
        information, not error (CON-6).
      - Participation ≠ Compatibility: parties may
        participate while remaining technically or
        semantically incompatible at any layer.

      ENTRYPOINT POSTURES (REG-5 fence addressed at the
      federation layer):
        - LocalOnly / LocalPreferred: intra-domain entrypoint
          postures — CONFIRMED unchanged, exercised entirely
          within one Authority Domain.
        - MeshPreferred / MeshRequired: these name MESH
          semantics; the mesh plane is undetermined (:12:7).
          :12:6 determines only their FEDERATION-PLANE
          component: an entrypoint posture is a DECLARED
          POSTURE of the owning domain about how it presents
          itself to federated interaction — it exercises the
          owning domain's declaration authority, creates
          none, and gates nothing by itself. The mesh-
          dependent component (MeshRequired in particular)
          remains fenced → :12:7.
```

**Authority statement:** postures are recorded acts of the declaring domain; they reference federation, they do not create it; no posture implies authority, trust, visibility or participation on the part of any other domain.

## 5. Failure Posture (FP-5)

```text
FP-5  FEDERATION FAILS CLOSED. The ratified failure
      mapping is consumed unchanged and adopted at :12:6:

        FF-3   gate/evaluation failure — deny, record.
        FF-8   operating outside federation doctrine;
               ungoverned boundary construction; attempted
               authority transfer; family construct used as
               a federation gate.
        FF-9   provenance carriage floor failure — the
               receiving domain cannot answer a floor
               element's question; fail closed.
        FF-10  any consumption of family structure,
               membership or trust metadata as a trust
               verdict or authority grant.

      Violation classification is per-boundary, recorded
      content-free where denial occurs (XB-3); unavailability
      is recorded distinctly from denial (ADR-0135).
```

**Authority statement:** failure classes are classification disciplines; the only authority exercised in any failure path is the evaluating domain's own refusal authority (AB-1 L-5/L-7).

## 6. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): ADR-0155, ADR-0130, ADR-0134, ADR-0135, ADR-0157, ADR-0158, ADR-0159 reviewed at full-record grade; the :12:5 estate and registers at full-record grade. Digest enumerations are lossy and never authoritative.
# ECOS-F-12-6-d3 — Exchange and Registry Federation Analysis

**Work Unit:** ECOS-F:12:6 — Federation Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-6-REVIEW-01 accepts).
**Consumes:** d1 (FD-1..FD-4), d2 (FP-1..FP-5); DM-1..DM-10 (:12:3 — governance ↓ visibility ↓ discovery ↓ addressing; DM-4; DM-10 cross-fabric discovery via Exchange); ADR-0130 (ratified), ADR-0155, ADR-0156 (via :12:3 estate), ADR-0157, ADR-0158, ADR-0159; Knowledge Exchange Model (exchange modes, agreements); REG-9, REG-15, REG-16, REG-18; F12-RFC-REG-01.
**Answers:** FQ-4, FQ-8, FQ-9, RG-12-6-F.

---

## 1. Exchange Posture (FE-1 — answers FQ-8)

```text
FE-1  EXCHANGE IS A GOVERNED CROSSING MECHANISM-CLASS
      FAMILY WITHIN FEDERATION — NOT FEDERATION ITSELF.

      Determined:

      (1) Federated Discovery Exchange (ADR-0130, ratified)
          is a BOUNDARY-COMPOSED CONCERN: "the governed
          cross-boundary relationship between independent
          Knowledge Fabrics joined by an explicit exchange
          relationship". It is not a fabric, capability,
          pipeline stage, discovery type, transport or
          federation regime (ADR-0130 D-1). Exchange is one
          of the instrumented ways the FP-2 gates are
          exercised at a boundary; it is not the definition
          of federation.

      (2) Cross-fabric discovery occurs ONLY via Exchange
          (DM-10, ratified at :12:3): participation is
          determined at the LATTICE/ESTATE level, never the
          node level; nodes never join an exchange
          relationship; distribution is within-lattice,
          federation is cross-lattice, and the two compose
          at the boundary with neither subsuming the other
          (ADR-0130 D-8).

      (3) The ratified boundary discipline XB-1..XB-6 is
          CONSUMED UNCHANGED as the governing crossing
          discipline for every federated exchange:
          source-enforced visibility (XB-1), intersection
          admission (XB-2), fail-closed denial recorded
          content-free (XB-3), monotonic narrowing (XB-4),
          ranking-boundary preservation — nine read-only
          surfaces, no tenth (XB-5), and authority-boundary
          preservation — "Discovery cannot self-authorise,
          locally or remotely" (XB-6).

      (4) Exchange composes at the Discovery Execution
          boundary only (ADR-0130 pipeline composition);
          the DM-1 chain (governance ↓ visibility ↓
          discovery ↓ addressing/resolution) is preserved
          per fabric on BOTH sides of every exchange:
          each party runs its own full evaluation chain;
          exchange never widens, re-opens or shortcuts any
          stage (XB-4).

      (5) The non-federated exchange modes (import, shared
          reference, subscription, mirror — Knowledge
          Exchange Model §14; I-3) remain collaboration-
          plane instruments (CB-5 (2)). They do not require
          the federation determination to be meaningful,
          and their use does not constitute federation
          unless the FED-4 test is met (FD-3).

      EXCHANGE ≠ FEDERATION (the determining distinction):
        an exchange relationship can exist without
        federation doctrine applying (no sustained declared
        participation posture); federation can exist with
        minimal exchange (consultation of declared state
        only). FED-4 (FD-3), not exchange presence, decides
        which doctrine governs.
```

**Authority statement:** exchange creates no authority — XB-6 is the binding sentence; every exchange surface exercises the declaring/evaluating domain's own authority (visibility governance, admission, trust evaluation — AB-1); transport, envelope and serialisation remain undetermined and implementation-class (ADR-0157 permanent format deferral consumed; no format adopted or recommended herein).

## 2. Registry Federation Posture (FE-2 — answers FQ-4, FQ-9; RG-12-6-F)

```text
FE-2  REGISTRY FEDERATION IS A COMPOSED BEHAVIOUR, NOT A
      MECHANISM. Determined:

      (1) NO registry-federation mechanism, protocol,
          participant class or architectural regime is
          determined to exist. There is no registry that
          federates, no registry-to-registry federation
          relationship class, and no registry federation
          authority (REG-10 continuity: the registry is an
          EXERCISE POINT of the owning domain's authority —
          AD-12-4-R3 — and introduces no new authority
          surface; a fortiori it introduces no federation
          surface).

      (2) What the estate actually exhibits under the name
          "registry federation" is the COMPOSITION of three
          ratified behaviours at the federation plane:

          (a) ADR-0157 registry-plane trust and provenance
              carriage — the six-element chain crosses under
              the carriage floor; the Layer A gate evaluates
              authority claims locally; trust verdicts never
              travel (I-5);

          (b) ADR-0159 Family Structural Participation —
              declared family structure crosses as governed
              declared state, consumed read-only by
              participants; it is "not a federation regime,
              not a federation mechanism, not a participant
              class" (I-7);

          (c) ADR-0155 participation — the AUTHORITIES
              behind the registries (the Authority Domains)
              federate; the registries exercise and exhibit
              the crossing but are never parties (FP-1).

      (3) Cross-registry DISCOVERY (F12-RFC-REG-01 area 4)
          is thereby FRAMED but not protocol-determined:
          cross-registry discovery occurs through the same
          crossing ledger as every federated interaction
          (FP-3) — candidates cross with governed provenance
          (DM-10/FE-1), registry-plane evaluation is local
          (Layer A), and no discovery protocol specification
          is created here (commission §13 restriction).
          Realisation-class questions (envelopes, transports,
          candidate protocols) remain F:13/future-ADR
          subjects.

      (4) RegistryHub federation (F11-FC12) REMAINS A
          DEFERRED FUTURE CONCERN (Knowledge Exchange Model
          register) — consumed, not discharged; no hub
          aggregation behaviour is elevated to federation
          (ADR-0155 PRR-01: same-domain multi-source
          aggregation is Declaration Admission Governance
          territory — "aggregation is local construction,
          not federation").

      (5) FAMILY FEDERATION (the ADR-0159 term) is adopted
          under its ratified meaning ONLY: consumption of
          declared family structure as governed declared
          state within federated interactions — structural
          only, establishes NO capability (ADR-0159
          Capability Clarification). The term shall not be
          used to imply a family-level federation mechanism
          (FD-4 discipline).
```

**Authority statement:** registry-plane crossing exercises only the owning domains' recorded authority; families federate nothing, own nothing, trust nothing (REG-7); the never-transfer triad holds unchanged at registry scope (ADR-0159); prohibited — any reading of registry alignment, family structure or hub aggregation as authority, trust or participation conferral.

## 3. Registry Architecture Independence — Confirmed Under Federation (FE-3)

```text
FE-3  REG-18 CONFIRMED AT THE FEDERATION PLANE: registry
      architecture (REG-1..REG-16) is COMPLETE and
      evaluable within a single Authority Domain, and
      federation consumes it as declared state without
      altering it (ADR-0159 D-1 consumption; ADR-0155 —
      "authoritative declared state remains authoritative
      at source").

      Effect: no registry determination is reopened by
      :12:6; the federation plane adds no registry
      responsibility, no registry authority and no registry
      artefact class (ADR-0130: no new registry artefact
      class; alignment records are never a registry
      artefact class — ADR-0134).
```

**Authority statement:** canonical meaning continues to arise only through governed admission at the owning registry (REG-15); taxonomy ownership follows authority (REG-16); no federation behaviour relocates canonical standing.

## 4. Cross-Estate Federation Posture (FE-4)

```text
FE-4  The Lattice↔Chorais boundary (XE-1: an authority
      boundary) participates in federation under the SAME
      model with no special regime:

      - The estates are the parties; their registries,
        collections and composed spaces are surfaces;
      - Cross-estate taxonomy assignment (XE-2) is a
        recorded cross-estate governance instrument — an
        instrument in the CB-4 set, already attributed, and
        fully compatible with federation participation;
      - Cross-estate registry relationships (XE-4) cross as
        FP-3 ledger items; no super-registry, no authority
        sub-lattice (XE-4 prohibition reaffirmed);
      - Interoperability REALISATION remains F:13 (XE-4
        route unchanged).
```

**Authority statement:** the cross-estate case exercises no authority beyond the two estates' own; fail-closed on conflict (XE-2); no harmonisation doctrine is introduced.

## 5. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): ADR-0130, ADR-0155, ADR-0157, ADR-0158, ADR-0159 reviewed at full-record grade; DM-1..DM-10 and REG-1..REG-18 estates at full-record grade via the :12:3/:12:4 determination packages. Digest enumerations are lossy and never authoritative.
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
# ECOS-F-12-6-d5 — Contradiction and Tension Disposition

**Work Unit:** ECOS-F:12:6 — Federation Determination
**Record class:** Disposition record (review-ready; ineffective until AUTHORITY-ECOS-F-12-6-REVIEW-01 accepts — AD-12-0-R2 closure discipline).
**Consumes:** C-10 (contradiction register, :12:0-d1 §C-10; route :12:6 + :12:7, joint mapping by trust object), TR-2 and TR-6 (tension register, :12:0-d5 §TR-2/§TR-6; commission §7 ownership), TR-10 (tension register; Priority Item per AD-12-0-R7), F12-RFC-REG-01 (deferred concern; :12:5-d5 §8 accounting); determination estates d1..d4.

---

## 0. Disposition Method

Each owned contradiction/tension receives a formal disposition from the closed set — RESOLVED, RESOLVED-BY-*, RECLASSIFIED, DEFERRED, ACCEPTED-AS-TENSION — with the resolution instrument named and any residual routed. The :12:0 classification set (T-1..T-8) is used to state what kind of non-contradiction an entry proves to be, where applicable. All dispositions are RECOMMENDATIONS; register entries remain active until an Authority act disposes of them. Nothing is silently removed.

## 1. C-10 — Two Trust Vocabularies (commission §7 obligation)

```text
DISPOSITION (recommended):  RESOLVED-BY-TRUST-OBJECT-MAPPING.
Classification (final):     T-2 → resolved (terminology
                            collision over different trust
                            objects, dissolved by naming the
                            plane).
Instrument:                 FT-2 (d4) — the trust-object
                            mapping determined at the
                            federation plane:
                              Vocabulary A — fabric-plane
                              trust (ADR-0134; capability
                              confidence);
                              Vocabulary B — registry-plane
                              trust (ADR-0157; authority-claim
                              acceptance / capability exercise).
                            Binding discipline M-1..M-4: name
                            the plane; never merge; map by
                            trust object, never by vocabulary
                            borrowing; each vocabulary keeps
                            its own records, evaluation
                            points, failure classes and
                            taxonomies.
Joint-route note:           The register route is ":12:6 +
                            :12:7 (joint mapping)". The
                            MAPPING is plane-independent and
                            is determined HERE; it already
                            names and constrains the fabric-
                            plane trust that :12:7 consumes.
                            The :12:7 role is APPLICATION of
                            the mapping, not determination.
                            No residual determination work
                            remains; the register entry may
                            close on review acceptance, with
                            :12:7 bound to apply M-1..M-4.
F12-CR-8 danger:            honoured — no unified trust
                            doctrine, scale or pseudo-record
                            is created; ADR-0157's explicit
                            no-trust-scale posture and
                            ADR-0134's Vocabulary-A-scoped
                            taxonomy are preserved.
```

**Authority statement:** the mapping creates no authority and relocates none; it constrains which records may be inputs to which evaluations; both vocabularies keep authority in the evaluating domain (AB-1 L-5).

## 2. TR-6 — Trust Vocabulary Alignment (commission §7 obligation)

```text
DISPOSITION (recommended):  RESOLVED.
Instrument:                 FT-2 completes what the :12:5
                            reclassification (AD-12-5-R7)
                            deferred: TR-6's subject — "the
                            two trust vocabularies are
                            parallel and non-interchangeable,
                            with no unified doctrine available
                            or wanted" — is exactly the state
                            the FT-2 mapping DETERMINES and
                            BINDS. The tension existed because
                            the mapping was owed; the mapping
                            is now determined (M-1..M-4), so
                            the tension no longer exists as a
                            tension: it is a standing mapping
                            discipline.
Classification history:     OPEN (register) → RECLASSIFIED as
                            binding layer-separation
                            discipline (:12:5, AD-12-5-R7) →
                            RESOLVED-BY-MAPPING (recommended
                            here; entry closes on review
                            acceptance).
Residual:                   none. :12:7 applies the mapping
                            (recorded in d6 §5 handoff).
```

**Authority statement:** resolution of the tension creates no authority; the binding discipline prevents the F12-CR-8 pseudo-doctrine failure mode.

## 3. TR-2 — Intra-Fabric Mesh without Federation (commission §7 obligation)

```text
DISPOSITION (recommended):  DEFERRED — route :12:7 CONFIRMED
                            AND SHARPENED.
Instrument:                 FD-3 (d1): the FED-4 engagement
                            test reduces the mesh/federation
                            boundary to a clean, testable
                            statement — where no authority
                            boundary is crossed, federation
                            doctrine does not apply, and any
                            remaining intra-fabric semantics
                            are mesh-plane semantics.
What :12:6 contributes:     the BOUNDARY of the TR-2 subject
                            is now precise (FD-3); what mesh
                            IS when no boundary is crossed
                            remains wholly undetermined and
                            is :12:7's subject (C-3 reserved
                            to :12:7 per commission §7 —
                            untouched here).
Register posture:           TR-2 remains OPEN; route :12:7
                            unchanged and strengthened.
Note:                       the commission §7 text "TR-2
                            Intra-Fabric Mesh without
                            Federation" matches the REGISTER
                            TR-2 exactly — no naming collision
                            arises in :12:6 (contrast the
                            :12:5 commission TR-2 collision,
                            recorded and unresolved there).
```

**Authority statement:** the boundary statement creates no authority; no mesh semantics are determined; C-3 is nowhere invoked (verified — the Mesh Authority Principle, IA-09 §1.4, is not relied upon anywhere in d1..d4).

## 4. TR-10 — Positive Authority Attribution Gap (standing Priority Item)

```text
DISPOSITION:                REMAINS OPEN — materially narrowed
                            at the federation plane.
Instrument:                 FT-3 (3)/(4) (d4): the instrument-
                            attribution doctrine (AD-12-5-R1)
                            is extended to every federation
                            instrument — Federation Agreement,
                            alignment record, trust posture
                            record, entrypoint posture
                            declaration; the four-part
                            authority-axis statement is
                            recorded for the trust plane
                            (FT-3 (4)).
Remaining gap:              mandate/declaration MECHANICS
                            (how declarations are issued,
                            recorded and verified) — GOV;
                            mesh-plane positive attribution
                            (what, if anything, attributes
                            authority at the mesh layer) —
                            :12:7.
Route (unchanged):          GOV + :12:7.
```

**Authority statement:** recorded in FT-3 (4); the gap is an attribution-mechanics question, not an architectural gap — the architecture now states where authority lives at every determined plane.

## 5. AC-1 / Refined-Hypothesis Status (inherited, recorded for the register)

The federation component of the refined hypothesis (AD-12-1-R2 — "mesh and federation semantics shall first be explainable within a single authority domain before being projected across authority boundaries") is SATISFIED at the recommendation layer: FD-3 grounds every federation element in single-domain semantics (agreements, designation, visibility, evaluation — all local instruments). The MESH component remains AC-1, UNPROVEN → :12:7 (SD-12-1-R3 discipline: downstream units may rely on the federation-layer satisfaction only as accepted upon review).

## 6. F12-RFC-REG-01 — Residual Accounting Update

```text
DISPOSITION (recommended):  REMAINS PARTIALLY DISCHARGED —
                            residual narrowed. NOT closed here;
                            final closure at :12:8 CONFIRMED
                            (AD-12-4-R12, AD-12-5-R12).
```

Updated capability-area accounting after :12:6 (changes from :12:5-d5 §8 marked):

| # | Capability area | Posture after :12:6 |
|---|---|---|
| 1 | Registry Federation | **DISPOSED** — no registry-federation mechanism exists as a separate architectural regime; the name denotes the composed behaviour FE-2 (carriage + structural participation + domain-level participation). **CHANGED.** |
| 2 | Registry Families | Determined — unchanged. |
| 3 | Taxonomy Architecture | Determined (intra-Lattice + cross-estate assignment) — unchanged; scheme enumeration deferred to F:13. |
| 4 | Cross-Registry Discovery | **FRAMED at the federation layer** — occurs through the FP-3 crossing ledger with governed provenance; no protocol specified (F:13/future-ADR). Narrowed from "framed, undetermined". **CHANGED.** |
| 5 | Cross-Estate Registry Relationships | Determined at the boundary layer (:12:5) + federation-plane posture recorded (FE-4) — unchanged. |
| 6 | Registry Authority Delegation | Narrowed (AB-4/FT-3 attribution extension); mandate/declaration mechanics → GOV/:12:7 — unchanged. |
| 7 | Lattice ↔ Chorais Registry Interoperability | Determined at the boundary layer; realisation → F:13 — unchanged. |

## 7. Contradiction and Tension Register — Projected State After :12:6 (review-ready)

- **C-10** — recommended RESOLVED-BY-TRUST-OBJECT-MAPPING; closes on review acceptance; :12:7 bound to apply M-1..M-4.
- **TR-6** — recommended RESOLVED (closes the :12:5 reclassification chain).
- **TR-2** — DEFERRED, route :12:7 confirmed and sharpened (FD-3).
- **TR-10** — OPEN Priority Item; narrowed; route GOV + :12:7.
- **Open contradiction estate otherwise unchanged:** C-3 (:12:7), C-12 (:12:8); C-1, C-2, C-4, C-5, C-6, C-7, C-8, C-9, C-11 CLOSED (per AD-12-5-R17 and prior review acts); C-10 closes on acceptance if the recommendation is adopted.

## 8. Inputs Consumed and Grade Notes

- **Register entries consumed at full-record grade:** C-10 (:12:0-d1 §C-10), TR-2 and TR-6 (:12:0-d5 §TR-2/§TR-6), TR-10 (register; AD-12-0-R7), AC-1 (AUTHORITY-ECOS-F-12-1-REVIEW-01 §9), F12-RFC-REG-01 (:12:5-d5 §8).
- **Determination estates at full-record grade:** :12:5 d1..d6 (CB/AB/E/XE), :12:4 d6 (REG-1..REG-18), :12:3 d2 (DM-1..DM-10), :12:1 review determinations (DT-1..DT-6, AD-12-1-R1..R5).
- **Authority-axis test: SATISFIED** — every dispositioned section carries the four-part statement or references the governing four-part statement (FT-3 (4)).

## 9. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): register entries were reviewed at full-record grade from the governing registers and accepted review acts; no determination relies on digest content. Digest enumerations are lossy and never authoritative.
# ECOS-F-12-6-d6 — Determination Package

**Work Unit:** ECOS-F:12:6 — Federation Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-6-REVIEW-01 accepts — charter §5.3).
**Consolidates:** d1 (FD-*), d2 (FP-*), d3 (FE-*), d4 (FT-*), d5 (dispositions).

---

## 1. Consolidated Determination Register

| ID | Determination | Source | Class |
|---|---|---|---|
| FD-1 | Federation IS governed interaction among independent Authority Domains across an authority boundary (DT-1) via recorded instruments, with full local-authority retention, FED-4-gated engagement, and a crossing ledger limited to the reference inventory; the authority boundary viewed from the PARTICIPATION plane (collaboration = relationship plane); ADR-0155 definition consumed and confirmed | d1 §1 | Determination |
| FD-2 | Federation is NOT mesh, NOT authority transfer, NOT trust federation, NOT replication/aggregation/caching, NOT a topology construct, NOT visibility/mechanism/automatic rights, NOT collaboration — ratified negations adopted as determination posture | d1 §2 | Determination |
| FD-3 | The FED-4 engagement test is the governing admission discipline: no authority boundary crossed → federation doctrine does not apply; single-domain grounding satisfies the federation component of AD-12-1-R2; sharpens the TR-2 boundary | d1 §3 | Determination |
| FD-4 | Terminology discipline: "Federation" only in the FD-1 sense; "Registry Federation" disposed (d3) as a composed-behaviour label; trust vocabularies mapped by object (d4); TD-7R and topology-qualification disciplines continue | d1 §4 | Discipline |
| FP-1 | Participants are Authority Domains ONLY; surfaces participate as sources/targets; Registry Families participate structurally only (declared state consumed); bridges are venues (two exchange events, per-leg records, no aggregates); estates (Lattice↔Chorais) participate as independent Authority Domains | d2 §1 | Determination |
| FP-2 | Three participation gates, all required, all fail-closed: instrument gate (Federation Agreement completing I-3), alignment gate (levels 0–3; Level 0 denies), evaluation gate (Layer A + requester admissibility; intersection admission) | d2 §2 | Determination |
| FP-3 | The crossing ledger: visibility-admits, candidates with governed provenance, six-element provenance carriage, declared state on consultation, family structure as declared state, trust/alignment metadata as read-only evidence CROSS; the never-transfer set N-1..N-7 NEVER crosses — unchanged and extended to every federation pattern | d2 §3 | Determination |
| FP-4 | Participation ≠ acceptance ≠ trust ≠ convergence ≠ compatibility (CON-7); entrypoint postures: LocalOnly/LocalPreferred confirmed; MeshPreferred/MeshRequired federation-plane component determined (declared postures of the owning domain), mesh-dependent component fenced → :12:7 | d2 §4 | Determination with fence |
| FP-5 | Federation fails closed — FF-3/FF-8/FF-9/FF-10 consumed and adopted at :12:6 | d2 §5 | Determination |
| FE-1 | Exchange is a mechanism-class family WITHIN federation, not federation itself; cross-fabric discovery only via Exchange (DM-10); XB-1..XB-6 consumed unchanged; exchange ≠ federation — FED-4 decides which doctrine governs | d3 §1 | Determination |
| FE-2 | Registry Federation is a COMPOSED BEHAVIOUR, not a mechanism: ADR-0157 carriage + ADR-0159 structural participation + ADR-0155 domain-level participation; no registry-federation mechanism, participant class or authority; RegistryHub federation (F11-FC12) remains deferred | d3 §2 | Determination |
| FE-3 | REG-18 confirmed at the federation plane: registry architecture complete and evaluable single-domain; federation consumes it as declared state; no registry determination reopened, no registry artefact class added | d3 §3 | Confirmation |
| FE-4 | Cross-estate federation under the same model — no special regime; XE-2 instruments compatible; no super-registry or authority sub-lattice (reaffirmed); realisation → F:13 | d3 §4 | Determination |
| FT-1 | Governance Alignment is the structural precondition of federated capability (gate G-2); levels 0–3; not merger, not authority; per-party records, no canonical joint record; crosses as evidence only | d4 §1 | Determination |
| FT-2 | The C-10 trust-object mapping is DETERMINED: Vocabulary A (fabric-plane trust, ADR-0134) and Vocabulary B (registry-plane trust, ADR-0157) are parallel and non-interchangeable, mapped BY TRUST OBJECT under binding discipline M-1..M-4 (name the plane; never merge; map by object; keep vocabularies separate); plane-independent — :12:7 applies it | d4 §2 | Determination |
| FT-3 | Federation trust posture: agreement-anchored, event-evolved, non-transitive; trust extends capability, never access; bridge four-leg graph with no aggregates; four-part authority-axis statement recorded for the trust plane; attribution extended to every federation instrument | d4 §3 | Determination |
| FT-4 | Governance Model consumed by reference; governance mechanics remain GOV-owned; cross-lattice governance authority deferred — nothing in :12:6 presumes it | d4 §4 | Consumption record |

## 2. Acceptance Criteria Compliance (AC-12-6-1 .. AC-12-6-10)

| AC | Requirement | Status | Where |
|---|---|---|---|
| AC-12-6-1 | Federation determined | SATISFIED | FD-1..FD-3 (d1) |
| AC-12-6-2 | Federation participants determined | SATISFIED | FP-1 (d2) |
| AC-12-6-3 | Authority posture determined | SATISFIED | FD-1 axis statement; FP-3; FT-3 (4) |
| AC-12-6-4 | Registry-federation posture determined | SATISFIED | FE-2/FE-3 (d3) |
| AC-12-6-5 | Exchange posture determined | SATISFIED | FE-1 (d3) |
| AC-12-6-6 | C-10 dispositioned | SATISFIED | d5 §1 — RESOLVED-BY-TRUST-OBJECT-MAPPING (recommended) |
| AC-12-6-7 | TR-2 dispositioned | SATISFIED | d5 §3 — DEFERRED, route :12:7 confirmed and sharpened |
| AC-12-6-8 | TR-6 dispositioned | SATISFIED | d5 §2 — RESOLVED (recommended) |
| AC-12-6-9 | F12-RFC-REG-01 residuals updated | SATISFIED | d5 §6 — areas 1 and 4 advanced; final closure → :12:8 confirmed |
| AC-12-6-10 | Authority-axis completeness | SATISFIED | four-part statement in every determination section (d1..d4) and consolidated at FT-3 (4) |

## 3. Review-Gate Answers (RG-12-6-A .. RG-12-6-G)

| Gate | Answer |
|---|---|
| RG-12-6-A — What is Federation? | Governed interaction among independent Authority Domains across an authority boundary via recorded instruments — the authority boundary viewed from the participation plane (FD-1) |
| RG-12-6-B — What participates in Federation? | Authority Domains only, as parties; surfaces as sources/targets; families structurally only; bridges as venues; estates as independent domains (FP-1) |
| RG-12-6-C — What does NOT participate in Federation? | Collections, Addressable Knowledge Spaces, registries, registry holdings, Registry Families and bridges never participate as parties; nodes never join exchange relationships (FP-1; FE-1; DM-10); family structure never gates federation (FD-3/FE-2) |
| RG-12-6-D — How does Federation differ from Collaboration? | Collaboration is the relationship plane over the same authority boundary — any governed crossing; federation is the declared, evaluated, capability-bearing participation posture over such crossings (FD-1 §1); collaboration without federation is determined (CB-5); federation without collaboration is incoherent — every federation crossing is a collaboration crossing instrumented by the CB-4 set |
| RG-12-6-E — How does Federation differ from Mesh? | Federation is cross-authority-boundary interaction under FED-4; mesh semantics (including intra-fabric mesh, TR-2) are :12:7's undetermined subject; the boundary sentence: no authority boundary crossed → federation doctrine does not apply (FD-3); C-3 remains reserved to :12:7 |
| RG-12-6-F — How is Registry Federation expressed? | It is not a mechanism: registry-plane cross-domain behaviour = ADR-0157 provenance carriage + Layer A evaluation + ADR-0159 structural family participation + ADR-0155 domain-level participation (FE-2); no registry-federation authority, participant class or artefact class exists |
| RG-12-6-G — What remains for :12:7? | Mesh semantics proper: what mesh IS (TR-2 sharpened boundary), C-3 (Mesh Authority Principle), TR-1 residual (AC-1 mesh component), TR-10 mesh-plane residual, MeshRequired entrypoint posture (mesh-dependent component), application of the FT-2 trust mapping to mesh-plane trust (Vocabulary A) — see §5 |

## 4. Authority-Axis Consolidation (AD-12-C-4 / RF-12-0-6)

| Construct | Authority lives | Authority does NOT live | Exercised | Prohibited |
|---|---|---|---|---|
| Federation (FD-1) | in each participating Authority Domain | in the federation relationship, instruments or participation posture | each party's recorded authority per interaction | transfer, widening, aggregation, new authority source |
| Federation Agreement (I-3 completion) | declaring domain's recorded act | in the agreement as an object | declaration of participation terms | conferring authority on any party |
| Participation gates (FP-2) | evaluating domain (admission, trust evaluation, visibility governance) | in the gate as construct | acceptance/refusal, admission, alignment evaluation | gate-waival by topology, membership or shape |
| Crossing ledger (FP-3) | source domain (visibility, declared state) | in crossed items | evidence/designation production | authority, ownership, trust, acceptance, canonical meaning transfer |
| Exchange (FE-1) | each fabric's evaluation chain | in exchange, transport or format | source-enforced visibility, intersection admission | self-authorisation (XB-6), filter widening (XB-4) |
| Registry "federation" (FE-2) | owning domains behind registries | in registries, families or the composed behaviour | exercise of owning domain's authority (AD-12-4-R3) | registry-level authority or participation conferral |
| Alignment (FT-1) | each holder's record estate | in the relationship or mappings | governance-model declaration | merger, canonical joint record, authority conferral |
| Trust (FT-2/FT-3) | evaluating domain (both vocabularies) | in postures, records, provenance | posture declaration; Layer A/B evaluation | verdicts travelling, transitivity, observation-derived trust |

## 5. Handoffs to Subsequent Work Units

**:12:7 — Mesh Determination (consumes):**
- FD-3 (the sharpened mesh/federation boundary — intra-fabric semantics begin exactly where FED-4 does not engage).
- C-3 (reserved — untouched here), TR-1 residual (AC-1 mesh component), TR-10 mesh-plane residual (GOV/:12:7).
- FT-2 M-1..M-4 (the trust-object mapping — :12:7 APPLIES it to mesh-plane/fabric trust, Vocabulary A; no re-determination).
- FP-4 MeshRequired fence (mesh-dependent entrypoint component) and REG-5 MeshPreferred fence residue.
- The single-domain-first doctrine (AD-12-1-R2) — mesh semantics must first be explainable within one authority domain.
- FP-1/FP-3 (participants and crossing ledger — mesh cannot introduce a new participant class or un-cross the never-transfer set).
- Federation determinations as a whole (SD-12-6-3) — mesh builds on, never revisits, FD-1..FT-4.

**:12:8 — Lattice 1.0 Completeness and Terminal-State Determination (consumes):**
- F12-RFC-REG-01 final closure recommendation (d5 §6 — areas now 3 determined, 1 disposed-as-composed-behaviour, 1 framed, 1 boundary-determined with F:13 realisation, 1 narrowed + GOV residual).
- The federation estate as the federation component of completeness.

**F:13 (consumes, recommendation-grade):**
- Exchange/transport/envelope realisation remains deferred (ADR-0157 permanent format deferral honoured); cross-registry discovery framing (FE-2 (3)); interoperability realisation (XE-4).

**GOV (consumes):**
- Mandate/declaration mechanics (AB-4 lineage; FT-3 (4) residual).
- Trust vocabulary mapping discipline M-1..M-4 as standing terminology governance.

**Annex D (terminology):** "Federation" per FD-4; "Registry Federation" as composed-behaviour label; "fabric trust" / "registry trust" plane-qualified per M-1; TD-7R and topology-qualification disciplines continue.

## 6. Deferred Items and Items Requiring Authority Action

- **C-10 closure** — recommended RESOLVED-BY-TRUST-OBJECT-MAPPING; requires AUTHORITY-ECOS-F-12-6-REVIEW-01; :12:7 bound to apply the mapping on acceptance.
- **TR-6 closure** — recommended RESOLVED; requires the review act.
- **TR-2** — remains OPEN, route :12:7 (no authority action required).
- **TR-10** — remains OPEN Priority Item; route GOV + :12:7 (no change).
- **REG-5 MeshPreferred/MeshRequired** — federation-plane component determined (FP-4); mesh-dependent component closes at :12:7.
- **No anomalies recorded this work unit** — the commission text matches the register throughout (contrast the :12:5 TR-2 collision; verified at d5 §3).

## 7. Restriction Compliance (commission §13)

- No mesh determination (FD-3 boundary statement only; TR-2, C-3, MeshRequired mesh-component all fenced → :12:7; the Mesh Authority Principle is nowhere invoked).
- No C-3 resolution (verified across d1..d4).
- No implementation of federation, exchange or registry federation — documentation-only, zero code, Lattice `56e0536` clean.
- No protocol specifications created (FE-2 (3) explicitly frames, does not specify; ADR-0157 format deferral honoured).
- No runtime topology created.
- No F:13 authority exercised (realisation routed, not scheduled).
- No pause lifted (thirteen standing pauses UNLIFTED); no Register mutation (Register Revision 14 unchanged); protected-concept Topology untouched; Annex D v2 discipline observed; no new record class.
- Determination-vs-conformance boundary preserved (F:12 determines; F:13 conforms — AD-12-C-9).
- All closures and dispositions review-ready only (AD-12-0-R2).

## 8. Inputs Consumed and Grade Notes

- **Governing determinations:** DT-1/DT-2/DT-6, N-1/N-2/N-5, TD-1..TD-7R, AD-12-1-R1..R5, DM-1..DM-10, AM-1..AM-8, AKS-1..AKS-6, VD-1..VD-3, REG-1..REG-18, CB-1..CB-7, AB-1..AB-5, E-1..E-5, XE-1..XE-5, AD-12-5-R1..R19.
- **Ratified ADRs (full-record grade):** ADR-0130, ADR-0134, ADR-0135, ADR-0155, ADR-0157, ADR-0158, ADR-0159.
- **Models (consumed-by-reference grade):** Knowledge Exchange Model, Governance Model (deferral registers honoured; never ratified herein).
- **Registers:** C-10, TR-2, TR-6, TR-10, AC-1, F12-RFC-REG-01.
- **Authority-axis test (AD-12-C-4/RF-12-0-6): SATISFIED** — consolidated in §4; every determination section carries the four-part statement.

## 9. TR-13 Digest-Depth Statement

Per FL-C-1 (TR-13): this package consolidates d1..d5, each of which carries its own digest-depth statement. Evidence was reviewed at full-record grade for all ratified ADRs, governing determination estates, register entries and models cited. Digest enumerations are lossy and never authoritative; no determination in the :12:6 estate relies on digest content.
