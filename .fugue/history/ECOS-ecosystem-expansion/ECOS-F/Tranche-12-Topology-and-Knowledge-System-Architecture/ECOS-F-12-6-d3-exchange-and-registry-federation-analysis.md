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
