# Output 4 — ECOS-F ADR Authoring Backlog

Recommended order for formal ADR authoring, honouring the commissioned priority (Ontology → Knowledge Model → Relationship Model → Understanding Model → Governance → Collections → Discovery → Distributed Fabric → Knowledge Exchange → Operational Model) while respecting the dependency graph in Output 3. Candidate numbers were pre-allocated in this order; authoring proceeds through ten waves.

## Authoring Order

| # | ADR | Concern | Priority slot | Dependencies (see Output 3) | Notes |
|---|---|---|---|---|---|
| 1 | **CAND-0115** Knowledge Ontology and Stewardship Foundations | Ontology | Ontology | None (root) | Authors first. Establishes all vocabulary, artefact classes and stewardship boundaries every later ADR consumes. |
| 2 | **CAND-0117** Knowledge Assertion Model | Knowledge | Knowledge Model | 0115; alignment with 0119/0122/0126 | Authors the assertion structure and self-containment invariants; linkage/interpretation fields are authored against ontology vocabulary and refined by upstream-refining ADRs. |
| 3 | **CAND-0118** Fact Status and Behaviour Profiles | Knowledge | Knowledge Model | 0117, 0126 | Pairs with 0117; the F1-OQ3 status-assignment governance is resolved within this ADR, consuming the 0126 governance model's acceptance concepts. |
| 4 | **CAND-0119** Relationship Model (Synaptic) | Relationships | Relationship Model | 0117, 0122 (alignment), 0126 | The stewardship split, lifecycle, polymorphic participants and candidate pipeline. Open areas A.1–A.2, A.4–A.7, A.9 resolved within (A.3 vocabulary governance resolves within CAND-0120; the A.1/F3-FC1 governance framework is deferred to the future GOV-programme set). |
| 5 | **CAND-0120** Layered Relationship Vocabulary | Relationships | Relationship Model | 0119, 0122, 0126 | Small; author immediately after 0119. |
| 6 | **CAND-0122** Perspective and Lens Registry Model | Understanding | Understanding Model | 0115, 0126, RegistryHub artefact model | First of the understanding cluster; establishes the registry-artefact pattern Understanding Strategies later reuse. |
| 7 | **CAND-0123** Engram Model | Understanding | Understanding Model | 0117, 0119, 0122, 0126 | Co-author with 0124 — engrams and the understanding process mutually reference (outputs/inputs). |
| 8 | **CAND-0124** Understanding Model | Understanding | Understanding Model | 0122, 0123, 0126 | Co-author with 0123; establishes the Understanding Input contract that Discovery (0130) consumes. |
| 9 | **CAND-0126** Governance Stewardship Model | Governance | Governance | 0115 (consumed by 0117/0119/0123/0124) | Ratify at this position; begin scope drafting during the foundational wave (see sequencing note below). Formal governance mechanisms stay with the future GOV-programme set. |
| 10 | **CAND-0128** Collection Model | Collections | Collections | 0117, 0119, 0123, 0126 | F8-OQ1/OQ4/OQ5 resolved within. Subscription-as-interest settled here; eventing deferred to the optional eventing ADR. |
| 11 | **CAND-0130** Discovery Model and Boundary | Discovery | Discovery | 0128, 0124, 0126 | Fixes the Pathfinder boundary and the Understanding Input contract consumption. |
| 12 | **CAND-0131** Discovery Context Model | Discovery | Discovery | 0130, 0126 | Sessions, activation states, trees, snapshots, pruning — one state-machine decision. |
| 13 | **CAND-0132** Discovery Ranking Strategy Model | Discovery | Discovery | 0130, 0117/0119/0123/0128 metadata | Smallest of the discovery set; pluggable strategy principle. |
| 14 | **CAND-0134** Distributed Discovery Model | Discovery | Discovery | 0126, 0127, 0128 | Authored, reviewed, remediated — READY. Claims F9-FC4 (Distributed Discovery Execution); F:10 consumed by reference with an explicit dependency on DF-A. Identity reconciled per the Register Reconciliation Act 2026-01. |
| 15 | **CAND-0135** Federated Discovery Exchange Model | Discovery | Discovery | 0126, 0127, 0128 | Authored, reviewed, remediated — READY. Claims the F9-FC3 exchange portion; delivery portion routed to 0144. Identity reconciled per the Register Reconciliation Act 2026-01. |
| 16 | **CAND-0136** Discovery Analytics Model | Discovery | Discovery | 0126, 0127, 0128 | Authored, reviewed, remediated — READY. Claims and resolves F9-FC5 (Discovery Analytics), removing its unowned status. Identity reconciled per the Register Reconciliation Act 2026-01. |
| 17 | **CAND-0137** Mesh Re-Evaluation and Contradiction Model | Discovery | Discovery | 0119, 0123, 0126, 0127, 0128, 0134, 0135 | **Next commission** (Register Reconciliation Act 2026-01, Determination 8). Reconciliation-of-understanding pipeline and outcome taxonomy. |
| 18 | **CAND-0139** Knowledge Exchange Modes and Agreements | Knowledge Exchange | Knowledge Exchange | 0126, 0128, 0137 | Five modes, agreements, subscription semantics, provenance final position. |
| 19 | **CAND-0140** Federation Trust and Governance Alignment | Knowledge Exchange | Knowledge Exchange | 0139, 0126 | Alignment levels 0–3 and the trust scale. |
| 20 | **CAND-0141** Bridge Lattice Pattern | Knowledge Exchange | Knowledge Exchange | 0139, 0140 | Preferred cross-organisational pattern; ownership model (F11-OQ6) resolved within. |
| 21 | **CAND-0143** Knowledge Lifecycle and Storage Tiering | Operations | Operational Model | 0126, 0117, 0123 | F:12 final positions. F12-OQ3 (dark-tier retention) resolved within. |
| 22 | **CAND-0144** Preservation, Snapshot, Backup and Recovery | Operations | Operational Model | 0143, 0139 | Persistence tiers, layered snapshots, archives, ordered recovery — F:12 final positions. |
| 23 | **CAND-0145** Operational Governance and Knowledge Health | Operations | Operational Model | 0143, 0126 | Knowledge-health metrics and AI-assisted lifecycle authorisation gates. |

## Optional Track (opportunistic scheduling)

| ADR | When to slot |
|---|---|
| CAND-0116 Declaration/Storage/Execution Independence | Any time after 0115; useful before collection/registry ADRs to fix declaration-surface boundaries. |
| CAND-0121 Relationship Storage Representation and Aggregates | After 0119; the materialisation decision (F3-OQ10) benefits from 0143/0144 persistence treatment, so late-wave 10 is also viable. |
| Chord Knowledge Representation | After 0116 and the artefact-family ADRs it would cover. |
| Collection Subscription and Eventing | After 0128 and 0139 (pair the event taxonomies). |
| RegistryHub Shared Ecosystem Fabric | After 0122/0124 establish the cross-fabric registry artefact classes. |
| Governance Framework Implementation Form | After 0126 ratification (F7-FC2 decision). |

## Wave Summary

```text
Wave 1 — Foundations          CAND-0115                       ratified as ADR-0115
Wave 2 — Knowledge            CAND-0117, 0118                 ratified as ADR-0116/0117
Wave 3 — Relationships        CAND-0119, 0120 (+ optional 0121)   ratified as ADR-0118/0119/0120
Wave 4 — Understanding        CAND-0122, 0123+0124            ratified as ADR-0121/0122/0123
Wave 5 — Governance           CAND-0126                       ratified as ADR-0124
Wave 6 — Collections          CAND-0128                       ratified as ADR-0125
Wave 7 — Discovery            CAND-0130, 0131, 0132           ratified as ADR-0126/0127/0128
Wave 8 Phase 1 — Discovery    CAND-0134, 0135, 0136           authored, reviewed, remediated — READY

WAVE AUTHORING RETIRED (Register Reconciliation Act 2026-01, Determination 7).
Future authoring proceeds by single-candidate commissioning:
commission → author → quality review → remediation → readiness →
disposition → ratification → next commission.

Next commission after Wave 8 Phase 1 ratifications: CAND-0137 (ratified as ADR-0132). CAND-0134/0135/0136 ratified as ADR-0129/0130/0131.
```

## Architecture Completion Phase Status (Register Reconciliation Act 2026-11)

Recorded 2026-11-13 (WP-01, WP-10). The Post-ADR-0138 Architecture
Completion Phase proceeded by serial single-candidate commissioning
through six completed stages:

```text
Stage 1  ADR-0139 Relationship Storage, Representation and Aggregates   ACTIVE
Stage 2  ADR-0140 Canonical Lattice Object Schema                       ACTIVE
Stage 3  ADR-0141 Governance Framework Implementation Form              ACTIVE
Stage 4  ADR-0142 Distributed Fabric Foundations (DF-A)                 ACTIVE
Stage 5  ADR-0143 Node And Mesh Membership Model (DF-B)                 ACTIVE
Stage 6  ADR-0144 Placement Policy Framework (DF-C)                     ACTIVE
```

WP-10 register observation: the Distributed Fabric Doctrine Sequence
(ADR-0142 Distributed Fabric Foundations → ADR-0143 Node And Mesh
Membership Model → ADR-0144 Placement Policy Framework) is COMPLETE.
This is a status recording; it creates no new authority. The displaced
DF-A/DF-B/DF-C concerns are promoted (see
`ECOS-F-01-adr-candidate-register.md`, Register Reconciliation Act
2026-11 section). The Canonical Contract Register is initiated at
`canonical-contract-register.md` (field-level production remains
ADR-0140 Follow-On F-4). No successor activity is authorised by this
recording; F10-OQ8, F10-FC1…FC11 and all other preserved concerns
stand where their owning records leave them.

## Sequencing Notes

1. **Governance scope starts early, ratifies mid-sequence.** CAND-0126 is consumed by Waves 2–4 yet sits at Wave 5 per the commissioned priority. Resolution: during Waves 2–4, authors consume the 0126 *stewardship concepts* (admissibility vs acceptance, candidate flow, authority roles) as established by the ontology and F:7's findings; 0126 is then ratified at Wave 5 with full detail. Consumers are reviewed against the ratified ADR before closure. This matches the corpus: F:7 records the framework's scope as settled findings, with only formal mechanisms deferred.
2. **0123/0124 are a co-authored pair.** The engram model and understanding model mutually reference each other (engrams as understanding outputs and inputs); author them together after 0122, ratifying 0123 first to keep the numbering order meaningful.
3. **Blocking vs alignment dependencies.** Dependencies marked *alignment* in Output 3 do not force reordering — the ontology (0115) already fixes the vocabulary every ADR authors against. Only the tier structure in Output 3 §1 (Blocking column) constrains sequence, and the wave plan above satisfies it.
4. **Futures are not scheduled.** Every Future-Concern entry (GOV formal models, federated reasoning, persona/scena integration, etc.) awaits its recorded trigger; they receive candidate numbers at draft time, next free after CAND-0145.
5. **Numbering re-confirmation.** All candidate numbers are working reservations; at draft time each is re-confirmed against `docs/adr/` per the candidate-area numbering discipline (CM-1), since no formal ADR is being authored in this exercise.
6. **Register Reconciliation Act 2026-01 (supersedes the wave plan).** CAND-0134/0135/0136 are Discovery-family candidates (Wave 8 Phase 1, READY); the former Group DF concerns are displaced to DF-A/DF-B/DF-C as uncommissioned independent work with all attached F10-OQ items Unassigned (Determination 4). Wave authoring is retired in favour of serial single-candidate commissioning (Determination 7); the next commission is CAND-0137 (Determination 8), with no commissioning dependency on DF-A/DF-B/DF-C. The Exchange and Operations rows above remain the standing order for their candidates, to be commissioned serially under Determination 7.

## Definition of Done for the Backlog

The backlog is exhausted when all 23 numbered candidates have been drafted, quality-assessed (Q-01–Q-10), and ratified or dispositioned, and each optional/future candidate has either been taken up or re-affirmed as deferred with a recorded trigger. This extraction exercise does not author any of them.
