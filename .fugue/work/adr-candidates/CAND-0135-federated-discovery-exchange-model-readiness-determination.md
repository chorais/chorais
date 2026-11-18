# CAND-0135 Readiness Determination — Federated Discovery Exchange Model

**Candidate:** CAND-0135 — Federated Discovery Exchange Model
(`.fugue/work/adr-candidates/CAND-0135-federated-discovery-exchange-model.md`)
**Determination date:** 2026-11-12
**Determining role:** Readiness Authority Review (ECOS-F method)
**Path used:** Path A — quality only. **No DECOR Assessment Present.**
**Commissioning basis:** CAND-0135 Readiness Determination Commission
(authority act, 2026-11-12) under the serial commissioning process
established by Register Reconciliation Act 2026-01 and exercised
through ADR-0129.

## Inputs Consumed

```text
Candidate             .fugue/work/adr-candidates/
                      CAND-0135-federated-discovery-exchange-model.md
                      (read in full; 10 determinations, 11-section
                      canonical structure; F9-FC3 exchange portion
                      claimed and resolved; XB-1…XB-6 boundary rules;
                      NQ1–NQ4 routed concerns; register divergence
                      recorded)

Quality Review        .fugue/work/adr-candidates/
                      CAND-0135-federated-discovery-exchange-model-
                      quality-review.md
                      (45/50 PASS; DR-01 PASS; no anti-pattern
                      instances AP-01…AP-10; no Critical findings; no
                      Major findings; five Minor findings F-1…F-5,
                      all remediable at authoring and all remediated
                      author-side with the remediation record
                      appended to the sidecar; no outstanding
                      remediation; Observations O-1…O-4 recorded;
                      effective recommendation READY)

Remediation Record    appended to the quality sidecar (2026-11-11):
                      F-1 XB-2 intersection/never-union re-grounding;
                      F-2 F:11 standing stated unratified-by-reference;
                      F-3 venue supersession recorded explicitly in
                      Determination 10; F-4 five citation
                      mis-attributions corrected; F-5 two
                      cross-reference fixes. All five verified as
                      landed in the candidate text during this review

Register Reconciliation
                      Register Reconciliation Act 2026-01 (ECOS-F
                      Architecture Authority) — CAND-0135 recorded in
                      the Discovery architecture track (READY,
                      projected ADR-0130); former Group DF entry
                      displaced to DF-B (Node and Mesh Membership
                      Model) as an uncommissioned Recommissioned
                      Concern; attached F10-OQ items returned
                      Unassigned (Determination 4); dependency graph
                      reconciled; wave authoring retired

Ratified baseline     docs/adr/ADR-0115 … ADR-0129 (consumed by
                      reference; ADR-0129 treated as ratified
                      doctrine per the commissioning direction and
                      its Determination 10 contract consumed — this
                      ADR composes with ADR-0129's intra-fabric
                      partition, construction, visibility and context
                      models and owns the cross-fabric layer above
                      them; boundary paragraphs of ADR-0126/0127/0128
                      spot-verified against the candidate's
                      consumption claims, per quality-review
                      Observation O-1)

Source references     F:9 (discovery-model.md — F9-FC3 verbatim;
                      F:9.5 traversal; F:9.7 understanding) and
                      F:11 (knowledge-exchange-model.md — §8/F:11.6
                      governance-controlled cross-lattice discovery;
                      §12/F:11.10 exchange never bypasses validation;
                      §14/F:11.19–11.20 five exchange modes; §17/F:11.27–11.28
                      provenance preservation; F:11 remains unratified
                      corpus consumed by reference)
```

## Readiness Findings

### RD-01 Architectural Integrity

**VERIFIED — PASS.** Discovery Exchange preserves every ratified
identity without redefinition:

```text
Discovery Identity    exchange is not a new Discovery type; the
                      canonical pipeline Governance Filter → Collection
                      Filter → Discovery Execution → Candidate Set →
                      Understanding Input is consumed unchanged, with
                      exchange composed as cross-boundary Discovery
                      Execution under XB-1…XB-4 — never a new pipeline
                      stage (OC-1/OC-4 rejected; AR-1/AR-4)
Governance Identity   governance authority is consumed at every
                      boundary and never acquired, delegated or
                      federated away (Determination 6; Authority
                      Fabric unchanged)
Collection Identity   Collection = Scope And Purpose with Membership
                      ≠ Ownership consumed; F:11.14 (collection
                      visibility does not imply artefact visibility)
                      consumed (Determination 4)
Context Identity      Discovery Context = Accumulated Discovery State
                      consumed unchanged; the reserved Mesh snapshot
                      Visibility Class is NOT activated
                      (CAND-0135-NQ2, Determination 4/10)
Ranking Identity      Ranking = Ordering Discipline Over Candidate
                      Sets applied unchanged over merged sets; remote
                      provenance read through the nine ratified
                      surfaces — no tenth surface (XB-5)
Knowledge Identity    assertions are self-contained canonical
                      knowledge; exchange moves references and
                      provenance, never copies, mutates or
                      re-canonicalises artefacts (ADR-0116 unchanged;
                      F:11.10 inherited)
```

ADR-0129's ratified doctrine is consumed as the intra-fabric
foundation: nothing herein extends any ADR-0129 semantic across a
fabric boundary; the cross-fabric layer is owned by this candidate
exactly as ADR-0129 Determination 10 routed it. No boundary breach.

### RD-02 Concern Closure

**VERIFIED — PASS.** F9-FC3 is correctly claimed and resolved for the
authorised exchange scope:

```text
Multiple Lattices        resolved at the discovery layer — independent
                         Knowledge Fabrics joined by explicit exchange
                         relationships; fabric-identity semantics
                         consumed by reference from CAND-0139 and the
                         Distributed Fabric Foundations ADR
Federated Discovery      resolved — Determinations 1–7 (exchange
                         identity, requests, responses, visibility,
                         provenance, trust, recovery)
Cross-Lattice Traversal  resolved by composition — each traversal step
                         crossing a boundary is an exchange event;
                         F:9.5 traversal discipline extended, not
                         redefined; deep-traversal bounds recorded as
                         CAND-0135-NQ3
```

The delivery remainder is correctly routed: cross-lattice subscription
and federated delivery are routed to CAND-0144 by the Wave 8
Commissioning Plan, with ADR-0128 recorded as deferring the delivery
portion without naming a venue (F-4(c) remediation verified) and no
successor permitted to assume the delivery portion resolved herein.
The superseded ADR-0126 provisional venue (Wave 9 exchange foundations)
is recorded as explicitly superseded by the commission (F-3
remediation verified) — no silent supersession.

### RD-03 Exchange Correctness

**VERIFIED — PASS.** Ratification suitability verified for:

```text
Discovery Exchange Identity   independent-fabric discovery boundary
                              relationship, not a fabric, capability,
                              pipeline stage or discovery type (D-1)
Exchange Requests             governance-first composition under
                              source and requester admissibility (D-2)
Exchange Responses            provenance-extending, never
                              acceptance-bearing (D-3)
Double-Boundary Evaluation    intersection of the two admissibility
                              decisions under the XB-4 double
                              filter-stage narrowing discipline (XB-2,
                              remediated)
Intersection Admission        no visibility union across the boundary;
                              per-fabric evaluation only (XB-2)
Source-Enforced Visibility    remote execution runs under source
                              governance first, fail-closed (XB-1)
Fail-Closed Denial            denial at either boundary fails closed
                              and is recorded content-free at the
                              denying boundary (XB-3)
```

### RD-04 Provenance Discipline

**VERIFIED — PASS.** The five ratified provenance classes (Match
Basis, Scope Basis, Traversal Path, Filter Trail, Ranking Selection)
are preserved unchanged; exchange provenance operates as subclass
discipline WITHIN the ratified classes (Determination 5), never as a
new class. No silent sixth class exists. CAND-0135-NQ1 (whether a
sixth first-class class is ever required) is dispositioned without
architectural leakage: routed to an explicit ADR-0126 amendment
decision, owned by the ECOS-F Architecture Authority, with no
successor permitted to assume a sixth class exists.

### RD-05 Trust And Governance

**VERIFIED — PASS.** Corpus-consistent:

```text
Per-Fabric Trust          trust evaluated per fabric under
                          Determination 6; governance-alignment levels
                          and the F:11 trust scale consumed as
                          unratified source doctrine (F-2 remediation
                          verified)
No Trust Transfer         trust never travels as a credential;
                          provenance is preserved and extended, never
                          replaced (F:11.8/F:11.10 posture consumed)
No Acceptance Transfer    source-side confidence and governance
                          classification travel as provenance, never
                          as local acceptance (Determination 6;
                          ADR-0122 acceptance boundary unchanged)
No Authority Transfer     visibility and governance authority consumed
                          at every boundary, never federated away
                          (Determination 6; ADR-0124 unchanged)
Local Re-Evaluation       imported/exchanged knowledge participates in
Participation             local re-evaluation per F:11.10 — exchange
                          never bypasses validation — bound at three
                          explicit points and handed to CAND-0137 as
                          its contract (Determination 9)
```

### RD-06 Exchange Boundary Safety

**VERIFIED — PASS.** All five prohibitions hold:

```text
No Visibility Union          XB-2 — per-fabric evaluation, never
                             unioned across the boundary
No Governance Federation     Determination 6 — authority consumed,
                             never delegated or federated
No Pipeline Extension        Determination 2 — exchange composes with
                             Discovery Execution; no stage added or
                             reordered
No Discovery-Type Expansion  Determination 1 — exchange is not a
                             discovery type or subclass
No Knowledge Mutation        references and provenance only; ADR-0116
                             canonicality unchanged
```

The XB-1…XB-6 rules are sufficient and internally coherent: XB-1
(source governance first) grounds XB-2's intersection; XB-3 grounds
the fail-closed denial surface; XB-4 preserves monotonic narrowing
across the boundary; XB-5 binds ranking doctrine over merged sets;
XB-6 binds requester-class admissibility so discovery cannot
self-authorise locally or remotely. The five prohibited alternatives
(AR-1…AR-5) are each rejected on specific ratified-doctrine grounds.

### RD-07 Quality Gate

**VERIFIED — PASS.** Quality review outcome: 45/50 PASS; DR-01 PASS;
no Critical findings; no Major findings; five Minor findings (F-1…F-5)
— all remediated during authoring with the remediation record appended
to the sidecar; no outstanding remediation; effective recommendation
READY. This review verified each remediation landed in the candidate
text (XB-2 re-grounding; F:11 standing at the Context narrative and
Determination 5; the venue-supersession note in Determination 10; the
F-4 citation corrections; the F-5 cross-reference fixes). No
unresolved matter remains.

### RD-08 Successor Sufficiency

**VERIFIED — PASS.** Determination 9 provides contract-grade
consumption obligations for all commissioned successors:

```text
CAND-0137   exchange responses carry provenance, never acceptance;
            re-evaluation taxonomy and contradiction-as-relationship
            remain CAND-0137's; re-evaluation events never novelty or
            popularity events
CAND-0143   persistence and tiering treatment for exchange records,
            lineage integrity at rest
CAND-0144   federated delivery and notification mechanics (the routed
            F9-FC3 delivery remainder); retry/resume/back-off;
            unavailability signalling; cross-lattice subscription
            delivery behind this ADR's exchange contract; volume
            governance — with the ADR-0128 O-3 flag and the
            exchange-boundary extension of the ADR-0128 V-discipline
            (quality Observation O-3) to be acknowledged in the
            CAND-0144 commissioning direction
CAND-0139   agreement artefact classes, provenance exchange
            boundaries (F11-OQ2), visibility policy mechanics;
            consumed read-only
CAND-0140   trust scoring/evolution and governance-mapping
            representation (F11-OQ1, F11-OQ8); consumed read-only
```

F11-OQ ownership is recorded: F11-OQ1 and F11-OQ8 → CAND-0140;
F11-OQ2 → CAND-0139/0140 (this ADR fixes the floor and minimisation
discipline without deciding their rules); F11-OQ3, F11-OQ4, F11-OQ5
and F11-OQ7 → CAND-0139. NQ ownership is recorded: NQ1 → Authority
amendment decision; NQ2 → Authority (ADR-0127 amendment, policy side
possibly with CAND-0139); NQ3 and NQ4 → deferred without an owner
until explicitly claimed. Delivery routing is explicit (CAND-0144).

Editorial note (non-blocking): the CAND-0143 successor contract uses
the register title "Knowledge Lifecycle and Storage Tiering", while
the Wave 8 Commissioning Plan labelled CAND-0143 "Persistence and
Recovery Model". The candidate correctly followed the register, whose
title is authoritative under serial commissioning; the persistence and
recovery required outcomes map onto the labelled scope. Reconciliation
is a matter for the CAND-0143 commission itself. No readiness impact.

### RD-09 Register Integrity

**VERIFIED — PASS.** Register Reconciliation Act 2026-01 fully
resolved all five drift classes for this candidate:

```text
Candidate Identity Drift      CAND-0135 recorded in the Discovery
                              architecture track, READY, projected
                              ADR-0130 (ECOS-F-01)
Group DF Re-Title Drift       former entry displaced to DF-B (Node and
                              Mesh Membership Model) as an
                              uncommissioned Recommissioned Concern
F10-OQ Ownership Drift        attached F10-OQ items returned Unassigned
                              (Act Determination 4; DF-B entry records
                              F10-OQ2 and F10-OQ7 Unassigned; no
                              ownership transfers automatically)
Dependency Drift              ECOS-F-03 reconciled: ADR-0126 →
                              CAND-0134/0135/0136; CAND-0135 →
                              CAND-0137; historical Group DF chain
                              recorded as superseded
Cluster Drift                 Discovery family membership recorded
                              (ECOS-F-02 cluster reconciliation)
```

The candidate's pre-reconciliation internal references (the Status
reconciliation paragraph, Determination 10's F9-FC4/F10-OQ orphaning
notes and CAND-0135-RC1) are discharged by the Act; recording their
completion in the candidate text is a promotion-time editorial
application of record, not an architectural change.

### RD-10 Ratification Suitability

**VERIFIED — SUITABLE.** The candidate is suitable for Category C
acceptance, ratification and promotion. The architectural decision —
boundary-composed exchange with source-enforced visibility,
intersection admission, provenance subclass discipline within the five
ratified classes, per-fabric trust and fail-closed degradation — is
sound, corpus-consistent and disposition-complete. Promotion target
verified: ADR-0129 is the highest ratified corpus identifier; the next
free identifier is ADR-0130.

## Readiness Summary

```text
Architectural Integrity        PASS
Concern Closure (F9-FC3)       PASS
Exchange Correctness           PASS
Provenance Discipline          PASS
Trust And Governance           PASS
Exchange Boundary Safety       PASS
Quality Gate                   PASS
Successor Sufficiency          PASS
Register Integrity             PASS
Ratification Suitability       SUITABLE
```

The candidate demonstrates architectural completeness, quality
sufficiency, corpus consistency and disposition readiness. No Critical
findings remain. No Major findings remain. No outstanding remediation
remains. No register reconciliation dependency remains.

## Determination

**READINESS STATUS: READY.**

The candidate is hereby advanced to the next lifecycle stage —
**Authority Disposition** — and may now be considered for ratification
and promotion as **ADR-0130 — Federated Discovery Exchange Model**,
subject to external authority and the established corpus-numbering
policy.

Carried observations for successor commissions (non-blocking):
O-3's exchange-boundary extension of the ADR-0128 delivery-time
visibility discipline and the ADR-0128 O-3 volume-governance flag
shall be acknowledged in the CAND-0144 commissioning direction; O-2's
duplicate F:11.14 locator caution shall be observed by CAND-0139
(section-qualified citations); O-4's sibling-consistency verification
is recorded as corpus evidence.

Readiness determination is complete. Authority disposition remains the
next stage's responsibility.
