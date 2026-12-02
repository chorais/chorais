# ECOS-F-12-3-d2 — Discovery Model Determination

**Work Unit:** ECOS-F:12:3 — Addressing and Discovery Determination
**Record class:** Architectural determination record (review-ready; ineffective until AUTHORITY-ECOS-F-12-3-REVIEW-01 accepts — charter §5.3; AD-12-0-R2 discipline applies to all dispositions herein).
**Consumes:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, TR-4, TR-10, TR-13, C-6 (via d1 AM-7); ADR-0129, ADR-0130, ADR-0133 (ratified), ADR-0152 (D-A..D-K), IA-03/IA-04 (candidate grade); discovery-model.md (F:9 estate), collection-model.md (F:8 estate; F8-D7/D9), knowledge-foundations.md Addendum C §C-R1, knowledge-exchange-model.md (F:11 estate); ADR-DISC-01 deferral posture.
**Authority-axis rule (RF-12-0-6 / AD-12-C-4):** every determination states where authority does not live and where authority does live.
**Question register:** the AQ-x labels below are the **commission §4 governing questions** (AUTHORITY-ECOS-F-12-3-COMMISSION-01). They are a different register from the SR-12-2 addendum's AQ-1..5 (see :12:2 addendum); no cross-register citation is made.

---

## 1. The Discovery Chain (DM-1)

```text
DM-1  The discovery chain of Lattice 1.0 is FIXED and NON-REORDERABLE:

      Step 1  GOVERNANCE FILTER
              Visibility evaluation (ADR-0133). ADR-0133 Det.7:
              the governance filter precedes discovery and the
              ordering is non-reorderable.

      Step 2  COLLECTION FILTER
              Collections operate as an optional pre-discovery
              filter on the candidate source estate (F8-D7,
              ACCEPTED). Optional: see DM-8.

      Step 3  DISCOVERY EXECUTION
              Discovery expressions (L4) are evaluated WITHIN
              DISCOVERY SCOPES (F:9.2 — first-class; values
              include "Everything") against the fabric (F:9 §18:
              discovery must operate directly against the fabric).

      Step 4  RANKED CANDIDATE SET
              The output is ONE LOGICAL ARTEFACT — the ranked
              candidate set — with MONOTONIC NARROWING: every
              stage may remove candidates, none may re-admit a
              removed candidate (ADR-0129 ratified posture).

      Step 5  CANDIDATE → RESOLUTION HANDOFF
              Candidate provenance is converted into LOCATOR
              AUTHORITY DESIGNATION at resolution entry
              (ADR-0152 D-J: visibility is not addressability;
              the handoff converts provenance into designation).

      Step 6  REFERENCE RESOLUTION
              Resolution consults authority per ADR-0152 D-D
              (identity-first procedure; classification per D-H;
              failure classes FR-CAN-1 only).

      Discovery widens candidate SOURCES. Resolution consults
      authority. Visibility is enforced at every contributing
      node, fail-closed, never delegated (ADR-0129; ADR-0133).
```

The chain is layer-consistent with ADR-0152 D-A: Steps 1–4 operate at the L4/discovery layer plus the governance plane; Steps 5–6 hand off into the L3/L2 planes. No step creates a new construct class.

**Authority statement (TR-10):** where authority does not live: in the discovery chain, candidate sets, ranking or scope values. Where authority does live: in authority domains via recorded acts; the chain *consults* authority (Steps 5–6) but is never itself an authority holder.

## 2. TR-4 Disposition — Visibility-First Sequencing (DM-2 — answers AC-12-3-6)

```text
DM-2  TR-4 (visibility-first vs addressing-derived discovery) —
      disposition: RESOLVED (review-ready).

      The visibility-first sequencing is ADOPTED:

      - ADR-0133 Det.7 is ratified: the governance filter
        precedes discovery; the ordering is non-reorderable.
      - ADR-0152 D-J is ratified: visibility is not
        addressability; discovery widens candidate sources and
        the resolution handoff converts provenance into
        designation downstream.
      - Therefore locators are CONSTRUCTED AT RESOLUTION, not
        derived at discovery time; discovery never requires an
        address in order to admit a candidate.

      Charter working assumption "discovery derives from
      addressing" is AMENDED to: discovery derives from
      VISIBILITY-GOVERNED SCOPE; locators are constructed at
      resolution, downstream of the candidate→resolution
      handoff (ADR-0152 D-J).
```

This disposition is review-ready; the tension register entry updates only via the accepting review act (AD-12-0-R2). The resolution order also confirms the dependency ordering adopted for the tranche: topology (authority-boundary sense) → addressing → discovery-exchange, with discovery execution visible-governed rather than locator-governed.

**Authority statement (TR-10):** visibility evaluation never grants authority and never substitutes for an authority act; authority does not live in filter ordering. Where authority does live: unchanged — authority domains via recorded acts.

## 3. Discovery Requires Visibility (DM-3 — answers AQ-6: NO)

```text
DM-3  Discovery CANNOT occur without visibility evaluation.

      - Visibility is enforced at EVERY CONTRIBUTING NODE,
        fail-closed, and is NEVER DELEGATED (ADR-0129 ratified;
        ADR-0133 ratified).
      - ADR-0152 D-5: "Discovery can widen candidate SOURCES;
        resolution cannot widen authority SCOPE — visibility
        federates, resolution consults authority." Widening
        sources therefore still evaluates visibility per source.
      - Scope values (F:9.2), including "Everything", are
        evaluated under the governance filter; no scope value
        bypasses visibility (DM-6).
      - Failure is fail-closed on the ACA-10 fail-closed plane
        (authority / visibility / discovery-scope) — a visibility
        failure yields no candidate, never a degraded answer.
```

**Authority statement:** no authority lives in visibility enforcement; enforcement is the mechanism plane executing authority decided elsewhere.

## 4. Visibility Exists Without Discovery (DM-4 — answers AQ-7: YES)

```text
DM-4  Visibility exists WITHOUT discovery.

      - Visibility is not a pipeline stage (ADR-0133 negations:
        "Not A Pipeline Stage"). It is a governance evaluation
        that stands whether or not discovery ever executes.
      - Reference resolution (L2/L3 planes) evaluates visibility
        and authority independently of discovery; the resolution
        path never requires a prior discovery event.
      - Consequently the reverse dependency (discovery ⇒
        visibility) holds, but (visibility ⇒ discovery) does not.
```

DM-3 and DM-4 jointly fix the dependency direction: visibility governs discovery; discovery never governs visibility.

**Authority statement:** unchanged — authority lives in authority domains; visibility is the governed evaluation surface, not an authority holder.

## 5. Discovery-Expression Boundary (DM-5 — completes RG-12-3-C with d1 AM-3)

```text
DM-5  A DISCOVERY EXPRESSION (L4):

      - is evaluated to 0..n candidates;
      - is never persisted as a reference;
      - is never embedded in a locator as identity;
      - carries no authority and no designation semantics
        (designation enters at the resolution handoff, ADR-0152
        D-J);
      - admits NO ADOPTED GRAMMAR at :12:3 — the discovery-
        language venue remains ADR-DISC-01 (deferral stands);
        IA-04's "Discovery is Query" YAML form (conjunctive-only,
        four field classes, seven output scopes, `as: references`
        → Reference collection) is consumed as candidate-grade
        implementation rendering, not doctrine.

      Classification of any scheme-shaped form remains governed
      by the determinism-of-intent test (d1 AM-3): a wildcard-
      bearing form is an L4 discovery expression regardless of
      surface.
```

**Authority statement:** discovery expressions confer no authority; no grammar decision at :12:3 creates or implies authority.

## 6. Discovery Scopes and Failure Posture (DM-6 — answers AQ-8)

```text
DM-6  The DISCOVERY SCOPE is a first-class construct (F:9.2,
      governing baseline of the F:9 estate).

      - Scopes bound the source estate a discovery expression
        may evaluate; they are evaluated UNDER the governance
        filter, never instead of it (DM-3).
      - No scope value (including "Everything") bypasses
        visibility evaluation.
      - Failure posture follows the ACA-10 plane split
        (ADR-0133 D-5/D-6, ratified):
          FAIL-CLOSED plane:    authority, visibility,
                                discovery-scope, governance,
                                access, authorisation failures —
                                no candidates, no degraded answer.
          GRACEFUL-DEGRADATION plane: resolution, retrieval,
                                location, materialisation,
                                availability failures — degrade
                                per contract.
        Degradation NEVER implies visibility admission
        (ADR-0133 D-6).
```

Fabric Scope (ADR-0152 clarification) participates here strictly as locator-layer context (d1 AM-1/AM-5 posture); it is not a discovery scope and grants no visibility.

**Authority statement:** scopes bound evaluation, not authority. Authority does not live in scope values; authority lives in authority domains via recorded acts.

## 7. Candidate-Set Rules and Exchange Provenance (DM-7)

```text
DM-7  Candidate-set discipline:

      - The ranked candidate set is ONE logical artefact with
        monotonic narrowing (ADR-0129); ranking occurs AFTER
        construction of the candidate set, never as a visibility
        or authority mechanism.
      - Cross-fabric candidate provenance carries SOURCE
        AUTHORITY provenance: the source lattice identity and
        the exchange relationship reference (ADR-0130 D-5,
        ratified).
      - The candidate set is an L4-layer outcome; it is never a
        persisted reference and never a tenth surface — no new
        architectural surface class is created by :12:3.
```

**Authority statement:** provenance references authority (source lattice identity); it does not confer it. Exchange relationships never grant visibility (ADR-0130 D-1) and never grant authority.

## 8. Collections and Discovery (DM-8 — answers AQ-9)

```text
DM-8  Collection-derived visibility interacts with discovery as
      an OPTIONAL ACCELERATOR, never a MANDATORY BOUNDARY:

      - F:9.6 (governing F:9 baseline): collections are optional
        accelerators for discovery, never mandatory boundaries.
      - ADR-0125 D-9 (ratified): VISIBILITY, not collection
        existence, defines reachability.
      - F8-D7 (ACCEPTED): collections operate as a pre-
        understanding/discovery filter — retained as DM-1
        Step 2, optional by the above.
      - F:9 §18: discovery must operate DIRECTLY against the
        fabric; the fabric is always a valid discovery source
        with or without collections.
      - Collection discovery (discovering collections themselves)
        is a REGISTRY CONCERN (F8-D9, ACCEPTED) — routed to
        :12:4 Registry Architecture Review as a mandatory
        handoff item.
      - The collection-model §9 strong reading ("only access
        artefacts visible through Collections") is NOT ADOPTED:
        it is a candidate-grade draft superseded by the ratified
        ADR-0125/ADR-0126 posture and the knowledge-foundations
        Addendum C §C-R1 supersession chain (consumed at
        :12:2 SL-5). The governing rule is ADR-0125 D-9.
```

**Authority statement:** collections carry no authority; visibility flows from governance evaluation, not from collection existence. Authority does not live in collections (consistent with :12:2 SL-3).

## 9. Discovery-Time Access Control — IA Alignment Observation (DM-9)

```text
DM-9  Observation (not a :12:3 gap): the candidate-grade IA
      estate records NO discovery-time access-control mechanism
      (IA-04), while the ratified visibility model (ADR-0133)
      already governs discovery-time admission through the
      governance filter.

      The ratified posture governs; the IA contracts are
      candidate grade and remain subordinate. The observation is
      recorded as an ALIGNMENT item for F:13 conformance work —
      the implementation contracts must be brought into
      conformance with the ratified governance-first chain.

      This is NOT an authority gap: the governance filter is
      ratified and governing (DM-1 Step 1).
```

**Authority statement:** where authority does not live: in the IA contracts' current silence. Where authority does live: in authority domains via recorded acts, expressed at the discovery plane through the ratified governance filter.

## 10. Cross-Fabric Discovery (DM-10)

```text
DM-10 Cross-fabric discovery occurs ONLY via Exchange (ADR-0130,
      ratified):

      - Participation is determined at the LATTICE level, never
        the node level; nodes never join an exchange
        relationship (ADR-0130 XB rules).
      - Distribution is WITHIN-lattice; federation is CROSS-
        lattice (ADR-0130 D-8) — the two are distinct subjects.
      - Exchange carries provenance (DM-7); connectivity never
        implies an exchange relationship, and an exchange
        relationship never automatically grants visibility
        (ADR-0130 D-1).
      - No federation semantics are determined by :12:3.
        Federation routes to :12:6; mesh routes to :12:7 —
        consistent with DT-6 (single-authority-domain reduction
        doctrine) and DT-8 (:12:1).
```

**Authority statement (TR-10):** where authority does not live: in exchange connectivity, discovery reach or provenance chains. Where authority does live: in authority domains via recorded acts; participation and visibility grants remain recorded governance decisions, never network effects.

---

## 11. Inputs Consumed and Grade Notes

- **Ratified (governing):** ADR-0129 (single logical fabric; visibility fail-closed per node), ADR-0130 (exchange model; XB-1..XB-6; D-1/D-5/D-8), ADR-0133 (visibility model; Det.7; ACA-10 D-5/D-6), ADR-0152 (D-A..D-K incl. D-J handoff; Fabric Scope Clarification).
- **Governing prior-estate baselines:** discovery-model.md F:9 (pipeline; Discovery Scope F:9.2; F:9.6 optional accelerators; §18 direct-against-fabric), collection-model.md F:8 (F8-D7, F8-D9 ACCEPTED), knowledge-foundations.md Addendum C §C-R1 (supersession chain), ADR-0125 D-9.
- **Candidate-grade (consumed, not doctrine):** IA-03, IA-04 (discovery-language candidates; O1/O2/O3 route to discovery-language work — untouched), knowledge-exchange-model.md F:11 (§5 independent addressability; §9 no-runtime-remote-dependencies; F11-FC12 RegistryHub federation deferred pending F:12 — recorded as a :12:4/:12:6 input, untouched here).
- **Governing instruments:** DT-1..DT-7, N-1/N-2/N-5, TD-1..TD-7R, TR-4/TR-10/TR-13, C-6 (via d1 AM-7), AD-12-2-R9.

## 12. TR-13 Digest-Depth Statement

Per FL-C-1 (digest-depth limitation, carried obligation TR-13): this record's evidence base was reviewed at full-record grade for the ratified ADRs and the governing prior-estate baselines cited above; candidate-grade items were reviewed at full-record grade where cited. Digest enumerations appearing anywhere in the programme record are lossy summaries and are never authoritative evidence. No determination in this record relies on digest content.
