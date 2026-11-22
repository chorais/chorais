# ECOS-F:P-01
# D-4 Remaining Work Breakdown Structure

## Status

Deliverable of ECOS-F:P-01. Planning record; creates no authority.

## Basis

Remaining work is derived from: residual risks R-1..R-7 and successor inputs
S-1..S-9 (ECOS-F:3 closure record); the outstanding-persistence register
OP-1..OP-16 (lattice `docs/providers/outstanding-persistence-capabilities.md`);
the part2 readiness decomposition (Tranche B/C/D staging); the ACA-08
pre-implementation reconciliation requirements; the recorded pause set; and
the D-1 capability inventory. Work items are classified per the commission:
domain model / behavioural / runtime / operational / platform / deferred.

---

## Domain Model Work (D)

| ID | Work item | Driven by | Notes |
|---|---|---|---|
| D-1 | Multi-class contract code generation — extend `classRegistry` beyond single FA-ASSERTION entry | R-2/S-2 | First multi-class generation cohort; exercises register dependency order |
| D-2 | Per-class types, validators, fixtures, tests for 41 derived classes | R-1/S-1 | In register dependency order; 411 fields / 255 invariants total |
| D-3 | Revision-envelope support across all generated validators (supported revisions [1..6]) | IC-4 compatibility chain | Persisted rev-1..6 records must remain conformant |
| D-4 | Typed-reference resolution among realised types | register typed_targets | Cross-class references; degradation not invalidation |
| D-5 | Enumeration surfaces (verbatim closed sets + recorded-not-enumerated posture) | register enums | F-F cohort deliberately open-postured |
| D-6 | Regeneration tooling hardening for scale | R-2 | Byte-stability must hold at 43-class generation |
| D-7 | Incorporate IC-2 naming review outcomes (FF-/FABRIC prefix collision; OBS-FF-1/FF-2) | S-8 | Governance-side review required before/with realisation |
| D-8 | Conformance corpus expansion to per-class fixtures | R-7/S-7 | Corpus scales with realised class population |

## Behavioural Work (B)

| ID | Work item | Driven by | Notes |
|---|---|---|---|
| B-1 | Layer-2 semantic-invariant evaluation engine | R-3/S-3 | Layer-1 stays structural (ADR-0140 D-5 posture change requires authority) |
| B-2 | Fact-status ladder behaviour (challenge/review/promotion/demotion) | ADR-0117 | Engines propose, governance decides |
| B-3 | Relationship lifecycle & acceptance-state behaviour | ADR-0118/0119/0120 | Synaptic-owned semantics |
| B-4 | Collection membership/boundary/split/merge behaviour | ADR-0125 | Collections are reference sets, not partitions |
| B-5 | Lifecycle state machines (F-C semantics realised) | ADR-0136 | Field-level semantics already derived |
| B-6 | Trust evaluation — fail-closed at use, event-bound, never cached | ADR-0134 D3–D4 | Hard behavioural invariant |
| B-7 | Visibility evaluation & propagation | ADR-0133 | Evaluation-at-access, no visibility-path caching (C-7) |
| B-8 | Discovery pipeline — canonical ordering, context composition, sessions | ADR-0126/0127 | Pathfinder semantics |
| B-9 | Ranking & selection behaviour | ADR-0128 | Recommendation/suggestion boundary separation |
| B-10 | Understanding execution — perspective/lens chains, working sets, replay | IA-05; ADR-0123 | **GATED: ADR-C01/ADR-C02 reconciliation required first** (ACA-08 O7); Event→Engram must not be a single stage |
| B-11 | Evolution / maturity / dissonance assessment behaviour | IA-07/IA-08 | **GATED: G-2 record-status grant before Evolution/Maturity/Dissonance artefacts persisted** (ACA-08 O7) |
| B-12 | Engram construction boundary (non-mutation of canonical knowledge) | IA-05-AC8/AC9 | Hard invariant |
| B-13 | Identity issuance | S-5/R-5 | Explicit non-goal today; requires its own authority act + design decision |

## Runtime Work (R)

| ID | Work item | Driven by | Notes |
|---|---|---|---|
| R-1 | Lattice platform binary | S-6/R-6 | `cmd/lattice` is a documented placeholder; binary requires realised capabilities |
| R-2 | Runtime registry projections (Record → Load → Projection → Execution) | PSU-006.6 | |
| R-3 | Stimulus surface | IA-06; FC-07 | Part2 places in Tranche C-era |
| R-4 | Event generation & distribution | PSU-002 | Part2 places in Tranche B |
| R-5 | Lifecycle scheduling / background processing | TA-R3 pause; part2 Tranche C | PAUSED until lift authority |
| R-6 | Mesh re-evaluation service | ADR-0132 | Fabric capability; depends on distribution work |
| R-7 | Distributed discovery execution | ADR-0129 | Depends on FABRIC/membership realisation |
| R-8 | Understanding provider framework | IA-05 §16; FC-03 | Provider ecosystem surface |

## Operational Work (O)

| ID | Work item | Driven by | Gate |
|---|---|---|---|
| O-1 | Extended repository surfaces: update, delete, enumeration/query, indexing, pagination | OP-1..OP-5 | None — un-paused |
| O-2 | Multi-record transactions | OP-6; PSU-002 | None recorded |
| O-3 | Optimistic concurrency | OP-7; PSU-002 | **IA-01 pause** |
| O-4 | Snapshot management, backup/restore | OP-8/OP-9 | **ADR-0137 pause** |
| O-5 | Replication | OP-10 | Fabric-era |
| O-6 | Sharding | OP-11; PSU-006.20 | **TA-01 D-7 pause** |
| O-7 | Externalised storage classes | OP-12 | None recorded |
| O-8 | Lifecycle management + record envelope | OP-13/OP-14; IC-4 | Record-envelope programme |
| O-9 | Collection & relationship persistence | OP-15/OP-16 | Unblocked by IC-1 discharge; realisation work |
| O-10 | Import/export (restore/replica/merge) | PSU-006.14 | None recorded |
| O-11 | Observation & health surfaces (F-E realisation + ADR-0138 metrics) | F-E | Depends discovery/lifecycle |
| O-12 | Operational scale model conformance | SU operational-model §5 | Targets recorded, not implemented |

## Platform Work (P)

| ID | Work item | Driven by | Gate |
|---|---|---|---|
| P-1 | CLI command surface on the platform binary | S-6 | Requires runtime capabilities |
| P-2 | Configuration model | platform-gap (feasibility §10) | None |
| P-3 | Core interface definition / error model ratification | PSU-001 Open Questions | Authority act required |
| P-4 | Authentication model + access control | PSU-004; PSU-001 | Authority act required; largest recorded platform gap |
| P-5 | Deployment forms + topology-invariance testing | PSU-001; C-2 | None |
| P-6 | Operations & observability stack | P-10 | Deferred selection |
| P-7 | Secrets / KMS | P-09 | Deferred |
| P-8 | Service contract model / external API surfaces | PSU-001 Open Question | Authority act required |
| P-9 | Query API/DSL external surface | IA-04 | Requires discovery engine |

## Deferred Work (X) — governed by owning authorities, not this programme

| ID | Item | Owning authority |
|---|---|---|
| X-1 | Federation/exchange agreement-artefact venue decision | F11-OQ2 (authority decision required) |
| X-2 | Formal governance models (admissibility, RBAC roles, escalation SLAs, policy profiles) | F7-OQ1..5 → GOV programme |
| X-3 | Governance automation | FC-04 |
| X-4 | Chord representation | F4-FC4 |
| X-5 | Paradigm concept | F4-OQ4 |
| X-6 | Understanding strategy set; future execution concerns | F6-OQ2; F6-FC1 |
| X-7 | AI orchestration platform (planning, orchestration, agent support, tool integration) | P-11 |
| X-8 | RegistryHub ownership model; large-scale fabric; lifecycle analytics; RegistryHub-as-shared-fabric | F10-OQ1/FC6/FC7/FC8 |
| X-9 | Vitality scoring & decay models | F12-FC2 |
| X-10 | Biological-analogue engram futures | F5-FC1 |
| X-11 | Knowledge corpus content | Own programme authority (beyond ECOS-F) |
| X-12 | Estate policy pack decision | FC-05 — required pre-implementation authority decision |
| X-13 | Registry Family Federation (ED-29) & Registry Identity/Addressability (ED-30) semantics | Future platform decision records |

## Governance-Side Items (non-implementation, must be scheduled)

```text
G-1  WP-08 disposition — authorised in Tranche A, never executed or
     dispositioned; needs explicit authority act
G-2  IC-2 review — OBS-2, OBS-FF-1, OBS-FF-2 routed to IC-2 (governance-side
     naming review); required before realisation proceeds past D-7
G-3  G-2 record-status grant (ACA-08) — required before Evolution/Maturity/
     Dissonance artefacts are persisted (gates B-11)
G-4  ADR-C01/ADR-C02 reconciliation — required before any Understanding/
     Engram surface is built (gates B-10)
G-5  ADR-C11/AR-02 degradation scoping — required before resolution-degradation
     behaviour is built (gates D-4/weak references)
G-6  ADR-C07 enhancement — required before Engram lifecycle surfaces (gates
     parts of B-11/R-2)
G-7  Layer-2 validation posture amendment (ADR-0140 D-5 interpretation) —
     authority act before B-1
G-8  Identity issuance authority decision — before B-13
```

## End Of D-4
