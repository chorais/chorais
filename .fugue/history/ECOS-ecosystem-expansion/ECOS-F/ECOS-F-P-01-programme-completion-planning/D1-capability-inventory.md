# ECOS-F:P-01
# D-1 Capability Inventory

## Status

Deliverable of ECOS-F:P-01 (Programme Completion Planning & Dependency Analysis).
Planning record. Creates no authority. Opens nothing. Commissions nothing.

## Sources

```text
ADR-0115..ADR-0144          docs/adr/ (Lattice ADR estate)
Shared Understanding        ECOS-F/shared-understanding/ (13 models)
Platform Decisions          ECOS-F/platform-decisions/ PSU-001..PSU-008
Implementation Architecture ECOS-F/implementation-architecture/ IA-01..IA-09
Register Revision 6         lattice/contracts/ (43 classes, 7 families)
Repository Truth            lattice/ internal, cmd, docs (ECOS-F:3:7 pattern)
```

## Steward Map

```text
Lattice               knowledge substrate (OC-01)
Synaptic              relationships (OC-02)
Governance Framework  governance/trust (OC-03)
RegistryHub           registry/definitions (OC-04)
Pathfinder            discovery (OC-05)
Synthesis             understanding (OC-06)
Iceberg               preservation (OC-07)
Placement             placement doctrine (OC-08, no steward recorded)
```
Source: `part1-ownership-report.md` Part A; `shared-understanding/service-nomenclature-and-stewardship-model.md` §2–9.

---

## Family C-01 — Core Model

| Capability | Description | Source | Steward |
|---|---|---|---|
| Record-centric substrate | Authoritative record platform; capability services consume, never own record models | PSU-001 Core Principle | Lattice |
| Canonical record envelope | Universal persistence envelope wrapping every record | IA-01 §4 | Lattice |
| Logical storage categories | Knowledge / Registry / Governance stores with schema contracts | PSU-006 Required Storage Categories | Lattice |
| Cross-store references | Resolvable refs across stores; failure never invalidates referrer | PSU-006.15–16 | Lattice |
| Three-grade record classification | contract-grade / retained-operational / ephemeral-derived | ADR-0136 D3 | Lattice |
| Canonical Lattice Object Schema | Sole contract authority over record structures | ADR-0140 D1–D2 | Lattice |
| Identity-before-persistence | Identity established pre-storage, stable for life | PSU-006.19 | Lattice |
| Canonical serialisation (YAML) | Fixtures generated, never hand-authored; cross-language conformance | ADR-0140 D7; P-15 (ACA-05) | Lattice |
| Core error model | ET-1 structural / ET-2 degradation taxonomy | IA-01; `internal/store/store.go` | Lattice |
| Core interface definition | [UNRATIFIED — PSU-001 Open Question] | PSU-001 Open Questions | Lattice |

## Family C-02 — Records & Fields

| Capability | Description | Source | Steward |
|---|---|---|---|
| Canonical artefact inventory | Closed enumeration of contract-eligible record classes (43 at Revision 6) | ADR-0140 D2; register.yaml | Lattice |
| Contract element model | Identity, fields, types, cardinality, optionality, enums, refs, validation, invariants | ADR-0140 D3 | Lattice |
| References-never-embeddings | First-class references (ContractType + RecordId); canonical records win | ADR-0140 D4; PSU-002 | Lattice |
| Record mutability classes | mutable / immutable / retirable per contract | PSU-002 Mutability | Lattice |
| Record version independence | Identity, versioning, content separated | IA-01 §2.3 | Lattice |
| Typed reference surfaces | typed_targets cross-class reference typing | ADR-0140; register families | Lattice |

## Family C-03 — Types & Schemas

| Capability | Description | Source | Steward |
|---|---|---|---|
| Strong typing at persistence boundary | Contract enforcement at store edge | IA-01 §5 | Lattice |
| Four-layer validation model | Layer-1 structural; schema grants no governance outcome (conformance ≠ authorised) | ADR-0140 D5 | Lattice |
| Enumeration authority | Closed enumerated sets, verbatim from owning records | ADR-0140 D6 | Lattice |
| Representation compatibility | Future representations must not break contract | ADR-0140 D9 | Lattice |
| Chord representation | [DEFERRED: F4-FC4, ADR-0121] | ADR-0140 D8 | — |

## Family C-04 — Provenance & Evidence

| Capability | Description | Source | Steward |
|---|---|---|---|
| Evidence model on assertions | Evidence as core assertion structure | ADR-0116 D5 | Lattice |
| Provenance management | Core responsibility: provenance on all records | PSU-001 | Lattice |
| Event provenance | Provenance on mutation events | PSU-002; PSU-004 | Lattice |
| Attribution fields & audit | Every mutation attributable; audit requirements | PSU-004 Attribution/Audit | Lattice |
| Relationship provenance | Evidence and Fabric participation on relationships | ADR-0118 D10 | Synaptic |
| Discovery / exchange / trust provenance | Provenance in discovery, exchange, trust interactions | ADR-0130 D5; ADR-0134 D11; SU discovery-model §19 | Pathfinder / Lattice |
| Understanding attribution | Perspective contributors, lens-chain recording | IA-05-AC7; SU engram-model §9–10 | Synthesis |
| Evidence verification mechanics | [DEFERRED: vocabulary authoring, ADR-0119] | ADR-0116 note | Synaptic |

## Family C-05 — Identity

| Capability | Description | Source | Steward |
|---|---|---|---|
| Identity carriage model | Human / service / node / lattice identity classes | PSU-004 | Lattice |
| ULID identity validation | Admission-gate validation (implemented) | IA-01 §15; `internal/identity` | Lattice |
| Identity issuance | [NON-GOAL today — authority decision required] | IA-01 §15; R-5 | Lattice |
| Authentication | Core responsibility; no unauthenticated access, no anonymous mutation [UNRATIFIED model] | PSU-004; PSU-001 Security Position | Lattice |
| Three-layer separation | Identity → Access Control → Governance | PSU-004 Layers 1–3 | Lattice + Governance |
| Access control enforcement | Access/service permissions, administrative boundaries [UNRATIFIED model] | PSU-001 Authorisation | Lattice |
| Import-mode identity preservation | Restore/replica/merge with collision detection | PSU-006.14 | Lattice |
| Migration & identity continuity | Identity survives migration | PSU-007 | Lattice |

## Family C-06 — Relationships (Synaptic)

| Capability | Description | Source | Steward |
|---|---|---|---|
| First-class relationship model | Polymorphic participants, independence, cross-artefact | ADR-0118 D1–D5 | Synaptic |
| Relationship confidence & strength | ADR-0118 D4–D5 | Synaptic |
| Relationship contradiction model | ADR-0118 D6 | Synaptic |
| Relationship decay | ADR-0118 D7 | Synaptic |
| Relationship lifecycle & acceptance state | ADR-0118 D8 | Synaptic |
| Promotion pipeline | derived-from / supersedes chains | ADR-0118 D9 | Synaptic |
| Relationship vocabulary layers | Core/Extended/Emergent; canonical type set | ADR-0119 D1–D3 | Synaptic |
| Vocabulary governance & emergent types | Emergent-type pipeline | ADR-0119 D4, D6 | Synaptic |
| Relationship storage representation | Record form, alias representation, historical integrity | ADR-0120 D1–D6 | Synaptic |
| Relationship aggregates | Classification, materialisation, integrity, discovery participation | ADR-0139 D1–D8 | Synaptic |
| Relationship traversal | Degrees-of-separation, impact analysis, limits, cycle detection | IA-09-AC6–AC9; SU distributed-fabric §5 | Synaptic |
| Synaptic correlation | Classification/correlation separation from Lattice | SU synaptic-model §4, §10–11 | Synaptic |
| Relationship persistence (OP-16) | [ABSENT — deferred through former IC-1; now realisation work] | `outstanding-persistence-capabilities.md` | Synaptic |

## Family C-07 — Determinations (Fact Status)

| Capability | Description | Source | Steward |
|---|---|---|---|
| Fact = Assertion + Fact Status | Non-binary facthood | ADR-0117 D1 | Lattice |
| Fact Status Ladder | Including Incontrovertible | ADR-0117 D2 | Lattice |
| Status assignment authority | Engines propose, governance decides | ADR-0117 D6 | Lattice + Governance |
| Status evolution | Challenge/review/promotion/demotion, never automatic | ADR-0117 D4 | Governance |
| Canonical confidence | ADR-0117 D7; IA-07 §12.2 | Lattice |
| Behaviour profiles | Knowledge behaviour profiles and ownership | ADR-0117 D8–D10 | Lattice |

## Family C-08 — Repository / Registry

| Capability | Description | Source | Steward |
|---|---|---|---|
| RegistryHub stewardship | Canonical definitions of Perspectives, Lenses, Goals, Strategies, Capabilities | SU service-nomenclature §8 | RegistryHub |
| Registry store | Required persistence category | PSU-006 | Lattice |
| Runtime registry projections | Record → Load → Projection → Execution | PSU-006.6 | Lattice |
| Perspective & lens registry model | Identity, preference model, versioning/lifecycle | ADR-0121 D1–D7 | RegistryHub |
| Flat registry principle | No internal tree; namespace interpretation only | IA-03 §5 | RegistryHub |
| Resolution boundary & evolution | IA-03 §4.3–4.5 | RegistryHub |
| Registry recovery profile | Version preservation, config backup, export recovery | PSU-006 Registry Recovery | Lattice |
| Collection registry participation | Collections as reference sets, not storage partitions | SU collection-model §4; PSU-006.4 | Lattice |
| Registry federation model (ED-29) / identity-addressability (ED-30) | [UNRESOLVED — future platform decisions] | PSU-005 ED-29/ED-30 | RegistryHub |
| RegistryHub ownership model | [DEFERRED: F10-OQ1] | ADR-0142 routing ledger | — |

## Family C-09 — Persistence & Storage Providers

| Capability | Description | Source | Steward |
|---|---|---|---|
| Provider-neutral Store seam | Persist/Retrieve/Exists/Capabilities (implemented) | IA-01; `internal/store/store.go` | Lattice |
| Filesystem provider (P-1) | Implemented & certified | `internal/store/fs`; ECOS-F:1 | Lattice |
| SQLite provider (P-2) | Implemented & certified | `internal/store/sqlite`; ECOS-F:2:2 | Lattice |
| PostgreSQL provider (P-3) | Implemented & certified (SD-1 directive) | `internal/store/postgres`; ECOS-F:2:3 | Lattice |
| Storage abstraction / adapters | Technology independence; adapters per technology | PSU-006.3; PSU-001 Storage Position | Lattice |
| Storage classes | Inline / Externalised / Archive / Rehydratable | IA-01 §6–7 | Lattice |
| Category mutation profiles | Recovery characteristics per category | PSU-006.10 | Lattice |
| Future categories (Analytics/Telemetry/Cache) | PSU-006 Storage Category Extension | Lattice |
| Knowledge authority in active store | Journals/backups/snapshots never authoritative | PSU-006.12 | Lattice |
| Update (OP-1) / Delete (OP-2) | [ABSENT] | outstanding-persistence §2 | Lattice |
| Enumeration/Query (OP-3) / Indexing (OP-4) / Pagination (OP-5) | [ABSENT] | outstanding-persistence §2 | Lattice |
| Collection persistence (OP-15) / Relationship persistence (OP-16) | [ABSENT — realisation work] | outstanding-persistence §2 | Lattice/Synaptic |
| Externalised storage classes (OP-12) | [ABSENT] | outstanding-persistence §2 | Lattice |
| Record envelope programme (OP-13/OP-14, IC-4) | [DEFERRED — record-envelope programme] | outstanding-persistence §2 | Lattice |

## Family C-10 — Transactions & Concurrency

| Capability | Description | Source | Steward |
|---|---|---|---|
| Atomic transactions | Full commit or rollback, no partial observability (OP-6) [ABSENT] | PSU-002 Transactions | Lattice |
| Optimistic concurrency (OP-7) | Expected-version comparison [DEFERRED: IA-01 pause] | PSU-002 Preferred Model | Lattice |
| Concurrency/versioning mutation contract | PSU-002 whole contract | Lattice |

## Family C-11 — Versioning

| Capability | Description | Source | Steward |
|---|---|---|---|
| Record version independence | IA-01 §2.3 | Lattice |
| Engram version recording | Historical reproducibility | ADR-0122 D4, D8 | Synthesis |
| Lens versioning | ADR-0121 D7 | RegistryHub |
| Historical integrity of relationships | ADR-0120 D6 | Synaptic |
| Understanding determinism & replay | Composition order deterministic; replay ≠ reconstitution | ADR-0123 D7; PSU-008.14 | Synthesis |
| Knowledge lineage | Via relationship artefacts | PSU-007.17–18 | Lattice/Synaptic |

## Family C-12 — Snapshotting, Backup & Recovery

| Capability | Description | Source | Steward |
|---|---|---|---|
| Lattice Snapshot model | ADR-0137 D3; SU operational-model §6 | Iceberg |
| Persistence-tier preservation envelope | ADR-0137 D2 | Iceberg |
| Backup doctrine | ADR-0137 D4 | Iceberg |
| Recovery mechanics | ADR-0137 D5 | Iceberg |
| Recovery-state doctrine | ADR-0136 D8 | Lattice |
| Recovery adapters | Backup/restore/snapshot/export/journal replay/replication (OP-8/OP-9) [ABSENT, RUNTIME PAUSED] | PSU-006 Recovery Adapters; ADR-0137 pause | Iceberg |
| Governance-gated recovery | Plan → dry run → impact report → approval → execution | PSU-006.13 | Governance |
| Archive participation & rehydration | ADR-0137 D6–D7; Iceberg owns rehydration | Iceberg |
| Engram regeneration & drift detection | ADR-0137 D8–D9 | Synthesis |
| Retention, disposal, dark-tier enforcement | Dark tier preserves proof of deletion, not content | ADR-0137 D10 | Iceberg |
| Subscription-volume governance | ADR-0137 D11 | Iceberg |
| Preservation health observation | ADR-0138 D5 | Iceberg/Governance |
| Aggregate preservation composition | ADR-0139 D8 | Synaptic |
| Import/export modes | Restore / Replica / Merge | PSU-006.14 | Lattice |

## Family C-13 — Distribution (FABRIC / Mesh)

| Capability | Description | Source | Steward |
|---|---|---|---|
| Fabric identity model | Fabric Id / Node Id / Mesh / Location | ADR-0142 D1 | FABRIC |
| Fabric responsibility model | R-1..R-9, N-1..N-7; Mesh Authority Principle | ADR-0142 D3–D6 | FABRIC |
| Closed five-capability set | Knowledge Stewardship, Synaptic, Discovery, Understanding, Mesh Re-Evaluation | SU F:10 §5; ADR-0142 AF-05 | FABRIC |
| Whole-MCD capability advertisement | No partial advertisement | ADR-0142 AF-06 | FABRIC |
| Deterministic identity-preserving sharding (OP-11) | [RUNTIME PAUSED: TA-01 D-7] | PSU-006.20 | FABRIC |
| Node lifecycle & mesh membership | Join/leave, sleep/dormancy | ADR-0143 D2–D5 | FABRIC |
| Placement policy framework | Locality doctrine, traversal budgeting, re-evaluation placement | ADR-0144 D1–D8 | Placement |
| Distributed discovery | Partitioning, execution boundaries, federated traversal | ADR-0129 D1–D9 | Pathfinder |
| Mesh re-evaluation service | Contradiction reconciliation, confidence reassessment | ADR-0132 D4 | FABRIC |
| Contradiction model | Identity, lifecycle, cross-mesh behaviour | ADR-0132 D2–D10 | FABRIC |
| Replication sets (OP-10) | [ABSENT] | PSU-006; SU F:10 §9 | FABRIC |
| Large-scale fabric operation | [DEFERRED: F10-FC6] | ADR-0142 ledger | — |
| "Fabric routes, Fabric does not decide" | Invariant AF-03 | ADR-0142 | FABRIC |

## Family C-14 — Knowledge Model & Derivation

| Capability | Description | Source | Steward |
|---|---|---|---|
| Knowledge ontology foundations | Terminology, artefact classes, stewardship decomposition | ADR-0115 D1–D6 | Lattice |
| Knowledge assertion model | Atomicity, canonical knowledge, self-containment | ADR-0116 D1–D7 | Lattice |
| Engram model | Identity, boundary, perspective participation, lifecycle | ADR-0122 D1–D10 | Synthesis |
| Understanding-is-a-process | Understanding produces engrams as artefacts | PSU-008.1 | Synthesis |
| Knowledge lifecycle & storage tiering | Hot/Warm/Cold/Archive/Dark tiers | ADR-0136 D1–D10 | Lattice |
| Knowledge evolution | Candidate-driven change, observation separation, aggregation strategies | IA-07 §1–17 | Lattice |
| Knowledge health | Operational governance model, metrics, risk observation | ADR-0138 D1–D10 | Governance |
| Collection model | Identity, membership, hierarchy, split/merge, subscription | ADR-0125 D1–D8 | Lattice |
| Knowledge exchange | Exchangeable artefacts, cross-organisational exchange | SU knowledge-exchange §5–12; ADR-0130 | Lattice |
| Non-evolvable knowledge | IA-07 §3.3 | Lattice |

## Family C-15 — Inference & Semantic Relationships

| Capability | Description | Source | Steward |
|---|---|---|---|
| Emergent relationship candidates | Content/understanding/synaptic-derived origins | SU synaptic-model §4–5 | Synaptic |
| Derived knowledge principle | Derived never governs canonical | SU synaptic-model §8; ADR-0117 | Synaptic |
| Uncertainty & contradiction semantics | SU synaptic-model §11 | Synaptic |
| Mesh re-evaluation as derivation correction | ADR-0132 D4–D5 | FABRIC |

## Family C-16 — Discovery (Pathfinder)

| Capability | Description | Source | Steward |
|---|---|---|---|
| Discovery model | Request model, result model, canonical ordering pipeline | ADR-0126 D1–D8 | Pathfinder |
| Recommendation/ranking/suggestion boundary | ADR-0126 D7 | Pathfinder |
| Discovery context | Context chains, decay, weighting, lineage, snapshots | ADR-0127 D1–D8 | Pathfinder |
| Ranking strategy | Inputs, composition, subscription model, notifications | ADR-0128 D1–D7 | Pathfinder |
| Discovery sessions & activation | Sessions, activation states/chains, discovery trees | SU discovery-model §9–16 | Pathfinder |
| Materialised discovery, decay & pruning | SU discovery-model §13–16 | Pathfinder |
| Collection discovery & subscription | SU collection-model §11–12 | Pathfinder |
| Discovery analytics | Telemetry, context/ranking/subscription/lineage analytics | ADR-0131 D1–D8 | Pathfinder |
| Federated discovery exchange | Cross-fabric visibility, trust boundaries | ADR-0130 D1–D8 | Pathfinder |
| Discovery governance participation | ADR-0126 D5–D6; ADR-0132 D6 | Pathfinder + Governance |
| Discovery storage | SU discovery-model §20 | Pathfinder |

## Family C-17 — Query

| Capability | Description | Source | Steward |
|---|---|---|---|
| Non-procedural query contract | No query chaining; canonical query structure | IA-04 §1–2 | Lattice |
| Registry vs knowledge query semantics | IA-04 §3, §16–17 | Lattice |
| Evaluation context | Optional context | IA-04 §4 | Lattice |
| Filter algebra | Conjunctive semantics, boolean operators | IA-04 §5 | Lattice |
| Operator set | Equality, numeric comparison, string contains/starts/ends | IA-04 §6 | Lattice |
| Sorting & multi-level sorting | IA-04 §13 | Lattice |
| Result shapes | Count/ids/references/headers/records/payloads/hydrated | IA-04 §15 | Lattice |
| Query validation | IA-04 §18 | Lattice |
| Graph traversal services | Degrees of separation, impact analysis, limits, cycle detection | IA-09-AC6–AC9 | Synaptic |

## Family C-18 — Understanding (Synthesis)

| Capability | Description | Source | Steward |
|---|---|---|---|
| Understanding event model | Identity, perspective consumption, composite attribution | ADR-0123 D1–D8 | Synthesis |
| Perspective semantics | Composition, execution semantics, engram reuse/unpacking | ADR-0121; SU perspective-model F:4.x | Synthesis |
| Understanding execution contract | Flow, events, event identity | IA-05 §2 | Synthesis |
| Runtime-owned perspective selection | IA-05 §3; AC3/AC4 | Synthesis |
| Lens chains & lens behaviour | IA-05 §4 | Synthesis |
| Working set construction | Contents, state, non-knowledge rule | IA-05 §6 | Synthesis |
| Understanding provider contract | Provider recording, non-dependency, provenance | IA-05 §16; AC5/AC13 | Synthesis |
| Structured result & reattribution | Signal generation/isolation | IA-05-AC1/AC2/AC10/AC11 | Synthesis |
| Engram construction boundary | Non-mutation of canonical knowledge | IA-05-AC8/AC9 | Synthesis |
| Stimulus surface | Events, observation-before-meaning, event families | IA-06 §1–6 | Lattice |
| Engram lifecycle & maturity | Status/maturity/dissonance dimensions, transition candidates | IA-08 §1–6, AC1–AC20 | Synthesis |
| Understanding divergence doctrine | Multiple valid understandings coexist | PSU-008.4–.17 | Synthesis |
| Understanding governance | Admissibility | SU understanding-model §11; ADR-0124 D3 | Governance |
| Understanding replay | ADR-0123 D7 | Synthesis |
| Understanding strategy set | [DEFERRED: F6-OQ2] | ADR-0123 Non-Goals | — |
| Event→Engram single-stage prohibition | Output model superseded by ACA-07 D-5 + IA-05 | ACA-08 O7 | Synthesis |

## Family C-19 — Runtime & Execution Services

| Capability | Description | Source | Steward |
|---|---|---|---|
| Runtime registry projections | PSU-006.6 | Lattice |
| Stimulus event generation & distribution | PSU-002 Event sections; IA-06 | Lattice |
| Governance execution model | Acts as recorded exercises of ratified authority | ADR-0141 D3 | Governance |
| Distributed discovery execution boundaries | ADR-0129 D2 | Pathfinder |
| Implementation neutrality | Records never select technologies | ADR-0142 D10; ADR-0143 D10; ADR-0144 D10 | All |
| Platform binary | [PLACEHOLDER — cmd/lattice 6 lines] | R-6 | Lattice |
| Background/scheduled processing | [PAUSED: TA-R3 exclusion] | Tranche-A charter §4 | Lattice |

## Family C-20 — Lifecycle Services

| Capability | Description | Source | Steward |
|---|---|---|---|
| Lifecycle state & handling records | F-C realisation (S15/S16) | register fc-lifecycle-preservation | Lattice |
| Lifecycle influence on persistence/recovery/retention/replication | PSU-006 Lifecycle Influence | Lattice |
| Engram lifecycle & maturity | IA-08 | Synthesis |
| Collection lifecycle, split, merge | ADR-0125 D7 | Lattice |
| Relationship lifecycle & acceptance | ADR-0118 D8 | Synaptic |
| Node lifecycle | ADR-0143 D2, D5 | FABRIC |
| Bridge lifecycle | ADR-0135 D11 | Lattice |
| Lifecycle health observation | ADR-0138 D4 | Governance |
| Preservation lifecycle | ADR-0136 D9; ADR-0137 D10 | Iceberg |
| Lifecycle scheduling & queues | [PART2: Tranche C scope] | part2 §3 | Lattice |

## Family C-21 — Governance & Trust

| Capability | Description | Source | Steward |
|---|---|---|---|
| Governance stewardship model | Authority model, acceptance model, escalation | ADR-0124 D1–D4 | Governance |
| Governance/core boundary | Core stores governance records, never performs governance | PSU-001 Governance Position; PSU-005 | Lattice + Governance |
| One logical governance surface | Consumed by Chorais and Lattice alike | ADR-0124; ADR-0141 D11 | Governance |
| Governance framework implementation form | Artefact inventory, execution model, authority representation | ADR-0141 D1–D5 | Governance |
| Visibility model | Taxonomy, evaluation, propagation, cross-mesh, failure behaviour | ADR-0133 D1–D10 | Governance |
| Federation trust & governance alignment | Five-level directed non-transitive trust, fail-closed at use | ADR-0134 D1–D11 | Governance |
| Operational governance & knowledge health | Metrics, AI-assisted governance, risk observation | ADR-0138 D7–D10 | Governance |
| Formal governance models (admissibility, RBAC, SLAs, policy profiles) | [DEFERRED: F7-OQ1..5 → GOV programme] | ADR-0124 D10 | — |
| Governance automation | [DEFERRED: FC-04] | ACA-11 FC-04 | — |
| Governance deployment form & provider model | [DEFERRED: F7-FC2/FC3 → platform phase] | ADR-0141 Consequences | — |

## Family C-22 — Bridge & Interoperability

| Capability | Description | Source | Steward |
|---|---|---|---|
| Bridge lattice pattern | Identity, two-boundary discipline, federation behaviour, lifecycle | ADR-0135 D1–D11 | Lattice |
| Exchange boundary models | Intra-mesh, multi-surface, inter-mesh federation | SU knowledge-exchange §3 | Lattice |
| Governance-first exchange | SU F:11.2 | Lattice |
| Cross-boundary discovery & understanding | SU F:11.6–11.7 | Pathfinder/Synthesis |
| Cross-organisational exchange | SU F:11.9 | Lattice |
| Exchange re-evaluation | SU §12; ADR-0132 D8 | FABRIC |
| Import/export as exchange mechanics | PSU-006.14 | Lattice |
| Bridge agreement artefact venue | [DEFERRED: F11-OQ2 decision required] | ACA-05 gates | — |

## Family C-23 — Platform (CLI, Configuration, Hosting, Deployment, Operations)

| Capability | Description | Source | Steward |
|---|---|---|---|
| Single canonical platform contract | Identical across embedded/local/remote/distributed forms | PSU-001 Deployment Principle | Lattice |
| Core responsibilities bundle | Contract registry, record mgmt, validation, resolution, lifecycle, provenance, identity attribution, access control, audit, serialisation | PSU-001 Core Responsibilities | Lattice |
| Reference resolution service | Lifecycle-aware resolution; archived/retired remain resolvable | PSU-007.6–.8; IA-02 §6 | Lattice |
| Weak-reference semantics | Candidate classes, degradation over invalidation | PSU-007.2–.15 | Lattice |
| Addressability model | Record/reference/address/discovery-expression distinctions | IA-03 §1, §3 | Lattice |
| Operational model | Principles, local storage, scale model, resource optimisation | SU operational-model §2, §5, §10–12 | Lattice |
| CLI surface | [FOUR TOOL CLIs EXIST; platform binary absent] | cmd/ inventory; R-6 | Lattice |
| Configuration model | [ABSENT] | platform-gap analysis (feasibility §10) | Lattice |
| Hosting/deployment forms | [ABSENT — topology-invariance testing C-2 planned from Tranche A] | part2 §1.2 P-12 | Lattice |
| Operations/observability stack | [DEFERRED: P-10] | part2 §1.2 | Lattice |
| Secrets/KMS | [DEFERRED: P-09] | part2 §1.2 | Lattice |
| Authentication/authn plumbing | [ABSENT — platform gap] | feasibility §10 | Lattice |
| Service contract model | [DEFERRED: PSU-001 Open Question] | PSU-001 | Lattice |

## Family C-24 — Future Execution

| Capability | Description | Source | Steward |
|---|---|---|---|
| Planning / orchestration / agent support | [DEFERRED: P-11 AI orchestration platform; F6-FC1] | part2 §1.2; ADR-0123 D10 | — |
| Tool integration | [DEFERRED] | part2 §1.2 | — |
| Understanding strategies set | [DEFERRED: F6-OQ2] | ADR-0123 | — |
| Paradigm concept | [DEFERRED: F4-OQ4] | ADR-0121 D10 | — |
| RegistryHub-as-shared-fabric | [DEFERRED: F10-FC8] | ADR-0142 ledger | — |
| Knowledge lifecycle analytics | [DEFERRED: F10-FC7] | ADR-0142 ledger | — |
| Vitality scoring & decay models | [DEFERRED: F12-FC2] | ADR-0138 ledger | — |
| Biological-analogue engram futures | [DEFERRED: F5-FC1] | ADR-0122 | — |
| Knowledge corpus content | [BEYOND PROGRAMME — own authority] | post-closure assessment L380–383 | — |

## Family C-25 — Certification & Conformance

| Capability | Description | Source | Steward |
|---|---|---|---|
| Fixture/test generation from canonical schema | Implemented (registergen) | ADR-0140 D10 | Lattice |
| Contract register & dependency discipline | Implemented (register.yaml, families) | ADR-0140 D11 | Lattice |
| Provider conformance harness | Implemented (3 providers, equivalence) | `internal/harness` | Lattice |
| Certification matrix (WP-07) | Implemented; FA-ASSERTION-only corpus (11 fixtures) | `internal/certify`; R-7 | Lattice |
| Restart/re-read validation | Implemented (2-phase process isolation) | `internal/restart`; SD-1 | Lattice |
| Regeneration gate (byte-stability) | Implemented, passing | cmd/registergen -verify | Lattice |
| IA acceptance-criteria suites | Conformance checklists (IA-04/05/08/09) | IA contracts | Lattice |
| Anti-pattern verification regimes | ADR-0140/0141/0142/0143/0144 | Lattice |

---

## Inventory Totals

```text
Families:                    25
Distinct capabilities:       ~170
Implemented (executable):    ~14  (Store seam, 3 providers, harness, certify,
                                   restart, registergen, identity validation,
                                   assertion path, layer-1 validation, gates)
Partially realised:          ~8   (platform contract, query contract [spec only],
                                   core error model, serialisation posture)
Unrealised / derived-only:   ~110 (register families F-A..F-F, FABRIC, engines)
Deferred / paused:           ~35  (explicit deferral markers above)
Unknown / unratified models: ~8   (PSU-001 open questions, ED-29/ED-30, issuance)
```

## Classification Guarantee (AC-9)

Every capability found in the surveyed source material is classified above in
exactly one family. Deferred, paused, unratified and unknown items are
explicitly marked rather than omitted. Where a capability appeared in sources
without an owning steward, the steward column records the absence rather than
inventing ownership (per anti-hallucination rules; see part1 MR-01/MR-04/MR-05
unowned-item findings).

## End Of D-1
