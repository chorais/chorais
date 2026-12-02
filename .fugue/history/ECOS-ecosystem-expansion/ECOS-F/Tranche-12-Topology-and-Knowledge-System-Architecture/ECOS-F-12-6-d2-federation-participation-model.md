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
