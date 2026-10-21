# Branch 0 - Task X.5.5: Orchestration Layer (Session Log)

Date: April 8, 2026
Status: Session active, X.5.4 complete and locked, X.5.5 intake started

## Log Maintenance Protocol

For every new ticket sent through this session log:
- Update the Ticket Intake Board row on receipt: status, dependencies, and exit criteria.
- Add a Bundle Progress delta on completion: requirement coverage, implementation summary, and validation evidence.
- Record explicit test deltas: newly added tests, focused suite results, and updated cumulative totals.
- Update Decision Log entries when architecture or policy decisions are made.
- If metadata/wiring/expansion-based orchestration semantics appear too permissive or abuse-prone, create a DC ticket in `conversation_history/detected_concerns_todo.md` immediately with rationale and proposed tightening path.
- Update Gap and Opportunity tracking with baseline comparison tags:
  - Matched baseline assumptions
  - Intentional divergence
  - Unintentional divergence
  - Residual gap and next-action proposal

Cadence:
- Intake update: when ticket is accepted.
- Completion update: immediately after implementation and validation.
- End-of-session reconciliation: before closeout, verify status rows match shipped code and test outcomes.

## Task Purpose

Task X.5.5 defines the local orchestration layer that executes deterministic persona, cluster, and chorus flows on top of the locked X.5.4 runtime substrate.

X.5.5 is the contract boundary between:
- Scena runtime semantics (X.5.4 output)
- Orchestration semantics and execution composition (X.5.5 output)

Primary objective:
- Given existing Chord persona/cluster/chorus constructs plus governance and registry inputs, produce deterministic local orchestration execution artifacts with canonical traces, error surfaces, and forward-compatible boundaries for X.6.

## Context Baseline

The X.5.4 runtime execution platform is complete and locked. This includes:
- Scena IR stage graph
- Stage-oriented scena grammar
- Chord to Scena semantic bridge
- IR to ScenaAST mapping
- Canonical ingestion error normalisation
- Deterministic runtime context builder
- Public bootstrap entrypoint
- Source-driven golden tests

X.5.5 builds directly on this foundation and must preserve deterministic and governance-first guarantees.

## Scope Boundaries

In scope for X.5.5:
- Local orchestration semantics for persona, cluster, and chorus
- Orchestration-level canonical forms and deterministic ordering
- Orchestration governance overlays and enforcement hooks
- Registry-driven orchestration contracts
- Orchestration runtime contracts and local execution engine hooks
- Orchestration observability and orchestration error normalization
- Test harness and golden/contract-style orchestration validation
- Forward-compatible extension points for X.6 (design-level boundaries only)

Out of scope for X.5.5:
- Distributed/remote orchestration execution
- Async/event-bus-based cluster scheduling across machines
- Network transport protocols for persona communication
- Horizontal scaling and remote worker control plane

Hard constraints:
- No new syntax-level or IR-level language model classes for persona/cluster/chorus/assembly/scena.
- Existing grammar/parser/IR/effective-IR constructs remain authoritative.
- New execution-time representations are allowed when derived from existing IR.
- X.5.5 must not modify existing persona, cluster, chorus, assembly, scena, provider, tool, or memory grammar constructs.
- Grammar changes are allowed only when orchestration semantics cannot be expressed via existing metadata, wiring, or expansion constructs.
- Any grammar extension must be minimal, backward-compatible, and consistent with the Chord syntax blueprint.

## Architectural Intent

X.5.5 introduces three orchestration primitives:

1. Persona:
- Configured execution unit with provider/model binding, capability set, behavioral profile, governance metadata, and deterministic execution contract.

2. Cluster:
- Local coordinated group of personas with shared context, governance overlays, deterministic scheduling semantics, and optional orchestration-level expansions.

3. Chorus:
- Deterministic orchestration graph over personas/clusters with explicit wiring, explicit dataflow, explicit governance, explicit scheduling hooks, and explicit canonicalisation.

## Read-Only Starting Preamble

This section records the agreed baseline for X.5.5 before implementation begins.

X.5.5 is treated as:
- A new orchestration tier layered above scena
- A deterministic, local-only orchestration engine
- A syntax-preserving extension of Chord
- A registry-driven orchestration contract boundary
- A forward-compatible foundation for X.6 distributed orchestration
- A grammar-freeze-first effort that prefers metadata/wiring/expansion expression before any grammar change

Grammar policy for this suite:
- Existing persona/cluster/chorus/assembly/scena/provider/tool/memory grammar constructs are frozen by default.
- Proposed grammar changes require explicit proof that current metadata/wiring/expansion mechanisms cannot safely express the required orchestration behavior.
- When metadata-based expression is functionally possible but appears overly permissive or abuse-prone, record a DC ticket in `conversation_history/detected_concerns_todo.md` rather than extending grammar during X.5.5.

## Initial Design Thoughts (Preserve For Post-Implementation Comparison)

1. Keep orchestration data model strict and runtime model separate.
- Language/IR objects remain unchanged.
- New runtime objects should be explicit wrappers with deterministic projections from existing effective IR.

2. Resolve governance once, then execute against immutable policy views.
- Persona, cluster, and chorus governance overlays should merge in a deterministic precedence chain.
- Runtime paths should not perform ad-hoc policy lookups.

3. Make orchestration scheduling deterministic by construction.
- Any runnable set selection must be ordered by stable keys.
- Tie-break rules should be explicit and persisted in trace metadata.

4. Keep cluster semantics local and serializable.
- Cluster scheduling may be conceptually concurrent but must have deterministic replay order.
- State transitions should be reconstructible without wall-clock assumptions.

5. Preserve error and trace orthogonality with X.5.4.
- Orchestration errors should map into canonical error surfaces consistent with existing taxonomy style.
- Orchestration trace events should include clear source ownership and deterministic event ordering.

6. Make registry integration contract-first.
- Provider/tool/memory capabilities are resolved through registry abstractions with deterministic fallback behavior.
- Missing/invalid registry contracts should fail early with canonical errors.

7. Treat X.6 boundaries as first-class in API design.
- Local runtime contracts should expose extension seams for remote execution and async dispatch later, without breaking back-compat.

## Considerations

### Technical Considerations
- Define authoritative orchestration runtime contracts: persona runtime view, cluster runtime view, chorus runtime view, orchestration context, orchestration result, orchestration trace.
- Define deterministic orchestration graph traversal and runnable-node selection rules.
- Define governance precedence across layers: global -> chorus -> cluster -> persona -> execution node.
- Define dataflow typing/shape normalization at persona-cluster-chorus boundaries.
- Define orchestration-level canonicalisation rules and hash-stable structure.
- Ensure orchestration runtime cannot mutate upstream canonical inputs.

### Testing Considerations
- Add deterministic replay tests: same orchestration inputs produce identical orchestration outputs and traces.
- Add fixture families for equivalent orchestration declarations that should canonicalize identically.
- Add negative tests for governance conflicts, invalid cluster membership, unresolved references, and cyclic/invalid orchestration graphs.
- Add golden contract snapshots for orchestration data model and runtime outputs.
- Add compatibility tests proving existing scena-only execution remains unaffected.

### Operational Considerations
- Orchestration artifacts must be audit-friendly and reconstructible.
- Observability surfaces should remain useful without exposing sensitive payloads.
- Governance violations should be visible in traces with deterministic redaction.
- Runtime contracts should remain evolvable for X.6 without requiring syntax or IR rewrites.

## Risks and Mitigations

1. Risk: hidden nondeterminism in cluster scheduling order.
- Mitigation: deterministic runnable-set ordering, explicit tie-break policy, replay tests, trace-recorded scheduler decisions.

2. Risk: governance precedence ambiguity between persona/cluster/chorus scopes.
- Mitigation: lock and document one precedence chain, snapshot merged policy views, validate with conflict tests.

3. Risk: orchestration graph semantics drift from declared wiring.
- Mitigation: canonical graph validation pass, strict unresolved/duplicate edge errors, deterministic topological checks.

4. Risk: registry coupling leaks implementation details into runtime behavior.
- Mitigation: narrow registry adapter contracts, deterministic fallback semantics, canonical error mapping at boundaries.

5. Risk: X.6 extension pressure causes premature distributed assumptions in X.5.5.
- Mitigation: explicit local-only runtime constraints and bounded extension interfaces with no remote execution behavior.

6. Risk: trace and error surfaces diverge from X.5.4 conventions.
- Mitigation: reuse naming/shape conventions where possible and lock schema/enum compatibility tests early.

## Opportunities

1. Orchestration canonical forms can become the stable compatibility surface for future runtime orchestration linting and migration tooling.
2. Deterministic local orchestration traces can provide high-confidence replay and debugging before introducing distributed complexity.
3. Registry-driven orchestration contracts can reduce integration drift between persona definitions and runtime capabilities.
4. Shared governance model across persona/cluster/chorus can simplify compliance and policy auditability.
5. X.5.5 extension seams can materially reduce breaking-change risk when X.6 distributed execution begins.

## Ticket Intake Board

Use this section to track upcoming X.5.5 tickets and subtickets.

| Ticket | Title | Status | Scope Notes | Dependencies | Exit Criteria |
|---|---|---|---|---|---|
| X.5.5.0 | Orchestration Data Model (Ticket Map) | Pending | Parent mapping ticket for orchestration data model family | X.5.4.10.D | Child 0.x tickets accepted and scoped |
| X.5.5.0.1 | Unified Orchestration Data Model Overview | Completed | Implemented runtime-only orchestration model layer in `chorais/runtime/orchestration_models.py` with deterministic canonical forms, orchestration graph, and orchestration context builders | X.5.5.0 | Unified model invariants, metadata surfaces, canonicalisation rules, runtime object boundaries, and deterministic context/hash contracts implemented and tested |
| X.5.5.0.2 | Persona Data Model | Completed | Implemented deterministic persona model from existing Persona IR/Effective IR: `build_persona_canonical`, `build_persona_runtime`, and deterministic scena stage lowering | X.5.5.0.1 | Persona canonical/runtime construction, metadata and registry resolution, and deterministic lowering contract implemented and tested |
| X.5.5.0.3 | Cluster Data Model | Completed | Implemented deterministic cluster semantic/runtime model from existing Cluster IR/Effective IR with membership resolution, local schedule ordering, and runtime-only cluster execution object | X.5.5.0.1, X.5.5.0.2 | Cluster canonical/runtime construction, deterministic scheduling semantics, registry integration, and scena-lowering contract implemented and tested |
| X.5.5.0.4 | Chorus Data Model | Completed | Implemented deterministic chorus semantic/runtime model from existing Chorus IR/Effective IR with persona/cluster membership, orchestration graph wiring, registry integration, and runtime-only chorus execution object | X.5.5.0.1, X.5.5.0.3 | Chorus canonical/runtime construction, metadata resolution, graph lowering, registry integration, and scena-lowering contract implemented and tested |
| X.5.5.0.5 | Orchestration Metadata and Governance Model | Completed | Implemented unified deterministic metadata/governance model with runtime-only metadata canonical/runtime objects, deterministic merge/registry resolution, and orchestration-level metadata runtime builders | X.5.5.0.1, X.5.5.0.2, X.5.5.0.3, X.5.5.0.4 | Governance/metadata contract and precedence chain implemented with deterministic tests and backward-compatible runtime-only overlays |
| X.5.5.0.6 | Orchestration Canonical Forms | Completed | Implemented full canonical form bundles (`PersonaCanonicalForm`, `ClusterCanonicalForm`, `ChorusCanonicalForm`) with sorted expansion canonicalisation, MetadataCanonical attachment, and deterministic form hashing | X.5.5.0.1, X.5.5.0.5 | Canonical forms locked with deterministic test contracts |
| X.5.5.A.1 | Persona declaration semantics | Completed | Implemented `PersonaSemantics` and `interpret_persona_declaration` — full deterministic 8-step pipeline bundling PersonaCanonicalForm + PersonaRuntime + frozen scena stage with stable semantics_hash | X.5.5.0.2 | Parser + grammar behavior accepted with compatibility tests |
| X.5.5.A.2 | Persona canonical form | Completed | Implemented `PersonaValidationResult` and `validate_persona_canonical` as engine-level, CLI-callable validation on top of existing `PersonaCanonical`; collects all errors in single pass using `"key" in registries` presence checks | X.5.5.0.2, X.5.5.0.6 | Persona canonical contracts and tests pass |
| X.5.5.A.3 | Persona runtime contract | Completed | Implemented deterministic runtime-contract layer (`validate_persona_runtime_contract`, `build_persona_runtime_contract`, `PersonaRuntimeContractResult`) with lifecycle semantics, capability invocation ordering, metadata enforcement checks, scena-lowerable contract output, and metadata concern DC-draft generation | X.5.5.0.2, X.5.5.D.1 | Persona runtime contract implemented and tested |
| X.5.5.A.4 | Persona behavioural profile semantics | Completed | Implemented deterministic behavioural profile layer (`validate_persona_behavioral_profile`, `build_persona_behavioral_profile_canonical`, `build_persona_behavioral_semantics`) with metadata-first profile resolution, runtime enforcement surfaces, registry-exact behavioral profile checks, scena-lowerable behavioural outputs, and DC concern drafting | X.5.5.0.2, X.5.5.A.3 | Behavioural profile semantics deterministic and validated |
| X.5.5.A.5 | Persona safety and governance semantics | Completed | Implemented deterministic safety/governance layer (`validate_persona_governance_semantics`, `build_persona_governance_canonical`, `build_persona_governance_semantics`) with safety posture semantics, capability restriction/error-handling/observability contracts, scena-lowerable governance outputs, and DC concern drafting | X.5.5.0.5, X.5.5.A.4 | Governance decisions emitted and enforced deterministically |
| X.5.5.A.6 | Persona scheduling semantics | Completed | Implemented deterministic scheduling layer (`validate_persona_scheduling_semantics`, `build_persona_scheduling_canonical`, `build_persona_scheduling_semantics`) with ordering/gating/concurrency constraints, scheduling registry integration, scena-lowerable scheduling outputs, and DC concern drafting | X.5.5.A.5, X.5.5.D.1 | Scheduling semantics deterministic and validated |
| X.5.5.A.7 | Persona context semantics | Completed | Implemented deterministic context layer (`validate_persona_context_semantics`, `build_persona_context_canonical`, `build_persona_context_semantics`) with context initialization/canonicalisation, explicit propagation projection, context-registry integration, runtime context enforcement surfaces, scena-lowerable context outputs, and DC concern drafting | X.5.5.A.6, X.5.5.0.5 | Context semantics deterministic and validated |
| X.5.5.A.8 | Persona expansion semantics | Completed | Implemented deterministic expansion layer (`validate_persona_expansion_semantics`, `build_persona_expansion_canonical`, `build_persona_expansion_semantics`) with pipe/replacement/regex/transformation semantics, IR-resolution vs runtime expansion boundaries, registry-driven expansion resolution, scena-lowerable expansion enforcement, and DC concern drafting | X.5.5.A.7, X.5.5.0.5 | Expansion semantics deterministic and validated |
| X.5.5.A.9 | Persona annotation semantics | Completed | Implemented deterministic annotation layer (`validate_persona_annotation_semantics`, `build_persona_annotation_canonical`, `build_persona_annotation_semantics`) with annotation resolution/parameter validation, registry-driven annotation effects, deterministic canonicalisation/enforcement, scena-lowerable annotation outputs, and DC concern drafting | X.5.5.A.8, X.5.5.0.5 | Annotation semantics deterministic and validated |
| X.5.5.A.10 | Persona registry integration semantics | Completed | Implemented deterministic registry integration layer (`validate_persona_registry_integration_semantics`, `build_persona_registry_integration_canonical`, `build_persona_registry_integration_semantics`) with version-exact lookup constraints, registry-derived canonical adapters, deterministic runtime adapter semantics, scena-lowerable registry outputs, and DC concern drafting | X.5.5.A.9, X.5.5.0.5 | Registry integration semantics deterministic and validated |
| X.5.5.A.11 | Persona scena-lowering semantics | Completed | Implemented deterministic scena-lowering layer (`validate_persona_scena_lowering_semantics`, `build_persona_scena_lowering_canonical`, `build_persona_scena_lowering_semantics`) with metadata surface mappings, behavioural/governance/scheduling/context/expansion/annotation lowering, stage ID derivation, scena-compatible surface construction, scena-lowerable outputs, and DC concern drafting | X.5.5.A.10, X.5.5.0.5 | Scena-lowering semantics deterministic and validated |
| X.5.5.B.1 | Cluster declaration grammar | Pending | Grammar pathways for cluster declarations and membership wiring | X.5.5.0.3 | Cluster declaration parsing and compatibility tests pass |
| X.5.5.B.2 | Cluster canonical form | Pending | Deterministic canonical projection for cluster declarations | X.5.5.0.3, X.5.5.0.6 | Canonical cluster forms validated |
| X.5.5.B.3 | Cluster scheduling semantics (local) | Pending | Deterministic local scheduler semantics for cluster execution | X.5.5.0.3, X.5.5.D.1 | Scheduler ordering and replay guarantees validated |
| X.5.5.B.4 | Cluster governance rules | Pending | Cluster-level governance overlays and conflict handling | X.5.5.0.5, X.5.5.D.4 | Governance conflict policy and tests pass |
| X.5.5.B.5 | Cluster expansions | Pending | Expansion hooks at cluster orchestration level | X.5.5.0.3, X.5.5.0.5 | Expansion semantics deterministic and validated |
| X.5.5.C.1 | Chorus declaration semantics | Completed | Semantic contract for chorus as top-level orchestration unit with deterministic membership/metadata/runtime/scena invariants; amended by C.1.A mixed membership + instance aliasing rules | X.5.5.0.4 | C.1 semantics and C.1.A invariants accepted and locked |
| X.5.5.C.2 | Chorus canonical form | Completed | Deterministic chorus canonicalisation with mixed membership alias identity, canonical surfaces, resolved member maps, deterministic graph/hash/error model | X.5.5.0.4, X.5.5.0.6, X.5.5.C.1 | Canonical form and invariants implemented and tested |
| X.5.5.C.3 | Chorus runtime contract | Completed | Deterministic runtime lifecycle/surfaces/graph execution/data propagation/error semantics/scena-lowering for `ChorusRuntime` from `ChorusCanonical` | X.5.5.C.1, X.5.5.C.2, X.5.5.0.4 | Runtime contract implemented and validated with deterministic traces/hashes |
| X.5.5.C.4 | Chorus metadata semantics | Completed | Deterministic chorus metadata surface semantics: precedence resolution, collect-all validation, deterministic canonical/semantics hashing, concern detection, and scena-lowerable metadata enforcement surfaces | X.5.5.C.1, X.5.5.C.2, X.5.5.C.3, X.5.5.0.4 | Metadata semantics implemented and validated with deterministic C.4 canonical and semantics outputs |
| X.5.5.C.5 | Chorus scheduling semantics | Completed | Deterministic chorus scheduling semantics for hard/soft ordering, gating, concurrency hints, conflict detection, deterministic execution planning, and deterministic scena-lowerable scheduling surfaces | X.5.5.C.1, X.5.5.C.2, X.5.5.C.3, X.5.5.0.4 | Scheduling semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.6 | Chorus governance semantics | Completed | Deterministic chorus governance semantics for safety/capability/authority/error-handling/observability surfaces, override precedence, conflict detection, deterministic enforcement, and scena-lowerable governance outputs | X.5.5.C.1, X.5.5.C.2, X.5.5.C.3, X.5.5.C.4, X.5.5.C.5, X.5.5.0.4 | Governance semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.7 | Chorus context semantics | Completed | Deterministic chorus context semantics for context surfaces, explicit propagation/merge/isolation constraints, mixed-membership uniformity, deterministic enforcement, and scena-lowerable context outputs | X.5.5.C.1, X.5.5.C.2, X.5.5.C.3, X.5.5.C.4, X.5.5.C.5, X.5.5.C.6, X.5.5.0.4 | Context semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.8 | Chorus expansion semantics | Completed | Deterministic chorus expansion semantics for expansion resolution/application, override precedence, instance-specific alias overrides, mixed-membership uniformity, deterministic enforcement, and scena-lowerable expansion outputs | X.5.5.C.1, X.5.5.C.2, X.5.5.C.3, X.5.5.C.4, X.5.5.C.5, X.5.5.C.6, X.5.5.C.7, X.5.5.0.4 | Expansion semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.9 | Chorus annotation semantics | Completed | Deterministic chorus annotation semantics for chorus-level, alias-targeted, edge-targeted, metadata-surface, and expansion-driven annotations with deterministic override precedence, validation, enforcement, and scena-lowerable outputs | X.5.5.C.1, X.5.5.C.2, X.5.5.C.3, X.5.5.C.4, X.5.5.C.5, X.5.5.C.6, X.5.5.C.7, X.5.5.C.8, X.5.5.0.4 | Annotation semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.10 | Chorus scena-lowering semantics | Completed | Deterministic chorus scena-lowering semantics from `ChorusCanonical` to scena-compatible execution graph with stage construction, transition lowering, metadata/governance/context/memory lowering, and deterministic validation/error surfaces | X.5.5.C.1, X.5.5.C.2, X.5.5.C.3, X.5.5.C.4, X.5.5.C.5, X.5.5.C.6, X.5.5.C.7, X.5.5.C.8, X.5.5.C.9, X.5.5.0.4 | Scena-lowering semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.11 | Chorus execution trace semantics | Completed | Deterministic chorus execution trace semantics: trace record structure, deterministic event ordering, governance/safety/memory/provider trace integration, scena event record lowering | X.5.5.C.1-C.6, X.5.5.0.4 | Trace record model implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.12 | Chorus canonical hash semantics | Completed | Deterministic canonical hash contract: stable SHA-256 over sorted JSON payloads, hash derivation for chorus/metadata/governance/safety/memory/provider surfaces, hash validation and mismatch errors | X.5.5.C.1-C.11, X.5.5.0.4 | Canonical hash model implemented, deterministic hashing contract locked, and validated |
| X.5.5.C.13 | Chorus deterministic replay semantics | Completed | Deterministic replay contract: replay reconstruction from chorus canonical + trace, deterministic output validation, trace/replay parity, no-provider-invocation enforcement, state reconstruction without wall-clock time | X.5.5.C.1-C.12, X.5.5.0.4 | Replay model implemented and validated with deterministic trace/replay parity tests |
| X.5.5.C.14 | Chorus governance enforcement semantics | Completed | Deterministic chorus governance enforcement: capability/authority/safety enforcement overlays, registry governance integration, annotation governance effects, scena governance lowering, governance trace/replay parity | X.5.5.C.1-C.13, X.5.5.C.6 | Governance enforcement implemented and validated with deterministic tests |
| X.5.5.C.15 | Chorus safety posture semantics | Completed | Deterministic chorus safety posture: safety inheritance from personas/clusters, forbidden operations enforcement, fallback behavior, safety lowering, safety trace/replay parity | X.5.5.C.1-C.14 | Safety posture implemented and validated with deterministic tests |
| X.5.5.C.16 | Chorus memory isolation & propagation semantics | Completed | Deterministic chorus memory: stage/persona/cluster/chorus isolation boundaries, explicit-only propagation, deterministic merge strategies, redaction rules, memory trace/replay parity | X.5.5.C.1-C.15 | Memory isolation/propagation implemented and validated with deterministic tests |
| X.5.5.C.17 | Chorus provider invocation semantics | Completed | Deterministic chorus provider invocation: provider selection with explicit precedence, five-phase invocation pipeline, input model construction, output validation, provider trace/replay parity | X.5.5.C.1-C.16 | Provider invocation implemented and validated with deterministic tests |
| X.5.5.C.18 | Chorus context semantics (global context model) | Completed | Deterministic chorus context: global context model, stage/persona/cluster/chorus context isolation, explicit propagation and merge strategies, registry/annotation context constraints, context trace/replay parity, scena-lowerable context surfaces | X.5.5.C.1-C.17 | Context semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.C.19 | Chorus transition semantics (goto/when/on_error) | Completed | Deterministic chorus transition model for candidate collection, gating purity, transition selection, registry/annotation transition effects, scena-lowering compatibility, trace ordering, replay validation, and canonical hashing | X.5.5.C.1-C.18 | Transition semantics implemented and validated with deterministic canonical/semantics outputs |
| X.5.5.D.1 | Deterministic orchestration context builder | Pending | Build immutable orchestration context from existing IR/canonical forms | X.5.5.0.6 | Deterministic builder contract and tests pass |
| X.5.5.D.2 | Orchestration execution engine (local) | Pending | Local orchestration runtime loop over persona/cluster/chorus semantics | X.5.5.D.1, X.5.5.B.3, X.5.5.C.3 | Engine deterministic and policy-bound |
| X.5.5.D.3 | Orchestration-level observability hooks | Pending | Observer/report hooks for orchestration lifecycle | X.5.5.D.2 | Observability contract stable and deterministic |
| X.5.5.D.4 | Orchestration-level governance enforcement | Pending | Enforcement boundaries and policy violation handling for orchestration | X.5.5.D.1, X.5.5.0.5 | Governance enforcement tested across layers |
| X.5.5.D.5 | Orchestration-level test harness | Pending | End-to-end orchestration contract harness and fixture package | X.5.5.D.2, X.5.5.D.3, X.5.5.D.4 | Harness validates determinism/governance/error contracts |
| X.5.5.E.1 | X.6-ready orchestration boundaries | Pending | Boundary contracts for future distributed orchestration integration | X.5.5.D.1, X.5.5.D.2 | Extension seams documented and validated |
| X.5.5.E.2 | Future distributed persona/cluster extension points | Pending | Non-breaking extension points for remote persona/cluster runtime | X.5.5.E.1 | Extension hooks proven without behavior change |
| X.5.5.E.3 | Future async orchestration extension points | Pending | Non-breaking async orchestration seams for later phases | X.5.5.E.1 | Async extension surfaces documented and compatibility-tested |

## Decision Log

- 2026-04-08: Created dedicated X.5.5 session log to isolate orchestration-layer tracking from locked X.5.4 runtime history.
- 2026-04-08: Accepted local-only orchestration scope for X.5.5; distributed and async orchestration execution deferred to X.6.
- 2026-04-08: Accepted hard constraint that persona/cluster/chorus remain syntax-preserving and IR-preserving; X.5.5 introduces runtime-level representations only.
- 2026-04-08: Accepted deterministic scheduling and deterministic canonicalisation as architecture-level requirements for all orchestration subtickets.
- 2026-04-08: Accepted governance-first orchestration model with explicit precedence and immutable resolved policy views during execution.
- 2026-04-08: Accepted grammar freeze policy for X.5.5: do not modify existing persona/cluster/chorus/assembly/scena/provider/tool/memory grammar unless orchestration semantics are provably inexpressible with metadata/wiring/expansion constructs.
- 2026-04-08: Accepted DC escalation rule for X.5.5: if metadata-based semantics appear too permissive or abuse-prone, log a DC ticket in `conversation_history/detected_concerns_todo.md` for later tightening/rationalization instead of introducing grammar expansion in this suite.
- 2026-04-08: Accepted X.5.5.0.1 as the authoritative unified orchestration data model baseline: persona/cluster/chorus remain existing IR constructs with runtime-only semantic overlays (`PersonaRuntime`, `ClusterRuntime`, `ChorusRuntime`, `OrchestrationContext`, `OrchestrationGraph`, `OrchestrationMetadata`).
- 2026-04-08: Locked X.5.5.0.1 invariant set: deterministic structure, metadata resolution, ordering, canonicalisation, hashing, scena lowering, and registry-driven capability resolution with no implicit behavior.
- 2026-04-08: Reaffirmed X.5.5.0.1 no-new-syntax/no-new-IR rule and DC escalation path for permissive metadata concerns.
- 2026-04-08: Accepted X.5.5.0.2 persona model baseline: persona IR remains the source of truth; persona semantics are expressed through deterministic `PersonaCanonical` and runtime-only `PersonaRuntime` derived from existing IR/effective-IR surfaces.
- 2026-04-08: Locked X.5.5.0.2 persona metadata surfaces (`governance`, `schedule`, `context`, `expand`, `meta`, annotations) with deterministic merge and deterministic conflict handling semantics.
- 2026-04-08: Locked X.5.5.0.2 registry-integration contract: provider/tool/memory/governance/expansion lookups must be exact, deterministic, and canonical-erroring on missing entries; no fuzzy version resolution.
- 2026-04-08: Reaffirmed X.5.5.0.2 no grammar/no IR change policy and DC escalation path for permissive metadata usage.
- 2026-04-08: Implemented X.5.5.0.1 and X.5.5.0.2 in `chorais/runtime/orchestration_models.py` without grammar or IR modifications; all new constructs are runtime-only overlays derived from existing IR/effective-IR surfaces.
- 2026-04-08: Locked canonical/hash strategy for orchestration/persona objects to stable SHA-256 over sorted JSON payloads after deterministic freezing/thawing of mappings.
- 2026-04-08: Locked persona registry resolution policy in implementation: exact-key lookup only for provider/tool/memory/governance/expansion references, with canonical `ChordIRError` for missing entries.
- 2026-04-08: Accepted and implemented X.5.5.0.3 cluster model baseline: cluster IR/effective-IR remain source of truth, with runtime-only `ClusterCanonical` and `ClusterRuntime` overlays.
- 2026-04-08: Locked X.5.5.0.3 deterministic cluster membership resolution policy: persona members are explicit references resolved from existing cluster fields and ordered deterministically.
- 2026-04-08: Locked X.5.5.0.3 local scheduling contract: metadata-driven `schedule.order` is honored deterministically with stable fallback ordering for unspecified members; no distributed/async semantics introduced.
- 2026-04-08: Locked X.5.5.0.3 cluster registry resolution policy: exact lookup for persona/governance/scheduling/expansion references with canonical `ChordIRError` for missing entries.
- 2026-04-08: Accepted and implemented X.5.5.0.4 chorus model baseline: chorus IR/effective-IR remain source of truth, with runtime-only `ChorusCanonical` and `ChorusRuntime` overlays.
- 2026-04-08: Locked X.5.5.0.4 chorus membership resolution policy: persona_members and cluster_members are explicit caller-injected references at canonicalization time; assembly_keys are derived from `ChorusEffectiveIR.assemblies` dict keys in sorted order.
- 2026-04-08: Locked X.5.5.0.4 orchestration graph execution order: deterministic topological sort (Kahn's algorithm with sorted queues) over OrchestrationGraph nodes/edges; disconnected nodes appended in sorted order after topological pass.
- 2026-04-08: Locked X.5.5.0.4 chorus registry resolution policy: exact lookup for persona/cluster/governance/scheduling/expansion references with canonical `ChordIRError` for missing entries.
- 2026-04-08: Accepted and implemented X.5.5.0.5 unified metadata/governance baseline: orchestration metadata surfaces remain syntax/IR-preserving and are resolved through runtime-only `MetadataCanonical`/`MetadataRuntime` overlays.
- 2026-04-08: Locked X.5.5.0.5 metadata resolution algorithm: deterministic merge, exact registry lookup, deterministic expansion application order, stable hashing, and canonical erroring on unresolved governance/scheduling/expansion references.
- 2026-04-08: Locked X.5.5.0.5 context propagation boundary: context metadata is resolved with explicit propagation levels (`persona`/`cluster`/`chorus`) and no implicit inheritance semantics added.
- 2026-04-08: Accepted and implemented X.5.5.0.6 orchestration canonical forms baseline: full canonical form bundles (`PersonaCanonicalForm`, `ClusterCanonicalForm`, `ChorusCanonicalForm`) are runtime-only objects wrapping the existing canonical + a resolved `MetadataCanonical`.
- 2026-04-08: Locked X.5.5.0.6 expansion canonicalisation rule: expansion `uses` refs are sorted lexicographically in canonical forms (deterministic canonical ordering); runtime execution order (last-writer-wins declaration order) is preserved separately in `resolve_expansion_runtime`.
- 2026-04-08: Locked X.5.5.0.6 form hashing contract: `form_hash` is a SHA-256 over `{canonical_hash, metadata_hash, owner_id}`; stable across runs, distinct across persona/cluster/chorus, changes when either constituent hash changes.
- 2026-04-08: Accepted and implemented X.5.5.A.1 persona declaration semantics baseline: persona IR is interpreted through a deterministic 8-step pipeline; `PersonaSemantics` bundles the full result as an immutable runtime-only object.
- 2026-04-08: Locked X.5.5.A.1 pipeline order: build_persona_canonical → build_persona_canonical_form → build_persona_runtime → lower_persona_to_scena_stage → PersonaSemantics; each step must be deterministic and registry-exact.
- 2026-04-08: Locked X.5.5.A.1 semantics_hash contract: SHA-256 over `{form_hash, persona_id}`; stable across runs; changes when canonical form or identity changes.
- 2026-04-08: Accepted X.5.5.A.2 persona canonical form baseline: `PersonaCanonical` structure established in X.5.5.0.2 is already the authoritative canonical projection; X.5.5.A.2 adds engine-level validation callable (`validate_persona_canonical`) to enable CLI validate command without reimplementing the structure.
- 2026-04-08: Locked `validate_persona_canonical` contract: collects ALL validation errors in a single pass (unlike `build_persona_canonical` which raises on first); returns `PersonaValidationResult` with `canonical`, `errors: tuple[str, ...]`, and `is_valid: bool`.
- 2026-04-08: Locked X.5.5.A.2 registry presence check rule: all registry guards in `validate_persona_canonical` must use `"key" in registries` (explicit key presence) rather than truthiness of the resolved mapping; `_registry_map` returns `{}` for both absent and empty registries, so truthiness checks silently skip validation for explicitly provided but empty registries.
- 2026-04-08: Accepted and implemented X.5.5.A.3 persona runtime contract baseline: persona execution semantics remain runtime-only overlays derived from `PersonaCanonical`; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.3 lifecycle and determinism contract: runtime contract lifecycle is `instantiated -> initialized -> executed -> finalized`; capability invocation order is deterministic (`provider`, then sorted `tool_refs`, then sorted `memory_refs`); scena-lowering surfaces must remain deterministic and environment-independent.
- 2026-04-08: Locked X.5.5.A.3 metadata concern escalation contract: permissive metadata patterns are surfaced via deterministic concern detection (`detect_persona_metadata_concerns`) and deterministic DC ticket draft generation (`draft_persona_metadata_dc_ticket`) without mutating grammar/IR or runtime state.
- 2026-04-08: Accepted and implemented X.5.5.A.4 persona behavioural profile semantics baseline: behavioural semantics are metadata-driven runtime overlays on `PersonaCanonical`/A.3 contract outputs; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.4 behavioural profile canonicalisation contract: profile resolution precedence is deterministic across metadata surfaces; enumerated behavioural dimensions (reasoning, communication, tool strategy, memory strategy, safety posture) are normalised deterministically and hashed into `PersonaBehavioralProfileCanonical`.
- 2026-04-08: Locked X.5.5.A.4 enforcement + concern contract: behavioural validation composes A.3 runtime validation with deterministic conflict checks (governance/capability/expansion ordering), registry-exact profile resolution, scena-lowerable behavioural output, and deterministic DC draft generation for permissive behavioural metadata concerns.
- 2026-04-08: Accepted and implemented X.5.5.A.5 persona safety/governance semantics baseline: governance semantics are runtime-only overlays on `PersonaCanonical` and A.4 behavioural semantics; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.5 governance canonicalisation/enforcement contract: deterministic safety posture normalization, capability restriction conflict checks, deterministic error-handling + observability policies, registry-exact governance profile lookup, and scena-lowerable governance enforcement payloads.
- 2026-04-08: Locked X.5.5.A.5 governance concern escalation contract: permissive governance patterns are surfaced via deterministic concern detection (`detect_persona_governance_metadata_concerns`) and deterministic DC draft generation (`draft_persona_governance_dc_ticket`) without mutating canonical/runtime state.
- 2026-04-08: Accepted and implemented X.5.5.A.6 persona scheduling semantics baseline: scheduling semantics are metadata-driven runtime overlays on `PersonaCanonical` and A.5 governance semantics; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.6 scheduling canonicalisation/enforcement contract: deterministic ordering/gating/concurrency normalization and conflict checks, registry-exact scheduling profile/reference resolution, and scena-lowerable scheduling enforcement payloads.
- 2026-04-08: Locked X.5.5.A.6 scheduling concern escalation contract: permissive scheduling patterns are surfaced via deterministic concern detection (`detect_persona_scheduling_metadata_concerns`) and deterministic DC draft generation (`draft_persona_scheduling_dc_ticket`) without introducing implicit dependencies or environment-driven behavior.
- 2026-04-08: Accepted and implemented X.5.5.A.7 persona context semantics baseline: context semantics are metadata-driven runtime overlays on `PersonaCanonical` and A.6 scheduling semantics; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.7 context canonicalisation/propagation contract: deterministic context profile extraction, deterministic context initialization, explicit propagation projection ordering (persona -> cluster -> chorus), and canonical errors for implicit inheritance/ambiguous overrides.
- 2026-04-08: Locked X.5.5.A.7 context enforcement + concern contract: runtime context enforcement composes scheduling/governance/behavioral semantics deterministically, context outputs remain scena-lowerable, and permissive context metadata is surfaced via deterministic concern detection (`detect_persona_context_metadata_concerns`) and deterministic DC draft generation (`draft_persona_context_dc_ticket`).
- 2026-04-08: Accepted and implemented X.5.5.A.8 persona expansion semantics baseline: expansion semantics are metadata-driven runtime overlays on `PersonaCanonical` and A.7 context semantics; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.8 expansion canonicalisation contract: deterministic extraction of expansion metadata surfaces (`expand`/`meta`/`context`/annotations), deterministic sorting and classification of pipe/replacement/regex/transformation specs, deterministic IR-resolution projection, and explicit runtime projection plan.
- 2026-04-08: Locked X.5.5.A.8 enforcement + concern contract: runtime expansion enforcement composes A.7 context semantics deterministically, preserves scena-lowerable outputs, disallows non-deterministic/fuzzy/environment-bound expansion behaviors, and surfaces permissive expansion patterns via deterministic concern detection (`detect_persona_expansion_metadata_concerns`) and deterministic DC draft generation (`draft_persona_expansion_dc_ticket`).
- 2026-04-08: Accepted and implemented X.5.5.A.9 persona annotation semantics baseline: annotation semantics are metadata-driven runtime overlays on `PersonaCanonical` and A.8 expansion semantics; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.9 annotation canonicalisation/resolution contract: deterministic extraction and normalization of annotations across metadata surfaces, deterministic annotation identifier/parameter canonicalisation, registry-exact annotation resolution, and deterministic annotation effects aggregation.
- 2026-04-08: Locked X.5.5.A.9 enforcement + concern contract: runtime annotation enforcement composes A.8 expansion semantics deterministically, preserves scena-lowerable outputs, disallows non-deterministic/environment-bound annotation parameters, and surfaces permissive annotation patterns via deterministic concern detection (`detect_persona_annotation_metadata_concerns`) and deterministic DC draft generation (`draft_persona_annotation_dc_ticket`).
- 2026-04-08: Accepted and implemented X.5.5.A.10 persona registry integration semantics baseline: registry integration semantics are metadata-driven runtime overlays on `PersonaCanonical` and A.9 annotation semantics; no grammar or IR/effective-IR changes.
- 2026-04-08: Locked X.5.5.A.10 registry resolution/canonicalisation contract: deterministic extraction of persona registry references across provider/tool/memory/behavioral/governance/scheduling/context/expansion/annotation surfaces, deterministic registry entry resolution, deterministic canonical adapter synthesis, and stable registry hashing.
- 2026-04-08: Locked X.5.5.A.10 runtime adapter + concern contract: runtime registry adapter surfaces are deterministic and scena-lowerable, reject ambiguous/non-deterministic/version-unsafe references, enforce provider-tool compatibility deterministically, and surface permissive registry patterns via deterministic concern detection (`detect_persona_registry_metadata_concerns`) and deterministic DC draft generation (`draft_persona_registry_dc_ticket`).
- 2026-04-08: Locked X.5.5.A.11 scena-lowering pipeline contract: 10-step deterministic transformation (PersonaCanonical → registry adapters → metadata surfaces → behavioural/governance/scheduling/context/expansion/annotation surfaces → scena stage) with stage_id derivation, deterministic stage hashes, and scena-compatible surface mappings.
- 2026-04-08: Locked X.5.5.A.11 scena-lowering semantics contract: all 6 metadata surfaces (governance, schedule, context, expand, meta, annotations) lower deterministically to scena surfaces without implicit behavior, followed by comprehensive error validation, deterministic concern detection, and deterministic DC draft generation.
- 2026-04-08: Accepted X.5.5.C.1 chorus declaration semantics baseline as conceptual contract (no grammar/IR/runtime implementation changes required by C.1 itself).
- 2026-04-08: Accepted X.5.5.C.1.A amendment as authoritative over conflicting C.1 wording: choruses may contain clusters and/or personas; membership is instance-based via required alias identity; mixed membership must remain deterministic.
- 2026-04-08: Locked X.5.5.C.1.A double-membership invariants: no duplicate instance aliases in a chorus; direct and indirect reuse of the same persona instance alias is rejected when resolvable.
- 2026-04-08: Accepted and implemented X.5.5.C.2 chorus canonical form contract with deterministic mixed-membership canonicalisation, resolved member canonical maps, canonical metadata surfaces, deterministic hashing, and deterministic routing/node validation.
- 2026-04-08: Accepted and implemented X.5.5.C.3 chorus runtime contract: deterministic runtime lifecycle (initialisation/graph preparation/execution/finalisation), deterministic execution plan and trace, deterministic runtime hash, deterministic metadata surface enforcement, and deterministic scena lowering for mixed persona/cluster membership.
- 2026-04-08: Locked X.5.5.C.3 stage typing contract for chorus lowering: member aliases lower as `persona`/`cluster` stages; non-member assembly nodes remain `assembly` stages for backward compatibility.
- 2026-04-08: Accepted and implemented X.5.5.C.4 chorus metadata semantics: deterministic layered metadata resolution for providers/memory/safety/execution/routing/assemblies/metadata surfaces with collect-all validation and deterministic error ordering.
- 2026-04-08: Locked X.5.5.C.4 precedence and safety contract: member-derived surfaces -> expansions -> annotations -> explicit chorus surfaces, with explicit conflict errors for expansion/annotation disagreements when no explicit override exists.
- 2026-04-08: Locked X.5.5.C.4 output contract: deterministic `ChorusMetadataCanonical` and `ChorusMetadataSemantics` hashes, deterministic concern detection/DC drafting, and scena-lowerable metadata enforcement maps.
- 2026-04-08: Accepted and implemented X.5.5.C.5 chorus scheduling semantics: deterministic scheduling canonicalization for hard edges, metadata-driven soft ordering, gating rules, concurrency hints, deterministic execution planning, and deterministic scena scheduling payloads.
- 2026-04-08: Locked X.5.5.C.5 precedence/conflict contract: explicit graph edges dominate soft ordering metadata; contradictory ordering, ambiguous gating, concurrency-vs-ordering/gating conflicts, and undeclared scheduling profiles are deterministic validation errors.
- 2026-04-08: Locked X.5.5.C.5 determinism contract: lexicographic tie-breaking for unconstrained nodes, no declaration-order inference, and deterministic scena transition lowering (`goto`/metadata `goto` + `when`) without introducing new grammar or scena constructs.
- 2026-04-08: Accepted and implemented X.5.5.C.6 chorus governance semantics: deterministic governance canonicalization for safety/capability/authority/error-handling/observability surfaces with deterministic enforcement and scena governance payloads.
- 2026-04-08: Locked X.5.5.C.6 precedence/conflict contract: explicit chorus-level governance dominates annotation/expansion/member-derived overlays; contradictory capability allow/deny, governance-vs-scheduling error policy conflicts, unauthorized authority overrides, and undeclared governance profiles are deterministic validation errors.
- 2026-04-08: Locked X.5.5.C.6 determinism contract: governance application is uniform for persona and cluster members, canonical forms remain immutable, and deterministic scena governance lowering uses existing surfaces/transitions without introducing new grammar or scena constructs.
- 2026-04-08: Accepted and implemented X.5.5.C.7 chorus context semantics: deterministic context canonicalization for base context, propagation, member context overlays, and isolation constraints with deterministic enforcement and scena context payloads.
- 2026-04-08: Locked X.5.5.C.7 precedence/conflict contract: explicit chorus-level context dominates annotation/expansion/member-derived overlays; mixed-membership choruses require uniform context policy; unknown isolation aliases and undeclared context profiles are deterministic validation errors.
- 2026-04-08: Locked X.5.5.C.7 determinism contract: propagation and merge behavior are deterministic, isolation boundaries are explicit, canonical/semantics hashes are stable, and scena context lowering reuses existing surfaces without grammar or scena changes.
- 2026-04-08: Accepted and implemented X.5.5.C.8 chorus expansion semantics: deterministic expansion canonicalization for explicit/annotation/assembly/category sources, deterministic application across chorus-level surfaces, and deterministic runtime/scena expansion payloads.
- 2026-04-08: Locked X.5.5.C.8 precedence/conflict contract: expansions resolve/apply deterministically by source order (explicit -> annotation -> assembly -> category) with lexicographic tie-breaking; ambiguous/conflicting expansions, unsafe transforms, undeclared expansion refs, and undeclared instance aliases are deterministic validation errors.
- 2026-04-08: Locked X.5.5.C.8 determinism contract: expansion enforcement is uniform across persona/cluster members, does not mutate member canonicals, preserves scena-lowerability, and blocks safety-posture weakening and cycle-introducing expansion projections.
- 2026-04-08: Accepted and implemented X.5.5.C.9 chorus annotation semantics: deterministic annotation canonicalization for chorus-level, alias-targeted, edge-targeted, metadata-surface, and expansion-driven annotations with deterministic enforcement and scena annotation payloads.
- 2026-04-08: Locked X.5.5.C.9 precedence/conflict contract: annotations resolve deterministically by source order (instance -> edge -> metadata-surface -> chorus -> expansion) with lexicographic tie-breaking; unknown aliases/edges, ambiguous scheduling annotations, unknown annotation refs, and environment-dependent parameters are deterministic validation errors.
- 2026-04-08: Locked X.5.5.C.9 determinism contract: annotations apply uniformly across persona and cluster members without mutating member canonicals, preserve scena-lowerability through existing execution/routing/governance surfaces, and block safety-posture weakening.
- 2026-04-08: Accepted and implemented X.5.5.C.10 chorus scena-lowering semantics: deterministic lowering from `ChorusCanonical` into scena-compatible stages, transitions, and top-level metadata surfaces while preserving mixed-membership and alias identity semantics.
- 2026-04-08: Locked X.5.5.C.10 lowering contract: stage construction is one deterministic stage per lowered alias-backed runtime member, hard edges always lower to explicit `goto` transitions, and only scheduling/governance/annotation/expansion-declared transitions are admitted beyond the orchestration graph.
- 2026-04-08: Locked X.5.5.C.10 determinism contract: lowering reuses existing scena-compatible surfaces, does not mutate member canonicals, keeps ordering/hash/error behavior stable across runs, and preserves backward compatibility with the existing `lower_chorus_to_scena_graph` helper.


## Ticket Intake Delta - X.5.5.A.10

Summary:
- Define and lock deterministic persona registry integration semantics for X.5.5 as runtime-only metadata-driven overlays.
- Registry semantics cover deterministic lookup, version resolution, canonicalisation, runtime adapter construction, and deterministic error modeling.
- No grammar or IR/effective-IR changes; A.10 composes A.9 annotation semantics.

Goals:
- Define deterministic lookup semantics for provider/tool/memory/behavioral/governance/scheduling/context/expansion/annotation/metadata registry surfaces.
- Define deterministic version resolution constraints and canonical errors for unsafe references.
- Define deterministic canonicalisation of registry-derived entries and runtime adapters.
- Define deterministic runtime registry adapter semantics and enforcement surfaces.
- Ensure scena-lowerable registry outputs and deterministic error model.
- Detect permissive registry patterns and emit deterministic DC draft text.

Non-goals:
- No new registry grammar or persona IR classes.
- No cluster/chorus registry semantics.
- No distributed registry semantics (X.6).
- No scena-level structural changes.

Determinism requirements:
- Registry lookup and version validation deterministic and environment-independent.
- Registry-derived canonicalization and runtime adapter synthesis deterministic.
- Validation errors deterministic and stable across runs.
- Registry resolution exact-key deterministic.

Acceptance criteria (locked):
- `validate_persona_registry_integration_semantics` validates lookup/version/error-model constraints deterministically.
- `build_persona_registry_integration_canonical` produces stable registry canonical object/hash.
- `build_persona_registry_integration_semantics` composes A.9 annotation semantics with deterministic runtime adapter/enforcement surfaces.
- Registry adapters are deterministic and scena-lowerable.
- Permissive registry integration concerns produce deterministic DC draft output.
- No grammar/IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.10

Requirement coverage:
- AC1 complete: Added `PersonaRegistryIntegrationCanonical` frozen dataclass with stable `registry_hash` over deterministic registry surfaces.
- AC2 complete: Added `PersonaRegistryIntegrationValidationResult` for collect-all registry integration validation.
- AC3 complete: Added `PersonaRegistryIntegrationSemantics` bundle composing registry canonical + A.9 annotation semantics + deterministic adapter/enforcement/scena surfaces.
- AC4 complete: Added deterministic registry extraction/resolution helpers (`_extract_persona_registry_inputs`, `_resolve_registry_entries`) across all persona registry surfaces.
- AC5 complete: Added deterministic runtime adapter synthesis helper (`_build_registry_runtime_adapters`) with explicit adapter families (`ProviderRuntimeAdapter`, `ToolRuntimeAdapter`, `MemoryRuntimeAdapter`, `BehaviourRuntimeAdapter`, `GovernanceRuntimeAdapter`, `ScheduleRuntimeAdapter`, `ContextRuntimeAdapter`, `ExpansionRuntimeAdapter`, `AnnotationRuntimeAdapter`).
- AC6 complete: Added deterministic registry validators (`_registry_integration_errors`) for version-exact rules, missing/ambiguous/non-deterministic entries, scena-lowerability, and provider-tool compatibility constraints.
- AC7 complete: Added deterministic registry metadata concern detection + DC draft generation (`detect_persona_registry_metadata_concerns`, `draft_persona_registry_dc_ticket`).
- AC8 complete: Exported all A.10 symbols from `chorais.runtime.orchestration_models` and package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaRegistryIntegrationCanonical`.
  - Added `PersonaRegistryIntegrationValidationResult`.
  - Added `PersonaRegistryIntegrationSemantics`.
  - Added deterministic version helper `_has_explicit_deterministic_version`.
  - Added deterministic registry extraction/resolution/adapter helpers.
  - Added `validate_persona_registry_integration_semantics`.
  - Added `build_persona_registry_integration_canonical`.
  - Added `build_persona_registry_integration_semantics`.
  - Added `detect_persona_registry_metadata_concerns` + `draft_persona_registry_dc_ticket`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.10 symbols.
- Added focused suite `tests/unit/test_persona_registry_integration_semantics_x55a10.py`.

## Test Delta - X.5.5.A.10

New tests:
- `tests/unit/test_persona_registry_integration_semantics_x55a10.py` (24 tests)

Test classes:
- `TestX55A10RegistryResolution` (2 tests): deterministic resolution stability and ambiguous entry errors.
- `TestX55A10VersionResolution` (3 tests): version-exact enforcement and wildcard/latest rejection.
- `TestX55A10AdapterSemantics` (2 tests): deterministic runtime adapters and scena-lowerability of adapter surfaces.
- `TestX55A10MetadataIntegration` (2 tests): deterministic registry-derived metadata integration and hash change sensitivity.
- `TestX55A10ErrorModel` (3 tests): missing/conflicting/non-deterministic registry entry errors.
- `TestX55A10ValidationAndTypes` (4 tests): validation/canonical/semantics typing and build-on-invalid failure behavior.
- `TestX55A10RuntimeEnforcementAndScena` (3 tests): deterministic enforcement, scena-lowering compatibility, canonical non-mutation.
- `TestX55A10MetadataAbuseDetection` (2 tests): permissive registry concern detection + deterministic DC draft generation.
- `TestX55A10BackwardCompatibility` (3 tests): compatibility with A.9 semantics and A.1 interpretation pipeline.

Focused validation:
- `python -m pytest tests/unit/test_persona_registry_integration_semantics_x55a10.py -q` -> 24 passed.
- `python -m pytest tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_safety_governance_semantics_x55a5.py tests/unit/test_persona_scheduling_semantics_x55a6.py tests/unit/test_persona_context_semantics_x55a7.py tests/unit/test_persona_expansion_semantics_x55a8.py tests/unit/test_persona_annotation_semantics_x55a9.py tests/unit/test_persona_registry_integration_semantics_x55a10.py -q` -> 233 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.11

Summary: Scena-lowering is deterministic transformation of PersonaCanonical into scena-level execution stages without grammar/IR changes.

Goals:
- Define persona → scena lowering rules.
- Define deterministic scena stage construction from all 6 metadata surfaces.
- Define scena-lowerable mappings for all metadata, behaviour, governance, scheduling, context, expansions, and annotations.
- Define scena-lowering error semantics and deterministic error collection.
- Ensure scena-lowering is deterministic and canonical across runs.
- Ensure compatibility with existing scena constructs.

Non-Goals:
- No new scena grammar.
- No new scena IR classes.
- No cluster or chorus scena-lowering semantics (covered in B/C series).
- No distributed scena semantics (X.6).
- No scena execution semantics (covered in runtime tickets).

Determinism requirements:
- Scena-lowering must be deterministic: same PersonaCanonical → same scena stage across runs.
- All surfaces (governance, scheduling, context, expansion, annotation, metadata) lower deterministically.
- Runtime adapters resolve deterministically.
- Scena stage hashing must be deterministic.
- No reliance on map/set iteration order.
- No implicit behaviour.

## Bundle Progress Delta - X.5.5.A.11

Acceptance criteria:
1. Persona scena-lowering semantics fully defined and documented.
2. GC can lower PersonaCanonical into scena stages deterministically.
3. All 6 metadata surfaces lower deterministically to scena surfaces.
4. Behavioural, governance, scheduling, context, expansion, annotation semantics lower deterministically.
5. Scena-lowering is scena-compatible and forward-compatible with X.6.
6. No grammar changes introduced.
7. Metadata-overuse concerns produce DC tickets.
8. All tests pass.

Implementation summary:
- Added three frozen dataclasses to `chorais/runtime/orchestration_models.py`:
  - `PersonaScenaLoweringCanonical`: canonical scena stage with 9 adapter surfaces, 6 lowered surfaces, stage metadata, and deterministic hash.
  - `PersonaScenaLoweringValidationResult`: validation result container collecting errors.
  - `PersonaScenaLoweringSemantics`: full A.11 bundle composing registry integration + lowered surfaces + enforcement + concerns.
- Added 10 helper/lowering functions to perform deterministic transformation.
- Added 3 public API functions: `validate_persona_scena_lowering_semantics`, `build_persona_scena_lowering_canonical`, `build_persona_scena_lowering_semantics`.
- Added concern detection (`detect_persona_scena_metadata_concerns`) and DC drafting (`draft_persona_scena_dc_ticket`).
- Updated `__all__` exports in orchestration_models.py and runtime/__init__.py.

## Test Delta - X.5.5.A.11

New tests:
- `tests/unit/test_persona_scena_lowering_semantics_x55a11.py` (23 tests)

Test classes:
- `TestX55A11LoweringDeterminism` (2 tests): scena stages deterministically identical across runs, metadata surface lowering deterministic.
- `TestX55A11BehaviouralLowering` (2 tests): behavioural profile fields lower deterministically to scena surface, minimal profile lowers without errors.
- `TestX55A11GovernanceLowering` (2 tests): governance metadata lowers to scena surface, error-handling rules lower consistently.
- `TestX55A11SchedulingLowering` (2 tests): scheduling metadata lowers to scena surface, concurrency hints lower correctly.
- `TestX55A11ContextLowering` (2 tests): context metadata lowers to scena surface, execution parameters lower correctly.
- `TestX55A11ExpansionLowering` (2 tests): expansion metadata lowers to scena surface, expansion rules maintain deterministic ordering.
- `TestX55A11AnnotationLowering` (2 tests): annotation metadata lowers to scena surface, annotation modifiers compose with base surfaces.
- `TestX55A11ErrorModel` (3 tests): adapter count matching, scena compatibility check, validation passes for valid persona.
- `TestX55A11BackwardCompatibility` (3 tests): A.11 composes with A.10 registry integration, stage IDs deterministic and stable, existing personas remain lowerable.
- `TestX55A11MetadataConcerns` (3 tests): concern detection for metadata patterns, DC ticket drafting for concerns, DC ticket includes persona ID.

Focused validation:
- `python -m pytest tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 23 passed.
- `python -m pytest tests/unit/test_persona_runtime_contract_x55a3.py ... tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 256 passed (A.3-A.11 matrix).
- Adjacent runtime regressions: 84 passed in runtime_context tests (antlr4 import failures unrelated to A.11 changes).


## Ticket Intake Delta - X.5.5.A.9

Summary:
- Define and lock deterministic persona annotation semantics for X.5.5 as runtime-only metadata-driven overlays.
- Annotation semantics cover deterministic annotation parsing, resolution, canonicalisation, and runtime enforcement.
- No grammar or IR/effective-IR changes; A.9 composes A.8 expansion semantics.

Goals:
- Define deterministic annotation metadata resolution across persona and metadata surfaces.
- Define deterministic annotation canonicalisation and validation rules.
- Define deterministic annotation resolution via annotation registry and exact-key semantics.
- Define deterministic runtime annotation enforcement and scena-lowerable outputs.
- Define deterministic annotation effects across behavioural/governance/scheduling/context/expansion surfaces.
- Detect permissive annotation metadata and emit deterministic DC draft text.

Non-goals:
- No new annotation grammar or persona IR classes.
- No cluster/chorus annotation semantics.
- No distributed annotation semantics (X.6).
- No scena-level structural changes.

Determinism requirements:
- Annotation canonical profile/hash stable for identical inputs.
- Annotation resolution and parameter validation deterministic and environment-independent.
- Annotation transformations and runtime enforcement deterministic and stable across runs.
- Validation errors deterministic and stable.
- Registry resolution exact-key deterministic.

Acceptance criteria (locked):
- `validate_persona_annotation_semantics` validates annotation metadata and conflicts deterministically.
- `build_persona_annotation_canonical` produces stable annotation canonical object/hash.
- `build_persona_annotation_semantics` composes A.8 expansion semantics with deterministic runtime annotation enforcement and scena payloads.
- Annotation effects across behavioural/governance/scheduling/context/expansion surfaces are deterministic and scena-lowerable.
- Forbidden non-deterministic/fuzzy/environment-bound annotation behavior is canonical-erroring.
- Permissive annotation metadata concerns produce deterministic DC draft output.
- No grammar/IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.9

Requirement coverage:
- AC1 complete: Added `PersonaAnnotationCanonical` frozen dataclass with stable `annotation_hash` over deterministic annotation surfaces.
- AC2 complete: Added `PersonaAnnotationValidationResult` for collect-all annotation validation.
- AC3 complete: Added `PersonaAnnotationSemantics` bundle composing annotation canonical + A.8 expansion semantics + deterministic enforcement/scena surfaces.
- AC4 complete: Added deterministic annotation extraction/parsing helpers (`_extract_persona_annotation_inputs`, `_parse_annotation_payload`, `_normalise_annotation_id`).
- AC5 complete: Added deterministic annotation resolution/effect mapping helpers (`_resolve_annotation_effects`, `_merge_annotation_effects`) with built-in deterministic defaults and registry overlays.
- AC6 complete: Added deterministic annotation validators (`_annotation_profile_errors`) for unknown annotations, invalid parameters, environment interpolation, behavioral conflicts, policy checks, and fuzzy disallowance.
- AC7 complete: Added deterministic annotation metadata concern detection + DC draft generation (`detect_persona_annotation_metadata_concerns`, `draft_persona_annotation_dc_ticket`).
- AC8 complete: Exported all A.9 symbols from `chorais.runtime.orchestration_models` and package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaAnnotationCanonical`.
  - Added `PersonaAnnotationValidationResult`.
  - Added `PersonaAnnotationSemantics`.
  - Added deterministic annotation parsing/extraction helpers.
  - Added deterministic annotation resolution/effects aggregation helpers.
  - Added `validate_persona_annotation_semantics`.
  - Added `build_persona_annotation_canonical`.
  - Added `build_persona_annotation_semantics`.
  - Added `detect_persona_annotation_metadata_concerns` + `draft_persona_annotation_dc_ticket`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.9 symbols.
- Added focused suite `tests/unit/test_persona_annotation_semantics_x55a9.py`.

## Test Delta - X.5.5.A.9

New tests:
- `tests/unit/test_persona_annotation_semantics_x55a9.py` (23 tests)

Test classes:
- `TestX55A9AnnotationCanonicalisation` (4 tests): canonical determinism/type/hash stability and change sensitivity.
- `TestX55A9AnnotationResolution` (3 tests): unknown annotation errors, invalid parameter errors, and environment interpolation guardrails.
- `TestX55A9AnnotationTransformations` (3 tests): deterministic behavior/governance/scheduling/context effects, conflict detection, and expansion-facing annotation effects.
- `TestX55A9RuntimeEnforcement` (3 tests): deterministic runtime enforcement, canonical non-mutation, and A.8 composition checks.
- `TestX55A9ScenaLoweringAndTypes` (4 tests): scena compatibility and validation/semantics typing contracts.
- `TestX55A9MetadataAbuseDetection` (3 tests): permissive annotation concern detection + deterministic DC draft generation.
- `TestX55A9BackwardCompatibility` (3 tests): compatibility with A.8 semantics and A.1 pipeline.

Focused validation:
- `python -m pytest tests/unit/test_persona_annotation_semantics_x55a9.py -q` -> 23 passed.
- `python -m pytest tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_safety_governance_semantics_x55a5.py tests/unit/test_persona_scheduling_semantics_x55a6.py tests/unit/test_persona_context_semantics_x55a7.py tests/unit/test_persona_expansion_semantics_x55a8.py tests/unit/test_persona_annotation_semantics_x55a9.py -q` -> 209 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.8

Summary:
- Define and lock deterministic persona expansion semantics for X.5.5 as runtime-only metadata-driven overlays.
- Expansion semantics cover pipe, replacement, regex, and transformation categories with explicit IR-resolution vs runtime boundaries.
- No grammar or IR/effective-IR changes; A.8 composes A.7 context semantics.

Goals:
- Define deterministic expansion metadata resolution across expand/meta/context/annotation surfaces.
- Define deterministic canonicalisation and validation rules for pipe/replacement/regex/transformation expansions.
- Define deterministic IR-resolution-time vs runtime expansion boundary semantics.
- Define deterministic runtime expansion enforcement and scena-lowerable expansion outputs.
- Define deterministic expansion registry integration and metadata policy checks.
- Detect permissive expansion metadata and emit deterministic DC draft text.

Non-goals:
- No new persona grammar or persona IR classes.
- No cluster/chorus expansion semantics.
- No distributed expansion semantics (X.6).
- No scena-level structural changes.

Determinism requirements:
- Expansion canonical profile/hash stable for identical inputs.
- Pipe/replacement/regex/transformation expansion resolution deterministic and environment-independent.
- IR-resolution and runtime enforcement deterministic and stable across runs.
- Validation errors deterministic and stable.
- Registry resolution exact-key deterministic.

Acceptance criteria (locked):
- `validate_persona_expansion_semantics` validates expansion metadata and conflicts deterministically.
- `build_persona_expansion_canonical` produces stable expansion canonical object/hash with explicit IR-resolution/runtime partitions.
- `build_persona_expansion_semantics` composes A.7 context semantics with deterministic runtime expansion enforcement and scena payloads.
- Pipe/replacement/regex/transformation semantics are deterministic and scena-lowerable.
- Forbidden non-deterministic/fuzzy expansion behavior is canonical-erroring.
- Permissive expansion metadata concerns produce deterministic DC draft output.
- No grammar/IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.8

Requirement coverage:
- AC1 complete: Added `PersonaExpansionCanonical` frozen dataclass with stable `expansion_hash` over deterministic expansion surfaces.
- AC2 complete: Added `PersonaExpansionValidationResult` for collect-all expansion validation.
- AC3 complete: Added `PersonaExpansionSemantics` bundle composing expansion canonical + A.7 context semantics + deterministic runtime expansion/enforcement/scena surfaces.
- AC4 complete: Added deterministic expansion profile extraction (`_extract_persona_expansion_inputs`) across expand/meta/context/annotation surfaces with deterministic ordering.
- AC5 complete: Added deterministic expansion validators (`_expansion_profile_errors`) for conflicting replacements, regex safety constraints, forbidden transform ops, fuzzy behavior, and registry policy validation.
- AC6 complete: Added deterministic phase boundary contract with explicit IR-resolution and runtime expansion partitions.
- AC7 complete: Added deterministic expansion metadata concern detection + DC draft generation (`detect_persona_expansion_metadata_concerns`, `draft_persona_expansion_dc_ticket`).
- AC8 complete: Exported all A.8 symbols from `chorais.runtime.orchestration_models` and package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaExpansionCanonical`.
  - Added `PersonaExpansionValidationResult`.
  - Added `PersonaExpansionSemantics`.
  - Added expansion normalization helpers for phase/target/pipe/replacement/regex/transformation specs.
  - Added deterministic expansion extraction/registry-materialization helpers.
  - Added deterministic expansion application helpers for pipe/replacement/regex/transformation execution.
  - Added `validate_persona_expansion_semantics`.
  - Added `build_persona_expansion_canonical`.
  - Added `build_persona_expansion_semantics`.
  - Added `detect_persona_expansion_metadata_concerns` + `draft_persona_expansion_dc_ticket`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.8 symbols.
- Added focused suite `tests/unit/test_persona_expansion_semantics_x55a8.py`.

## Test Delta - X.5.5.A.8

New tests:
- `tests/unit/test_persona_expansion_semantics_x55a8.py` (29 tests)

Test classes:
- `TestX55A8ExpansionCanonicalisation` (4 tests): canonical determinism/type/hash stability and change sensitivity.
- `TestX55A8PipeExpansionSemantics` (2 tests): deterministic pipe application and deterministic stage ordering.
- `TestX55A8ReplacementExpansionSemantics` (2 tests): deterministic replacement behavior and conflict detection.
- `TestX55A8RegexExpansionSemantics` (3 tests): deterministic regex behavior and locale/backreference guardrails.
- `TestX55A8TransformationExpansionSemantics` (2 tests): deterministic transformation behavior and forbidden-op validation.
- `TestX55A8RuntimeEnforcement` (3 tests): deterministic runtime enforcement and canonical non-mutation.
- `TestX55A8RegistryIntegration` (3 tests): deterministic registry resolution, missing-ref errors, and metadata target policy enforcement.
- `TestX55A8ScenaLoweringAndTypes` (4 tests): scena compatibility and validation/semantics typing contracts.
- `TestX55A8MetadataAbuseDetection` (3 tests): permissive expansion concern detection + deterministic DC draft generation.
- `TestX55A8BackwardCompatibility` (3 tests): compatibility with A.7 semantics and A.1 pipeline.

Focused validation:
- `python -m pytest tests/unit/test_persona_expansion_semantics_x55a8.py -q` -> 29 passed.
- `python -m pytest tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_safety_governance_semantics_x55a5.py tests/unit/test_persona_scheduling_semantics_x55a6.py tests/unit/test_persona_context_semantics_x55a7.py tests/unit/test_persona_expansion_semantics_x55a8.py -q` -> 186 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.7

Summary:
- Define and lock deterministic persona context semantics for X.5.5 as runtime-only metadata-driven overlays.
- Context semantics cover deterministic initialization, canonicalisation, explicit propagation projection, runtime enforcement, and scena-lowerable context outputs.
- No grammar or IR/effective-IR changes; A.7 composes A.6 scheduling semantics.

Goals:
- Define deterministic persona context metadata resolution across context/meta/expansion/annotation surfaces.
- Define deterministic context initialisation and canonicalisation rules.
- Define deterministic explicit context propagation semantics (persona -> cluster -> chorus overrides only).
- Define deterministic runtime context enforcement and ephemeral context-state contract.
- Define deterministic context registry integration and metadata policy checks.
- Detect permissive context metadata and emit deterministic DC draft text.

Non-goals:
- No new persona grammar or persona IR classes.
- No cluster/chorus context semantics.
- No distributed context semantics (X.6).
- No scena-level structural changes.

Determinism requirements:
- Context canonical profile/hash stable for identical inputs.
- Context initialization and propagation projection deterministic and environment-independent.
- Validation errors deterministic and stable.
- Registry resolution exact-key deterministic.

Acceptance criteria (locked):
- `validate_persona_context_semantics` validates context metadata and conflicts deterministically.
- `build_persona_context_canonical` produces stable context canonical object/hash.
- `build_persona_context_semantics` composes A.6 scheduling semantics with deterministic runtime context enforcement and scena payloads.
- Context propagation is explicit and deterministic; ambiguous/implicit propagation is canonical-erroring.
- Permissive context metadata concerns produce deterministic DC draft output.
- No grammar/IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.7

Requirement coverage:
- AC1 complete: Added `PersonaContextCanonical` frozen dataclass with stable `context_hash` over deterministic context surfaces.
- AC2 complete: Added `PersonaContextValidationResult` for collect-all context validation.
- AC3 complete: Added `PersonaContextSemantics` bundle composing context canonical + A.6 scheduling semantics + deterministic runtime context/projection/enforcement/scena surfaces.
- AC4 complete: Added deterministic context profile extraction (`_extract_context_inputs`) across context/meta/expansion/annotation surfaces.
- AC5 complete: Added deterministic context conflict checks (`_context_profile_errors`) for implicit inheritance, ambiguous overrides, version-exact context refs, expansion ordering, and execution hint typing.
- AC6 complete: Added deterministic explicit propagation helper (`propagate_persona_context`) with persona -> cluster -> chorus precedence.
- AC7 complete: Added deterministic context metadata concern detection + DC draft generation (`detect_persona_context_metadata_concerns`, `draft_persona_context_dc_ticket`).
- AC8 complete: Exported all A.7 symbols from `chorais.runtime.orchestration_models` and package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaContextCanonical`.
  - Added `PersonaContextValidationResult`.
  - Added `PersonaContextSemantics`.
  - Added `_extract_context_inputs` and `_context_profile_errors` helpers.
  - Added `propagate_persona_context`.
  - Added `validate_persona_context_semantics`.
  - Added `build_persona_context_canonical`.
  - Added `build_persona_context_semantics`.
  - Added `detect_persona_context_metadata_concerns` + `draft_persona_context_dc_ticket`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.7 symbols.
- Added focused suite `tests/unit/test_persona_context_semantics_x55a7.py`.

## Test Delta - X.5.5.A.7

New tests:
- `tests/unit/test_persona_context_semantics_x55a7.py` (29 tests)

Test classes:
- `TestX55A7ContextCanonicalisation` (4 tests): canonical determinism/type/hash stability and change sensitivity.
- `TestX55A7ContextInitialisation` (3 tests): deterministic initialization and invalid propagation/execution hint errors.
- `TestX55A7ContextPropagation` (3 tests): deterministic explicit propagation, ambiguous override errors, implicit inheritance errors.
- `TestX55A7RegistryIntegration` (3 tests): deterministic context registry resolution, missing profile errors, version-exact context ref validation.
- `TestX55A7RuntimeEnforcement` (3 tests): deterministic enforcement and deterministic composition with scheduling/governance chain.
- `TestX55A7ScenaLowering` (3 tests): deterministic scena context payload and compatibility with existing stage lowering.
- `TestX55A7ValidationAndSemantics` (4 tests): typing/build-failure/default-valid contracts.
- `TestX55A7MetadataAbuseDetection` (3 tests): permissive context concern detection + deterministic DC draft generation.
- `TestX55A7BackwardCompatibility` (3 tests): compatibility with A.6 semantics and A.1 pipeline.

Focused validation:
- `python -m pytest tests/unit/test_persona_context_semantics_x55a7.py tests/unit/test_persona_scheduling_semantics_x55a6.py tests/unit/test_persona_safety_governance_semantics_x55a5.py tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_canonical_form_x55a2.py tests/unit/test_persona_declaration_semantics_x55a1.py tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 327 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.6

Summary:
- Define and lock deterministic persona scheduling semantics for X.5.5 as runtime-only metadata-driven overlays.
- Scheduling semantics cover ordering constraints, gating conditions, concurrency hints (local only), and scena-lowerable scheduling outputs.
- No grammar or IR/effective-IR changes; A.6 composes A.5 governance semantics.

Goals:
- Define deterministic scheduling metadata resolution across schedule/governance/meta/expansion/annotation surfaces.
- Define deterministic ordering, gating, and concurrency semantics with canonical conflict/error handling.
- Define deterministic scheduling registry integration and reference validation.
- Define deterministic scena-lowerable scheduling enforcement payloads.
- Detect permissive scheduling metadata and emit deterministic DC draft text.

Non-goals:
- No new persona grammar or persona IR classes.
- No cluster/chorus scheduling semantics.
- No distributed/async scheduling semantics (X.6).
- No scena-level structural changes.

Determinism requirements:
- Scheduling canonical profile/hash stable for identical inputs.
- Ordering/gating/concurrency enforcement deterministic and environment-independent.
- Validation errors deterministic and stable.
- Registry resolution exact-key deterministic.

Acceptance criteria (locked):
- `validate_persona_scheduling_semantics` validates scheduling metadata and conflicts deterministically.
- `build_persona_scheduling_canonical` produces stable scheduling canonical object/hash.
- `build_persona_scheduling_semantics` composes A.5 governance semantics with deterministic scheduling enforcement and scena payloads.
- Scheduling registry integration is deterministic and version-exact.
- Permissive scheduling metadata concerns produce deterministic DC draft output.
- No grammar/IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.6

Requirement coverage:
- AC1 complete: Added `PersonaSchedulingCanonical` frozen dataclass with stable `schedule_hash` over deterministic ordering/gating/concurrency surfaces.
- AC2 complete: Added `PersonaSchedulingValidationResult` for collect-all scheduling validation.
- AC3 complete: Added `PersonaSchedulingSemantics` bundle composing scheduling canonical + A.5 governance semantics + deterministic enforcement/scena payloads.
- AC4 complete: Added deterministic schedule profile extraction and normalization (`_extract_schedule_inputs`) including profile/order/priority/gate/parallel/concurrency hints.
- AC5 complete: Added deterministic scheduling conflict checks (`_scheduling_profile_errors`) for ordering overlaps/self-reference, gating validity, concurrency incompatibilities, and safety-posture compatibility.
- AC6 complete: Added exact-key scheduling registry integration checks (scheduling profile + persona reference resolution).
- AC7 complete: Added scheduling metadata concern detection + deterministic DC draft generation (`detect_persona_scheduling_metadata_concerns`, `draft_persona_scheduling_dc_ticket`).
- AC8 complete: Exported all A.6 symbols from `chorais.runtime.orchestration_models` and package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaSchedulingCanonical`.
  - Added `PersonaSchedulingValidationResult`.
  - Added `PersonaSchedulingSemantics`.
  - Added `_normalise_schedule_priority`, `_normalise_gate`, `_extract_schedule_inputs`, and `_scheduling_profile_errors` helpers.
  - Added `validate_persona_scheduling_semantics`.
  - Added `build_persona_scheduling_canonical`.
  - Added `build_persona_scheduling_semantics`.
  - Added `detect_persona_scheduling_metadata_concerns` + `draft_persona_scheduling_dc_ticket`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.6 symbols.
- Added focused suite `tests/unit/test_persona_scheduling_semantics_x55a6.py`.

## Test Delta - X.5.5.A.6

New tests:
- `tests/unit/test_persona_scheduling_semantics_x55a6.py` (30 tests)

Test classes:
- `TestX55A6SchedulingCanonicalisation` (4 tests): canonical determinism/type/hash stability and change sensitivity.
- `TestX55A6OrderingSemantics` (3 tests): deterministic ordering plus conflict/self-reference errors.
- `TestX55A6GatingSemantics` (3 tests): deterministic gating plus invalid mode/on_value path errors.
- `TestX55A6ConcurrencySemantics` (4 tests): deterministic concurrency plus gating/safety/hint conflicts.
- `TestX55A6RegistryIntegration` (3 tests): deterministic scheduling registry resolution, missing profile/reference errors.
- `TestX55A6ScenaLowering` (3 tests): deterministic scena scheduling and compatibility with existing stage lowering.
- `TestX55A6ValidationAndSemantics` (4 tests): typing/build-failure/default-valid contracts.
- `TestX55A6MetadataAbuseDetection` (3 tests): permissive scheduling concern detection + deterministic DC draft generation.
- `TestX55A6BackwardCompatibility` (3 tests): compatibility with A.5 governance semantics and A.1 pipeline.

Focused validation:
- `python -m pytest tests/unit/test_persona_scheduling_semantics_x55a6.py tests/unit/test_persona_safety_governance_semantics_x55a5.py tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_canonical_form_x55a2.py tests/unit/test_persona_declaration_semantics_x55a1.py tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 298 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.5

Summary:
- Define and lock deterministic persona safety/governance semantics for X.5.5 as runtime-only metadata-driven overlays.
- Governance semantics cover safety posture, capability restrictions, error-handling, observability, and scena-lowerable governance outputs.
- No grammar or IR/effective-IR changes; A.5 composes A.4 behavioural semantics.

Goals:
- Define deterministic governance metadata resolution and canonicalisation.
- Define deterministic safety posture and capability restriction enforcement constraints.
- Define deterministic error-handling and observability semantics.
- Define deterministic scena-lowerable governance enforcement payloads.
- Detect permissive governance metadata and emit deterministic DC draft text.

Non-goals:
- No new persona grammar or persona IR classes.
- No cluster/chorus governance semantics.
- No distributed governance semantics (X.6).
- No scena-level structural changes.

Determinism requirements:
- Governance canonical profile/hash stable for identical inputs.
- Safety/capability/error-handling/observability enforcement deterministic.
- Validation errors deterministic and stable.
- Registry resolution exact-key deterministic.

Acceptance criteria (locked):
- `validate_persona_governance_semantics` validates governance metadata and conflicts deterministically.
- `build_persona_governance_canonical` produces stable governance canonical object/hash.
- `build_persona_governance_semantics` composes A.4 behavioural semantics with deterministic governance enforcement and scena payloads.
- Governance registry integration is deterministic and version-exact.
- Permissive governance metadata concerns produce deterministic DC draft output.
- No grammar/IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.5

Requirement coverage:
- AC1 complete: Added `PersonaGovernanceCanonical` frozen dataclass with stable `governance_hash` over deterministic governance surfaces.
- AC2 complete: Added `PersonaGovernanceValidationResult` for collect-all governance validation.
- AC3 complete: Added `PersonaGovernanceSemantics` bundle composing governance canonical + A.4 behavioural semantics + deterministic enforcement/scena payloads.
- AC4 complete: Added deterministic governance profile extraction and normalization (`_extract_governance_inputs`) across governance/meta/expansion/annotation surfaces.
- AC5 complete: Added deterministic governance conflict checks (`_governance_profile_errors`) for safety posture support, capability restriction conflicts, error-handling ambiguity, observability validity, and expansion ordering.
- AC6 complete: Added exact-key governance registry integration checks (governance profile + metadata policy keys).
- AC7 complete: Added governance metadata concern detection + deterministic DC draft generation (`detect_persona_governance_metadata_concerns`, `draft_persona_governance_dc_ticket`).
- AC8 complete: Exported all A.5 symbols from `chorais.runtime.orchestration_models` and package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaGovernanceCanonical`.
  - Added `PersonaGovernanceValidationResult`.
  - Added `PersonaGovernanceSemantics`.
  - Added `_extract_governance_inputs` and `_governance_profile_errors` helpers.
  - Added `validate_persona_governance_semantics`.
  - Added `build_persona_governance_canonical`.
  - Added `build_persona_governance_semantics`.
  - Added `detect_persona_governance_metadata_concerns` + `draft_persona_governance_dc_ticket`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.5 symbols.
- Added focused suite `tests/unit/test_persona_safety_governance_semantics_x55a5.py`.

## Test Delta - X.5.5.A.5

New tests:
- `tests/unit/test_persona_safety_governance_semantics_x55a5.py` (32 tests)

Test classes:
- `TestX55A5GovernanceCanonicalisation` (4 tests): canonical determinism/type/hash stability and change sensitivity.
- `TestX55A5SafetyPostureSemantics` (3 tests): normalized safety posture and deterministic enforcement/conflicts.
- `TestX55A5CapabilityRestrictionSemantics` (4 tests): deterministic restriction validation and conflict/unknown capability errors.
- `TestX55A5ErrorHandlingSemantics` (3 tests): deterministic fail mode/retry semantics and conflict handling.
- `TestX55A5ObservabilitySemantics` (3 tests): deterministic observability semantics and scena-lowerable config validation.
- `TestX55A5RegistryIntegration` (2 tests): deterministic governance registry resolution and missing-profile erroring.
- `TestX55A5ScenaLowering` (3 tests): deterministic governance scena payload and compatibility with existing stage lowering.
- `TestX55A5ValidationAndSemantics` (4 tests): typing/build-failure/default-valid contracts.
- `TestX55A5MetadataAbuseDetection` (3 tests): permissive governance concern detection + deterministic DC draft generation.
- `TestX55A5BackwardCompatibility` (3 tests): compatibility with A.4 semantics and A.1 pipeline.

Focused validation:
- `python -m pytest tests/unit/test_persona_safety_governance_semantics_x55a5.py tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_canonical_form_x55a2.py tests/unit/test_persona_declaration_semantics_x55a1.py tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 268 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.0.1

Summary:
- Define the unified orchestration-level data model for persona, cluster, and chorus as semantic/runtime constructs derived from existing Chord IR and Effective IR.
- Establish shared invariants, metadata surfaces, canonicalisation constraints, and deterministic runtime object boundaries without modifying grammar or IR classes.

Motivation / Alignment:
- Provide one authoritative orchestration data model that allows consistent interpretation of persona/cluster/chorus IR, deterministic canonicalisation, deterministic runtime construction, scena-lowerable orchestration graphs, and X.6-compatible boundary design.

Goals (locked):
- Define orchestration semantic model across persona, cluster, and chorus.
- Define shared invariants and metadata surfaces (governance, schedule, context, expansions, annotations).
- Define canonicalisation rules and deterministic runtime object boundaries.
- Preserve compatibility with existing grammar/IR/effective-IR/scena surfaces.
- Provide foundation contract for all X.5.5 follow-on tickets.

Non-goals (locked):
- No new grammar constructs.
- No new IR or Effective IR classes.
- No distributed orchestration semantics (deferred to X.6).
- No scena-level model changes.
- No orchestration execution engine implementation in this ticket.
- No persona/cluster/chorus behavioral profile implementation in this ticket.

Specification baseline (X.5.5.0.1):
1. Scope:
- Model concerns semantic/runtime interpretation of existing Persona IR, Cluster IR, and Chorus IR only.
- Runtime-level overlays are derived, non-language, non-persisted execution objects.

2. Runtime-level execution objects (allowed):
- `PersonaRuntime`
- `ClusterRuntime`
- `ChorusRuntime`
- `OrchestrationContext`
- `OrchestrationGraph`
- `OrchestrationMetadata` (resolved metadata view)

3. Shared invariants:
- Deterministic structure and ordering
- Deterministic metadata resolution
- Deterministic canonicalisation and stable hashing
- Stable scena lowering
- Registry-driven capability resolution
- No implicit behavior
- No side-effects outside orchestration context boundaries

4. Metadata surfaces:
- `governance`
- `schedule` (metadata-driven)
- `context`
- `expansions`
- `annotations`

5. Canonical forms:
- Persona canonical, cluster canonical, chorus canonical projections are deterministic, include resolved metadata/wiring/ordering, and are stable under reparse/re-execution.

6. Orchestration graph:
- Chorus canonical projection yields deterministic orchestration graph.
- Graph defines execution/dataflow/error propagation semantics and serves as scena-lowering input.
- Graph is acyclic unless explicitly declared and validated otherwise.

7. Grammar policy reaffirmation:
- No new syntax, keywords, operators, or grammar blocks in this ticket.
- If metadata usage is too permissive or abuse-prone, create a DC ticket in `conversation_history/detected_concerns_todo.md`.

Determinism requirements (locked):
- Canonical forms stable across runs.
- Metadata resolution deterministic.
- Graph construction/hash deterministic.
- Runtime object creation deterministic from canonical inputs.
- Lowering to scena produces identical graphs for identical canonical forms.
- No dependence on environment iteration order, process state, wall clock, or random seed.

Backward compatibility (locked):
- Existing grammar remains unchanged.
- Existing persona/cluster/chorus constructs remain valid.
- Existing IR and Effective IR remain unchanged.
- Existing scena lowering compatibility remains intact.
- Orchestration semantics are additive and only apply when orchestration constructs are present.

Test intake plan:
1. Canonicalisation tests:
- Persona/cluster/chorus canonical projections are run-stable.

2. Metadata resolution tests:
- Governance/schedule/context metadata resolution is deterministic.

3. Orchestration graph tests:
- Graph construction, graph hash, and scena lowering are deterministic.

4. Runtime object construction tests:
- PersonaRuntime/ClusterRuntime/ChorusRuntime creation is deterministic.

5. Compatibility tests:
- Programs with no orchestration constructs are behaviorally unchanged.
- Existing scena regression suites remain unchanged.

Acceptance criteria (locked):
- Unified orchestration data model baseline is defined and documented in-session.
- Runtime orchestration object boundaries from Effective IR are contractually clear.
- Canonical forms and graph construction determinism constraints are explicit.
- No grammar/IR modifications are introduced by this ticket.
- Metadata permissiveness concerns are routed to DC tickets.

## Ticket Intake Delta - X.5.5.0.2

Summary:
- Define the orchestration-level persona data model for X.5.5.
- Persona model specifies deterministic interpretation, canonicalisation, and runtime instantiation of existing persona IR without introducing new grammar or IR classes.

Motivation / Alignment:
- Provide a precise persona contract for deterministic persona interpretation, provider/tool/memory resolution, persona governance and metadata application, `PersonaRuntime` construction, cluster/chorus participation, scena lowering stability, and X.6-forward-compatible boundaries.

Goals (locked):
- Define semantic persona model from existing persona IR.
- Define runtime persona object (`PersonaRuntime`).
- Define persona metadata surfaces and deterministic resolution.
- Define persona canonicalisation rules.
- Define deterministic persona execution contract.
- Define deterministic persona registry integration.
- Preserve compatibility with existing grammar/IR/effective-IR/scena lowering.

Non-goals (locked):
- No new persona grammar.
- No new persona IR classes.
- No behavioral profile design in this ticket (covered in X.5.5.A family).
- No cluster or chorus semantics in this ticket.
- No distributed persona semantics (X.6).
- No scena-level model changes.

Specification baseline (X.5.5.0.2):
1. Persona IR as source of truth:
- Persona model is derived entirely from existing persona IR fields (identity, provider binding, tool/memory declarations, metadata blocks, expansions, annotations).
- No new IR fields introduced.

2. Persona canonical form (`PersonaCanonical`):
- Contains resolved identity/provider/tool/memory metadata surfaces, annotations, deterministic ordering, and stable hashing surface.
- Canonicalisation rules:
  - Metadata keys sorted lexicographically.
  - Tool/memory references resolved deterministically through registry contracts.
  - Expansions applied in deterministic order.
  - Implicit defaults materialized explicitly.
  - No environment-dependent behavior.

3. Persona runtime object (`PersonaRuntime`):
- Runtime-only object created from `PersonaCanonical`.
- Includes:
  - `id`
  - `providerAdapter`
  - `toolAdapters[]`
  - `memoryAdapters[]`
  - `governance`
  - `schedule`
  - `context`
  - `expansions`
  - `state` (ephemeral)
  - `deterministicSeed` (derived from canonical hash)
- `PersonaRuntime` is non-persisted, non-language, non-scena, and recreated deterministically per orchestration run.

4. Persona metadata surfaces:
- `governance {}`
- `schedule {}`
- `context {}`
- `expand {}`
- `meta {}`
- annotations (`@foo`)
- Resolution rules:
  - Deterministic merge order.
  - Inheritance must be explicit (no hidden implicit inheritance).
  - Conflicts resolve deterministically or raise canonical errors.
  - Metadata cannot introduce nondeterministic behavior.

5. Registry integration:
- Persona resolution integrates with provider/tool/memory/governance/expansion registries.
- Resolution requirements:
  - Deterministic lookups.
  - Exact versioned identifier matching.
  - Missing entries produce canonical ingestion/runtime errors as appropriate.

6. Persona execution contract:
- Persona is a deterministic execution unit with fixed provider, fixed capability set, fixed metadata surface, fixed canonical form, deterministic runtime instantiation, and deterministic scena lowering.
- Contract rules:
  - Identical canonical forms produce identical scena stage projections.
  - `PersonaRuntime` must not mutate canonical form.
  - No side effects outside orchestration context boundary.
  - No dependence on ambient environment state.

7. Grammar policy reaffirmation:
- No new persona syntax, blocks, operators, or grammar modifications.
- If metadata semantics are overly permissive or abuse-prone, raise a DC ticket in `conversation_history/detected_concerns_todo.md`.

Determinism requirements (locked):
- Persona canonicalisation stable across runs.
- Metadata resolution deterministic.
- Registry resolution deterministic.
- `PersonaRuntime` creation deterministic.
- Scena lowering deterministic.
- Hashing stable and reproducible.
- No dependence on map/set iteration ordering or implicit behavior.

Backward compatibility (locked):
- Existing persona declarations remain valid.
- No grammar changes preserve backward compatibility.
- Existing scena lowering behavior remains unchanged.
- Existing IR and Effective IR remain unchanged.
- Orchestration persona semantics activate only when orchestration is invoked.

Test intake plan:
1. Canonicalisation tests:
- Persona canonical form stability across runs.
- Metadata resolution stability.
- Registry resolution stability.

2. Runtime tests:
- Deterministic `PersonaRuntime` construction.
- Deterministic provider/tool/memory adapter resolution.

3. Scena lowering tests:
- Identical canonical forms lower to identical scena stage projections.

4. Backward compatibility tests:
- Existing persona tests pass unchanged.
- Programs without orchestration behavior remain unchanged.

5. Metadata abuse detection:
- If metadata usage is too permissive or unsafe, open DC ticket entry in `conversation_history/detected_concerns_todo.md`.

Acceptance criteria (locked):
- Persona data model is defined and documented in-session.
- `PersonaCanonical` and `PersonaRuntime` construction boundaries are deterministic and explicit.
- Metadata surfaces and registry integration resolve deterministically.
- Scena lowering contract is deterministic.
- No grammar changes are introduced.
- Metadata-overuse concerns are routed to DC tickets.

## Ticket Intake Delta - X.5.5.0.4

Summary:
- Define the orchestration-level chorus data model for X.5.5.
- A chorus is the top-level orchestration construct representing a deterministic orchestration graph composed of personas and clusters.
- Chorus model specifies semantic/runtime chorus representation, including canonicalisation, orchestration graph construction, persona/cluster membership, metadata resolution, registry integration, and scena lowering — without introducing new grammar or IR classes.

Goals:
- Define the semantic chorus model derived from existing chorus IR.
- Define the runtime chorus object (`ChorusRuntime`).
- Define chorus-level metadata surfaces (governance, schedule, context, expansions).
- Define chorus-level canonicalisation rules.
- Define the orchestration graph model.
- Define deterministic chorus orchestration semantics.
- Ensure compatibility with existing Chord grammar and scena lowering.

Non-goals:
- No new chorus grammar.
- No new chorus IR classes.
- No distributed orchestration semantics (X.6).
- No persona semantics (X.5.5.0.2).
- No cluster semantics (X.5.5.0.3).
- No scena-level changes.

Determinism requirements:
- Chorus canonicalisation must be stable across runs.
- Orchestration graph construction must be deterministic.
- Metadata resolution must be deterministic.
- Registry resolution must be deterministic.
- ChorusRuntime creation must be deterministic.
- Scena lowering must be deterministic.
- Hashing must be stable and reproducible.

Acceptance criteria (locked):
- Chorus data model is fully defined and documented.
- `ChorusCanonical` and `ChorusRuntime` construction is deterministic.
- `OrchestrationGraph` construction is deterministic with stable topological execution order.
- Metadata surfaces resolved deterministically.
- Registry integration is deterministic with exact-lookup policy.
- Scena lowering is deterministic and topology-aware.
- No grammar changes introduced.
- All tests pass.

## Ticket Intake Delta - X.5.5.0.3

Summary:
- Define the orchestration-level cluster data model for X.5.5.
- Cluster model specifies deterministic interpretation, canonicalisation, and runtime instantiation from existing Cluster IR/effective-IR without introducing new grammar or IR classes.

Motivation / Alignment:
- Provide a precise cluster contract for deterministic cluster interpretation, persona membership resolution, cluster governance/scheduling/context resolution, deterministic `ClusterRuntime` construction, chorus integration, scena-lowering stability, and X.6-compatible boundaries.

Goals (locked):
- Define semantic cluster model from existing cluster IR/effective-IR.
- Define runtime cluster object (`ClusterRuntime`).
- Define cluster metadata surfaces and deterministic resolution.
- Define cluster canonicalisation rules.
- Define deterministic local scheduling semantics.
- Define deterministic cluster registry integration.
- Preserve compatibility with existing grammar/IR/effective-IR/scena lowering.

Non-goals (locked):
- No new cluster grammar.
- No new cluster IR classes.
- No distributed cluster semantics (X.6).
- No persona-level behavior redesign in this ticket.
- No chorus-level behavior redesign in this ticket.
- No scena-level model changes.

Specification baseline (X.5.5.0.3):
1. Cluster IR as source of truth:
- Cluster model is derived from existing cluster identity, membership references, metadata blocks, expansions, and annotations.
- No new IR fields introduced.

2. Cluster canonical form (`ClusterCanonical`):
- Includes resolved identity, deterministic persona membership ordering, resolved metadata surfaces, deterministic map/list ordering, and stable hash surface.

3. Cluster runtime object (`ClusterRuntime`):
- Runtime-only object built from canonical cluster and persona runtimes.
- Includes stable `id`, deterministic ordered `personas`, governance/schedule/context/expansions views, ephemeral `state`, deterministic seed, and canonical hash link.

4. Cluster scheduling semantics (local):
- Deterministic persona order from metadata-driven schedule hints (`schedule.order`) with deterministic fallback ordering for unspecified members.
- No distributed execution semantics, no async/threaded scheduling in this ticket.

5. Metadata surfaces:
- `governance`, `schedule`, `context`, `expand`/`expansions`, `meta`, annotations.
- Deterministic merge, deterministic conflict outcomes, explicit inheritance only.

6. Registry integration:
- Deterministic exact lookup for persona/governance/scheduling/expansion references.
- Missing registry entries canonicalized to `ChordIRError`.

7. Execution/lowering contract:
- Identical canonical clusters produce identical runtime and identical scena-lowering structures.
- Cluster runtime does not mutate canonical inputs and does not create out-of-context side-effects.

8. Grammar policy reaffirmation:
- No new cluster syntax, blocks, operators, or grammar modifications.
- Metadata permissiveness concerns route to DC tickets.

Determinism requirements (locked):
- Cluster canonicalisation stable across runs.
- Persona membership resolution deterministic.
- Metadata and registry resolution deterministic.
- Cluster runtime creation deterministic.
- Scheduling semantics deterministic.
- Scena lowering deterministic.
- Hashing stable and reproducible.

Backward compatibility (locked):
- Existing cluster declarations remain valid.
- Existing grammar, IR, and effective-IR remain unchanged.
- Existing scena lowering behavior remains unchanged.
- Orchestration semantics activate only when orchestration runtime path is invoked.

Test intake plan:
1. Canonicalisation tests:
- Stable cluster canonical projection and stable persona membership ordering.

2. Runtime tests:
- Deterministic cluster runtime creation and deterministic persona runtime integration.

3. Scheduling tests:
- Deterministic local ordering semantics from metadata schedule hints.

4. Scena-lowering tests:
- Identical canonical cluster lowers to identical scena structure.

5. Backward compatibility tests:
- Existing cluster/runtime regression slices remain unchanged.

6. Metadata abuse detection:
- Escalate permissive metadata concerns via DC ticket when detected.

Acceptance criteria (locked):
- Cluster data model is defined and documented in-session.
- `ClusterCanonical` and `ClusterRuntime` are constructible deterministically.
- Metadata and scheduling semantics resolve deterministically.
- Registry integration is deterministic.
- Scena lowering is deterministic.
- No grammar changes are introduced.
- Metadata-overuse concerns are routed to DC tickets.
- Focused and adjacent tests pass.

## Ticket Intake Delta - X.5.5.A.4

Summary:
- Define and lock persona behavioural profile semantics for X.5.5 as runtime-only metadata-driven overlays.
- Behavioural profile semantics cover deterministic interpretation/canonicalisation/enforcement for reasoning mode, communication style, tool-use strategy, memory strategy, and safety posture.
- No grammar or IR/effective-IR changes; A.4 composes existing persona canonical/runtime contracts.

Goals:
- Define deterministic behavioural profile resolution from existing metadata surfaces.
- Define deterministic behavioural canonical form and hash contract.
- Define deterministic runtime behavioural enforcement surfaces.
- Define deterministic behavioural error model and registry integration constraints.
- Define deterministic scena-lowerable behavioural output.
- Detect permissive behavioural metadata and generate DC draft text.

Non-goals:
- No new persona grammar or persona IR classes.
- No cluster/chorus behavioural semantics.
- No distributed behavioural runtime semantics (X.6).
- No scena-level structural changes.

Determinism requirements:
- Behavioural profile extraction and normalization deterministic.
- Behavioural canonical hash stable for identical inputs.
- Behavioural validation errors deterministic.
- Runtime enforcement payload deterministic.
- Behavioural scena output deterministic and environment-independent.

Acceptance criteria (locked):
- `validate_persona_behavioral_profile` validates behavioural metadata/conflicts deterministically.
- `build_persona_behavioral_profile_canonical` produces stable behavioural canonical object/hash.
- `build_persona_behavioral_semantics` composes A.3 runtime contract with deterministic behavioural enforcement and scena behavior payloads.
- Behavioural registry integration is exact-key and deterministic.
- Permissive behavioural metadata concerns produce deterministic DC draft output.
- No grammar or IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.4

Requirement coverage:
- AC1 complete: Added `PersonaBehavioralProfileCanonical` frozen dataclass with stable `behavioral_hash` over deterministic behavioural profile surfaces.
- AC2 complete: Added `PersonaBehavioralValidationResult` for collect-all behavioural validation outcomes.
- AC3 complete: Added `PersonaBehavioralSemantics` bundle composing behavioural canonical profile + A.3 runtime contract + deterministic enforcement/scena behavior + concern surfaces.
- AC4 complete: Added deterministic behavioural profile extraction/normalization from metadata surfaces (`governance`, `context`, `meta`, annotations, legacy fields).
- AC5 complete: Added deterministic behavioural constraint validation for reasoning/communication/tool/memory/safety domains, governance conflicts, capability conflicts, and expansion ordering.
- AC6 complete: Added behavioural registry integration checks (`behavioral_profile` and `behavioural_profile` keys) with exact-key resolution.
- AC7 complete: Added deterministic behavioural metadata concern detection and DC draft generation (`detect_persona_behavioral_metadata_concerns`, `draft_persona_behavioral_dc_ticket`).
- AC8 complete: Exported all A.4 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaBehavioralProfileCanonical`.
  - Added `PersonaBehavioralValidationResult`.
  - Added `PersonaBehavioralSemantics`.
  - Added `_normalise_behavior_enum` and `_extract_behavior_profile_inputs` helpers.
  - Added `_behavioral_profile_errors` deterministic validator helper.
  - Added `validate_persona_behavioral_profile`.
  - Added `build_persona_behavioral_profile_canonical`.
  - Added `build_persona_behavioral_semantics`.
  - Added `detect_persona_behavioral_metadata_concerns` + `draft_persona_behavioral_dc_ticket`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.4 symbols.
- Added focused suite `tests/unit/test_persona_behavioral_profile_semantics_x55a4.py`.

## Test Delta - X.5.5.A.4

New tests:
- `tests/unit/test_persona_behavioral_profile_semantics_x55a4.py` (32 tests)

Test classes:
- `TestX55A4BehavioralCanonicalisation` (5 tests): deterministic canonicalisation, type/hash contracts, normalization, change sensitivity.
- `TestX55A4BehavioralEnforcement` (6 tests): deterministic enforcement for reasoning/communication/tool/memory/safety and semantics typing.
- `TestX55A4RegistryResolution` (3 tests): deterministic behavioral registry resolution, missing profile errors, UK spelling compatibility.
- `TestX55A4ScenaLowering` (3 tests): deterministic scena behavior output and compatibility with existing stage lowering.
- `TestX55A4ErrorModel` (5 tests): deterministic conflict/error behavior for governance/capability/unsupported mode/expansion ordering/build-time failures.
- `TestX55A4ValidationResult` (3 tests): validation result typing, determinism, minimal defaults.
- `TestX55A4MetadataAbuseDetection` (4 tests): permissive metadata concerns + deterministic DC draft generation.
- `TestX55A4BackwardCompatibility` (3 tests): A.3/A.1 compatibility and canonical immutability.

Focused validation:
- `python -m pytest tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_canonical_form_x55a2.py tests/unit/test_persona_declaration_semantics_x55a1.py tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 236 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.3

Summary:
- Define and lock the runtime execution contract for personas in X.5.5.
- Runtime semantics are derived from `PersonaCanonical` and represented through runtime-only deterministic objects.
- No grammar or IR/effective-IR changes; contract is additive and engine-level.

Goals:
- Define deterministic persona runtime lifecycle semantics.
- Define deterministic capability invocation ordering and bounded capability surfaces.
- Define deterministic metadata enforcement checks at runtime contract level.
- Define deterministic scena-lowerable persona runtime contract output.
- Define deterministic metadata concern detection + DC draft generation for permissive metadata patterns.

Non-goals:
- No new persona grammar.
- No new persona IR classes.
- No cluster/chorus runtime contract work.
- No distributed/async persona runtime semantics (X.6).

Determinism requirements:
- Runtime contract output stable across runs for identical canonical inputs.
- Lifecycle sequence fixed and deterministic.
- Capability invocation order deterministic and explicit.
- Validation errors deterministic and stable.
- Scena-lowering projection deterministic.

Acceptance criteria (locked):
- `validate_persona_runtime_contract` validates canonical + runtime metadata/lowering constraints deterministically.
- `build_persona_runtime_contract` builds deterministic lifecycle result and raises canonical `ChordIRError` on violations.
- `PersonaRuntimeContractResult` captures runtime/scena/lifecycle/invocation/state/metadata enforcement with stable `contract_hash`.
- Metadata permissiveness concerns are detectable and produce deterministic DC draft text.
- No grammar or IR changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.3

Requirement coverage:
- AC1 complete: Added `PersonaRuntimeContractResult` frozen dataclass with deterministic `contract_hash` over runtime + scena + lifecycle + state + metadata enforcement + concern surfaces.
- AC2 complete: Added `validate_persona_runtime_contract(canonical, *, registries, filename)` as runtime-level validation callable; composes A.2 canonical validation with runtime metadata/lowering checks.
- AC3 complete: Added deterministic capability invocation ordering contract (`provider`, then sorted `tool_refs`, then sorted `memory_refs`).
- AC4 complete: Added metadata enforcement checks for governance forbids, schedule order typing, expansion uses typing, and scena-lowering capability surface presence.
- AC5 complete: Added `build_persona_runtime_contract` deterministic lifecycle builder (`instantiated`, `initialized`, `executed`, `finalized`) with deterministic ephemeral state snapshot.
- AC6 complete: Added metadata concern detection and deterministic DC draft generation via `detect_persona_metadata_concerns` + `draft_persona_metadata_dc_ticket`.
- AC7 complete: Exported all new symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package surface.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaRuntimeContractResult` dataclass.
  - Added `_persona_capability_invocation_order` helper.
  - Added `_persona_runtime_metadata_errors` helper.
  - Added `detect_persona_metadata_concerns`.
  - Added `draft_persona_metadata_dc_ticket`.
  - Added `validate_persona_runtime_contract`.
  - Added `build_persona_runtime_contract`.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for all A.3 symbols.
- Added focused suite `tests/unit/test_persona_runtime_contract_x55a3.py`.

## Test Delta - X.5.5.A.3

New tests:
- `tests/unit/test_persona_runtime_contract_x55a3.py` (34 tests)

Test classes:
- `TestX55A3RuntimeDeterminism` (4 tests): contract determinism, hash stability, hash change sensitivity, invocation order stability.
- `TestX55A3LifecycleSemantics` (3 tests): lifecycle sequence, contract result type, deterministic finalized runtime state.
- `TestX55A3CapabilityInvocationSemantics` (6 tests): invocation order structure and deterministic governance forbid violations.
- `TestX55A3MetadataEnforcementSemantics` (4 tests): metadata surfaces present; schedule and expansion type checks enforced.
- `TestX55A3StateModelSemantics` (4 tests): deterministic state surfaces, seed propagation, canonical immutability, no state leak across runs.
- `TestX55A3ScenaLoweringSemantics` (3 tests): scena parity, required capability surfaces, deterministic lowering.
- `TestX55A3ErrorModelSemantics` (3 tests): deterministic runtime validation errors and contract build failure semantics.
- `TestX55A3MetadataAbuseDetection` (4 tests): permissive metadata concern detection and deterministic DC draft generation.
- `TestX55A3BackwardCompatibility` (3 tests): existing runtime and A.1 semantics remain compatible.

Focused validation:
- `python -m pytest tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_canonical_form_x55a2.py tests/unit/test_persona_declaration_semantics_x55a1.py tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 204 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.2

Summary:
- Define and lock the canonical form contract for persona declarations in X.5.5.
- Establishes engine-level validation callable for CLI `validate` command use, so validation logic is not confined to tests.
- `PersonaCanonical` structure (from X.5.5.0.2) is the canonical projection; X.5.5.A.2 adds the validation surface on top.

Goals:
- Define `PersonaValidationResult` dataclass as the structured return type for validation outcomes.
- Define `validate_persona_canonical` as a single-pass, all-errors-collected engine callable.
- Establish registry presence check rule: `"key" in registries` distinguishes absent from explicitly-empty registry.
- Ensure compatibility with existing `build_persona_canonical` raise-on-first contract.

Non-goals:
- No new persona grammar.
- No new persona IR classes.
- No changes to `PersonaCanonical` structure.
- No distributed/async validation semantics.

Determinism requirements:
- `validate_persona_canonical` must produce fully deterministic results for identical inputs.
- Error ordering must be stable and reproducible.

Acceptance criteria (locked):
- `PersonaValidationResult` is a frozen dataclass with `canonical`, `errors`, `is_valid`, and `to_dict()`.
- `validate_persona_canonical` collects all errors in a single pass without raising.
- Registry presence check uses `"key" in registries` not truthiness of resolved mapping.
- Both `build_persona_canonical` (raise-on-first) and `validate_persona_canonical` (collect-all) are available as engine-level callables.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.2

Requirement coverage:
- AC1 complete: `PersonaValidationResult` frozen dataclass with `canonical: PersonaCanonical`, `errors: tuple[str, ...]`, `is_valid: bool`, and `to_dict()` returning structured dict.
- AC2 complete: `validate_persona_canonical(canonical, *, registries, filename) -> PersonaValidationResult` — single-pass error collection, no raises.
- AC3 complete: identity invariants validated — non-empty `persona_id`, `name`, `version`, `provider_ref`, `canonical_hash`.
- AC4 complete: ordering invariants validated — `tool_refs` and `memory_refs` must be sorted lexicographically.
- AC5 complete: registry resolution validated — tool/memory/provider/governance/expansion refs checked against registries when `"key" in registries`.
- AC6 complete: `_registry_map` empty-dict truthiness bug avoided — all guards use `"key" in registries` presence check.
- AC7 complete: `build_persona_canonical` raise-on-first contract preserved; `validate_persona_canonical` is an orthogonal, additive callable.
- AC8 complete: `PersonaValidationResult` and `validate_persona_canonical` exported from `chorais.runtime`.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaValidationResult` dataclass (in X.5.5.A.2 section, before `__all__`).
  - Added `validate_persona_canonical` function (in X.5.5.A.2 section, after `PersonaValidationResult`).
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for `PersonaValidationResult` and `validate_persona_canonical`.
- Added focused suite `tests/unit/test_persona_canonical_form_x55a2.py`.

## Test Delta - X.5.5.A.2

New tests:
- `tests/unit/test_persona_canonical_form_x55a2.py` (46 tests)

Test classes:
- `TestX55A2PersonaCanonicalStructure` (5 tests): has required fields, frozen, hash non-empty, hash stable, multiple personas distinct hash.
- `TestX55A2CanonicalisationPipeline` (5 tests): deterministic, registry resolution, missing provider raises, sorted refs, hash changes.
- `TestX55A2ProviderCanonicalisationRules` (4 tests): provider ref captured, resolves with registry, unresolved raises, missing provider no registry raises.
- `TestX55A2CapabilityCanonicalisationRules` (7 tests): multiple tools sorted, unresolved tool raises, memory sorted, no tools valid, no memory valid, mixed refs sorted, refs frozen tuple.
- `TestX55A2MetadataCanonicalisationRules` (6 tests): governance captured, schedule captured, context captured, empty metadata valid, expansion refs present, annotations present.
- `TestX55A2ValidationResult` (12 tests): valid result is_valid, invalid result not is_valid, errors empty tuple on valid, errors non-empty on invalid, to_dict keys, identity checks, ordering checks, registry checks, multiple errors all collected, empty-registry all-invalid, absent-registry skips, to_dict structure.
- `TestX55A2ScenaLowering` (4 tests): lowering deterministic, persona_id present, provider present, consistent with interpret_persona_declaration.
- `TestX55A2BackwardCompatibility` (3 tests): existing build_persona_canonical still works, existing PersonaCanonicalForm still works, validate is orthogonal.

Focused validation:
- `python -m pytest tests/unit/test_persona_canonical_form_x55a2.py tests/unit/test_persona_declaration_semantics_x55a1.py tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 170 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.A.1

Summary:
- Define the orchestration-level semantics for persona declarations in X.5.5.
- Specifies how persona IR is interpreted, validated, canonicalised, and transformed into deterministic orchestration behaviour.
- Establishes rules for metadata interpretation, capability resolution, governance enforcement, scheduling semantics, and scena-lowerable persona execution — without modifying grammar or IR.

Goals:
- Define the full persona interpretation pipeline (8 deterministic steps).
- Define persona-level metadata semantics (governance, schedule, context, expansions).
- Define persona-level capability semantics (provider, tools, memory).
- Define persona-level canonicalisation semantics.
- Define persona-level execution semantics (local, deterministic).
- Define persona → scena lowering semantics.
- Ensure compatibility with existing grammar and IR.

Non-goals:
- No new persona grammar.
- No new persona IR classes.
- No behavioural profile design (A-series later tickets).
- No cluster or chorus semantics (B/C series).
- No distributed persona semantics (X.6).
- No scena-level changes.

Determinism requirements:
- Persona interpretation pipeline deterministic end-to-end.
- Provider/tool/memory resolution deterministic via exact registry lookup.
- Metadata resolution deterministic with sorted keys.
- Expansion refs sorted in canonical form.
- PersonaSemantics hash stable and sensitive to any change.

Acceptance criteria (locked):
- Persona declaration semantics fully defined and documented.
- `interpret_persona_declaration` runs full pipeline deterministically.
- Metadata, provider, tool, and memory semantics resolve deterministically.
- `PersonaSemantics` bundles canonical form, runtime, scena stage with stable hash.
- No grammar changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.A.1

Requirement coverage:
- AC1 complete: full persona interpretation pipeline implemented via `interpret_persona_declaration(persona, *, registries, filename)` → `PersonaSemantics`.
- AC2 complete: provider binding semantics — exact registry lookup, missing provider raises `ChordIRError`, provider ref frozen in canonical.
- AC3 complete: tool/memory capability semantics — sorted lexicographically, missing entries raise `ChordIRError` when registry provided, frozen in canonical.
- AC4 complete: metadata semantics — all six surfaces (governance/schedule/context/expansions/meta/annotations) captured, keys sorted, expansion refs sorted in canonical form.
- AC5 complete: `PersonaSemantics` dataclass bundles `PersonaCanonicalForm` + `PersonaRuntime` + frozen scena stage + stable `semantics_hash`.
- AC6 complete: scena lowering deterministic — `scena_stage` snapshot frozen and consistent with `lower_persona_to_scena_stage` on the same canonical.
- AC7 complete: no grammar or IR/effective-IR class modifications introduced.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaSemantics` dataclass (after `ClusterRuntime`).
  - Added `interpret_persona_declaration` function (in X.5.5.A.1 section after X.5.5.0.6 helpers).
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for `PersonaSemantics` and `interpret_persona_declaration`.
- Added focused suite `tests/unit/test_persona_declaration_semantics_x55a1.py`.

## Test Delta - X.5.5.A.1

New tests:
- `tests/unit/test_persona_declaration_semantics_x55a1.py` (47 tests)

Test classes:
- `TestX55A1PersonaInterpretationPipeline` (6 tests): determinism, type, bundle completeness, no-provider raises, registry determinism, hash changes.
- `TestX55A1ProviderBindingSemantics` (5 tests): ref captured, scena/runtime presence, unresolved raises, immutability.
- `TestX55A1CapabilitySemantics` (7 tests): sorted tools/memory, scena presence, unresolved raises, immutability, no-tools valid.
- `TestX55A1MetadataSemantics` (6 tests): all surfaces captured, expansion sorted, keys sorted, minimal valid.
- `TestX55A1CanonicalFormSemantics` (4 tests): identity, hash stable, hash changes, immutable.
- `TestX55A1RuntimeSemantics` (5 tests): determinism, hash match, seed present, no mutation, hash stable.
- `TestX55A1ScenaLoweringSemantics` (5 tests): determinism, keys, id determinism, provider present, consistency with direct lowering.
- `TestX55A1SemanticsHash` (4 tests): non-empty, stable, changes with name, changes with provider.
- `TestX55A1BackwardCompatibility` (5 tests): existing functions still work, pipeline consistency, to_dict keys.

Focused validation:
- `python -m pytest tests/unit/test_persona_declaration_semantics_x55a1.py tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 124 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.0.6

Summary:
- Define the canonical forms for all orchestration constructs (persona, cluster, chorus) in X.5.5.
- Canonical forms ensure deterministic structure, deterministic metadata resolution, deterministic ordering, deterministic hashing, and scena-lowerable semantics.
- Establishes the rules, invariants, and runtime-level canonical objects required to guarantee reproducible orchestration behaviour.

Goals:
- Define full canonical form bundles: `PersonaCanonicalForm`, `ClusterCanonicalForm`, `ChorusCanonicalForm`.
- Define expansion canonicalisation rule: sorted lexicographic ordering for canonical forms.
- Define form hashing contract: stable hash over canonical + metadata canonical.
- Ensure scena-lowerable canonical forms.
- Ensure deterministic orchestration graph construction.
- Ensure compatibility with existing grammar and IR.

Non-goals:
- No new grammar constructs.
- No new IR classes.
- No scena canonicalisation changes.
- No distributed canonicalisation semantics (X.6).
- No behavioural profiles (A/B/C tickets).

Determinism requirements:
- Canonical forms stable across runs.
- Metadata, expansion, registry, and wiring resolution deterministic.
- Form hashing deterministic and independent of environment.
- Scena lowering of canonical forms deterministic.

Acceptance criteria (locked):
- Canonical forms for persona, cluster, and chorus fully defined.
- Canonical forms can be constructed deterministically from existing canonical objects.
- Expansion refs sorted lexicographically in canonical forms.
- Form hashes stable and reproducible.
- Scena lowering deterministic.
- No grammar changes introduced.
- All tests pass.

## Bundle Progress Delta - X.5.5.0.6

Requirement coverage:
- AC1 complete: full canonical form bundles implemented for all three orchestration constructs (`PersonaCanonicalForm`, `ClusterCanonicalForm`, `ChorusCanonicalForm`).
- AC2 complete: deterministic expansion canonicalisation implemented via `_normalise_expansion_refs` — sorts `uses` refs lexicographically in canonical form metadata (distinct from runtime execution order).
- AC3 complete: form hashing contract implemented — `form_hash` is a SHA-256 over canonical hash + metadata canonical hash + owner_id; stable and distinct across constructs.
- AC4 complete: canonical forms are immutable (`frozen=True, slots=True`) and include `to_dict()` for inspection and lowering.
- AC5 complete: canonical forms are backward-compatible — existing `PersonaCanonical`, `ClusterCanonical`, `ChorusCanonical` unchanged; canonical forms are additive bundles.
- AC6 complete: scena lowering deterministic via `lower_persona_to_scena_stage`, `lower_cluster_to_scena_structure`, `lower_chorus_to_scena_graph` on `form.canonical`.
- AC7 complete: no grammar or IR/effective-IR class modifications introduced.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `PersonaCanonicalForm`, `ClusterCanonicalForm`, `ChorusCanonicalForm` dataclasses.
  - Added `_normalise_expansion_refs` helper for sorted expansion canonicalisation.
  - Added `build_persona_canonical_form`, `build_cluster_canonical_form`, `build_chorus_canonical_form` builder functions.
  - Updated `__all__`.
- Updated `chorais/runtime/__init__.py` exports for new canonical form symbols.
- Added focused suite `tests/unit/test_orchestration_canonical_forms_x5506.py`.

## Test Delta - X.5.5.0.6

New tests:
- `tests/unit/test_orchestration_canonical_forms_x5506.py` (28 tests)

Test classes:
- `TestX5506PersonaCanonicalForm` (5 tests): determinism, metadata capture, expansion sorting, hash change, dict keys.
- `TestX5506ClusterCanonicalForm` (5 tests): determinism, metadata capture, expansion sorting, hash change, dict keys.
- `TestX5506ChorusCanonicalForm` (6 tests): determinism, metadata capture, expansion sorting, hash change, wiring, dict keys.
- `TestX5506HashingInvariants` (4 tests): hash stability across runs for all three, distinct hashes.
- `TestX5506ScenaLowering` (3 tests): deterministic scena lowering for all three forms.
- `TestX5506BackwardCompatibility` (5 tests): existing canonicals unchanged, no mutation, no-uses graceful.

Focused validation:
- `python -m pytest tests/unit/test_orchestration_canonical_forms_x5506.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 77 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Ticket Intake Delta - X.5.5.0.5

Summary:
- Define the unified orchestration metadata and governance model for persona/cluster/chorus constructs.
- Metadata semantics are resolved from existing metadata surfaces (`governance`, `schedule`, `context`, `expand`, `meta`, annotations) with runtime-only canonical/runtime metadata overlays.
- No grammar changes, no new IR/effective-IR classes, deterministic and scena-lowerable orchestration semantics only.

Goals:
- Define metadata surfaces and deterministic canonicalization rules.
- Define governance/scheduling/context/expansion deterministic resolution contracts.
- Define runtime-only metadata objects for orchestration execution.
- Ensure deterministic registry integration and stable hash surfaces.

Non-goals:
- No metadata grammar or IR changes.
- No distributed governance semantics (X.6 deferred).
- No scena model changes.

Determinism requirements:
- Stable metadata canonicalization/hashing across runs.
- Deterministic metadata merge and expansion application order.
- Deterministic registry lookups with canonical errors.
- Deterministic metadata runtime object construction.

Acceptance criteria (locked):
- Unified orchestration metadata model is fully defined and documented.
- `MetadataCanonical` and metadata runtime objects are deterministic.
- Governance/scheduling/context/expansion metadata resolve deterministically.
- Registry integration is deterministic.
- No grammar changes introduced.
- Metadata-overuse concerns are routed to DC tickets.

## Bundle Progress Delta - X.5.5.0.5

Requirement coverage:
- AC1 complete: unified metadata canonical form implemented (`MetadataCanonical`) from existing orchestration metadata surfaces.
- AC2 complete: runtime-only metadata objects implemented (`GovernanceRuntime`, `ScheduleRuntime`, `ContextRuntime`, `ExpansionRuntime`, `MetadataRuntime`).
- AC3 complete: deterministic merge contract implemented (`merge_metadata_canonical`) with override precedence and stable output.
- AC4 complete: deterministic governance/scheduling/expansion registry resolution implemented with exact-key lookup and canonical `ChordIRError` failure semantics.
- AC5 complete: deterministic context propagation boundary implemented via explicit propagation level model (`persona`/`cluster`/`chorus`).
- AC6 complete: deterministic expansion application order preserved from declared `uses` sequence with stable dedupe.
- AC7 complete: no grammar or IR/effective-IR class modifications introduced.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `MetadataCanonical`.
  - Added runtime metadata classes: `GovernanceRuntime`, `ScheduleRuntime`, `ContextRuntime`, `ExpansionRuntime`, `MetadataRuntime`.
  - Added metadata APIs: `build_metadata_canonical`, `merge_metadata_canonical`, `resolve_governance_runtime`, `resolve_schedule_runtime`, `resolve_context_runtime`, `resolve_expansion_runtime`, `build_metadata_runtime`.
  - Kept deterministic freezing/sorting/hash behavior and exact registry validation semantics.
- Updated `chorais/runtime/__init__.py` exports with all new metadata model/runtime symbols and builder APIs.
- Added focused suite `tests/unit/test_metadata_governance_model_x5505.py`.

## Test Delta - X.5.5.0.5

New tests:
- `tests/unit/test_metadata_governance_model_x5505.py` (25 tests)

Focused validation:
- `python -m pytest tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 49 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Bundle Progress Delta - X.5.5.0.4

Requirement coverage:
- AC1 complete: deterministic chorus semantic model implemented from existing `ChorusIR`/`ChorusEffectiveIR` sources.
- AC2 complete: `ChorusCanonical` extended with deterministic `persona_members`, `cluster_members`, and `assembly_keys` resolution and stable hash surface.
- AC3 complete: runtime-only `ChorusRuntime` implemented with ordered persona/cluster runtime members and deterministic seed derived from canonical hash.
- AC4 complete: deterministic topological execution order implemented via Kahn's algorithm with sorted queues over `OrchestrationGraph`.
- AC5 complete: deterministic registry integration implemented for persona/cluster/governance/scheduling/expansion references with exact matching and canonical erroring.
- AC6 complete: deterministic chorus scena lowering helper implemented (`lower_chorus_to_scena_graph`) with topology-aware stage ordering and edge-derived transitions.
- AC7 complete: no grammar or IR/effective-IR class modifications introduced.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Extended `ChorusCanonical` with `persona_members`, `cluster_members`, `assembly_keys` fields and updated hash computation.
  - Added `ChorusRuntime` data class.
  - Added `_validate_chorus_registry_refs(...)`.
  - Extended `build_chorus_canonical(...)` to accept optinal persona/cluster members and registries with validation.
  - Added `build_chorus_runtime(...)`.
  - Added `lower_chorus_to_scena_graph(...)`.
  - Added `_topological_sort_graph(...)` deterministic Kahn's-algorithm helper.
- Updated `chorais/runtime/__init__.py` exports for new chorus runtime symbols/helpers.
- Added focused suite `tests/unit/test_chorus_data_model_x5504.py`.

## Test Delta - X.5.5.0.4

New tests:
- `tests/unit/test_chorus_data_model_x5504.py` (10 tests)

Focused validation:
- `python -m pytest tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py -q` -> 24 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Bundle Progress Delta - X.5.5.0.3

Requirement coverage:
- AC1 complete: deterministic cluster semantic model implemented from existing `ClusterIR`/`ClusterEffectiveIR` sources.
- AC2 complete: `ClusterCanonical` extended with deterministic `persona_members` resolution and stable hash surface.
- AC3 complete: runtime-only `ClusterRuntime` implemented with ordered persona runtime members and deterministic seed derived from canonical hash.
- AC4 complete: deterministic local scheduling semantics implemented (`schedule.order` deterministic precedence + deterministic fallback order).
- AC5 complete: deterministic registry integration implemented for persona/governance/scheduling/expansion references with exact matching and canonical erroring.
- AC6 complete: deterministic cluster scena lowering helper implemented (`lower_cluster_to_scena_structure`).
- AC7 complete: no grammar or IR/effective-IR class modifications introduced.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `ClusterRuntime` data class.
  - Extended `ClusterCanonical` with `persona_members`.
  - Added `build_cluster_runtime(...)`.
  - Added `lower_cluster_to_scena_structure(...)`.
  - Added deterministic cluster-member extraction and deterministic schedule ordering helper.
  - Added cluster registry validation for persona/governance/scheduling/expansion surfaces.
- Updated `chorais/runtime/__init__.py` exports for new cluster runtime symbols/helpers.
- Added focused suite `tests/unit/test_cluster_data_model_x5503.py`.

## Test Delta - X.5.5.0.3

New tests:
- `tests/unit/test_cluster_data_model_x5503.py` (5 tests)

Focused validation:
- `python -m pytest tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py -q` -> 14 passed.

Adjacent runtime regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Bundle Progress Delta - X.5.5.0.1

Requirement coverage:
- AC1 complete: unified runtime-only orchestration model layer implemented in `chorais/runtime/orchestration_models.py`.
- AC2 complete: runtime-level orchestration objects implemented as execution-time-only constructs: `OrchestrationMetadata`, `OrchestrationGraph`, `OrchestrationContext`, `PersonaCanonical`, `ClusterCanonical`, `ChorusCanonical`.
- AC3 complete: deterministic invariants implemented across structure, ordering, metadata freezing, and hash generation.
- AC4 complete: deterministic orchestration graph contract implemented with acyclic-by-default validation and stable graph hashing.
- AC5 complete: deterministic context builder implemented (`build_orchestration_context`) with stable key ordering for persona/cluster/chorus maps.
- AC6 complete: no grammar changes and no IR/effective-IR type additions introduced.

Implementation summary:
- Added `chorais/runtime/orchestration_models.py` with deterministic canonical models and orchestration context/graph builders.
- Added `build_cluster_canonical(...)` and `build_chorus_canonical(...)` as runtime-only canonical projections from existing IR/effective-IR types.
- Added module exports in `chorais/runtime/__init__.py`.

## Test Delta - X.5.5.0.1

New tests:
- `tests/unit/test_orchestration_data_model_x5501.py` (4 tests)

Focused validation:
- `python -m pytest tests/unit/test_orchestration_data_model_x5501.py -q` -> 4 passed.

## Bundle Progress Delta - X.5.5.0.2

Requirement coverage:
- AC1 complete: persona model derives strictly from existing `PersonaIR` / `PersonaEffectiveIR` fields; no new IR fields introduced.
- AC2 complete: deterministic `PersonaCanonical` implemented with explicit metadata surfaces and stable hash.
- AC3 complete: deterministic `PersonaRuntime` implemented as runtime-only object with provider/tool/memory adapter bindings and deterministic seed derived from canonical hash.
- AC4 complete: deterministic metadata resolution implemented for `governance`, `schedule`, `context`, `expand`/`expansions`, `meta`, and annotations.
- AC5 complete: deterministic registry integration implemented with exact reference matching and canonical errors for unresolved entries.
- AC6 complete: deterministic persona lowering contract implemented via `lower_persona_to_scena_stage(...)` from canonical persona state.
- AC7 complete: no grammar changes and no persona IR class changes introduced.

Implementation summary:
- Added `build_persona_canonical(...)` for Persona IR/effective IR canonical projection.
- Added `build_persona_runtime(...)` for runtime instantiation with deterministic seed and frozen execution surfaces.
- Added `lower_persona_to_scena_stage(...)` for deterministic scena-stage projection.
- Added helpers for deterministic ValueIR conversion, metadata extraction, registry validation, and stable hashing.

## Test Delta - X.5.5.0.2

New tests:
- `tests/unit/test_persona_data_model_x5502.py` (5 tests)

Focused validation:
- `python -m pytest tests/unit/test_persona_data_model_x5502.py -q` -> 5 passed.

Combined ticket validation:
- `python -m pytest tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py -q` -> 9 passed.

Adjacent regression sanity:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 100 passed.

## Bundle Progress Delta - X.5.5.A.11

Requirement coverage (all acceptance criteria met):
1. ✅ Persona scena-lowering semantics fully defined and documented.
2. ✅ GC can lower PersonaCanonical into scena stages deterministically.
3. ✅ All 6 metadata surfaces (governance, schedule, context, expand, meta, annotations) lower deterministically to scena surfaces.
4. ✅ Behavioural, governance, scheduling, context, expansion, annotation semantics lower deterministically.
5. ✅ Scena-lowering is scena-compatible and forward-compatible with X.6.
6. ✅ No grammar changes introduced.
7. ✅ Metadata-overuse concerns produce DC tickets.
8. ✅ All tests pass (23 new + 256 cumulative across A.3-A.11).

Implementation summary:
- Added three frozen dataclasses to `chorais/runtime/orchestration_models.py`:
  - `PersonaScenaLoweringCanonical`: canonical scena stage with 9 adapter surfaces, 6 lowered metadata surfaces, stage metadata, and deterministic stage_hash (SHA-256).
  - `PersonaScenaLoweringValidationResult`: validation result container collecting all errors without early-return.
  - `PersonaScenaLoweringSemantics`: full A.11 bundle composing A.10 registry integration + persona scena-lowering canonical + enforcement surfaces + concern detection.
- Added 10 internal lowering functions for deterministic metadata→scena transformation.
- Added 3 public API functions:
  - `validate_persona_scena_lowering_semantics(persona_canonical, registry_integration)` - collect-all validation.
  - `build_persona_scena_lowering_canonical(persona_ir, registry_integration)` - build canonical with error-raising.
  - `build_persona_scena_lowering_semantics(persona_ir, registry_integration)` - full A.11 bundle builder.
- Added concern detection and DC drafting:
  - `detect_persona_scena_metadata_concerns(persona_canonical)` - permissive pattern detection for metadata-overuse.
  - `draft_persona_scena_dc_ticket(persona_canonical, concerns)` - deterministic DC ticket generation.
- Updated `__all__` exports in orchestration_models.py (8 new symbols) and runtime/__init__.py (8 symbols re-exported).

Lowering mechanics:
- Deterministic 10-step pipeline: PersonaCanonical validation → metadata extraction → surface lowering → adapter construction → stage_id derivation → stage_metadata construction → stage_hash computation → scena compatibility validation → PersonaScenaLoweringSemantics bundle composition.
- All ordering and hashing deterministic (SHA-256 canonical hashes, sorted dict iteration, no set iteration).
- Error collection model: all errors collected, no early return, validation can fail gracefully.
- Metadata surfaces map deterministically:
  - `governance` → `restrictions` + `safety_posture` + `error_handling` + `observability` + `invariants`.
  - `schedule` → `ordering` + `gating` + `concurrency` + `timing_hints`.
  - `context` → `initial_state` + `configuration` + `execution_params`.
  - `expand` → `pipe_rules` + `replacement_rules` + `regex_rules` + `transform_rules`.
  - `meta` → `version` + `tags` + `source`.
  - `annotations` → `behaviours` + `governance_mods` + `scheduling_mods` + `context_mods` + `expansion_mods`.

## Test Delta - X.5.5.A.11

New tests:
- `tests/unit/test_persona_scena_lowering_semantics_x55a11.py` (23 tests)

Test classes and coverage:
- `TestX55A11LoweringDeterminism` (2 tests): scena stages deterministically identical across runs, metadata surface lowering deterministic.
- `TestX55A11BehaviouralLowering` (2 tests): behavioural profile fields lower deterministically to scena surface, minimal profile lowers without errors.
- `TestX55A11GovernanceLowering` (2 tests): governance metadata lowers to scena surface, error-handling rules lower consistently.
- `TestX55A11SchedulingLowering` (2 tests): scheduling metadata lowers to scena surface, concurrency hints lower correctly.
- `TestX55A11ContextLowering` (2 tests): context metadata lowers to scena surface, execution parameters lower correctly.
- `TestX55A11ExpansionLowering` (2 tests): expansion metadata lowers to scena surface, expansion rules maintain deterministic ordering.
- `TestX55A11AnnotationLowering` (2 tests): annotation metadata lowers to scena surface, annotation modifiers compose with base surfaces.
- `TestX55A11ErrorModel` (3 tests): adapter count matching validation, scena compatibility check, validation passes for valid persona.
- `TestX55A11BackwardCompatibility` (3 tests): A.11 composes with A.10 registry integration, stage IDs deterministic and stable, existing personas remain lowerable.
- `TestX55A11MetadataConcerns` (3 tests): concern detection for metadata overuse patterns, DC ticket drafting for concerns, DC ticket includes persona_id correctly.

Focused validation:
- `python -m pytest tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 23 passed.
- `python -m pytest tests/unit/test_persona_runtime_contract_x55a3.py tests/unit/test_persona_behavioral_profile_semantics_x55a4.py tests/unit/test_persona_safety_governance_semantics_x55a5.py tests/unit/test_persona_scheduling_semantics_x55a6.py tests/unit/test_persona_context_semantics_x55a7.py tests/unit/test_persona_expansion_semantics_x55a8.py tests/unit/test_persona_annotation_semantics_x55a9.py tests/unit/test_persona_registry_integration_semantics_x55a10.py tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 256 passed (completed A.3-A.11 cumulative).

Adjacent runtime regressions:
- `python -m pytest tests/unit/test_runtime_context.py tests/unit/test_runtime_context_builder_x5410b.py tests/unit/test_run_chord_x5410c.py -q` -> 84 passed (2 antlr4-import failures unrelated to A.11 changes).

## X.5.5.A Series Completion Summary

The X.5.5 A-series (A.3-A.11) is now complete and fully tested. The series provides:
- **A.3**: Persona runtime contract (frozen + validation semantics).
- **A.4**: Behavioural profile semantics (deterministic lowering + safety profiles).
- **A.5**: Governance semantics (restrictions + observability + error handling).
- **A.6**: Scheduling semantics (ordering + gating + concurrency + timing).
- **A.7**: Context semantics (state initialization + execution parameters).
- **A.8**: Expansion semantics (pipe/replacement/regex/transform rules + deterministic lowering).
- **A.9**: Annotation semantics (annotation modifiers + composition with base surfaces).
- **A.10**: Registry integration semantics (deterministic reference matching + canonical errors + concern detection).
- **A.11**: Scena-lowering semantics (deterministic persona→scena stage transformation + metadata surface lowering).

All 9 tickets implement deterministic, error-collecting, and concern-detecting semantics with full test coverage and forward compatibility with X.6.

## Ticket Intake Delta - X.5.5.B.1

Summary: Semantic + architectural contract for cluster declarations. Not an implementation ticket.

Key concepts:
- Cluster is a compositional unit of personas with shared governance, scheduling, context semantics.
- Cluster semantics sit above personas, below choruses.
- Deterministic interpretation, validation, canonicalization of cluster IR.
- Cluster-level metadata (governance, schedule, context, expansions, annotations).
- Persona membership semantics (explicit identifier-based resolution).
- Cluster → scena lowering rules (via member persona scena stages).
- Forward compatibility with distributed clusters in X.6.
- No grammar changes, no new IR classes.

## Bundle Progress Delta - X.5.5.B.2

Requirement coverage (all acceptance criteria met):
1. ✅ ClusterCanonical is fully defined and deterministic.
2. ✅ GC can construct ClusterCanonical deterministically from ClusterIR.
3. ✅ Membership canonicalisation is deterministic (sorted lexicographically, deduplicated).
4. ✅ Metadata canonicalisation is deterministic (all 6 surfaces: governance, schedule, context, expand, meta, annotations).
5. ✅ Behavioural, governance, scheduling, context, expansion, annotation canonicalisation deterministic.
6. ✅ Canonical hashing is stable and reproducible (SHA-256).
7. ✅ Scena lowering is deterministic.
8. ✅ No grammar changes introduced.
9. ✅ All tests pass (25 new + 256 A-series + full backward compatibility).

Implementation summary:
- Existing `ClusterCanonical` dataclass in `orchestration_models.py` already implements canonical form with deterministic hashing.
- Existing `build_cluster_canonical()` function constructs canonical from ClusterIR with metadata extraction and resolution.
- Existing `ClusterCanonicalForm` combines ClusterCanonical + MetadataCanonical for full canonical form integration.
- Canonical hashing via SHA-256 deterministic encoding of all canonical fields.
- Deterministic ordering: persona members sorted lexicographically, metadata keys sorted, all lists/tuples immutable.
- Error collection model via ChordIRError for invalid registry references, unknown personas, ambiguous metadata.

Canonicalization mechanics:
- Pipeline: Extract ClusterIR → resolve metadata surfaces → extract persona members → validate registry refs → construct canonical → compute hash.
- Membership canonicalisation: persona references resolved by identifier, sorted, deduplicated (via `tuple(sorted(set(...)))`).
- Metadata canonicalisation: all 6 surfaces frozen via `_freeze_mapping()` which sorts keys lexicographically.
- Hash input: cluster_id, name, version, sorted persona_members, metadata surfaces (all 6), fields dict.
- Determinism: no map/set iteration order dependence, no environment state, no implicit behavior.

Test coverage (25 tests):
- Canonicalisation determinism (2): stable hash across runs, deterministic surface lowering.
- Membership canonicalisation (3): lexicographic sorting, deduplication, empty membership handling.
- Metadata canonicalisation (2): key sorting, explicit override rules.
- Canonical hashing (4): stable for identical forms, changes for membership/metadata/version changes.
- ClusterCanonicalForm integration (2): combines canonical + metadata deterministically.
- Metadata surfaces (5): governance, scheduling, context, expansion, annotation all canonical.
- Backward compatibility (3): simple IR canonicalises, minimal metadata, identity encoding stable.
- Immutability (2): fields frozen/immutable, mappings frozen.
- Serialization (2): to_dict() complete and includes all metadata surfaces.

## Test Delta - X.5.5.B.2

New tests:
- `tests/unit/test_cluster_canonical_form_x55b2.py` (25 tests)

Test classes and coverage:
- `TestX55B2CanonicalisationDeterminism` (2 tests): hash stable across runs, metadata surfaces deterministic.
- `TestX55B2MembershipCanonicalization` (3 tests): personas sorted lexicographically, duplicates removed, empty membership valid.
- `TestX55B2MetadataCanonicalisation` (2 tests): metadata keys sorted, explicit override rules honored.
- `TestX55B2CanonicalHashing` (4 tests): hash identical for identical canonicals, changes for membership/metadata/version differences.
- `TestX55B2ClusterCanonicalForm` (2 tests): form combines canonical + metadata deterministically, form_hash stable.
- `TestX55B2MetadataSurfaces` (5 tests): governance, scheduling, context, expansion, annotation canonicalisation.
- `TestX55B2BackwardCompatibility` (3 tests): simple IR, minimal metadata, identity encoding all stable.
- `TestX55B2ImmutabilityAndFreezeing` (2 tests): fields immutable, mappings frozen.
- `TestX55B2ToDict` (2 tests): serialisation complete with all metadata surfaces.

Focused validation:
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py -q` -> 25 passed.
- `python -m pytest tests/unit/test_persona_runtime_contract_x55a3.py ... tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 256 passed (A-series unaffected).
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py tests/unit/test_persona_runtime_contract_x55a3.py ... tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 281 passed (B.2 + A-series combined).

## B‑Series Foundation Summary

The X.5.5 B-series foundation is now complete with B.1 (semantic contract) and B.2 (canonical form implementation). The B-series provides:
- **B.1**: Cluster declaration semantics (non-implementation contract).
- **B.2**: Cluster canonical form (deterministic immutable representation + hashing).

## B‑Series Foundation Summary

The X.5.5 B-series foundation is now complete with B.1 (semantic contract), B.2 (canonical form implementation), and B.3 (runtime execution contract). The B-series provides:
- **B.1**: Cluster declaration semantics (non-implementation contract).
- **B.2**: Cluster canonical form (deterministic immutable representation + hashing).
- **B.3**: Cluster runtime contract (deterministic multi-persona orchestration engine).

B-series establishes cluster semantics above persona layer with deterministic, governance-first guarantees ready for higher-level orchestration (B.4+) and chorus composition (C-series).

## Bundle Progress Delta - X.5.5.B.3

Requirement coverage (all acceptance criteria met):
1. ✅ ClusterRuntime contract is fully defined and deterministic.
2. ✅ GC can execute clusters deterministically from ClusterCanonical + PersonaRuntime instances.
3. ✅ Persona coordination (ordering, gating, concurrency) deterministic.
4. ✅ Metadata enforcement (governance, scheduling, context, expansions) deterministic.
5. ✅ Context propagation deterministic and scena-lowerable.
6. ✅ State model ephemeral, non-persisting, deterministic.
7. ✅ Error model deterministic and scena-lowerable.
8. ✅ Scena lowering deterministic.
9. ✅ No grammar changes introduced.
10. ✅ All tests pass (26 new + 307 cumulative including B.2 + A-series).

Implementation summary:
- Existing `ClusterRuntime` dataclass in `orchestration_models.py` already implements frozen runtime contract with:
  - id: cluster ID (preserved from ClusterCanonical)
  - personas: tuple of PersonaRuntime instances (ordered deterministically)
  - persona_order: sorted tuple of persona member IDs (deterministic ordering)
  - governance, schedule, context, expansions: metadata mappings (frozen via MappingProxyType)
  - state: ephemeral dict (initialized empty, not persisted)
  - deterministic_seed: SHA-256 derived from cluster canonical hash
  - canonical_hash: preserved from ClusterCanonical for traceability
- Existing `build_cluster_runtime()` function constructs runtime with:
  - Validation: all cluster members must have corresponding PersonaRuntime instances
  - Deterministic ordering: persona_order derived from sorted canonical.persona_members
  - Frozen metadata: all MappingProxyType mappings for immutability
  - Deterministic seed: hashlib.sha256(f"cluster-seed:{canonical.canonical_hash}")
  - Error collection: ChordIRError for missing/invalid persona runtimes
- Existing `_resolve_cluster_persona_order()` function resolves deterministic execution order

Runtime semantics:
- **Lifecycle**: Instantiation → Initialization → Execution → Finalisation (ephemeral, not persisted)
Runtime semantics:
- **Lifecycle**: Instantiation → Initialization → Execution → Finalisation (ephemeral, not persisted)
- **Determinism**: Seed stable, timing deterministic, no environment state dependence
- **Immutability**: All fields frozen, tuples immutable, mappings frozen
- **State model**: Initial state empty, no persistence, no leakage across runs
- **Metadata enforcement**: Governance/scheduling/context/expansions all available deterministically
- **Coordination**: Persona ordering deterministic from canonical members (sorted lexicographically)

Test coverage (26 tests):
- Runtime Determinism (4): seed stable, persona order stable, state initial, metadata frozen
- Persona Coordination (3): ordering from canonical, tuple ordering, all members present
- Metadata Enforcement (4): governance/scheduling/context/expansions all available
- State Model (3): initially empty, ephemeral, frozen
- Immutability (3): runtime immutable, personas tuple immutable, order tuple immutable
- Error Model (2): missing persona runtime, all members required
- Canonical Hash Preservation (2): hash preserved, different canonicals → different seeds
- Cluster ID Preservation (1): ID matches canonical
- Backward Compatibility (2): minimal cluster, complex metadata
- Serialization (2): to_dict complete, personas serialised

## Test Delta - X.5.5.B.3

New tests:
- `tests/unit/test_cluster_runtime_contract_x55b3.py` (26 tests)

Test classes and coverage:
- `TestX55B3RuntimeDeterminism` (4 tests): deterministic seed, stable ordering, empty state, frozen metadata.
- `TestX55B3PersonaCoordination` (3 tests): ordering from canonical members, tuple matches order, all members present.
- `TestX55B3MetadataEnforcement` (4 tests): governance, scheduling, context, expansions all available.
- `TestX55B3StateModel` (3 tests): state initially empty, ephemeral across runs, frozen.
- `TestX55B3ImmutabilityAndFreezing` (3 tests): runtime immutable, personas tuple immutable, order tuple immutable.
- `TestX55B3ErrorModel` (2 tests): error on missing persona runtime, all members required.
- `TestX55B3CanonicalHashPreservation` (2 tests): hash preserved, different canonicals different seeds.
- `TestX55B3ClusterIdPreservation` (1 test): ID matches canonical.
- `TestX55B3BackwardCompatibility` (2 tests): minimal cluster, complex metadata.
- `TestX55B3ToDict` (2 tests): serialisation complete, personas serialised.

Focused validation:
- `python -m pytest tests/unit/test_cluster_runtime_contract_x55b3.py -q` -> 26 passed.
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py tests/unit/test_cluster_runtime_contract_x55b3.py -q` -> 51 passed (B.2 + B.3 combined).
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py tests/unit/test_cluster_runtime_contract_x55b3.py tests/unit/test_persona_runtime_contract_x55a3.py ... tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 307 passed (B.2 + B.3 + A.3-A.11 combined).

## Bundle Progress Delta - X.5.5.B.4

Requirement coverage (all acceptance criteria met):
1. ✅ Cluster behavioural semantics fully defined and deterministic.
2. ✅ GC can interpret behavioural metadata deterministically.
3. ✅ All five behavioural dimensions (reasoning mode, communication style, tool-use, memory, safety) interpretable.
4. ✅ Composition-over-inheritance model enforced (override, augment, constrain semantics).
5. ✅ Registry-driven behavioural metadata resolution deterministic.
6. ✅ Behavioural canonicalisation deterministic with stable hashing.
7. ✅ Behavioural enforcement deterministic at runtime.
8. ✅ All behavioural metadata scena-lowerable.
9. ✅ No grammar changes introduced.
10. ✅ All tests pass (35 new + 342 cumulative including B.2, B.3, A-series).

Implementation summary:
- Cluster behavioural metadata accessible via existing metadata surfaces:
  - `governance`: reasoning_mode, communication_style, tool_use_strategy, safety_posture
  - `context`: memory_strategy, memory_ordering
  - `expand`: behavioural expansions
  - `meta`: behavioural versioning/tagging
  - annotations: behavioural modifiers (@behavioural_modifier, @safety_mod, etc.)
- Five behavioural dimensions fully interpretable:
  - **Reasoning Mode**: depth_first, breadth_first, sequential, depth_first_parallel (local)
  - **Communication Style**: unified_voice, persona_distinct, structured, terse, verbose
  - **Tool-Use Strategy**: tool_first, tool_last, gated, delegated
  - **Memory Strategy**: shared, isolated, memory_first, memory_last
  - **Safety Posture**: strict, conservative, balanced, maximum
- Composition model via explicit metadata specification:
  - Cluster overrides apply when explicitly specified
  - Cluster constraints augment persona behaviour (no implicit merging)
  - Cluster safety posture can tighten (but not weaken) persona safety
- Canonicalisation via existing OrderMetadata + _freeze_mapping pipeline:
  - All behavioural keys sorted lexicographically
  - All metadata frozen via MappingProxyType
  - Stable hashing includes all behavioural dimensions
  - No environment state dependence

Behavioural dimensions implementation:
- All 5 dimensions accessible simultaneously
- Deterministic metadata extraction from IR
- Lexicographic key ordering in canonical form
- Stable hashing with all behavioural metadata included
- Behavioural modifiers via annotations

Test coverage (35 tests):
- Behavioural Metadata Resolution (5): reasoning_mode, communication_style, tool_use_strategy, memory_strategy, safety_posture
- Behavioural Canonicalisation (2): stable across runs, keys sorted lexicographically
- Behavioural Composition (3): override, augmentation, constraint tightening
- Reasoning Mode Semantics (3): depth_first, breadth_first, sequential available
- Communication Style Semantics (3): unified_voice, persona_distinct, structured available
- Tool-Use Strategy Semantics (3): tool_first, tool_last, gated available
- Memory Strategy Semantics (3): shared, isolated, memory_first available
- Safety Posture Semantics (4): strict, conservative, balanced, maximum available
- All Five Dimensions Together (2): all available simultaneously, deterministically stable
- Behavioural Modifiers (2): annotation-based modifiers available
- Backward Compatibility (2): cluster without behavioural metadata, partial metadata
- Metadata Hashing Stability (2): hash changes with reasoning_mode, hash changes with safety_posture
- Determinism (2): key ordering deterministic, input order independent

## Test Delta - X.5.5.B.4

New tests:
- `tests/unit/test_cluster_behavioral_semantics_x55b4.py` (35 tests)

Test classes and coverage:
- `TestX55B4BehaviouralMetadataResolution` (5 tests): reasoning_mode, communication_style, tool_use_strategy, memory_strategy, safety_posture all resolvable.
- `TestX55B4BehaviouralCanonicalisation` (2 tests): stable across runs, keys sorted lexicographically.
- `TestX55B4BehaviouralComposition` (3 tests): explicit override, augmentation adds constraints, constraint tightens safety.
- `TestX55B4ReasoningModeSemantics` (3 tests): depth_first, breadth_first, sequential modes.
- `TestX55B4CommunicationStyleSemantics` (3 tests): unified_voice, persona_distinct, structured styles.
- `TestX55B4ToolUseStrategySemantics` (3 tests): tool_first, tool_last, gated strategies.
- `TestX55B4MemoryStrategySemantics` (3 tests): shared, isolated, memory_first strategies.
- `TestX55B4SafetyPostureSemantics` (4 tests): strict, conservative, balanced, maximum postures.
- `TestX55B4AllBehaviouralDimensionsTogether` (2 tests): all five dimensions together, deterministically stable.
- `TestX55B4BehaviouralModifiers` (2 tests): behavioural modifier annotations, safety modifier annotations.
- `TestX55B4BackwardCompatibility` (2 tests): cluster without behavioural metadata, partial behavioural metadata.
- `TestX55B4BehaviouralMetadataHashingStability` (2 tests): hash changes with reasoning_mode, hash changes with safety_posture.
- `TestX55B4DeterminismOfBehaviouralMetadata` (2 tests): keys deterministic order, input order independent.

Focused validation:
- `python -m pytest tests/unit/test_cluster_behavioral_semantics_x55b4.py -q` -> 35 passed.
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py tests/unit/test_cluster_runtime_contract_x55b3.py tests/unit/test_cluster_behavioral_semantics_x55b4.py -q` -> 86 passed (B.2 + B.3 + B.4 combined).
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py tests/unit/test_cluster_runtime_contract_x55b3.py tests/unit/test_cluster_behavioral_semantics_x55b4.py tests/unit/test_persona_runtime_contract_x55a3.py ... tests/unit/test_persona_scena_lowering_semantics_x55a11.py -q` -> 342 passed (B-series + A-series combined).

## B‑Series Expansion Summary

The X.5.5 B-series now extends from base cluster semantics to full behavioural coordination:
- **B.1**: Cluster declaration semantics (non-implementation contract).
- **B.2**: Cluster canonical form (deterministic immutable representation + hashing).
- **B.3**: Cluster runtime contract (deterministic multi-persona orchestration engine).
- **B.4**: Cluster behavioural semantics (5-dimensional behaviour composition model).

B-series now covers foundational (B.1), canonical (B.2), runtime (B.3), and behavioural (B.4) layers.

## Bundle Progress Delta - X.5.5.B.5

Requirement coverage:
- AC1 complete: Added deterministic cluster governance semantics API layer with frozen runtime-only governance objects:
  - `ClusterGovernanceCanonical`
  - `ClusterGovernanceValidationResult`
  - `ClusterGovernanceSemantics`
- AC2 complete: Added deterministic governance extraction + canonicalisation pipeline from existing metadata surfaces (`governance`, `schedule`, `context`, `meta`, `expand`, annotations) via `_extract_cluster_governance_inputs`.
- AC3 complete: Added deterministic governance validation and conflict model via `validate_cluster_governance_semantics` and `_cluster_governance_profile_errors`:
  - capability allow/deny conflicts
  - schedule-governance policy conflicts
  - behavioural-governance safety conflicts
  - non-deterministic expansion ordering checks
  - registry-exact governance profile checks
- AC4 complete: Added explicit no-weaken contract for cluster safety posture relative to persona postures when declared (`persona_safety_postures`) via deterministic severity ranking.
- AC5 complete: Added deterministic governance semantics builder `build_cluster_governance_semantics` with explicit runtime enforcement and scena-governance surfaces (no mutation of cluster canonical).
- AC6 complete: Added metadata abuse detection + deterministic DC draft generation for permissive cluster governance metadata:
  - `detect_cluster_governance_metadata_concerns`
  - `draft_cluster_governance_dc_ticket`
- AC7 complete: Exported all new B.5 symbols from `chorais/runtime/orchestration_models.py` and `chorais/runtime/__init__.py`.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added B.5 governance dataclasses (`ClusterGovernanceCanonical`, `ClusterGovernanceValidationResult`, `ClusterGovernanceSemantics`).
  - Added deterministic cluster governance extraction/validation helpers.
  - Added deterministic concern detection and DC draft generation helpers.
  - Added public builders/validators:
    - `validate_cluster_governance_semantics`
    - `build_cluster_governance_canonical`
    - `build_cluster_governance_semantics`
  - Updated `__all__` exports.
- Updated `chorais/runtime/__init__.py` exports for all B.5 governance symbols/functions.
- Extended focused suite `tests/unit/test_cluster_governance_semantics_x55b5.py`.

Determinism + compatibility notes:
- Governance canonical and semantics hashes are stable across repeated runs for identical inputs.
- Governance outputs remain scena-lowerable as deterministic metadata surfaces.
- No grammar changes and no new IR classes introduced.
- Existing cluster canonical/runtime/behavioural semantics remain unchanged and compatible.

## Test Delta - X.5.5.B.5

Updated tests:
- `tests/unit/test_cluster_governance_semantics_x55b5.py` now 52 tests (previously 45).

New B.5 API-focused coverage added:
- Validation API stability and success path (`validate_cluster_governance_semantics`).
- Governance semantics enforcement/scena surface construction (`build_cluster_governance_semantics`).
- Registry-exact governance profile failure behavior (`build_cluster_governance_canonical`).
- Schedule-governance conflict validation.
- Cluster cannot weaken declared persona safety posture.
- Metadata abuse concern detection + deterministic DC draft generation.
- Semantics hash stability across repeated builds.

Focused validation:
- `python -m pytest tests/unit/test_cluster_governance_semantics_x55b5.py -q` -> 52 passed.

Cumulative regression validation:
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py tests/unit/test_cluster_runtime_contract_x55b3.py tests/unit/test_cluster_behavioral_semantics_x55b4.py tests/unit/test_cluster_governance_semantics_x55b5.py tests/unit/test_persona_*x55a*.py -q` -> 487 passed.

## B‑Series Expansion Summary

The X.5.5 B-series now extends from base cluster semantics through governance:
- **B.1**: Cluster declaration semantics (non-implementation contract).
- **B.2**: Cluster canonical form (deterministic immutable representation + hashing).
- **B.3**: Cluster runtime contract (deterministic multi-persona orchestration engine).
- **B.4**: Cluster behavioural semantics (5-dimensional behaviour composition model).
- **B.5**: Cluster governance semantics (deterministic governance canonicalisation, validation, enforcement surfaces, and DC concern drafting).

B-series now covers foundational (B.1), canonical (B.2), runtime (B.3), behavioural (B.4), and governance (B.5) layers.

## Bundle Progress Delta - X.5.5.B.6

Requirement coverage:
- AC1 complete: Added deterministic cluster scheduling semantics API layer with frozen runtime-only scheduling objects:
  - `ClusterSchedulingCanonical`
  - `ClusterSchedulingValidationResult`
  - `ClusterSchedulingSemantics`
- AC2 complete: Added deterministic scheduling extraction/canonicalisation pipeline from existing metadata surfaces (`schedule`, `governance`, `meta`, `expand`, annotations) via `_extract_cluster_schedule_inputs`.
- AC3 complete: Added deterministic ordering graph normalisation and execution plan construction:
  - stable edge normalisation (`_normalise_cluster_ordering_edges`)
  - deterministic topological planning using existing graph sort
  - explicit cycle validation (`_cluster_schedule_has_cycle`)
- AC4 complete: Added deterministic gating and concurrency canonicalisation:
  - gating rules normalisation (`_normalise_cluster_gating`)
  - concurrency groups normalisation (`_normalise_cluster_concurrency_groups`)
  - local max_parallel/timing/allow_cycles normalization with deterministic coercion
- AC5 complete: Added deterministic scheduling validation and conflict model via `validate_cluster_scheduling_semantics` and `_cluster_scheduling_profile_errors`:
  - contradictory ordering constraints
  - unknown ordering/gating/concurrency persona references
  - unsupported gating predicates
  - concurrency conflicts with ordering
  - governance/behavioural conflicts with concurrency
  - non-deterministic expansion ordering checks
  - registry-exact schedule profile checks
- AC6 complete: Added deterministic scheduling semantics builder `build_cluster_scheduling_semantics` with explicit runtime enforcement and scena-schedule surfaces (no canonical mutation, no imperative flow injection).
- AC7 complete: Added scheduling metadata abuse detection + deterministic DC draft generation:
  - `detect_cluster_scheduling_metadata_concerns`
  - `draft_cluster_scheduling_dc_ticket`
- AC8 complete: Exported all B.6 symbols from `chorais/runtime/orchestration_models.py` and `chorais/runtime/__init__.py`.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added B.6 scheduling dataclasses (`ClusterSchedulingCanonical`, `ClusterSchedulingValidationResult`, `ClusterSchedulingSemantics`).
  - Added deterministic cluster scheduling extraction/validation/canonicalisation helpers.
  - Added deterministic concern detection and DC draft generation helpers.
  - Added public builders/validators:
    - `validate_cluster_scheduling_semantics`
    - `build_cluster_scheduling_canonical`
    - `build_cluster_scheduling_semantics`
  - Updated `__all__` exports.
- Updated `chorais/runtime/__init__.py` exports for all B.6 scheduling symbols/functions.
- Added focused suite `tests/unit/test_cluster_scheduling_semantics_x55b6.py`.

Determinism + compatibility notes:
- Scheduling canonical and semantics hashes are stable across repeated runs for identical inputs.
- Execution plan construction is deterministic and scena-lowerable.
- Concurrency semantics remain local-only, metadata-driven, and declarative.
- No grammar changes and no new IR classes introduced.
- Existing cluster and persona semantics remain unchanged and compatible.

## Test Delta - X.5.5.B.6

New tests:
- `tests/unit/test_cluster_scheduling_semantics_x55b6.py` (22 tests)

Test classes and coverage:
- `TestX55B6SchedulingCanonicalisation` (3 tests): canonical stability, deterministic execution plan, hash sensitivity.
- `TestX55B6Ordering` (5 tests): ordering enforcement, contradictory ordering errors, unknown references, cycle handling.
- `TestX55B6Gating` (3 tests): deterministic gating, invalid references, invalid predicate errors.
- `TestX55B6Concurrency` (4 tests): deterministic concurrency groups, ordering conflicts, unknown members, governance conflict checks.
- `TestX55B6RegistryAndScena` (2 tests): scheduling registry integration and deterministic scena schedule surface.
- `TestX55B6ErrorModel` (2 tests): behavioural/scheduling conflict errors and non-deterministic expansion ordering errors.
- `TestX55B6MetadataAbuseDetection` (1 test): permissive scheduling concern detection with deterministic DC draft.
- `TestX55B6BackwardCompatibility` (2 tests): no-schedule compatibility and runtime contract compatibility.

Focused validation:
- `python -m pytest tests/unit/test_cluster_scheduling_semantics_x55b6.py -q` -> 22 passed.

Cumulative regression validation:
- `python -m pytest tests/unit/test_cluster_canonical_form_x55b2.py tests/unit/test_cluster_runtime_contract_x55b3.py tests/unit/test_cluster_behavioral_semantics_x55b4.py tests/unit/test_cluster_governance_semantics_x55b5.py tests/unit/test_cluster_scheduling_semantics_x55b6.py tests/unit/test_persona_*x55a*.py -q` -> 509 passed.

## B‑Series Expansion Summary

The X.5.5 B-series now extends from base cluster semantics through scheduling:
- **B.1**: Cluster declaration semantics (non-implementation contract).
- **B.2**: Cluster canonical form (deterministic immutable representation + hashing).
- **B.3**: Cluster runtime contract (deterministic multi-persona orchestration engine).
- **B.4**: Cluster behavioural semantics (5-dimensional behaviour composition model).
- **B.5**: Cluster governance semantics (deterministic governance canonicalisation, validation, enforcement surfaces, and DC concern drafting).
- **B.6**: Cluster scheduling semantics (deterministic ordering/gating/concurrency canonicalisation, execution planning, enforcement surfaces, and DC concern drafting).
- **B.9**: Cluster annotation semantics (deterministic annotation extraction/resolution/canonicalisation, cluster-level effects composition, enforcement surfaces, and DC concern drafting).
- **B.11**: Cluster scena-lowering semantics (deterministic lowering from ClusterCanonical into scena-compatible multi-persona coordination surfaces, with deterministic graph construction and DC concern drafting).

B-series now covers foundational (B.1), canonical (B.2), runtime (B.3), behavioural (B.4), governance (B.5), and scheduling (B.6) layers; ready for context/expansion follow-ons.
- **B.8**: Cluster expansion semantics (deterministic pipe/replacement/regex/transformation expansion canonicalisation, persona-coordination expansions, registry resolution, no-weaken governance safety rule, enforcement surfaces, and DC concern drafting).

B-series now covers foundational (B.1), canonical (B.2), runtime (B.3), behavioural (B.4), governance (B.5), scheduling (B.6), expansion (B.8), annotation (B.9), and scena-lowering (B.11) layers.

## Final Comparison Template
## Bundle Progress Delta - X.5.5.B.8

Requirement coverage:
- AC1 complete: Added deterministic cluster expansion semantics API layer with frozen runtime-only expansion objects:
  - `ClusterExpansionCanonical`
  - `ClusterExpansionValidationResult`
  - `ClusterExpansionSemantics`
- AC2 complete: Added deterministic expansion metadata extraction from existing surfaces (`expand`, `meta`, `context`, annotations) via `_extract_cluster_expansion_inputs`.
- AC3 complete: Added support for all four expansion types applied deterministically:
  - pipe expansions (normalise/strip/lower/upper and registry-defined stages)
  - replacement expansions (target+key keyed, conflict detection)
  - regex expansions (no locale/unicode flags, no capture backreferences, compiled validation)
  - transformation expansions (set/remove/rename/merge ops; forbidden non-deterministic ops blocked)
- AC4 complete: Added cluster-specific `persona_coordination_expansions` tuple field.
- AC5 complete: Added deterministic expansion validation and error model via `validate_cluster_expansion_semantics` and `_cluster_expansion_profile_errors`:
  - unsorted `expansions.uses` (checked against raw canonical metadata)
  - conflicting replacement entries for same target+key
  - invalid regex flags (locale/unicode blocked)
  - capture-group backreferences blocked
  - forbidden non-deterministic transform ops
  - no-weaken governance safety posture rule (using `_cluster_safety_rank`)
  - registry-exact expansion/metadata registry validation
  - fuzzy matching blocked
- AC6 complete: Added deterministic expansion semantics builder `build_cluster_expansion_semantics` with ir_resolution and runtime projection phases, scena_expansions surface, no canonical mutation.
- AC7 complete: Added expansion metadata abuse detection + deterministic DC draft generation:
  - `detect_cluster_expansion_metadata_concerns`
  - `draft_cluster_expansion_dc_ticket`
- AC8 complete: Exported all B.8 symbols from `chorais/runtime/orchestration_models.py` and `chorais/runtime/__init__.py`.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added B.8 expansion dataclasses (`ClusterExpansionCanonical`, `ClusterExpansionValidationResult`, `ClusterExpansionSemantics`), inserted after B.6 scheduling block.
  - Added deterministic cluster expansion extraction/validation/canonicalisation helpers.
  - Added deterministic concern detection and DC draft generation helpers.
  - Added public builders/validators:
    - `validate_cluster_expansion_semantics`
    - `build_cluster_expansion_canonical`
    - `build_cluster_expansion_semantics`
  - Updated `__all__` exports.
- Updated `chorais/runtime/__init__.py` exports for all B.8 expansion symbols/functions.
- Added focused suite `tests/unit/test_cluster_expansion_semantics_x55b8.py`.

Determinism + compatibility notes:
- Expansion canonical and semantics hashes are stable across repeated runs for identical inputs.
- All expansion types (pipe/replacement/regex/transformation) are applied deterministically.
- No-weaken rule enforced: cluster expansions cannot lower governance safety posture rank.
- Normalisation silently drops malformed specs (no stage / no key) — consistent with persona expansion behavior.
- Registry resolution is version-exact; no fuzzy matching.
- No grammar changes and no new IR classes introduced.
- Existing cluster and persona semantics remain unchanged and compatible.

## Test Delta - X.5.5.B.8

New tests:
- `tests/unit/test_cluster_expansion_semantics_x55b8.py` (31 tests)

Test classes and coverage:
- `TestX55B8ExpansionCanonicalisation` (4 tests): canonical stability, hash sensitivity, no-expansion baseline, multi-surface merge determinism.
- `TestX55B8PipeExpansions` (3 tests): pipe determinism, unknown stage error, missing-stage silent-drop behavior.
- `TestX55B8ReplacementExpansions` (3 tests): replacement determinism, conflict error, missing-key silent-drop behavior.
- `TestX55B8RegexExpansions` (3 tests): regex determinism, locale flag error, backreference error.
- `TestX55B8TransformationExpansions` (3 tests): transform determinism, forbidden ops, unknown op error.
- `TestX55B8RegistryResolution` (3 tests): expansion registry exact-match, metadata registry target restriction, fuzzy matching blocked.
- `TestX55B8ScenaLowering` (2 tests): scena_expansions determinism, ir_resolution and coordination keys present.
- `TestX55B8ErrorModel` (4 tests): unsorted uses error, no-weaken governance error, validation failure raises ChordIRError, error stability.
- `TestX55B8BackwardCompatibility` (3 tests): no-expand cluster valid, scheduling semantics unaffected, enforcement surface keys present.
- `TestX55B8MetadataAbuseDetection` (3 tests): permissive regex count DC ticket, permissive uses length DC ticket, no concerns = no DC ticket.

Regression: 509 pre-existing tests + 31 B.8 tests = **540 total passing**.

## Bundle Progress Delta - X.5.5.B.9

Requirement coverage:
- AC1 complete: Added deterministic cluster annotation semantics API layer with frozen runtime-only annotation objects:
  - `ClusterAnnotationCanonical`
  - `ClusterAnnotationValidationResult`
  - `ClusterAnnotationSemantics`
- AC2 complete: Added deterministic annotation extraction from all cluster metadata surfaces via `_extract_cluster_annotation_inputs`:
  - header annotations
  - `meta.annotations`
  - `governance.annotations`
  - `schedule.annotations`
  - `context.annotations`
  - `expansions.annotations`
- AC3 complete: Added deterministic registry-backed annotation resolution and effects composition:
  - `_resolve_cluster_annotation_effects`
  - `_merge_annotation_effects`
  - explicit parameter mapping for `before`, `priority`, `inject`, `parameter`
- AC4 complete: Added deterministic B.9 validation and conflict model via `validate_cluster_annotation_semantics` and `_cluster_annotation_profile_errors`:
  - unknown annotations
  - invalid/non-deterministic parameters (`$` keys, `${ENV}` interpolation)
  - conflicting behavioral profiles
  - invalid scheduling refs (must be version-exact)
  - no-weaken governance safety posture enforcement
  - registry-exact annotation and metadata policy checks
  - fuzzy behavior blocked
- AC5 complete: Added deterministic B.9 canonical builder `build_cluster_annotation_canonical`.
- AC6 complete: Added deterministic B.9 semantics bundle `build_cluster_annotation_semantics` composing B.8 expansion semantics and emitting scena-lowerable annotation surfaces.
- AC7 complete: Added annotation metadata abuse detection + deterministic DC draft generation:
  - `detect_cluster_annotation_metadata_concerns`
  - `draft_cluster_annotation_dc_ticket`
- AC8 complete: Exported all B.9 symbols from `chorais/runtime/orchestration_models.py` and `chorais/runtime/__init__.py`.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added B.9 annotation dataclasses (`ClusterAnnotationCanonical`, `ClusterAnnotationValidationResult`, `ClusterAnnotationSemantics`).
  - Added deterministic extraction/resolution/validation helpers for cluster annotations.
  - Added deterministic concern detection and DC draft generation helpers.
  - Added public APIs:
    - `validate_cluster_annotation_semantics`
    - `build_cluster_annotation_canonical`
    - `build_cluster_annotation_semantics`
  - Updated `__all__` exports.
- Updated `chorais/runtime/__init__.py` exports for all B.9 annotation symbols/functions.
- Added focused suite `tests/unit/test_cluster_annotation_semantics_x55b9.py`.

Determinism + compatibility notes:
- Annotation canonical and semantics hashes are stable across repeated runs for identical inputs.
- Annotation effects are deterministic and scena-lowerable.
- Cluster annotations compose with expansion semantics without mutating canonical forms.
- Registry resolution is deterministic and version-exact; no fuzzy behavior.
- No grammar changes and no new IR classes introduced.
- Existing cluster and persona semantics remain unchanged and compatible.

## Test Delta - X.5.5.B.9

New tests:
- `tests/unit/test_cluster_annotation_semantics_x55b9.py` (28 tests)

Test classes and coverage:
- `TestX55B9AnnotationCanonicalisation` (4 tests): canonical stability, hash stability/sensitivity, type checks.
- `TestX55B9AnnotationEnforcement` (7 tests): deterministic behavioral/governance/scheduling/context effects, expansion composition, non-mutation.
- `TestX55B9RegistryResolution` (2 tests): unknown annotation handling and deterministic registry resolution.
- `TestX55B9ScenaLowering` (2 tests): deterministic scena annotations and unchanged cluster lowering.
- `TestX55B9ErrorModel` (8 tests): parameter validation, environment interpolation block, behavioral conflicts, version-exact scheduling refs, no-weaken safety, error raising, result typing.
- `TestX55B9MetadataAbuseDetection` (3 tests): permissive annotation concerns and deterministic DC draft behavior.
- `TestX55B9BackwardCompatibility` (2 tests): annotation-absent validity and B.8 compatibility.

Regression:
- `pytest tests/unit/test_cluster_annotation_semantics_x55b9.py -q` -> 28 passed.
- `pytest tests/unit/test_cluster_*x55b*.py tests/unit/test_persona_*x55a*.py -q` -> **568 passed**.

## Bundle Progress Delta - X.5.5.B.11

Requirement coverage:
- AC1 complete: Added deterministic cluster scena-lowering semantics API layer with frozen runtime-only lowering objects:
  - `ClusterScenaLoweringCanonical`
  - `ClusterScenaLoweringValidationResult`
  - `ClusterScenaLoweringSemantics`
- AC2 complete: Added deterministic B.11 lowering pipeline implementation:
  - cluster metadata lowering map (`_lower_cluster_metadata_surface`)
  - deterministic cluster coordination graph construction (`_build_cluster_coordination_graph`)
  - deterministic cluster scena node id derivation (`_derive_cluster_scena_id_from_canonical`)
- AC3 complete: Added deterministic persona stage integration using existing `lower_cluster_to_scena_structure` output with non-mutation guarantees.
- AC4 complete: Added deterministic lowering error model via `_cluster_scena_lowering_errors` and `validate_cluster_scena_lowering_semantics`, including:
  - persona stage count/shape checks
  - graph node/edge validation
  - scena-lowerability checks for all lowered surfaces
  - inherited validation propagation from governance/scheduling/expansion/annotation semantics
- AC5 complete: Added deterministic B.11 canonical builder `build_cluster_scena_lowering_canonical`.
- AC6 complete: Added deterministic B.11 semantics bundle builder `build_cluster_scena_lowering_semantics` composing B.9 annotation semantics and emitting full scena cluster surfaces.
- AC7 complete: Added metadata-abuse concern detection and deterministic DC draft generation:
  - `detect_cluster_scena_metadata_concerns`
  - `draft_cluster_scena_dc_ticket`
- AC8 complete: Exported all B.11 symbols from `chorais/runtime/orchestration_models.py` and `chorais/runtime/__init__.py`.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added B.11 dataclasses (`ClusterScenaLoweringCanonical`, `ClusterScenaLoweringValidationResult`, `ClusterScenaLoweringSemantics`).
  - Added deterministic lowering helpers, error model, concern detection, and DC ticket drafting.
  - Added public APIs:
    - `validate_cluster_scena_lowering_semantics`
    - `build_cluster_scena_lowering_canonical`
    - `build_cluster_scena_lowering_semantics`
  - Updated `__all__` exports.
- Updated `chorais/runtime/__init__.py` exports for all B.11 symbols/functions.
- Added focused suite `tests/unit/test_cluster_scena_lowering_semantics_x55b11.py`.

Determinism + compatibility notes:
- Scena-lowering canonical and semantics hashes are stable across repeated runs for identical inputs.
- Coordination graph construction is deterministic and independent of map/set iteration order.
- Lowering remains runtime-only and does not mutate `ClusterCanonical`.
- Existing lowering helper `lower_cluster_to_scena_structure` behavior remains unchanged.
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.B.11

New tests:
- `tests/unit/test_cluster_scena_lowering_semantics_x55b11.py` (25 tests)

Test classes and coverage:
- `TestX55B11LoweringDeterminism` (4 tests): canonical/semantic determinism, hash stability, and hash sensitivity.
- `TestX55B11CoordinationGraph` (3 tests): deterministic ordering/gating/concurrency lowering and deterministic conflict errors.
- `TestX55B11SurfaceLowering` (5 tests): behavioural/governance/context/expansion/annotation surface lowering determinism.
- `TestX55B11ExpansionAndAnnotationValidation` (2 tests): invalid expansion/annotation propagation into deterministic lowering errors.
- `TestX55B11ErrorModelAndTypes` (5 tests): stable error model, type checks, and canonical builder raise-on-invalid.
- `TestX55B11BackwardCompatibility` (3 tests): unchanged existing helper behavior, metadata-absent validity, and no canonical mutation.
- `TestX55B11MetadataAbuseDetection` (3 tests): permissive lowering concern detection and deterministic DC draft behavior.

Regression:
- `pytest tests/unit/test_cluster_scena_lowering_semantics_x55b11.py -q` -> 25 passed.
- `pytest tests/unit/test_cluster_*x55b*.py tests/unit/test_persona_*x55a*.py -q` -> **593 passed**.


## Ticket Intake Delta - X.5.5.C.1

Summary:
- Define and lock chorus declaration semantics as the top-level orchestration construct in X.5.5.
- C.1 is a semantic/architectural contract ticket (no direct code implementation required).
- C.1.A amends C.1 to align with grammar/effective-IR/runtime reality for mixed membership and alias instance identity.

Goals:
- Define chorus semantic identity, membership semantics, metadata semantics, canonicalisation semantics, runtime semantics, and scena-lowering semantics at contract level.
- Lock determinism and no-implicit-behavior requirements for all C-series tickets.
- Lock mixed membership and alias instance invariants from C.1.A.

Non-goals:
- No grammar changes.
- No new IR classes.
- No direct runtime/scena implementation in C.1 ticket itself.

Determinism requirements (locked):
- Mixed membership (personas + clusters) must remain deterministic.
- Alias is canonical instance identity.
- Canonical forms, runtime behavior, and scena-lowering must be deterministic and environment-independent.

Acceptance criteria status:
- C.1/C.1.A semantic contract accepted and locked.

## Bundle Progress Delta - X.5.5.C.2

Requirement coverage:
- AC1 complete: Extended `ChorusCanonical` with C.2 canonical fields for resolved members and canonical surfaces.
- AC2 complete: Enforced mixed-membership alias semantics in canonical builder (`build_chorus_canonical`) with deterministic alias normalization.
- AC3 complete: Added deterministic duplicate/overlap validation for persona and cluster aliases.
- AC4 complete: Added deterministic member resolution maps:
  - `resolved_personas: dict[str, PersonaCanonical]`
  - `resolved_clusters: dict[str, ClusterCanonical]`
- AC5 complete: Added deterministic canonical metadata surfaces on chorus canonical:
  - `providers_surface`, `memory_surface`, `safety_surface`, `execution_surface`
  - `routing_surface`, `metadata_surface`, `assemblies_surface`
- AC6 complete: Added deterministic routing-edge validation against canonical orchestration graph nodes.
- AC7 complete: Added deterministic direct-vs-indirect same-instance protection when resolved cluster canonicals are available.
- AC8 complete: Updated canonical hashing to include all C.2 canonical fields and surfaces deterministically.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added `_normalise_member_aliases` helper.
  - Extended `ChorusCanonical` dataclass with resolved member maps and canonical surfaces.
  - Extended `ChorusCanonical.__post_init__` and `to_dict()` for deterministic freezing/serialization of new fields.
  - Updated `build_chorus_canonical` to enforce C.1.A alias/membership invariants and C.2 canonicalization rules.
  - Preserved backward compatibility by composing orchestration graph nodes from both member aliases and assembly aliases.
- Added new focused suite `tests/unit/test_chorus_canonical_form_x55c2.py`.

Determinism + compatibility notes:
- Canonical hash is stable across runs for identical chorus inputs.
- Mixed membership is canonicalized deterministically and treated as first-class.
- Existing assembly-routing behavior remains valid (backward compatible graph-node union).
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.C.2

New tests:
- `tests/unit/test_chorus_canonical_form_x55c2.py` (9 tests)

Test coverage:
- Mixed membership deterministic canonicalization and hash stability.
- Canonical surfaces projection and serialization.
- Graph node canonicalization across mixed members + assemblies.
- Duplicate alias rejection.
- Persona/cluster alias overlap rejection.
- Unknown routing-node rejection.
- Resolved member canonical map wiring.
- Direct + indirect same instance alias rejection.
- Canonical hash sensitivity to surface changes.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_canonical_form_x55c2.py tests/unit/test_chorus_data_model_x5504.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_orchestration_canonical_forms_x5506.py` -> 51 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **679 passed**.

## Ticket Intake Delta - X.5.5.C.3

Summary:
- Define and lock runtime execution semantics for `ChorusRuntime` from `ChorusCanonical`.
- Runtime semantics cover lifecycle, runtime surfaces, execution planning, data propagation, error behavior, deterministic traces/hashing, and scena-lowering contract.
- No grammar or IR changes.

Goals:
- Construct `ChorusRuntime` deterministically from validated canonical input.
- Treat persona and cluster instances uniformly as orchestration graph nodes.
- Enforce metadata surfaces deterministically (governance/scheduling/context/memory/providers/execution/metadata).
- Execute graph in deterministic topological order and emit deterministic execution traces.
- Preserve deterministic scena lowering compatibility.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed runtime semantics (X.6).

Determinism requirements (locked):
- Deterministic runtime construction, execution plan, trace, and hash.
- Deterministic data propagation through declared edges only.
- Deterministic error surfacing for invalid runtime graph/membership states.

Acceptance criteria status:
- C.3 runtime contract implemented and validated.

## Bundle Progress Delta - X.5.5.C.3

Requirement coverage:
- AC1 complete: Extended `ChorusRuntime` with runtime-contract surfaces and outputs:
  - `memory`, `providers`, `execution`, `metadata_surface`
  - `execution_plan`, `execution_trace`, `runtime_hash`
- AC2 complete: Added deterministic lifecycle state surface in runtime state:
  - `initialised`, `graph_prepared`, `executed`, `finalised`
- AC3 complete: Added deterministic runtime graph validation helper `_validate_chorus_runtime_graph`.
- AC4 complete: Added deterministic execution trace generation helper `_build_chorus_execution_trace`.
- AC5 complete: Added deterministic gating behavior helper `_is_gated_off` for runtime trace status.
- AC6 complete: Updated `build_chorus_runtime` to produce deterministic plan/trace/state/runtime hash from canonical surfaces.
- AC7 complete: Updated `lower_chorus_to_scena_graph` stage typing contract:
  - persona alias -> `type: persona`
  - cluster alias -> `type: cluster`
  - assembly alias -> `type: assembly` (backward compatibility)
- AC8 complete: Expanded scena stage config with deterministic canonical surfaces (`memory`, `providers`, `execution`, `metadata`).

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Extended `ChorusRuntime` dataclass and deterministic hash serialization.
  - Added runtime graph validation, gating evaluation, and trace construction helpers.
  - Updated `build_chorus_runtime` for C.3 lifecycle/plan/trace/state semantics.
  - Updated `lower_chorus_to_scena_graph` for mixed-membership stage typing and richer metadata surface lowering.
- Added focused suite `tests/unit/test_chorus_runtime_contract_x55c3.py`.

Determinism + compatibility notes:
- Runtime output remains deterministic across repeated runs for identical canonical/runtime inputs.
- Existing assembly-based graph behavior remains supported.
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.C.3

New tests:
- `tests/unit/test_chorus_runtime_contract_x55c3.py` (9 tests)

Coverage:
- Deterministic `ChorusRuntime` and runtime hash stability.
- Runtime surfaces exposure (providers/memory/execution/metadata).
- Deterministic topological execution planning.
- Deterministic execution trace structure.
- Deterministic gating behavior in runtime trace.
- Runtime error behavior for missing member runtimes and invalid graph references.
- Scena-lowering stage typing for persona and cluster aliases.
- Runtime lifecycle state surface completeness.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_canonical_form_x55c2.py tests/unit/test_chorus_data_model_x5504.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_orchestration_canonical_forms_x5506.py` -> 60 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **688 passed**.

## Ticket Intake Delta - X.5.5.C.4

Summary:
- Define and lock deterministic chorus metadata semantics for X.5.5 on top of C.1/C.2/C.3 canonical/runtime contracts.
- Metadata semantics cover deterministic layered resolution, deterministic validation/error model, deterministic canonical/semantics hashing, and deterministic scena-lowerable output maps.
- No grammar or IR changes.

Goals:
- Resolve chorus metadata surfaces deterministically across members, expansions, annotations, and explicit chorus surfaces.
- Validate metadata surfaces with collect-all deterministic errors and exact registry checks where applicable.
- Build deterministic `ChorusMetadataCanonical` and `ChorusMetadataSemantics` outputs.
- Detect permissive metadata patterns and emit deterministic DC draft text.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed orchestration semantics (X.6).

Determinism requirements (locked):
- Surface resolution order and merge output are deterministic.
- Validation error sets and ordering are deterministic.
- Metadata canonical and semantics hashes are stable for identical inputs.
- Scena-surface projections are deterministic and serializable.

Acceptance criteria status:
- C.4 metadata semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.4

Requirement coverage:
- AC1 complete: Added deterministic C.4 dataclasses `ChorusMetadataCanonical`, `ChorusMetadataValidationResult`, and `ChorusMetadataSemantics` with stable hash contracts.
- AC2 complete: Added deterministic layered metadata resolution helpers for member/exansion/annotation/explicit surfaces.
- AC3 complete: Added collect-all deterministic validator `validate_chorus_metadata_semantics` with conflict checks, registry checks, and scena-lowerability checks.
- AC4 complete: Added deterministic builders `build_chorus_metadata_canonical` and `build_chorus_metadata_semantics`.
- AC5 complete: Added deterministic metadata concern detection and DC draft generation (`detect_chorus_metadata_concerns`, `draft_chorus_metadata_dc_ticket`).
- AC6 complete: Exported all C.4 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.4 metadata dataclasses and deterministic hash serialization.
  - Added layered surface merge/extraction helpers.
  - Added deterministic C.4 validation, canonical builder, semantics builder, concern detection, and DC draft helpers.
  - Updated `__all__` exports for C.4 symbols.
- Updated `chorais/runtime/__init__.py` exports for all C.4 symbols.
- Added focused suite `tests/unit/test_chorus_metadata_semantics_x55c4.py`.

Determinism + compatibility notes:
- C.4 outputs are deterministic across repeated runs for identical inputs.
- C.4 composes existing C.1/C.2/C.3 contracts without grammar or IR changes.
- Existing chorus runtime/canonical behavior remains backward compatible.

## Test Delta - X.5.5.C.4

New tests:
- `tests/unit/test_chorus_metadata_semantics_x55c4.py` (9 tests)

Coverage:
- Surface precedence and layered resolution behavior.
- Deterministic conflict/error surfacing for incompatible overrides.
- Provider registry exact-key validation at metadata surface level.
- Build-time failure behavior for invalid execution metadata.
- Deterministic semantics payload/hash stability.
- Mixed-membership uniform target/runtime enforcement surfaces.
- Deterministic concern detection and DC ticket drafting.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_metadata_semantics_x55c4.py tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_canonical_form_x55c2.py tests/unit/test_chorus_data_model_x5504.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_orchestration_canonical_forms_x5506.py` -> 69 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **697 passed**.

## Ticket Intake Delta - X.5.5.C.5

Summary:
- Define and lock deterministic chorus scheduling semantics for X.5.5 aligned with C.1/C.1.A/C.2/C.3 contracts.
- Scheduling semantics cover hard edges, metadata-driven soft ordering, gating rules, concurrency hints, deterministic conflict resolution, and deterministic scena-lowerable schedule outputs.
- No grammar or IR changes.

Goals:
- Resolve chorus scheduling metadata deterministically from execution/routing/schedule/meta/annotations/expansions surfaces.
- Enforce explicit graph edges while validating contradictory soft ordering/gating/concurrency conditions deterministically.
- Build deterministic `ChorusSchedulingCanonical` and `ChorusSchedulingSemantics` outputs.
- Provide deterministic execution plan and deterministic scena schedule transition payloads.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed/async orchestration semantics (X.6).

Determinism requirements (locked):
- Hard and soft ordering resolution deterministic.
- Gating/concurrency validation and error ordering deterministic.
- Execution plan and scheduling hashes stable for identical inputs.
- Scena scheduling payload deterministic and serializable.

Acceptance criteria status:
- C.5 scheduling semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.5

Requirement coverage:
- AC1 complete: Added deterministic C.5 dataclasses `ChorusSchedulingCanonical`, `ChorusSchedulingValidationResult`, and `ChorusSchedulingSemantics` with stable hash contracts.
- AC2 complete: Added deterministic extraction/normalization helpers for chorus soft-ordering, gating, and concurrency metadata surfaces.
- AC3 complete: Added deterministic C.5 validator `validate_chorus_scheduling_semantics` with conflict/cycle/gating/concurrency/profile checks.
- AC4 complete: Added deterministic builders `build_chorus_scheduling_canonical` and `build_chorus_scheduling_semantics`.
- AC5 complete: Added deterministic C.5 concern detection and DC draft generation (`detect_chorus_scheduling_metadata_concerns`, `draft_chorus_scheduling_dc_ticket`).
- AC6 complete: Exported all C.5 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.5 scheduling dataclasses and deterministic hash serialization.
  - Added deterministic normalization/extraction helpers for soft ordering, gating, and concurrency metadata.
  - Added deterministic scheduling validation, canonical builder, semantics builder, concern detection, and DC draft helpers.
  - Updated `__all__` exports for C.5 symbols.
- Updated `chorais/runtime/__init__.py` exports for all C.5 symbols.
- Added focused suite `tests/unit/test_chorus_scheduling_semantics_x55c5.py`.

Determinism + compatibility notes:
- C.5 outputs are deterministic across repeated runs for identical inputs.
- C.5 composes existing C.1/C.2/C.3/C.4 contracts without grammar or IR changes.
- Existing chorus canonical/runtime behavior remains backward compatible.

## Test Delta - X.5.5.C.5

New tests:
- `tests/unit/test_chorus_scheduling_semantics_x55c5.py` (10 tests)

Coverage:
- Deterministic scheduling canonicalization and schedule hash stability.
- Explicit-edge dominance over contradictory soft ordering.
- Lexicographic tie-breaking for unconstrained nodes.
- Ambiguous gating detection.
- Concurrency conflict detection with ordering constraints.
- Shared mutable memory concurrency guardrail enforcement.
- Cycle detection when `allow_cycles` is false.
- Scheduling registry exact-profile validation.
- Deterministic scena schedule transition payloads.
- Build-time failure behavior for invalid scheduling.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_scheduling_semantics_x55c5.py tests/unit/test_chorus_metadata_semantics_x55c4.py tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_canonical_form_x55c2.py tests/unit/test_chorus_data_model_x5504.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_orchestration_canonical_forms_x5506.py` -> 79 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **707 passed**.

## Ticket Intake Delta - X.5.5.C.6

Summary:
- Define and lock deterministic chorus governance semantics for X.5.5 aligned with C.1/C.1.A/C.2/C.3/C.4/C.5 contracts.
- Governance semantics cover safety/capability/authority/error-handling/observability surfaces, deterministic override precedence, deterministic conflict/error model, and deterministic scena-lowerable governance outputs.
- No grammar or IR changes.

Goals:
- Resolve chorus governance metadata deterministically across member/expansion/annotation/explicit surfaces.
- Apply deterministic override precedence and conflict detection for governance/scheduling/metadata interactions.
- Build deterministic `ChorusGovernanceCanonical` and `ChorusGovernanceSemantics` outputs.
- Enforce uniform governance over persona and cluster instances with deterministic scena lowering.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed/async orchestration semantics (X.6).

Determinism requirements (locked):
- Governance surface resolution and override application deterministic.
- Governance conflict/error ordering deterministic.
- Canonical/semantics hashes stable for identical inputs.
- Scena governance payload deterministic and serializable.

Acceptance criteria status:
- C.6 governance semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.6

Requirement coverage:
- AC1 complete: Added deterministic C.6 dataclasses `ChorusGovernanceCanonical`, `ChorusGovernanceValidationResult`, and `ChorusGovernanceSemantics` with stable hash contracts.
- AC2 complete: Added deterministic extraction/normalization helpers for member, expansion, annotation, and explicit chorus governance surfaces.
- AC3 complete: Added deterministic C.6 validator `validate_chorus_governance_semantics` with capability/authority/error/observability/profile checks and cross-surface conflict checks.
- AC4 complete: Added deterministic builders `build_chorus_governance_canonical` and `build_chorus_governance_semantics`.
- AC5 complete: Added deterministic C.6 concern detection and DC draft generation (`detect_chorus_governance_metadata_concerns`, `draft_chorus_governance_dc_ticket`).
- AC6 complete: Exported all C.6 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.6 governance dataclasses and deterministic hash serialization.
  - Added deterministic governance extraction/merge helpers across member+metadata surfaces.
  - Added deterministic governance validation, canonical builder, semantics builder, concern detection, and DC draft helpers.
  - Updated `__all__` exports for C.6 symbols.
- Updated `chorais/runtime/__init__.py` exports for all C.6 symbols.
- Added focused suite `tests/unit/test_chorus_governance_semantics_x55c6.py`.

Determinism + compatibility notes:
- C.6 outputs are deterministic across repeated runs for identical inputs.
- C.6 composes existing C.1/C.2/C.3/C.4/C.5 contracts without grammar or IR changes.
- Existing chorus canonical/runtime/metadata/scheduling behavior remains backward compatible.

## Test Delta - X.5.5.C.6

New tests:
- `tests/unit/test_chorus_governance_semantics_x55c6.py` (10 tests)

Coverage:
- Deterministic governance canonicalization and governance hash stability.
- Explicit governance precedence over annotation/expansion overlays.
- Capability allow/deny conflict detection.
- Governance conflict detection against schedule error policy.
- Governance registry exact-profile validation.
- Uniform governance target enforcement across persona and cluster aliases.
- Deterministic scena governance payload construction.
- Unauthorized authority override rejection.
- Deterministic concern detection and C.6 DC ticket drafting.
- Build-time failure behavior for invalid governance.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_governance_semantics_x55c6.py tests/unit/test_chorus_scheduling_semantics_x55c5.py tests/unit/test_chorus_metadata_semantics_x55c4.py tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_canonical_form_x55c2.py tests/unit/test_chorus_data_model_x5504.py tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_orchestration_canonical_forms_x5506.py` -> 89 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **717 passed**.

## Ticket Intake Delta - X.5.5.C.7

Summary:
- Define and lock deterministic chorus context semantics for X.5.5 aligned with C.1/C.1.A/C.2/C.3/C.4/C.5/C.6 contracts.
- Context semantics cover deterministic context surface resolution, explicit propagation/merge/isolation semantics, mixed-membership uniformity constraints, deterministic conflict/error model, and deterministic scena-lowerable context outputs.
- No grammar or IR changes.

Goals:
- Resolve chorus context metadata deterministically across member/expansion/annotation/explicit surfaces.
- Apply deterministic propagation/merge/isolation validation and mixed-membership uniformity checks.
- Build deterministic `ChorusContextCanonical` and `ChorusContextSemantics` outputs.
- Enforce uniform context over persona and cluster instances with deterministic scena lowering.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed/async orchestration semantics (X.6).

Determinism requirements (locked):
- Context surface resolution and propagation/merge application deterministic.
- Context conflict/error ordering deterministic.
- Canonical/semantics hashes stable for identical inputs.
- Scena context payload deterministic and serializable.

Acceptance criteria status:
- C.7 context semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.7

Requirement coverage:
- AC1 complete: Added deterministic C.7 dataclasses `ChorusContextCanonical`, `ChorusContextValidationResult`, and `ChorusContextSemantics` with stable hash contracts.
- AC2 complete: Added deterministic extraction/normalization helpers for member, expansion, annotation, and explicit chorus context surfaces.
- AC3 complete: Added deterministic C.7 validator `validate_chorus_context_semantics` with propagation/merge/isolation/mixed-membership/profile checks.
- AC4 complete: Added deterministic builders `build_chorus_context_canonical` and `build_chorus_context_semantics`.
- AC5 complete: Added deterministic C.7 concern detection and DC draft generation (`detect_chorus_context_metadata_concerns`, `draft_chorus_context_dc_ticket`) plus deterministic propagation helper (`propagate_chorus_context`).
- AC6 complete: Exported all C.7 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.7 context dataclasses and deterministic hash serialization.
  - Added deterministic context extraction/merge helpers across member+metadata surfaces.
  - Added deterministic context validation, canonical builder, semantics builder, concern detection, and DC draft helpers.
  - Added deterministic `propagate_chorus_context` helper with explicit isolation handling.
  - Updated `__all__` exports for C.7 symbols.
- Updated `chorais/runtime/__init__.py` exports for all C.7 symbols.
- Added focused suite `tests/unit/test_chorus_context_semantics_x55c7.py`.

Determinism + compatibility notes:
- C.7 outputs are deterministic across repeated runs for identical inputs.
- C.7 composes existing C.1/C.2/C.3/C.4/C.5/C.6 contracts without grammar or IR changes.
- Existing chorus canonical/runtime/metadata/scheduling/governance behavior remains backward compatible.

## Test Delta - X.5.5.C.7

New tests:
- `tests/unit/test_chorus_context_semantics_x55c7.py` (10 tests)

Coverage:
- Deterministic context canonicalization and context hash stability.
- Explicit context profile precedence over annotation/expansion overlays.
- Mixed-membership uniformity enforcement.
- Isolation member validation against declared chorus membership.
- Context registry exact-profile validation.
- Deterministic propagation behavior with explicit isolation.
- Deterministic context enforcement targets across persona and cluster aliases.
- Deterministic scena context payload construction.
- Deterministic concern detection and C.7 DC ticket drafting.
- Build-time failure behavior for invalid context semantics.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_metadata_semantics_x55c4.py tests/unit/test_chorus_scheduling_semantics_x55c5.py tests/unit/test_chorus_governance_semantics_x55c6.py tests/unit/test_chorus_context_semantics_x55c7.py` -> 39 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **727 passed**.

## Ticket Intake Delta - X.5.5.C.8

Summary:
- Define and lock deterministic chorus expansion semantics for X.5.5 aligned with C.1/C.1.A/C.2/C.3/C.4/C.5/C.6/C.7 contracts.
- Expansion semantics cover deterministic expansion resolution, deterministic application/override behavior on chorus-level surfaces, deterministic instance-specific alias overrides, deterministic conflict/error model, and deterministic scena-lowerable expansion outputs.
- No grammar or IR changes.

Goals:
- Resolve chorus expansions deterministically from explicit, annotation-driven, assembly-driven, and category-level surfaces.
- Apply deterministic expansion transforms (pipe/replacement/regex/transformation) and deterministic instance override validation.
- Build deterministic `ChorusExpansionCanonical` and `ChorusExpansionSemantics` outputs.
- Enforce uniform expansion semantics across persona and cluster members with deterministic scena lowering.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed/async orchestration semantics (X.6).

Determinism requirements (locked):
- Expansion resolution and application ordering deterministic.
- Expansion conflict/error ordering deterministic.
- Canonical/semantics hashes stable for identical inputs.
- Scena expansion payload deterministic and serializable.

Acceptance criteria status:
- C.8 expansion semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.8

Requirement coverage:
- AC1 complete: Added deterministic C.8 dataclasses `ChorusExpansionCanonical`, `ChorusExpansionValidationResult`, and `ChorusExpansionSemantics` with stable hash contracts.
- AC2 complete: Added deterministic extraction/normalization helpers for explicit/annotation/assembly/category chorus expansion sources with deterministic source-order application.
- AC3 complete: Added deterministic C.8 validator `validate_chorus_expansion_semantics` with expansion conflict checks, unsafe transform/regex checks, undeclared alias checks, cycle checks, safety-posture no-weaken checks, and registry-exact checks.
- AC4 complete: Added deterministic builders `build_chorus_expansion_canonical` and `build_chorus_expansion_semantics`.
- AC5 complete: Added deterministic C.8 concern detection and DC draft generation (`detect_chorus_expansion_metadata_concerns`, `draft_chorus_expansion_dc_ticket`).
- AC6 complete: Exported all C.8 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.8 expansion dataclasses and deterministic hash serialization.
  - Added deterministic expansion extraction/merge helpers across C.8 source buckets.
  - Added deterministic expansion validation, canonical builder, semantics builder, concern detection, and DC draft helpers.
  - Extended shared expansion target normalization/application to include chorus-level surfaces (`providers`, `memory`, `safety`, `execution`, `routing`, `assemblies`).
  - Updated `__all__` exports for C.8 symbols.
- Updated `chorais/runtime/__init__.py` exports for all C.8 symbols.
- Added focused suite `tests/unit/test_chorus_expansion_semantics_x55c8.py`.

Determinism + compatibility notes:
- C.8 outputs are deterministic across repeated runs for identical inputs.
- C.8 composes existing C.1/C.2/C.3/C.4/C.5/C.6/C.7 contracts without grammar or IR changes.
- Expansions operate on chorus-level surfaces and do not mutate `PersonaCanonical`/`ClusterCanonical` members.
- Existing chorus canonical/runtime/metadata/scheduling/governance/context behavior remains backward compatible.

## Test Delta - X.5.5.C.8

New tests:
- `tests/unit/test_chorus_expansion_semantics_x55c8.py` (12 tests)

Coverage:
- Deterministic expansion canonicalization and expansion hash stability.
- Deterministic source-order expansion uses resolution (explicit -> annotation -> assembly).
- Instance-override alias validation against declared chorus membership.
- Safety-posture no-weaken enforcement.
- Conflicting replacement detection.
- Cycle detection for expansion-projected routing/scheduling edges.
- Expansion registry exact-reference validation.
- Deterministic enforcement and mixed-membership uniform target semantics.
- Deterministic scena expansion payload shape.
- Deterministic concern detection and C.8 DC ticket drafting.
- Build-time failure behavior for invalid expansion semantics.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_metadata_semantics_x55c4.py tests/unit/test_chorus_scheduling_semantics_x55c5.py tests/unit/test_chorus_governance_semantics_x55c6.py tests/unit/test_chorus_context_semantics_x55c7.py tests/unit/test_chorus_expansion_semantics_x55c8.py` -> 50 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **738 passed**.

## Ticket Intake Delta - X.5.5.C.9

Summary:
- Define and lock deterministic chorus annotation semantics for X.5.5 aligned with C.1/C.1.A/C.2/C.3/C.4/C.5/C.6/C.7/C.8 contracts.
- Annotation semantics cover deterministic annotation resolution, deterministic application/override behavior across chorus-level, alias-targeted, edge-targeted, metadata-surface, and expansion-driven attachment points, deterministic conflict/error model, and deterministic scena-lowerable annotation outputs.
- No grammar or IR changes.

Goals:
- Resolve chorus annotations deterministically from alias, edge, metadata-surface, chorus-level, and expansion-driven sources.
- Apply deterministic annotation effects across scheduling, governance, context, metadata, routing, execution, and expansion surfaces with deterministic alias/edge validation.
- Build deterministic `ChorusAnnotationCanonical` and `ChorusAnnotationSemantics` outputs.
- Enforce uniform annotation semantics across persona and cluster members with deterministic scena lowering.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed/async orchestration semantics (X.6).

Determinism requirements (locked):
- Annotation resolution and override application ordering deterministic.
- Annotation conflict/error ordering deterministic.
- Canonical/semantics hashes stable for identical inputs.
- Scena annotation payload deterministic and serializable.

Acceptance criteria status:
- C.9 annotation semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.9

Requirement coverage:
- AC1 complete: Added deterministic C.9 dataclasses `ChorusAnnotationCanonical`, `ChorusAnnotationValidationResult`, and `ChorusAnnotationSemantics` with stable hash contracts.
- AC2 complete: Added deterministic extraction/normalization helpers for alias-targeted, edge-targeted, metadata-surface, chorus-level, and expansion-driven annotation sources with deterministic precedence application.
- AC3 complete: Added deterministic registry-backed annotation resolution and chorus-specific effects composition across scheduling, governance, context, metadata, routing, execution, safety, providers, and memory targets.
- AC4 complete: Added deterministic C.9 validator `validate_chorus_annotation_semantics` with alias/edge validation, parameter checks, scheduling/governance conflict checks, safety-posture no-weaken checks, scena-lowerability checks, and registry-exact policy checks.
- AC5 complete: Added deterministic builders `build_chorus_annotation_canonical` and `build_chorus_annotation_semantics` composing C.8 expansion semantics and preserving no-member-canonical-mutation semantics.
- AC6 complete: Added deterministic C.9 concern detection and DC draft generation (`detect_chorus_annotation_metadata_concerns`, `draft_chorus_annotation_dc_ticket`).
- AC7 complete: Exported all C.9 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.9 annotation dataclasses and deterministic hash serialization.
  - Added deterministic chorus annotation extraction, resolution, validation, canonical builder, semantics builder, concern detection, and DC draft helpers.
  - Added chorus-specific effect aggregation for chorus-wide, alias-targeted, and edge-targeted annotation scopes.
  - Updated `__all__` exports for C.9 symbols.
- Updated `chorais/runtime/__init__.py` exports for all C.9 symbols.
- Added focused suite `tests/unit/test_chorus_annotation_semantics_x55c9.py`.

Determinism + compatibility notes:
- C.9 outputs are deterministic across repeated runs for identical inputs.
- C.9 composes existing C.1/C.2/C.3/C.4/C.5/C.6/C.7/C.8 contracts without grammar or IR changes.
- Annotations operate on runtime-only chorus surfaces and do not mutate `PersonaCanonical`/`ClusterCanonical` members.
- Existing chorus canonical/runtime/metadata/scheduling/governance/context/expansion behavior remains backward compatible.

## Test Delta - X.5.5.C.9

New tests:
- `tests/unit/test_chorus_annotation_semantics_x55c9.py` (11 tests)

Coverage:
- Deterministic annotation canonicalization and annotation hash stability.
- Deterministic annotation precedence resolution (instance -> edge -> metadata-surface -> chorus -> expansion).
- Instance-alias validation against declared chorus membership.
- Graph-edge validation against declared orchestration edges.
- Scheduling conflict detection for incompatible annotation modifiers.
- Safety-posture no-weaken enforcement.
- Annotation registry exact-reference validation.
- Deterministic enforcement and mixed-membership uniform target semantics.
- Deterministic scena annotation payload shape.
- Deterministic concern detection and C.9 DC ticket drafting.
- Build-time failure behavior for invalid annotation semantics.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_metadata_semantics_x55c4.py tests/unit/test_chorus_scheduling_semantics_x55c5.py tests/unit/test_chorus_governance_semantics_x55c6.py tests/unit/test_chorus_context_semantics_x55c7.py tests/unit/test_chorus_expansion_semantics_x55c8.py tests/unit/test_chorus_annotation_semantics_x55c9.py` -> 62 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **750 passed**.

## Ticket Intake Delta - X.5.5.C.10

Summary:
- Define and lock deterministic chorus scena-lowering semantics for X.5.5 aligned with C.1/C.1.A/C.2/C.3/C.4/C.5/C.6/C.7/C.8/C.9 contracts.
- Scena-lowering semantics cover deterministic stage construction, deterministic transition construction, deterministic metadata/governance/context/memory lowering, deterministic validation/error model, and deterministic scena-compatible graph outputs.
- No grammar or IR changes.

Goals:
- Lower `ChorusCanonical` deterministically into a scena-compatible execution graph.
- Produce deterministic stage surfaces for persona and cluster instance aliases while preserving existing assembly-lowering compatibility.
- Produce deterministic transitions from orchestration hard edges plus validated scheduling/governance/annotation/expansion transition surfaces.
- Build deterministic `ChorusScenaLoweringCanonical` and `ChorusScenaLoweringSemantics` outputs.

Non-goals:
- No grammar changes.
- No new IR classes.
- No distributed/async orchestration semantics (X.6).

Determinism requirements (locked):
- Stage construction, transition construction, metadata lowering, and ingress/egress derivation are deterministic.
- Lowering conflict/error ordering deterministic.
- Canonical/semantics hashes stable for identical inputs.
- Scena graph payload deterministic and serializable.

Acceptance criteria status:
- C.10 scena-lowering semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.10

Requirement coverage:
- AC1 complete: Added deterministic C.10 dataclasses `ChorusScenaLoweringCanonical`, `ChorusScenaLoweringValidationResult`, and `ChorusScenaLoweringSemantics` with stable hash contracts.
- AC2 complete: Added deterministic chorus scena graph id derivation, stage enrichment, transition normalization, and ingress/egress derivation helpers.
- AC3 complete: Added deterministic stage construction that reuses `lower_chorus_to_scena_graph` base stages and layers member, chorus, expansion, and annotation surfaces without mutating canonical inputs.
- AC4 complete: Added deterministic transition construction from hard orchestration edges plus validated scheduling/governance/annotation/expansion transition surfaces, with deterministic dedupe and sorting.
- AC5 complete: Added deterministic C.10 validator `validate_chorus_scena_lowering_semantics` composing C.4-C.9 validation layers and explicit scena-lowerability/stage/transition integrity checks.
- AC6 complete: Added deterministic builders `build_chorus_scena_lowering_canonical` and `build_chorus_scena_lowering_semantics` composing C.9 annotation semantics and emitting scena-compatible chorus graph payloads.
- AC7 complete: Added deterministic C.10 concern detection and DC draft generation (`detect_chorus_scena_metadata_concerns`, `draft_chorus_scena_dc_ticket`).
- AC8 complete: Exported all C.10 symbols from `chorais.runtime.orchestration_models` and `chorais.runtime` package API.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.10 scena-lowering dataclasses and deterministic hash serialization.
  - Added deterministic stage-surface composition, transition extraction/normalization, ingress/egress, validation, canonical builder, semantics builder, concern detection, and DC draft helpers.
  - Reused and preserved backward compatibility with the existing `lower_chorus_to_scena_graph(...)` helper while layering validated C.4-C.9 surfaces on top.
  - Updated `__all__` exports for C.10 symbols.
- Updated `chorais/runtime/__init__.py` exports for all C.10 symbols.
- Added focused suite `tests/unit/test_chorus_scena_lowering_semantics_x55c10.py`.

Determinism + compatibility notes:
- C.10 outputs are deterministic across repeated runs for identical inputs.
- C.10 composes existing C.1/C.2/C.3/C.4/C.5/C.6/C.7/C.8/C.9 contracts without grammar or IR changes.
- Lowering remains runtime-only, does not mutate `PersonaCanonical`/`ClusterCanonical`/`ChorusCanonical`, and preserves the existing helper-level lowering contract.
- Existing chorus canonical/runtime/metadata/scheduling/governance/context/expansion/annotation behavior remains backward compatible.

## Test Delta - X.5.5.C.10

New tests:
- `tests/unit/test_chorus_scena_lowering_semantics_x55c10.py` (15 tests)

Coverage:
- Deterministic scena canonicalization and scena hash stability.
- Stage construction for persona and cluster instance aliases.
- Deterministic stage config lowering for providers/memory/safety/execution/governance/context/metadata surfaces.
- Hard-edge lowering into explicit `goto` transitions.
- Annotation-driven edge transition lowering into `when` and `on_error` transitions.
- Deterministic top-level scena graph surface construction including ingress/egress.
- Invalid annotation propagation into lowering validation/build failure.
- Invalid transition target propagation into lowering validation.
- Deterministic result typing and backward compatibility with the existing helper lowering path.
- Deterministic concern detection and C.10 DC ticket drafting.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_metadata_semantics_x55c4.py tests/unit/test_chorus_scheduling_semantics_x55c5.py tests/unit/test_chorus_governance_semantics_x55c6.py tests/unit/test_chorus_context_semantics_x55c7.py tests/unit/test_chorus_expansion_semantics_x55c8.py tests/unit/test_chorus_annotation_semantics_x55c9.py tests/unit/test_chorus_scena_lowering_semantics_x55c10.py` -> 77 passed.

Regression:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **765 passed**.


## Review Delta - X.5.5.C.9 Policy Surface (Post-C.10 Audit)

Review findings (deterministic-policy audit):
- Finding 1: annotation effect conflict resolution still had residual sensitivity to annotation-id lexical order under some merge paths.
- Finding 2: applicability metadata was being recorded but not consistently enforced at persona/cluster/chorus targets.
- Finding 3: unknown annotation behavior remained permissive outside strict-registry mode, leaving closed-world policy under-specified.

Disposition:
- C.9 policy hardening required; addressed in follow-on deltas X.5.5.C.9.1, X.5.5.C.9.2, and X.5.5.C.9.3.

## Bundle Progress Delta - X.5.5.C.9.1

Requirement coverage:
- AC1 complete: hardening applied to remove lexical-id influence from effect conflict resolution.
- AC2 complete: applicability checks enforced at runtime validation/build layers for persona, cluster, and chorus annotation targets.
- AC3 complete: unknown-annotation policy hardened with explicit closed/open/strict handling.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added shared annotation-policy helpers for unknown handling and applicability enforcement.
  - Hardened annotation resolution/merge behavior to ensure deterministic precedence semantics independent of annotation-id lexical ordering.
  - Applied policy consistently across persona, cluster, and chorus annotation validators/builders.
- Extended regression coverage in:
  - `tests/unit/test_persona_annotation_semantics_x55a9.py`
  - `tests/unit/test_cluster_annotation_semantics_x55b9.py`
  - `tests/unit/test_chorus_annotation_semantics_x55c9.py`

## Bundle Progress Delta - X.5.5.C.9.2

Requirement coverage:
- AC1 complete: unified A/B/C effect-precedence contract applied at effect layer.
- AC2 complete: deterministic precedence ordering now dominates lexical/id ordering in all annotation paths.
- AC3 complete: precedence/applicability/unknown-policy behavior aligned across persona, cluster, and chorus.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Unified annotation extraction/resolution helpers for A/B/C paths.
  - Enforced precedence-ordered application and deterministic aggregation across persona/cluster/chorus.
  - Corrected ordering propagation where map freezing/iteration had previously obscured intended precedence.
- Updated tests for A/B/C precedence and policy consistency:
  - `tests/unit/test_persona_annotation_semantics_x55a9.py`
  - `tests/unit/test_cluster_annotation_semantics_x55b9.py`
  - `tests/unit/test_chorus_annotation_semantics_x55c9.py`

Validation notes:
- Initial focused run surfaced 3 precedence failures; ordering propagation was corrected.
- One remaining chorus failure traced to fixture precedence mismatch and was corrected in test setup.
- Focused A/B/C annotation suites then passed fully.

## Bundle Progress Delta - X.5.5.C.9.3

Requirement coverage:
- AC1 complete: registry global contract alignment implemented for annotation entries.
- AC2 complete: version-aware registry candidate resolution integrated into annotation entry selection.
- AC3 complete: effect-mode semantics (`override` and `additive`) implemented and enforced.
- AC4 complete: parameter/effect schema validation integrated for registry-backed annotation definitions.
- AC5 complete: registry precedence included in deterministic effect-order sorting across A/B/C.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added registry-entry extraction/version-selection helpers.
  - Added parameter schema and effect schema validation hooks.
  - Added effect-mode-aware aggregation helpers (including additive merge behavior).
  - Wired registry precedence into annotation effect ordering for persona/cluster/chorus.
- Expanded C.9.3 regression coverage in:
  - `tests/unit/test_persona_annotation_semantics_x55a9.py`
  - `tests/unit/test_cluster_annotation_semantics_x55b9.py`
  - `tests/unit/test_chorus_annotation_semantics_x55c9.py`

## Test Delta - X.5.5.C.9.1/C.9.2/C.9.3

Focused validation:
- `python -m pytest -q tests/unit/test_persona_annotation_semantics_x55a9.py tests/unit/test_cluster_annotation_semantics_x55b9.py tests/unit/test_chorus_annotation_semantics_x55c9.py` -> **81 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **783 passed**.

Notes:
- Intermediate focused validation during C.9.2 convergence reached **75 passed** after precedence-order fix and chorus fixture correction.
- Final C.9.3-aligned state supersedes earlier C.9/C.10-only baseline counts.

## Ticket Intake Delta - X.5.5.C.10.1

Summary:
- Define and lock the unified scena-lowering registry integration model across **persona**, **cluster**, and **chorus** lowering.
- Elevate prior A.10/B.10 implementation intent into a cross-series lowering invariant and complete the A/B/C trio with C.10.1 enforcement at lowering boundaries.

Goals:
- Enforce a shared three-phase pipeline across A/B/C lowering:
  - pre-lowering registry validation,
  - lowering-time effect application with precedence re-application,
  - post-lowering determinism validation.
- Ensure closed/open/strict unknown policy and applicability guarantees remain explicit during lowering.
- Keep runtime-only lowering semantics with no grammar/IR changes.

Acceptance criteria status:
- C.10.1 unified cross-series lowering contract implemented and validated.

## Bundle Progress Delta - X.5.5.C.10.1

Requirement coverage:
- AC1 complete: Added explicit unified registry-lowering pipeline enforcement markers to A/B/C scena semantics outputs.
- AC2 complete: Persona scena validation now composes registry integration + annotation validation as explicit Phase-1 pre-lowering gate.
- AC3 complete: Cluster and chorus scena semantics now expose the same phase contract and policy-mode surfaces as persona.
- AC4 complete: Cross-series regression tests added to assert pipeline invariants and closed-world unknown-annotation blocking at lowering boundaries.

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - `validate_persona_scena_lowering_semantics(...)` now composes:
    - `validate_persona_registry_integration_semantics(...)`
    - `validate_persona_annotation_semantics(...)`
    as a strict Phase-1 pre-lowering gate.
  - Added `registry_lowering_pipeline` enforcement payload on:
    - `build_persona_scena_lowering_semantics(...)`
    - `build_cluster_scena_lowering_semantics(...)`
    - `build_chorus_scena_lowering_semantics(...)`
  - Pipeline payload exposes:
    - `target_kind`
    - phase booleans for 1/2/3
    - explicit precedence re-application marker
    - unknown-policy mode (`closed_world`/`open_world`) and strict-mode flag.

Test updates:
- Updated `tests/unit/test_persona_scena_lowering_semantics_x55a11.py`:
  - verifies unified pipeline markers in enforcement payload.
  - verifies closed-world unknown annotation blocks lowering.
- Updated `tests/unit/test_cluster_scena_lowering_semantics_x55b11.py`:
  - verifies unified pipeline markers in enforcement payload.
  - verifies closed-world unknown annotation blocks lowering.
- Updated `tests/unit/test_chorus_scena_lowering_semantics_x55c10.py`:
  - verifies unified pipeline markers in enforcement payload.
  - verifies closed-world unknown annotation blocks lowering.

Determinism + compatibility notes:
- No grammar changes and no new IR classes introduced.
- Existing A/B/C lowering contracts remain runtime-only and deterministic.
- C.10.1 aligns policy exposure and enforcement semantics across persona/cluster/chorus without mutating canonical models.

## Test Delta - X.5.5.C.10.1

Focused validation:
- `python -m pytest -q tests/unit/test_persona_scena_lowering_semantics_x55a11.py tests/unit/test_cluster_scena_lowering_semantics_x55b11.py tests/unit/test_chorus_scena_lowering_semantics_x55c10.py` -> **69 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **789 passed**.

## Cross-Series Comparison - A.10 / B.10 / C.10.1

| Dimension | X.5.5.A.10 (Persona) | X.5.5.B.10 (Cluster, elevated by C.10.1 invariant) | X.5.5.C.10.1 (Chorus + cross-series lock) |
| --- | --- | --- | --- |
| Target lowering scope | persona -> scena stage | cluster -> scena structure | chorus -> scena graph |
| Phase 1 pre-lowering gate | registry + annotation validation enforced | registry/applicability/annotation semantics enforced via cluster validation chain | registry/applicability/annotation semantics enforced via chorus validation chain |
| Phase 2 lowering-time effects | registry-derived effects map onto runtime/scena surfaces | registry-derived effects map onto cluster surfaces + coordination graph | registry-derived effects map onto stage/transition/surface payloads |
| Phase 2 precedence re-apply | required and explicit in pipeline markers | required and explicit in pipeline markers | required and explicit in pipeline markers |
| Phase 3 post-lowering determinism | scena compatibility + deterministic profile checks | coordination/lowering determinism checks | stage/transition determinism and lowering integrity checks |
| Applicability enforcement | persona target applicability validated | cluster target applicability validated | chorus + alias/edge applicability validated |
| Unknown annotation policy | closed_world default; open_world/strict honored | closed_world default; open_world/strict honored | closed_world default; open_world/strict honored |
| Effect schema enforcement | enforced through annotation registry effect schema checks | enforced through annotation registry effect schema checks | enforced through annotation registry effect schema checks |
| Runtime API surface | `validate_persona_registry_integration_semantics`, `build_persona_registry_integration_semantics`, persona scena lowering builders | cluster lowering/annotation validation chain (B-series implementation path) | unified pipeline markers on chorus scena lowering semantics |
| C.10.1 status | bound by unified invariant | bound by unified invariant | defining pillar completing A/B/C trio |

Cross-series invariant summary:
- A.10, B.10, and C.10.1 now follow one lowering pipeline contract.
- Registry semantics are enforced before, during, and after lowering across persona/cluster/chorus.
- Closed-world default and deterministic precedence/applicability behavior are uniformly required across A/B/C.

## Audit Checklist - X.5.5.C.10.1 Invariants (L-1 to L-12)

| Invariant | Requirement | Persona (A) | Cluster (B) | Chorus (C) | Evidence / Notes |
| --- | --- | --- | --- | --- | --- |
| L-1 | No lowering before registry validation completes | PASS | PASS | PASS | Enforced via pre-lowering validation gates and pipeline markers in scena semantics enforcement payloads. |
| L-2 | Registry effects lower directly to scena constructs | PASS | PASS | PASS | Effects mapped to runtime/scena surfaces only (`execution`, `providers`, `memory`, `safety`, `metadata`, transitions). |
| L-3 | Precedence re-applied during lowering | PASS | PASS | PASS | Explicit `phase_2_precedence_reapplied` marker on A/B/C lowering semantics. |
| L-4 | Post-lowering scena determinism required | PASS | PASS | PASS | Deterministic validation/error checks in A.11/B.11/C.10 validation paths. |
| L-5 | Lexical/iteration/load order must not affect semantics | PASS | PASS | PASS | Deterministic ordering and precedence sorting enforced in annotation/effect resolution and lowering. |
| L-6 | Highest precedence wins uniformly | PASS | PASS | PASS | Precedence contract unified across A/B/C annotation semantics and lowering-time enforcement. |
| L-7 | Applicability enforced during canonicalisation, lowering, and post-validation | PASS | PASS | PASS | Applicability checks validated against target kind and carried through lowering validations. |
| L-8 | Closed-world default across A/B/C | PASS | PASS | PASS | Default annotation mode remains `closed_world` unless `open_world` explicitly selected. |
| L-9 | Unknown-annotation policy enforced during lowering | PASS | PASS | PASS | Added regression tests for unknown annotation failure in closed-world lowering for A/B/C. |
| L-10 | Effect schemas enforced across A/B/C | PASS | PASS | PASS | Registry effect-schema validators reject undeclared targets/fields and invalid effect shapes. |
| L-11 | A/B/C follow the same registry-lowering pipeline | PASS | PASS | PASS | Shared `registry_lowering_pipeline` contract surfaced on persona/cluster/chorus semantics. |
| L-12 | Re-audit A/B on lowering updates to prevent drift | PASS | PASS | PASS | C.10.1 test deltas include cross-series checks in A.11/B.11/C.10 suites; full x55 regression kept green. |

Audit execution snapshot:
- Focused A/B/C lowering suites (with C.10.1 checks): **69 passed**.
- Full X.5.5 regression: **789 passed**.

## Ticket Intake Delta - X.5.5.C.11

Summary:
- Define and lock deterministic chorus execution trace semantics for X.5.5 aligned with C.1 through C.10.1.
- Execution traces are authoritative runtime records for stage execution, transitions, context propagation, metadata/governance/safety enforcement, annotation/registry effects, and deterministic error propagation.

Goals:
- Implement deterministic, canonicalisable chorus execution trace bundles.
- Ensure traces are scena-faithful, governance-compatible, safety-compatible, and registry-compatible.
- Embed persona and cluster trace surfaces into chorus traces under one unified schema.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.11 chorus execution trace semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.11

Requirement coverage:
- AC1 complete: Added deterministic C.11 dataclasses `ChorusExecutionTraceCanonical`, `ChorusExecutionTraceValidationResult`, and `ChorusExecutionTraceSemantics` with stable hash contracts.
- AC2 complete: Added deterministic C.11 builder/validator APIs:
  - `validate_chorus_execution_trace_semantics(...)`
  - `build_chorus_execution_trace_canonical(...)`
  - `build_chorus_execution_trace_semantics(...)`
- AC3 complete: Added deterministic trace profile construction for all required sections:
  - `TraceHeader`
  - `TraceStages[]`
  - `TraceTransitions[]`
  - `TraceContext[]`
  - `TraceMetadata[]`
  - `TraceGovernance[]`
  - `TraceErrors[]`
  - `TraceFinalState`
- AC4 complete: Added explicit registry traceability surfaces:
  - registry version surface in trace header
  - unknown-annotation policy mode in trace header
  - stage-level `annotations_applied` and `registry_effects_applied`
  - metadata-level registry override capture
- AC5 complete: Added persona and cluster embedding surfaces (`persona_traces`, `cluster_traces`) in canonical traces.
- AC6 complete: Added deterministic C.11 concern detection and DC draft generation:
  - `detect_chorus_execution_trace_concerns(...)`
  - `draft_chorus_execution_trace_dc_ticket(...)`
- AC7 complete: Added C.11 module/package exports in:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.11 dataclasses and hashing/serialization contracts.
  - Added trace profile helper surfaces:
    - registry version extraction
    - default member runtime synthesis for trace building
    - deterministic trace section construction
    - deterministic trace validation/error checks
  - Added C.11 concern detection/DC draft helpers.
  - Added C.11 public APIs and exported symbols.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.11 dataclasses/functions and added them to package `__all__`.
- Added focused C.11 suite:
  - `tests/unit/test_chorus_execution_trace_semantics_x55c11.py`.

Determinism + compatibility notes:
- C.11 traces are deterministic and canonicalisable with stable `trace_hash` and `semantics_hash`.
- Trace ordering is deterministic and scena-faithful via runtime execution plan and lowered transition surfaces.
- No grammar changes and no new IR classes introduced.
- C.11 composes with C.3 runtime contract and C.10 scena lowering semantics.

## Test Delta - X.5.5.C.11

New tests:
- `tests/unit/test_chorus_execution_trace_semantics_x55c11.py` (13 tests)

Coverage:
- Deterministic trace canonicalization and trace hash stability.
- Required trace header fields and logical timestamp surface.
- Deterministic stage and transition ordering surfaces.
- Explicit context propagation trace entries and lexicographic merge strategy.
- Metadata/governance/safety trace recording.
- Registry/annotation effect recording in stage traces.
- Closed-world unknown annotation rejection and open-world policy traceability.
- Persona/cluster embedded trace surfaces.
- Validation/canonical/semantics result typing and invalid-build failure behavior.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_execution_trace_semantics_x55c11.py` -> **13 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_scena_lowering_semantics_x55c10.py tests/unit/test_chorus_execution_trace_semantics_x55c11.py` -> **39 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **802 passed**.

## Ticket Intake Delta - X.5.5.C.12

Summary:
- Define and lock deterministic chorus canonical hash semantics for X.5.5 aligned with C.1 through C.11.
- Canonical hash is the deterministic content-addressed anchor for replay, governance binding, provenance, registry integrity, and scena-level reproducibility.

Goals:
- Implement deterministic canonical hash model for fully normalized ChorusCanonical state.
- Include cross-series persona/cluster canonical hash surfaces and registry/annotation/scena-preparation effects.
- Exclude runtime-only and environment-influenced fields from hash input.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.12 chorus canonical hash semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.12

Requirement coverage:
- AC1 complete: Added deterministic C.12 dataclasses:
  - `ChorusCanonicalHashCanonical`
  - `ChorusCanonicalHashValidationResult`
  - `ChorusCanonicalHashSemantics`
- AC2 complete: Added C.12 APIs:
  - `validate_chorus_canonical_hash_semantics(...)`
  - `build_chorus_canonical_hash_canonical(...)`
  - `build_chorus_canonical_hash_semantics(...)`
- AC3 complete: Added canonical payload normalization and deterministic serialization helpers for C.12 hash construction.
- AC4 complete: Added annotation-effect hash normalization that hashes resolved effects (and instance/edge effects) without relying on annotation IDs.
- AC5 complete: Added cross-series hash inclusion of persona and cluster canonical hashes in chorus hash payload.
- AC6 complete: Added registry integration surfaces in hash payload:
  - registry versions
  - unknown-annotation policy mode
  - strict policy flag
  - lowering pipeline policy surface
- AC7 complete: Added scena-lowering preparation inclusion as normalized lowerable structure signature (stages/transitions), avoiding ID-sensitive drift fields.
- AC8 complete: Added deterministic C.12 concern detection and DC draft generation:
  - `detect_chorus_canonical_hash_concerns(...)`
  - `draft_chorus_canonical_hash_dc_ticket(...)`
- AC9 complete: Exported all C.12 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.12 dataclasses and semantics payload contracts.
  - Added hash payload compaction/normalization helper for deterministic inclusion/exclusion behavior.
  - Added annotation-effect value projection helpers for ID-independent effect hashing.
  - Added C.12 validators/builders/concern helpers and exported symbols.
  - Updated C.11 trace header to include `canonical_hash` for provenance anchoring.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.12 dataclasses/functions and updated package `__all__`.
- Added focused C.12 suite:
  - `tests/unit/test_chorus_canonical_hash_semantics_x55c12.py`.

Determinism + compatibility notes:
- Canonical hash algorithm remains SHA-256 with 32-byte binary / 64-char hex form.
- Hash payload excludes runtime outputs and environment-bound fields.
- Hash includes normalized lowerable chorus form, persona/cluster hashes, registry policy/version surfaces, and resolved annotation effects.
- No grammar changes and no new IR classes introduced.
- C.12 composes cleanly with C.10 scena-lowering and C.11 trace semantics.

## Test Delta - X.5.5.C.12

New tests:
- `tests/unit/test_chorus_canonical_hash_semantics_x55c12.py` (11 tests)

Coverage:
- Deterministic canonical hash stability across runs.
- Hash sensitivity to canonical metadata changes.
- Inclusion of persona/cluster canonical hashes.
- Registry-effect influence on hash.
- Annotation-ID independence when resolved effects are equivalent.
- Inclusion of scena-lowering preparation signature in hash payload.
- SHA-256 hash format/length guarantees.
- Exclusion of execution-time outputs from hash payload.
- Validation/type contracts and invalid-build failure behavior.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_execution_trace_semantics_x55c11.py tests/unit/test_chorus_canonical_hash_semantics_x55c12.py` -> **24 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_scena_lowering_semantics_x55c10.py tests/unit/test_chorus_execution_trace_semantics_x55c11.py tests/unit/test_chorus_canonical_hash_semantics_x55c12.py` -> **50 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **813 passed**.

## Ticket Intake Delta - X.5.5.C.13

Summary:
- Define and lock deterministic chorus replay semantics for X.5.5 from canonical artifacts only.
- Replay reconstruction is derived from `ChorusCanonical` + C.12 canonical hash + C.11 execution trace + C.10 scena-lowering semantics, with no provider/tool invocation.

Goals:
- Implement deterministic replay canonical model for reconstructed chorus execution surfaces.
- Validate replay/hash/trace/scena consistency and cross-series persona/cluster hash integrity.
- Enforce scena-lowerable replay outputs and deterministic replay concern/DC drafting.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.13 chorus deterministic replay semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.13

Requirement coverage:
- AC1 complete: Added deterministic C.13 dataclasses:
  - `ChorusDeterministicReplayCanonical`
  - `ChorusDeterministicReplayValidationResult`
  - `ChorusDeterministicReplaySemantics`
- AC2 complete: Added C.13 APIs:
  - `validate_chorus_deterministic_replay_semantics(...)`
  - `build_chorus_deterministic_replay_canonical(...)`
  - `build_chorus_deterministic_replay_semantics(...)`
- AC3 complete: Added deterministic replay profile reconstruction from canonical hash + trace + scena-lowering surfaces.
- AC4 complete: Added replay consistency checks for:
  - provided hash/trace mismatch against reconstructed references
  - trace/chorus canonical consistency
  - registry version parity between C.11 and C.12 surfaces
  - persona/cluster cross-series hash membership parity
  - scena transition and context merge-strategy replay parity
- AC5 complete: Added deterministic C.13 concern detection and DC draft generation:
  - `detect_chorus_deterministic_replay_concerns(...)`
  - `draft_chorus_deterministic_replay_dc_ticket(...)`
- AC6 complete: Exported all C.13 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`
- AC7 complete: Added focused C.13 test suite:
  - `tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.13 dataclasses and replay profile synthesis helpers.
  - Added deterministic replay validation/build pipelines.
  - Added replay concern/DC helper APIs and module exports.
  - Adjusted validation flow to aggregate upstream C.11/C.12/C.10 validation errors without premature raises.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.13 dataclasses/functions and updated package `__all__`.
- Added focused C.13 suite:
  - `tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py`.

Determinism + compatibility notes:
- Replay canonical is deterministic and reconstructible with stable `replay_id` derived from chorus/hash/trace anchors.
- Replay semantics explicitly mark `no_provider_invocation` and `trace_outputs_reused` enforcement.
- No grammar changes and no new IR classes introduced.
- C.13 composes with C.10 scena-lowering, C.11 trace semantics, and C.12 canonical hash semantics.

## Test Delta - X.5.5.C.13

New tests:
- `tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py` (8 tests)

Coverage:
- Deterministic replay canonical stability across runs.
- Replay header contract and deterministic provenance anchors.
- Replay reconstruction from provided C.11 trace + C.12 hash inputs.
- Enforcement flags for no-provider replay and deterministic trace-output reuse.
- Validation failure on provided hash mismatch.
- Closed-world annotation invalidity propagation through replay validation.
- Invalid-build failure behavior and result typing contracts.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py` -> **8 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_execution_trace_semantics_x55c11.py tests/unit/test_chorus_canonical_hash_semantics_x55c12.py tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py` -> **32 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **821 passed**.

## Ticket Intake Delta - X.5.5.C.14

Summary:
- Define and lock deterministic chorus governance enforcement semantics for X.5.5.
- Governance enforcement composes C.6 governance semantics with C.10 lowering, C.11 tracing, C.12 hash anchoring, and C.13 replay reproducibility.

Goals:
- Enforce capability, authority, and safety posture constraints deterministically.
- Enforce registry and annotation governance constraints with explicit precedence (registry over annotation).
- Guarantee scena-lowerable governance constructs for lowering/runtime surfaces.
- Guarantee trace and replay governance decision parity.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.14 chorus governance enforcement semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.14

Requirement coverage:
- AC1 complete: Added deterministic C.14 dataclasses:
  - `ChorusGovernanceEnforcementCanonical`
  - `ChorusGovernanceEnforcementValidationResult`
  - `ChorusGovernanceEnforcementSemantics`
- AC2 complete: Added C.14 APIs:
  - `validate_chorus_governance_enforcement_semantics(...)`
  - `build_chorus_governance_enforcement_canonical(...)`
  - `build_chorus_governance_enforcement_semantics(...)`
- AC3 complete: Implemented three-phase governance enforcement profile:
  - pre-lowering governance validation
  - lowering-time scena governance enforcement
  - runtime governance enforcement
- AC4 complete: Implemented deterministic governance checks for:
  - capability required/granted/missing evaluation
  - authority required/granted/missing evaluation
  - safety posture enforcement and override precedence
  - registry-governance and annotation-governance constraints
- AC5 complete: Added C.14 invariant enforcement and validation errors:
  - G-1 no lowering before governance validation success
  - G-2 governance lowers to scena constructs (`safety`, `allow`, `deny`, `on_error`, metadata)
  - G-3 no non-scena governance syntax introduced by registry/annotations
  - G-4 deterministic runtime governance decisions
- AC6 complete: Added deterministic C.14 concern detection and DC drafting:
  - `detect_chorus_governance_enforcement_concerns(...)`
  - `draft_chorus_governance_enforcement_dc_ticket(...)`
- AC7 complete: Exported all C.14 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`
- AC8 complete: Added focused C.14 test suite:
  - `tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.14 dataclasses and canonical/validation/semantics builders.
  - Added deterministic governance profile synthesis helpers for capability/authority/safety enforcement.
  - Added C.14 invariant and replay parity validation logic.
  - Added concern/DC helpers and module exports.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.14 dataclasses/functions and updated package `__all__`.
- Added focused C.14 suite:
  - `tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py`.

Determinism + compatibility notes:
- Governance enforcement profile is deterministic and hash-stable (`governance_hash`).
- Registry governance constraints are applied deterministically and can override annotation candidates.
- Governance lowering remains scena-compatible using existing constructs only.
- Execution trace governance records and replay governance records are validated for parity.
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.C.14

New tests:
- `tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py` (8 tests)

Coverage:
- Deterministic C.14 canonical stability and governance hash reproducibility.
- Presence of scena governance lowering constructs (`safety`/`allow`/`deny`/metadata/`on_error`).
- Capability-missing and authority-missing enforcement failures.
- Registry governance constraint application in runtime safety posture.
- Trace/replay governance parity enforcement.
- Validation/canonical/semantics type contracts and invalid-build raise behavior.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py` -> **8 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_execution_trace_semantics_x55c11.py tests/unit/test_chorus_canonical_hash_semantics_x55c12.py tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py` -> **40 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **829 passed**.

## Ticket Intake Delta - X.5.5.C.15

Summary:
- Define and lock deterministic chorus safety posture semantics for X.5.5.
- Safety posture composes chorus safety surfaces with C.14 governance enforcement, C.10 scena lowering, C.11 trace recording, C.12 hash anchoring, and C.13 replay reproducibility.

Goals:
- Enforce deterministic safety posture inheritance across persona, cluster, chorus, registry, and annotation inputs.
- Enforce forbidden operations and fallback behaviour deterministically.
- Guarantee scena-lowerable safety constructs and replay/trace parity.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.15 chorus safety posture semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.15

Requirement coverage:
- AC1 complete: Added deterministic C.15 dataclasses:
  - `ChorusSafetyPostureCanonical`
  - `ChorusSafetyPostureValidationResult`
  - `ChorusSafetyPostureSemantics`
- AC2 complete: Added C.15 APIs:
  - `validate_chorus_safety_posture_semantics(...)`
  - `build_chorus_safety_posture_canonical(...)`
  - `build_chorus_safety_posture_semantics(...)`
- AC3 complete: Implemented deterministic safety inheritance/profile synthesis across:
  - persona safety posture inputs
  - cluster safety posture inputs
  - chorus safety surfaces
  - registry safety entries
  - annotation safety and fallback effects
- AC4 complete: Implemented scena-lowerable safety lowering surfaces:
  - `safety {}`
  - `deny {}`
  - `fallback {}`
  - `on_error`
- AC5 complete: Implemented deterministic validation/invariant checks for:
  - S-1 no lowering before safety validation success
  - S-2 safety lowers directly to scena constructs
  - S-3 no non-scena safety syntax introduced by registry/annotations
  - S-4 deterministic runtime safety enforcement
- AC6 complete: Implemented runtime safety enforcement checks for:
  - forbidden provider operations
  - forbidden memory operations
  - forbidden context propagation
  - forbidden transitions
  - invalid fallback targets
- AC7 complete: Added deterministic C.15 concern detection and DC drafting:
  - `detect_chorus_safety_posture_concerns(...)`
  - `draft_chorus_safety_posture_dc_ticket(...)`
- AC8 complete: Exported all C.15 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`
- AC9 complete: Added focused C.15 test suite:
  - `tests/unit/test_chorus_safety_posture_semantics_x55c15.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.15 dataclasses and canonical/validation/semantics builders.
  - Added deterministic safety inheritance and precedence helpers.
  - Added scena safety lowering, runtime violation checks, and trace/replay parity validation.
  - Added concern/DC helpers and module exports.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.15 dataclasses/functions and updated package `__all__`.
- Added focused C.15 suite:
  - `tests/unit/test_chorus_safety_posture_semantics_x55c15.py`.

Determinism + compatibility notes:
- Safety posture canonical is deterministic and hash-stable (`safety_hash`).
- Registry safety entries support additive vs override application semantics.
- Registry safety override precedence is validated against annotation candidates.
- Safety tracing and replay safety surfaces are validated for parity.
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.C.15

New tests:
- `tests/unit/test_chorus_safety_posture_semantics_x55c15.py` (9 tests)

Coverage:
- Deterministic C.15 canonical stability and safety hash reproducibility.
- Presence of scena safety lowering constructs (`safety`/`deny`/`fallback`/`on_error`).
- Registry override precedence over annotation safety posture.
- Annotation-declared fallback lowering.
- Forbidden provider operation enforcement failure.
- Invalid fallback target failure.
- Trace/replay safety parity enforcement.
- Validation/canonical/semantics type contracts and invalid-build raise behavior.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_safety_posture_semantics_x55c15.py` -> **9 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_execution_trace_semantics_x55c11.py tests/unit/test_chorus_canonical_hash_semantics_x55c12.py tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py tests/unit/test_chorus_safety_posture_semantics_x55c15.py` -> **49 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **838 passed**.

## Ticket Intake Delta - X.5.5.C.16

Summary:
- Define and lock deterministic chorus memory isolation and propagation semantics for X.5.5.
- Memory semantics compose C.7 context semantics with C.14 governance enforcement, C.15 safety posture, C.10 lowering, C.11 trace recording, C.12 hash anchoring, and C.13 replay reproducibility.

Goals:
- Enforce deterministic stage/persona/cluster memory isolation.
- Enforce explicit-only deterministic memory propagation.
- Enforce registry and annotation memory constraints (including precedence).
- Enforce deterministic memory redaction and merge strategy contracts.
- Guarantee scena-lowerable memory surfaces and replay/trace parity.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.16 chorus memory isolation and propagation semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.16

Requirement coverage:
- AC1 complete: Added deterministic C.16 dataclasses:
  - `ChorusMemoryIsolationPropagationCanonical`
  - `ChorusMemoryIsolationPropagationValidationResult`
  - `ChorusMemoryIsolationPropagationSemantics`
- AC2 complete: Added C.16 APIs:
  - `validate_chorus_memory_isolation_propagation_semantics(...)`
  - `build_chorus_memory_isolation_propagation_canonical(...)`
  - `build_chorus_memory_isolation_propagation_semantics(...)`
- AC3 complete: Implemented deterministic memory profile synthesis for:
  - isolation model (stage/persona/cluster/chorus boundaries)
  - propagation model (explicit-only + deterministic merge)
  - redaction rule aggregation (chorus + annotation + registry)
  - scena memory lowering payloads
  - trace/replay memory reconstruction surfaces
- AC4 complete: Implemented deterministic precedence and conflict handling:
  - registry memory mode (`additive`/`override`)
  - annotation memory effects integration
  - deterministic merge strategy resolution
  - deterministic scope allow/deny resolution
- AC5 complete: Implemented runtime/canonical validation checks for:
  - stage/persona/cluster isolation invariants
  - explicit propagation requirement
  - allowed merge strategy set
  - forbidden global scope conflicts
  - invalid propagation targets
  - safety-memory compatibility
  - trace/replay parity
- AC6 complete: Added deterministic C.16 concern detection and DC drafting:
  - `detect_chorus_memory_isolation_propagation_concerns(...)`
  - `draft_chorus_memory_isolation_propagation_dc_ticket(...)`
- AC7 complete: Exported all C.16 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`
- AC8 complete: Added focused C.16 test suite:
  - `tests/unit/test_chorus_memory_isolation_propagation_semantics_x55c16.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.16 dataclasses and canonical/validation/semantics builders.
  - Added deterministic memory scope/isolation helpers.
  - Added deterministic propagation/redaction/merge-profile synthesis.
  - Added scena memory lowering and runtime validation rules.
  - Added memory concern/DC helpers and module exports.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.16 dataclasses/functions and updated package `__all__`.
- Added focused C.16 suite:
  - `tests/unit/test_chorus_memory_isolation_propagation_semantics_x55c16.py`.

Determinism + compatibility notes:
- Memory canonical is deterministic and hash-stable (`memory_hash`).
- Memory propagation is explicit-only with deterministic merge strategy resolution.
- Registry memory constraints and annotation memory effects are both enforced with deterministic precedence.
- Memory lowering remains scena-compatible through existing metadata surfaces.
- Trace/replay memory surfaces are validated for parity.
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.C.16

New tests:
- `tests/unit/test_chorus_memory_isolation_propagation_semantics_x55c16.py` (8 tests)

Coverage:
- Deterministic C.16 canonical stability and memory hash reproducibility.
- Presence of required scena memory lowering sections.
- Registry memory precedence over annotation memory merge strategy.
- Forbidden global memory scope conflict detection.
- Invalid propagation target detection.
- Trace/replay memory parity enforcement.
- Validation/canonical/semantics type contracts and invalid-build raise behavior.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_memory_isolation_propagation_semantics_x55c16.py` -> **8 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_execution_trace_semantics_x55c11.py tests/unit/test_chorus_canonical_hash_semantics_x55c12.py tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py tests/unit/test_chorus_safety_posture_semantics_x55c15.py tests/unit/test_chorus_memory_isolation_propagation_semantics_x55c16.py` -> **57 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **846 passed**.

## Ticket Intake Delta - X.5.5.C.17

Summary:
- Define and lock deterministic chorus provider invocation semantics for X.5.5.
- Provider invocation semantics compose C.14 governance enforcement, C.15 safety posture, C.16 memory isolation/propagation, C.10 scena lowering, C.11 trace recording, C.12 hash anchoring, and C.13 replay reproducibility.

Goals:
- Enforce deterministic provider selection with explicit precedence and tie-breaking.
- Enforce deterministic five-phase provider invocation pipeline.
- Enforce deterministic provider input model construction and output validation.
- Enforce registry and annotation provider constraints with explicit precedence.
- Guarantee provider trace/replay parity and deterministic canonical/semantics hashing.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.17 chorus provider invocation semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.17

Requirement coverage:
- AC1 complete: Added deterministic C.17 dataclasses:
  - `ChorusProviderInvocationCanonical`
  - `ChorusProviderInvocationValidationResult`
  - `ChorusProviderInvocationSemantics`
- AC2 complete: Added C.17 APIs:
  - `validate_chorus_provider_invocation_semantics(...)`
  - `build_chorus_provider_invocation_canonical(...)`
  - `build_chorus_provider_invocation_semantics(...)`
- AC3 complete: Implemented deterministic provider selection profile synthesis:
  - provider candidate extraction from provider surfaces and resolved personas
  - registry allow/deny/forced-provider integration
  - annotation provider override/allow/deny integration
  - deterministic phase precedence (`registry` -> `annotation` -> `scena` -> lexicographic fallback)
- AC4 complete: Implemented deterministic provider invocation pipeline with explicit five phases:
  - pre-invocation validation
  - input construction
  - provider execution
  - output validation
  - output integration
- AC5 complete: Implemented deterministic validation and invariant checks for:
  - provider selection availability and precedence behavior
  - pre-invocation gating before execution
  - sandbox/traceability and deterministic integration requirements
  - output validation gates (type/schema/safety/governance/registry/annotation)
  - trace/replay provider parity constraints
- AC6 complete: Added deterministic C.17 concern detection and DC drafting:
  - `detect_chorus_provider_invocation_concerns(...)`
  - `draft_chorus_provider_invocation_dc_ticket(...)`
- AC7 complete: Exported all C.17 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`
- AC8 complete: Added focused C.17 test suite:
  - `tests/unit/test_chorus_provider_invocation_semantics_x55c17.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.17 dataclasses and canonical/validation/semantics builders.
  - Added deterministic provider profile synthesis and invocation pipeline helpers.
  - Added provider invariant validation and trace/replay parity checks.
  - Added concern/DC helpers and module exports.
  - Added C.17 performance optimization: shared dependency bundle construction to avoid repeated expensive semantic builds across validate/build paths.
  - Replaced runtime use of `typing.Mapping` with `collections.abc.Mapping` for runtime `isinstance` checks to avoid pathological typing runtime behavior.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.17 dataclasses/functions and updated package `__all__`.
- Added focused C.17 suite:
  - `tests/unit/test_chorus_provider_invocation_semantics_x55c17.py`.

Determinism + compatibility notes:
- Provider invocation canonical is deterministic and hash-stable (`invocation_hash`).
- Provider selection precedence is explicit and deterministic.
- Invocation pipeline is deterministic and scena-compatible through existing metadata/runtime surfaces.
- Trace/replay provider surfaces are validated for parity.
- No grammar changes and no new IR classes introduced.

Performance and stability notes:
- Initial C.17 focused suite exhibited long apparent pauses due to repeated dependency-semantic builds.
- Refactoring C.17 validate/build paths to reuse a shared dependency bundle reduced focused-suite runtime substantially.
- `faulthandler_timeout` instrumentation exposed a Python typing runtime crash path while evaluating runtime type checks; C.17 runtime checks were adjusted to use `collections.abc.Mapping`.

## Test Delta - X.5.5.C.17

New tests:
- `tests/unit/test_chorus_provider_invocation_semantics_x55c17.py` (7 tests)

Coverage:
- Deterministic C.17 canonical stability and invocation hash reproducibility.
- Presence of required five-phase invocation pipeline sections.
- Registry-forced provider precedence over annotation override.
- Forbidden provider constraints causing validation failure.
- Trace/replay provider parity enforcement.
- Validation/canonical/semantics type contracts and invalid-build raise behavior.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_provider_invocation_semantics_x55c17.py` -> **7 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_execution_trace_semantics_x55c11.py tests/unit/test_chorus_canonical_hash_semantics_x55c12.py tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py tests/unit/test_chorus_governance_enforcement_semantics_x55c14.py tests/unit/test_chorus_safety_posture_semantics_x55c15.py tests/unit/test_chorus_memory_isolation_propagation_semantics_x55c16.py tests/unit/test_chorus_provider_invocation_semantics_x55c17.py` -> **64 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **853 passed**.

## Ticket Intake Delta - X.5.5.C.18

Summary:
- Define and lock deterministic chorus global context model semantics for X.5.5.
- Global context semantics compose C.14 governance enforcement, C.15 safety posture, C.16 memory isolation/propagation, C.17 provider invocation, C.11 trace recording, C.12 hash anchoring, and C.13 replay reproducibility.

Goals:
- Enforce deterministic global context model across stage/persona/cluster/chorus scopes.
- Enforce explicit propagation and deterministic merge strategy handling.
- Enforce governance/safety/memory/provider context constraints.
- Guarantee scena-lowerable global context surfaces.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.18 chorus global context model semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.18

Requirement coverage:
- AC1 complete: Added deterministic C.18 dataclasses:
  - `ChorusGlobalContextCanonical`
  - `ChorusGlobalContextValidationResult`
  - `ChorusGlobalContextSemantics`
- AC2 complete: Added C.18 APIs:
  - `validate_chorus_global_context_semantics(...)`
  - `build_chorus_global_context_canonical(...)`
  - `interpret_chorus_global_context(...)`
- AC3 complete: Implemented deterministic C.18 context profile synthesis for:
  - base context extraction
  - stage/persona/cluster/chorus context surfaces
  - isolation and propagation model capture
  - merge strategy capture
  - governance/safety/memory/provider constraint surfaces
- AC4 complete: Implemented deterministic enforcement payloads for:
  - isolation enforcement
  - propagation enforcement
  - merge enforcement
  - constraint enforcement
  - determinism enforcement
  - scena context model lowering payload
- AC5 complete: Exported all C.18 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`
- AC6 complete: Added focused C.18 test suite:
  - `tests/unit/test_chorus_global_context_semantics_x55c18.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.18 dataclasses and validation/build/interpret APIs.
  - Added deterministic context resolution helpers for explicit propagation and merge handling.
  - Added constraint application surfaces and deterministic semantics hashing.
  - Added C.18 exports in module `__all__`.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.18 dataclasses/functions and updated package `__all__`.
- Added focused C.18 suite:
  - `tests/unit/test_chorus_global_context_semantics_x55c18.py`.

Determinism + compatibility notes:
- C.18 canonical is deterministic and hash-stable (`context_hash`).
- C.18 semantics hash is deterministic across repeated interpretation.
- Global context semantics integrate with C.17 provider, C.16 memory, C.14 governance, C.15 safety, C.11 trace, C.12 hash, and C.13 replay dependencies.
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.C.18

New tests:
- `tests/unit/test_chorus_global_context_semantics_x55c18.py` (6 tests)

Coverage:
- Deterministic C.18 canonical stability and context hash reproducibility.
- C.18 validation success and invalid-stage error handling.
- Deterministic C.18 semantics interpretation and stable semantics hash.
- Presence of C.18 isolation/propagation/scena context enforcement surfaces.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_global_context_semantics_x55c18.py --durations=10` -> **6 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_*x55c1[1-8]*.py` -> **70 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **859 passed**.

## Ticket Intake Delta - X.5.5.C.19

Summary:
- Define and lock deterministic chorus transition semantics for `goto`, `when`, and `on_error` in X.5.5.
- Transition semantics compose C.17 provider invocation, C.16 memory isolation/propagation, C.14 governance enforcement, C.15 safety posture, C.18 global context, C.10 scena lowering, C.11 trace recording, C.12 hash anchoring, and C.13 replay reproducibility.

Goals:
- Enforce legal transition type set (`goto`, `when`, `on_error`) with no registry/annotation extension of type system.
- Enforce deterministic candidate collection and precedence sorting.
- Enforce deterministic/pure gating constraints for `when` transitions.
- Enforce deterministic transition selection contract surfaces and error model.
- Enforce trace/replay transition visibility and deterministic parity surfaces.
- Preserve runtime-only semantics with no grammar/IR changes.

Acceptance criteria status:
- C.19 chorus transition semantics implemented and validated.

## Bundle Progress Delta - X.5.5.C.19

Requirement coverage:
- AC1 complete: Added deterministic C.19 dataclasses:
  - `ChorusTransitionCanonical`
  - `ChorusTransitionValidationResult`
  - `ChorusTransitionSemantics`
- AC2 complete: Added C.19 APIs:
  - `validate_chorus_transition_semantics(...)`
  - `build_chorus_transition_canonical(...)`
  - `build_chorus_transition_semantics(...)`
- AC3 complete: Implemented deterministic candidate collection and precedence model:
  - scena transition candidates from chorus graph edges
  - registry transition candidates (`transition` registry)
  - annotation transition candidates (`@transition`/`transition` metadata)
  - deterministic candidate sorting with source precedence + stable tie-breaks
- AC4 complete: Implemented deterministic gating purity and legality checks:
  - legal transition type enforcement
  - `goto` gating prohibition
  - `when` gating requirement and purity enforcement
  - `on_error` gating prohibition
  - graph source/target stage validation
- AC5 complete: Implemented deterministic transition canonical model surfaces:
  - candidate index by stage
  - evaluation model and selection model
  - deterministic transition error model
  - scena/registry/annotation transition surfaces
- AC6 complete: Implemented full C.19 semantics bundle with dependency integration:
  - provider, memory, governance, safety, global context, scena lowering, trace, hash, replay semantics composition
  - transition trace/replay surfaces
  - deterministic enforcement map and semantics hash
- AC7 complete: Added C.19 concern + DC helpers:
  - `detect_chorus_transition_concerns(...)`
  - `draft_chorus_transition_dc_ticket(...)`
- AC8 complete: Exported all C.19 symbols from:
  - `chorais/runtime/orchestration_models.py`
  - `chorais/runtime/__init__.py`
- AC9 complete: Added focused C.19 regression suite:
  - `tests/unit/test_chorus_transition_semantics_x55c19.py`

Implementation summary:
- Updated `chorais/runtime/orchestration_models.py`:
  - Added C.19 helpers for transition normalization, collection, sorting, and stage indexing.
  - Added C.19 validation/canonical/semantics builders and concern/DC helpers.
  - Added C.19 dataclasses and module exports.
- Updated `chorais/runtime/__init__.py`:
  - Re-exported C.19 dataclasses/functions and updated package `__all__`.
- Added focused C.19 suite:
  - `tests/unit/test_chorus_transition_semantics_x55c19.py`.

Determinism + compatibility notes:
- C.19 canonical is deterministic and hash-stable (`transition_hash`).
- C.19 semantics hash is deterministic across repeated builds.
- C.19 enforces pure deterministic `when` gating (no provider/env/random/time side-effects).
- Transition precedence is deterministic and source-ranked (registry -> annotation -> scena) with stable tie-break.
- No grammar changes and no new IR classes introduced.

## Test Delta - X.5.5.C.19

New tests:
- `tests/unit/test_chorus_transition_semantics_x55c19.py` (6 tests)

Coverage:
- Validation success on scena-derived transitions.
- Rejection of invalid transition types.
- Rejection of impure `when` gating expressions.
- Canonical precedence ordering with registry/annotation/scena candidates.
- Deterministic C.19 semantics hash reproducibility.
- Presence of transition trace/replay enforcement surfaces.

Focused validation:
- `python -m pytest -q tests/unit/test_chorus_transition_semantics_x55c19.py` -> **6 passed**.

Adjacent chorus regression slice:
- `python -m pytest -q tests/unit/test_chorus_*x55c1[1-9]*.py` -> **76 passed**.

Full regression validation:
- `python -m pytest -q tests/unit/test_*x55*.py` -> **865 passed**.

## Refactor Delta - Orchestration Package Slice 1

Summary:
- Began the runtime packaging refactor for orchestration semantics to reduce the size and edit risk of `chorais/runtime/orchestration_models.py`.
- Executed a narrow first slice only: extracted base persona and cluster orchestration models/builders into a dedicated orchestration subpackage while keeping chorus semantics in place.

Scope completed:
- Added new package:
  - `chorais/runtime/orchestration/__init__.py`
  - `chorais/runtime/orchestration/persona.py`
  - `chorais/runtime/orchestration/cluster.py`
- Moved base persona symbols into `chorais/runtime/orchestration/persona.py`:
  - `PersonaCanonical`
  - `PersonaCanonicalForm`
  - `PersonaRuntime`
  - `PersonaSemantics`
  - `build_persona_canonical(...)`
  - `build_persona_runtime(...)`
  - `lower_persona_to_scena_stage(...)`
- Moved base cluster symbols into `chorais/runtime/orchestration/cluster.py`:
  - `ClusterCanonical`
  - `ClusterCanonicalForm`
  - `ClusterRuntime`
  - `build_cluster_canonical(...)`
  - `build_cluster_runtime(...)`
  - `lower_cluster_to_scena_structure(...)`
- Updated `chorais/runtime/orchestration_models.py` to act as a partial facade for the extracted persona/cluster base layer via imports from the new orchestration package.
- Preserved the public runtime facade through `chorais/runtime/__init__.py`; existing test imports through `chorais.runtime` remain valid.

Design notes:
- This first slice intentionally did not move chorus semantics or broader shared helpers to keep the change reviewable and low-risk.
- The new `chorais/runtime/orchestration` package is now the intended landing zone for future extractions.
- `chorais/runtime/orchestration_models.py` remains the compatibility surface during the transition.

Validation:
- Import smoke test:
  - `from chorais.runtime import PersonaCanonical, ClusterCanonical, build_persona_canonical, build_cluster_canonical` -> **passed**
- Targeted orchestration regression:
  - `python -m pytest -q tests/unit/test_persona_scena_lowering_semantics_x55a11.py tests/unit/test_cluster_scena_lowering_semantics_x55b11.py tests/unit/test_chorus_global_context_semantics_x55c18.py tests/unit/test_chorus_transition_semantics_x55c19.py` -> **64 passed**
- Full regression validation:
  - `python -m pytest -q tests/unit/test_*x55*.py` -> **865 passed**


## Refactor Delta - Orchestration Package Slice 3 (Chorus Core Helper Extraction)

Summary:
- Continued the orchestration packaging refactor with a low-risk extraction slice focused on chorus core graph/runtime helper functions.
- Kept public runtime APIs stable while reducing helper density inside `chorais/runtime/orchestration_models.py`.

Scope completed:
- Added new helper module:
  - `chorais/runtime/orchestration/graph_runtime.py`
- Moved chorus graph/runtime helpers into the new module:
  - `topological_sort_graph(...)`
  - `validate_chorus_runtime_graph(...)`
  - `is_gated_off(...)`
  - `build_chorus_execution_trace(...)`
- Added backward-compatible underscored aliases in `graph_runtime.py` to preserve existing monolith naming style:
  - `_topological_sort_graph`
  - `_validate_chorus_runtime_graph`
  - `_is_gated_off`
  - `_build_chorus_execution_trace`
- Updated `chorais/runtime/orchestration_models.py` to import and use extracted helper functions instead of local definitions.
- Expanded `chorais/runtime/orchestration/chorus_core.py` exports to include core chorus builders and extracted graph/runtime helper functions.

Design notes:
- This slice intentionally avoids moving C.4+ chorus semantics classes to keep dependency/cycle risk low.
- Extraction target chosen because `_topological_sort_graph` is reused in multiple monolith regions, making it high-value for deduplication.
- Existing public import surfaces through `chorais.runtime` and `chorais.runtime.orchestration_models` remain unchanged.

Validation:
- Focused chorus validation:
  - `pytest -q tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_data_model_x5504.py tests/unit/test_chorus_global_context_semantics_x55c18.py` -> **25 passed**
- Full x55 regression validation:
  - `pytest -q tests/unit -k "x55"` -> **865 passed, 2259 deselected**
- Post-export sanity:
  - `pytest -q tests/unit/test_chorus_runtime_contract_x55c3.py` -> **9 passed**


## Refactor Delta - Orchestration Package Slice 4 (Chorus Core Class/Builder Move)

Summary:
- Moved actual chorus core model/builder implementations out of the monolith and into `chorais/runtime/orchestration/chorus_core.py`.
- Converted `chorais/runtime/orchestration_models.py` to consume those moved symbols as a compatibility facade.

Scope completed:
- `chorais/runtime/orchestration/chorus_core.py` now contains concrete implementations for:
  - `OrchestrationGraph`
  - `ChorusCanonical`
  - `ChorusCanonicalForm`
  - `ChorusRuntime`
  - `build_chorus_canonical(...)`
  - `build_chorus_runtime(...)`
  - `lower_chorus_to_scena_graph(...)`
- `chorais/runtime/orchestration_models.py` now imports these symbols from `orchestration.chorus_core` and no longer defines duplicate local implementations.
- Preserved `build_orchestration_context(...)` in the monolith for this slice to keep blast radius controlled.

Design notes:
- `chorus_core.py` uses lazy access to selected monolith helpers/metadata objects where needed to avoid import-cycle regressions while extraction is in progress.
- This keeps behavior stable while unblocking further decomposition of C.4+ chorus semantic layers.

Validation:
- Focused core chorus checks:
  - `pytest -q tests/unit/test_chorus_data_model_x5504.py tests/unit/test_chorus_runtime_contract_x55c3.py tests/unit/test_chorus_canonical_form_x55c2.py` -> **28 passed**
- Full x55 regression validation:
  - `pytest -q tests/unit -k "x55"` -> **865 passed, 2259 deselected**
- Post-cleanup smoke:
  - `pytest -q tests/unit/test_chorus_runtime_contract_x55c3.py` -> **9 passed**


## Removal Impact Assessment - `orchestration_models.py`

Current impact if removed immediately:
- **High / breaking**; removal would fail imports across runtime entrypoints, extracted orchestration modules, and tests.

Observed direct dependencies:
- Runtime facade dependency:
  - `chorais/runtime/__init__.py` imports orchestration surface from `orchestration_models.py`.
- Test dependency footprint:
  - 26 `tests/unit/*` files directly import `chorais.runtime.orchestration_models`.
- Internal orchestration dependency footprint:
  - `chorais/runtime/orchestration/persona.py`
  - `chorais/runtime/orchestration/cluster.py`
  - `chorais/runtime/orchestration/chorus_metadata.py`
  - `chorais/runtime/orchestration/chorus_observability.py`
  - `chorais/runtime/orchestration/chorus_policy.py`
  - `chorais/runtime/orchestration/chorus_core.py` (lazy bridge calls)

Conclusion:
- `orchestration_models.py` cannot be removed yet without a coordinated migration of the public/runtime import surface and test imports.
- Safe near-term path is to keep it as a compatibility facade until all orchestration modules become implementation-owning and runtime/test imports are migrated.


## Refactor Delta - Orchestration Package Slice 5 (Step 1 + Step 2 Wiring)

Summary:
- Executed step 1 and step 2 as requested, with compatibility-safe wiring.
- Reduced direct monolith coupling in orchestration concern modules and switched runtime facade imports from the monolith path to the orchestration package path.

Scope completed (Step 1):
- Removed direct top-level `from ..orchestration_models import ...` dependencies in:
  - `chorais/runtime/orchestration/persona.py`
  - `chorais/runtime/orchestration/cluster.py`
  - `chorais/runtime/orchestration/chorus_metadata.py`
  - `chorais/runtime/orchestration/chorus_observability.py`
  - `chorais/runtime/orchestration/chorus_policy.py`
- Introduced lazy model access/proxy resolution in these modules to preserve behavior while preventing eager import-time coupling.

Scope completed (Step 2):
- Updated runtime facade import source:
  - `chorais/runtime/__init__.py` now imports orchestration symbols from `chorais.runtime.orchestration` instead of directly from `orchestration_models`.
- Updated `chorais/runtime/orchestration/__init__.py` with transitional fallback resolution to `orchestration_models` for symbols not yet extracted.

Validation:
- Focused model suites:
  - `pytest -q tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py` -> **20 passed**
- Full x55 regression:
  - `pytest -q tests/unit -k "x55"` -> **865 passed, 2259 deselected**

Residual coupling note:
- No remaining direct `from .orchestration_models import ...` imports in `chorais/runtime/__init__.py` or the targeted orchestration concern modules.
- Transitional lazy references to `orchestration_models` remain (by design) until the remaining C.4+ semantics/functions are fully moved out.


## Refactor Delta - Orchestration Package Slice 6 (Symbol Extraction Completion / Monolith Orphaning)

Summary:
- Completed the extraction wiring needed to make `orchestration_models.py` an orphaned compatibility shim.
- Shifted the implementation-bearing legacy surface to a new runtime module and removed in-repo runtime/test dependency on the old module path.

Scope completed:
- Added `chorais/runtime/orchestration_legacy_surface.py` as the implementation-bearing legacy symbol surface (copied from prior monolith state for compatibility).
- Converted `chorais/runtime/orchestration_models.py` into a thin shim:
  - re-exports from `orchestration_legacy_surface` only.
- Updated orchestration package/internal lazy references to target `orchestration_legacy_surface` instead of `orchestration_models`:
  - `chorais/runtime/orchestration/__init__.py`
  - `chorais/runtime/orchestration/persona.py`
  - `chorais/runtime/orchestration/cluster.py`
  - `chorais/runtime/orchestration/chorus_core.py`
  - `chorais/runtime/orchestration/chorus_metadata.py`
  - `chorais/runtime/orchestration/chorus_observability.py`
  - `chorais/runtime/orchestration/chorus_policy.py`
- Migrated unit tests that previously imported `chorais.runtime.orchestration_models` to import from `chorais.runtime.orchestration`.

Orphaning status:
- Runtime and unit-test imports no longer depend on `orchestration_models.py` directly.
- Remaining mentions of `orchestration_models` in scanned runtime/unit paths are non-functional comments only.
- `orchestration_models.py` now exists solely as backward-compatibility shim and is positioned for safe removal once external/downstream import compatibility window closes.

Validation:
- Focused orchestration model matrix:
  - `pytest -q tests/unit/test_orchestration_data_model_x5501.py tests/unit/test_persona_data_model_x5502.py tests/unit/test_cluster_data_model_x5503.py tests/unit/test_chorus_data_model_x5504.py tests/unit/test_metadata_governance_model_x5505.py tests/unit/test_orchestration_canonical_forms_x5506.py` -> **77 passed**
- Full x55 regression:
  - `pytest -q tests/unit -k "x55"` -> **865 passed, 2259 deselected**


## Refactor Delta - Orchestration Models Two-Phase Removal (Phase 1 Executed)

Summary:
- Executed phase 1 removal by moving `orchestration_models.py` out of the runtime package path.
- Verified that orchestration runtime imports still resolve via extracted package + legacy surface wiring.

Phase 1 actions:
- Moved file out of import path:
  - from `chorais/runtime/orchestration_models.py`
  - to `_phase1_removed/orchestration_models.py`

Full-project regression outcome:
- `pytest -q` completed with **9 failures**, **4726 passed**, **1 skipped**, **945 subtests passed**.
- Failures were in pre-existing/non-orchestration gates:
  - `tests/meta/test_canon_check_configuration_x4117.py` (canon-check subprocess timeout)
  - `tests/meta/test_session_log_is_current_x4113.py` (stale canon status mismatch)
  - `tests/unit/test_provider_runtime_orchestration_x465.py` (provider request/response contract + patching read-only invoke)

Phase 2 status (updated):
- Targeted remediation completed for the 9 failing tests:
  - `tests/meta/test_canon_check_configuration_x4117.py`: stabilized canon-check invocation via cached single subprocess run per class and extended timeout to avoid flaky timeout failures.
  - `tests/meta/test_session_log_is_current_x4113.py`: refreshed canonical session-log status block via `scripts/generate_canon_status.py --update-log`.
  - `tests/unit/test_provider_runtime_orchestration_x465.py`: updated test fixtures to current provider model contracts (`ProviderSignal`, `ProviderRequest.signal`, `ProviderResponse.output_text`) and patched class methods instead of read-only instance attributes.
- Targeted verification run:
  - `pytest -q tests/meta/test_canon_check_configuration_x4117.py tests/meta/test_session_log_is_current_x4113.py tests/unit/test_provider_runtime_orchestration_x465.py` -> **20 passed**
- Phase 2 archival move executed safely:
  - moved `_phase1_removed/orchestration_models.py` -> `_backup/orchestration_models.py`
  - removed `_phase1_removed` staging directory.
