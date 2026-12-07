# WS-E-1-D5 — Handler Contract Registry

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 (COMMISSIONED) §4, deliverable D5 -->
<!-- Checklist: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 ADDENDUM-01 §2 (D5) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Milestone:** WS-E-1 Signal Family Contracts
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance
- **Realisation:** `lattice/internal/stimulus/family/handler.go` (`HandlerClass`, `RL1MinimumIdentifiers`, `HandlerContract`, `ContractDispatcher`, `validateContractRegistration`) · fixture set `productionContracts()` in `family_test.go`
- **Architectural basis:** WS-E-SR-D4 §1 HR-1..HR-8 (amended, adopted); RETENTION-DISPOSITION-01 §§3, 5, 6 (adopted); ADDENDUM-01 §9 D4 (HR-8 Escalation Discipline, DEAD-LETTER handler adopted)

---

## 1. Handler classes

| Class | Signature intent | Families served (D4 §2 derivation) |
|---|---|---|
| `Observer` | Observe and carry — telemetry, evidence carriage | F-1, F-2 (carriage), F-4 (decay/relationship), F-5 (traces), F-7 |
| `Router` | Closed-set routing under SCR-9-2-style handling | F-3, F-5, F-8 |
| `CandidateProducer` | Emit governed candidates — proposals only | F-2, F-3, F-4 |
| `GovernanceNotifier` | Record governance acts and lifecycle records; audit-only | F-3 (records), F-6 |
| `DeadLetter` | Explicit failure sink — unroutable signals never vanish | F-3 (failure sink), F-5 |

A handler classifies into exactly one class; multi-role handlers compose (HM-1) rather than conflate. `ParseHandlerClass` refuses unknown classes (ET-1, WS-E-1-D5).

## 2. Handler contracts of record (production fixture set)

The WS-E-SR-D4 §3 candidate production handler set, expressed as contracts. All register cleanly (RAT-E1-G5); conformance is enforced structurally at `ContractDispatcher.Register`.

| Contract | Class | Families | Types consumed | Outcome class | Durable | Replay requirement |
|---|---|---|---|---|---|---|
| `USAGE-RECORDER` | Observer | F-1 | KnowledgeAccessed, KnowledgeUtilised | Observational | no | NONE |
| `UNDERSTANDING-OBSERVER` | Observer | F-2 | UnderstandingStarted/Completed/Failed, DerivedAssertionProduced | Observational | no | NONE |
| `DISSONANCE-CANDIDATE` | CandidateProducer | F-2, F-4 | DissonanceDetected, EvidenceContradicted | Candidate | yes (RL-1 full) | AUTHORITATIVE |
| `LIFECYCLE-GOVERNANCE-NOTIFIER` | GovernanceNotifier | F-3 | *(none — F-3 untyped at WS-E-1)* | Governed | yes (RL-1 full) | AUTHORITATIVE |
| `LIFECYCLE-CANDIDATE` | CandidateProducer | F-3 | *(none)* | Candidate | yes (RL-1 full) | AUTHORITATIVE |
| `LIFECYCLE-FAILURE-SINK` | DeadLetter | F-3 | *(none)* | Operational | no | NONE |
| `MATURITY-EVIDENCE` | Observer | F-4 | MaturityEvidenceObserved, KnowledgeStaleObserved | Observational | no | NONE |
| `RELATIONSHIP-OBSERVER` | Observer | F-4 | RelationshipEstablished/Changed/Decayed | Observational | no | NONE |
| `REEVAL-CANDIDATE` | CandidateProducer | F-4 | ConfidenceShifted | Candidate | yes (RL-1 full) | AUTHORITATIVE |
| `RUNTIME-TELEMETRY` | Observer | F-5 | HandlerDelivered | Observational | no | NONE |
| `DEAD-LETTER` | DeadLetter | F-5 | HandlerFailed, DispatchUnrouted | Operational | yes (RL-1 full) | HISTORICAL |
| `GOVERNANCE-OBSERVER` | GovernanceNotifier | F-6 | GovernanceActObserved, EngramPromotedObserved | Governed | yes (RL-1 full) | AUTHORITATIVE |
| `DISCOVERY-OBSERVER` | Observer | F-7 | DiscoveryAdmissionObserved, VisibilityChangeObserved | Observational | no | NONE |
| `REPLAY-AUDIT` | Router | F-8 | ReplayRequested, ReplayCompleted, ReplayOutcomeAssigned, AuditTrailRequested | Operational | yes (RL-1 full) | HISTORICAL |

Every family F-1..F-8 is served by at least one contract; every Required outcome class is reachable (F-3 all three via the lifecycle trio; F-4 Candidate via the two producers) — AC-E1-8, no silent outcome path. Contracts with no declared signal types (the F-3 trio) are **contract-only declarations** (nil handler binding is legal only where nothing can be routed); contracts with types bind a handler and exercise real WS-B-4 dispatch semantics unchanged (delivery, unrouted-as-explicit-outcome, CONC-2 — proven in RAT-E1-G5).

## 3. HR-1..HR-8 declaration map

| HR | Requirement | How declared / enforced |
|---|---|---|
| HR-1 | Closed handling — exactly one recorded, classified outcome or a typed failure; never silent | `ExplicitFailure` mandatory (RAT-E1-F5 refusal, ET-1 HR-1); outcome class mandatory and matrixed (AC-E1-4); unrouted delivery is an explicit outcome (WS-B-4 CONC-2) |
| HR-2 | Cloned immutable input | Surface guarantee (RAT-B4-3-17) — delegated unchanged; the contract layer adds no mutation path |
| HR-3 | Classified outcomes only, per family matrix | `OutcomeClass` ∈ Permitted of **every** served family (RAT-E1-F1 refusal, ET-1 AC-E1-1); unknown classes refused (RAT-E1-F4) |
| HR-4 | Mandatory lineage propagation | `DurableOutcomes` ⇒ `LineageFields` ⊇ RL-1 minimum `[SignalID, EventID, Subjects, Source]` (RAT-E1-F3 refusal, ET-1 RL-1) |
| HR-5 | Attribution preserved | `Attribution` mandatory non-empty on every contract (verification DOCUMENTATION_DEFECT otherwise); DP-ID-E carried unchanged where understanding-emitted |
| HR-6 | Idempotent replay | `ReplaySemantics` mandatory non-empty (HR-6); durable contracts declare collapse keys ("one candidate per (Subject, trigger-digest)", "duplicate evidence collapses on Subjects+EventID"); source discipline on REPLAY-AUDIT |
| HR-7 | Context honesty | Surface guarantee (CXL-1..3, SRP-3/CONC-1 bounded dispatcher) — delegated unchanged |
| HR-8 | Escalation discipline — never self-elevate outcome class; cross-family escalation by new Stimulus into the permitting family | `Escalation` mandatory non-empty on every contract; every fixture's escalation text declares the F-5 (or permitting-family) emission route; DEAD-LETTER disposition is a recorded operational act, resurrection by new stimulus |

## 4. Checklist disposition (ADDENDUM-01 §2, D5)

- [x] Handler Classes — Observer, Router, CandidateProducer, GovernanceNotifier, DeadLetter (§1)
- [x] HR-1..HR-8 all declared (§3)
- [x] Handler Outcome Class — every contract declares exactly one (§2; AC-E1-4)
- [x] Replay Requirements — every durable contract declares a floor-conformant guarantee (§2; RL-2)
- [x] Audit Requirements — durable contracts declare lineage-bearing audit semantics (HR-4/HR-6 declarations)
- [x] Escalation Rules — every contract declares HR-8 discipline (§3)

Acceptance:
- [x] AC-E1-4 satisfied — RAT-E1-G5 + RAT-E1-F4
- [x] AC-E1-5 satisfied — RAT-E1-G5 (outcome class legal in every served family; type routing resolvable; RAT-E1-F1 for the refusal path)
- [x] AC-E1-10 satisfied — RAT-E1-ConformanceReportDeterministic (double-run byte-identical findings)

*End of WS-E-1-D5.*
